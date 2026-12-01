"use strict";

const shared = "../assets/1122_galgame女主_配色变体/live2d/";
const characters = [
  ["amamiya-hiiro", "天宮 陽彩", "Amamiya Hiiro", "v3", ["#f9dfd8", "#eac5d1", "#bc8da2"]],
  ["kuroba-rinka", "黒羽 凛花", "Kuroba Rinka", "v3", ["#f9e4e5", "#dfbcc8", "#a67797"]],
  ["kazami-suiha", "風見 翠葉", "Kazami Suiha", "v3", ["#eef3da", "#d3e1c9", "#93ae9a"]],
  ["shirasaki-satsuki", "白崎 咲月", "Shirasaki Satsuki", "v4", ["#e7edf9", "#d3d9ed", "#9a9ec1"]],
  ["momoi-rion", "桃井 璃音", "Momoi Rion", "v4", ["#ffe3ec", "#f0c1d7", "#c387ae"]],
  ["kagura-akari", "神楽 灯里", "Kagura Akari", "v4", ["#ffe7ce", "#f0d0bd", "#bd9397"]],
  ["hoshimi-ren", "星見 戀", "Hoshimi Ren", "v5", ["#f7e9d8", "#e4c8cc", "#ad8396"]],
  ["makino-hayate", "槙野 颯", "Makino Hayate", "v5", ["#e5f2e7", "#bddee0", "#79a3a0"]],
  ["segawa-ruri", "瀬川 瑠璃", "Segawa Ruri", "v5", ["#ede5f8", "#cfc1de", "#9881ac"]],
  ["yukine", "雪音", "Yukine", "", ["#e0f0f7", "#bfd5e6", "#91a9cb"]],
  ["wakaba", "若叶", "Wakaba", "", ["#e8f3db", "#c2dfca", "#86ae9d"]],
  ["shion", "紫苑", "Shion", "", ["#efe3fa", "#d8c7ed", "#a087be"]],
].map(([id, name, roman, cast, colors]) => ({
  id, name, roman, colors,
  collection: cast ? "卡司 " + cast : "初版卡司",
  path: cast ? `../cast-${cast}/${id}/live2d/` : shared + id + "/",
}));

const byId = id => document.getElementById(id);
const stage = byId("stage");
const poster = byId("poster");
const canvas = byId("portrait");
const context = canvas.getContext("2d");
const controls = byId("controls");
const autoplay = byId("autoplay");
const roster = byId("roster");
const views = byId("views");
const retry = byId("retry");
const profile = byId("profile");
const profileBody = byId("profile-body");
const mouths = [...controls.querySelectorAll("[data-mouth]")];
const reducedMotion = matchMedia("(prefers-reduced-motion: reduce)");
const cache = new Map();
const wardrobe = {
  "amamiya-hiiro": ["outfit-", "outfit-03-", "outfit-04-", "light-looks-", "hiiro-looks-", "hiiro-looks-10-12-"],
  "shirasaki-satsuki": ["outfit-", "outfit-03-", "outfit-04-", "light-looks-", "satsuki-look-07-"],
  "kuroba-rinka": ["outfit-", "outfit-03-", "outfit-04-", "light-looks-", "rinka-looks-"],
  "kazami-suiha": ["outfit-"],
  "hoshimi-ren": ["summer-draw-"],
  "momoi-rion": ["summer-draw-"],
  "kagura-akari": ["summer-draw-"],
  "makino-hayate": ["summer-four-"],
  "segawa-ruri": ["summer-four-"],
  yukine: ["summer-"],
  wakaba: ["summer-"],
  shion: ["summer-"],
};
const outfitLinks = document.querySelectorAll("[data-outfit-anchor]");
const syllables = ["Closed", "A", "I", "U", "E", "O", "Closed"];

let selected;
let rig;
let camera = "bust";
let playing = !reducedMotion.matches;
let mouth = null;
let action = null;
let start = performance.now();
let frameRequest = 0;
let lastPaint = 0;
let profileRequest;

function selectButtons(container, dataKey, value) {
  for (const button of container.querySelectorAll(`[data-${dataKey}]`)) {
    button.setAttribute("aria-pressed", String(button.dataset[dataKey] === value));
  }
}

function renderControlState() {
  autoplay.setAttribute("aria-pressed", String(playing));
  byId("autoplay-label").textContent = playing ? "暂停动画" : "自动演示";
  for (const button of mouths) button.setAttribute("aria-pressed", String(button.dataset.mouth === mouth));
}

async function loadRig(character) {
  const response = await fetch(character.path + "layers.json");
  if (!response.ok) throw new Error("Could not retrieve " + character.id);
  const manifest = await response.json();
  const parts = await Promise.all(manifest.parts
    .filter(part => part.defaultVisible || /^(Eye|Mouth)_/.test(part.name))
    .sort((a, b) => a.drawOrder - b.drawOrder)
    .map(async part => {
      const image = new Image();
      image.src = character.path + part.png;
      await image.decode();
      return { ...part, image };
    }));
  const surface = document.createElement("canvas");
  [surface.width, surface.height] = manifest.canvas;
  const skin = parts.find(part => part.name === "Face_Skin");
  const hair = manifest.suggestedParameters.ParamHairSide;
  const breath = manifest.suggestedParameters.ParamBreath;
  return {
    surface, parts, hair,
    shoulderTravel: breath.previewShoulderMaxPixels ?? 3.4,
    centerX: skin.position[0] + skin.size[0] / 2,
    originalMouth: parts.find(part => part.name.startsWith("Mouth_") && part.defaultVisible).name.slice(6),
    context: surface.getContext("2d"),
  };
}

function cachedRig(character) {
  if (!cache.has(character.id)) {
    cache.set(character.id, loadRig(character).catch(error => {
      cache.delete(character.id);
      throw error;
    }));
  }
  return cache.get(character.id);
}

function setLoadState(state) {
  stage.dataset.state = state;
  stage.setAttribute("aria-busy", String(state === "loading"));
  controls.disabled = state !== "ready";
  retry.hidden = state !== "error";
  byId("status").textContent = state === "error" ? "图层加载失败" : state === "loading" ? "正在加载图层" : "";
}

async function showCharacter(character) {
  selected = character;
  rig = null;
  mouth = null;
  action = null;
  byId("collection").textContent = character.collection;
  byId("character-name").textContent = character.name;
  byId("roman-name").textContent = character.roman;
  canvas.setAttribute("aria-label", character.name + "的动态半身立绘");
  byId("psd-link").href = character.path + character.id + "_import.psd";
  byId("clip-link").href = character.path + "motion-preview.webp";
  for (const link of outfitLinks) {
    link.hidden = !wardrobe[character.id]?.includes(link.dataset.outfitAnchor);
    link.href = "../#" + link.dataset.outfitAnchor + character.id;
  }
  poster.src = character.path + "neutral-preview.png";
  for (const [index, color] of ["light", "middle", "dark"].entries()) {
    stage.style.setProperty("--stage-" + color, character.colors[index]);
  }
  selectButtons(roster, "character", character.id);
  setLoadState("loading");
  renderControlState();
  if (profile.open) renderProfile();
  try {
    const loaded = await cachedRig(character);
    if (character !== selected) return;
    rig = loaded;
    start = performance.now();
    draw(start);
    setLoadState("ready");
    if (playing) schedule();
  } catch (error) {
    if (character === selected) setLoadState("error");
    console.error(error);
  }
}

function loadProfiles() {
  profileRequest ??= fetch("character-notes.json").then(response => {
    if (!response.ok) throw new Error("Could not retrieve character notes");
    return response.json();
  }).catch(error => {
    profileRequest = undefined;
    throw error;
  });
  return profileRequest;
}

function setPrompt(prefix, prompt) {
  byId(prefix + "-en").textContent = prompt.en;
  byId(prefix + "-zh").textContent = prompt.zh;
  const source = byId(prefix + "-source");
  source.href = "https://github.com/ssttmkkw-hue/galgame-image-gen/blob/main/" + prompt.source;
}

async function renderProfile() {
  const character = selected;
  const content = byId("profile-content");
  const status = byId("profile-status");
  const retryProfile = byId("profile-retry");
  byId("profile-name").textContent = character.name;
  content.hidden = true;
  retryProfile.hidden = true;
  status.textContent = "正在加载角色资料";
  try {
    const notes = await loadProfiles();
    if (!profile.open || character !== selected) return;
    const note = notes.characters[character.id];
    byId("profile-thumb").src = "thumbs/" + character.id + ".webp";
    byId("profile-thumb").style.backgroundColor = character.colors[1];
    byId("profile-bio").textContent = note.bio;
    byId("profile-design").textContent = note.design;
    setPrompt("profile", note.prompt);
    const extra = note.uniform || notes.styles[note.style];
    const details = byId("extra-prompt");
    details.hidden = !extra;
    details.open = false;
    if (extra) {
      byId("extra-title").textContent = extra.title;
      setPrompt("extra", extra);
    }
    status.textContent = "";
    content.hidden = false;
    profileBody.scrollTop = 0;
  } catch (error) {
    if (!profile.open || character !== selected) return;
    status.textContent = "角色资料加载失败";
    retryProfile.hidden = false;
  }
}

function drawHair(target, part, swing, root) {
  const [left, top] = part.position;
  const [width, height] = part.size;
  const fixed = Math.min(height, Math.max(0, Math.ceil(root - top)));
  if (fixed > 0) target.drawImage(part.image, 0, 0, width, fixed, left, top, width, fixed);
  for (let y = fixed; y < height; y += 6) {
    const rows = Math.min(6, height - y);
    const weight = ((y + rows / 2 - fixed) / (height - fixed)) ** 1.4;
    target.drawImage(part.image, 0, y, width, rows, left + swing * weight, top + y, width, rows);
  }
}

function blink(time) {
  if (time < 0 || time >= 260) return "Open";
  return time >= 65 && time < 180 ? "Closed" : "Half";
}

function motionAt(now) {
  const time = playing ? now - start : 0;
  const cycle = time % 5400;
  const speech = Math.floor((cycle - 690) / 160);
  const manualTime = action ? now - action.start : 0;
  const manualSpeech = action?.name === "speak";
  const motion = {
    left: blink(cycle - 3320),
    right: blink(cycle - 3320),
    mouth: mouth || (playing && speech >= 0 && syllables[speech]) || rig.originalMouth,
    swing: playing ? Math.sin(time / 515) * rig.hair.previewMaxPixels : 0,
    breath: playing ? (.5 - .5 * Math.cos(time / 590)) * rig.shoulderTravel : 0,
  };
  if (action && manualTime < (manualSpeech ? 1060 : 260)) {
    if (manualSpeech) motion.mouth = syllables[Math.floor(manualTime / 155)];
    if (action.name === "blink" || action.name === "left") motion.left = blink(manualTime);
    if (action.name === "blink" || action.name === "right") motion.right = blink(manualTime);
  } else {
    action = null;
  }
  return motion;
}

function paintPortrait(active, breath) {
  const { surface, centerX } = active;
  const { width, height } = surface;
  const scale = (canvas.height - 20) / (height * (camera === "close" ? .55 : .89));
  context.resetTransform();
  context.clearRect(0, 0, canvas.width, canvas.height);
  context.setTransform(scale, 0, 0, scale, canvas.width / 2 - centerX * scale, 20);
  if (!breath) {
    context.drawImage(surface, 0, 0);
    return;
  }
  // Keep the face fixed while the shoulders lift and the movement fades toward the waist.
  context.drawImage(surface, 0, 0, width, 316, 0, 0, width, 316);
  const sample = y => y + breath * Math.min((y - 316) / 120, 1) * Math.min((height - y) / 240, 1);
  for (let y = 316; y < height; y += 12) {
    const next = Math.min(y + 12, height);
    const sourceY = sample(y);
    context.drawImage(surface, 0, sourceY, width, sample(next) - sourceY, 0, y, width, next - y);
  }
}

function draw(now) {
  const movement = motionAt(now);
  const { context: target, surface, parts, hair } = rig;
  const expression = new Set([
    "Eye_L_" + movement.left, "Eye_R_" + movement.right, "Mouth_" + movement.mouth,
  ]);
  target.clearRect(0, 0, surface.width, surface.height);
  for (const part of parts) {
    if (/^(Eye|Mouth)_/.test(part.name)) {
      if (expression.has(part.name)) target.drawImage(part.image, ...part.position);
    } else if (movement.swing && hair.textures.includes(part.name)) {
      const side = part.name.startsWith("Hair_L") ? 1 : -.72;
      drawHair(target, part, movement.swing * side, hair.rootFixedAboveY);
    } else {
      target.drawImage(part.image, ...part.position);
    }
  }
  paintPortrait(rig, movement.breath);
  lastPaint = now;
}

function schedule() {
  if (frameRequest) return;
  frameRequest = requestAnimationFrame(now => {
    frameRequest = 0;
    if (!rig) return;
    if (now - lastPaint >= 1000 / 32) draw(now);
    if (playing || action) schedule();
  });
}

function hashCharacter() {
  return characters.find(character => "#" + character.id === location.hash) || characters[0];
}

byId("cast-count").textContent = characters.length + " 位角色";
for (const character of characters) {
  const tile = document.createElement("button");
  tile.className = "character";
  tile.type = "button";
  tile.dataset.character = character.id;
  tile.style.setProperty("--thumb-color", character.colors[1]);
  const image = new Image(192, 160);
  image.src = "thumbs/" + character.id + ".webp";
  image.alt = "";
  image.decoding = "async";
  const label = document.createElement("span");
  label.textContent = character.name;
  tile.append(image, label);
  tile.addEventListener("click", () => {
    if (character !== selected) {
      history.replaceState(null, "", "#" + character.id);
      showCharacter(character);
    }
    if (stage.getBoundingClientRect().top < 0) {
      stage.scrollIntoView({ block: "start", behavior: reducedMotion.matches ? "instant" : "smooth" });
    }
  });
  roster.append(tile);
}

views.addEventListener("click", event => {
  const button = event.target.closest("[data-view]");
  if (!button) return;
  camera = button.dataset.view;
  selectButtons(views, "view", camera);
  if (rig) draw(performance.now());
});

controls.addEventListener("click", event => {
  const button = event.target.closest("button");
  if (!rig || !button) return;
  const now = performance.now();
  if (button === autoplay) {
    playing = !playing;
    action = null;
    if (playing) {
      start = now;
      mouth = null;
    }
  } else if (button.dataset.action) {
    action = { name: button.dataset.action, start: now };
  } else if (button.dataset.mouth) {
    action = null;
    mouth = mouth === button.dataset.mouth ? null : button.dataset.mouth;
  }
  renderControlState();
  draw(now);
  if (playing || action) schedule();
});

retry.addEventListener("click", () => showCharacter(selected));
byId("open-profile").addEventListener("click", () => {
  profile.showModal();
  renderProfile();
});
byId("profile-retry").addEventListener("click", renderProfile);
byId("jump-translation").addEventListener("click", () => {
  const heading = byId("translation-title");
  heading.focus({ preventScroll: true });
  heading.scrollIntoView({ block: "start" });
});
window.addEventListener("hashchange", () => {
  const character = hashCharacter();
  if (character !== selected) showCharacter(character);
});
showCharacter(hashCharacter());
