"use strict";

const names = { hiiro: "天宮 陽彩", rinka: "黒羽 凛花", suiha: "風見 翠葉" };
const backgrounds = {
  day: { src: "art/station-day.webp", alt: "白天的海边车站，木棚下挂着玻璃风铃", label: "海边车站 · 午后" },
  dusk: { src: "art/station-dusk.webp", alt: "同一座海边车站入黄昏，海面映着晚霞", label: "海边车站 · 黄昏" },
  cg: { src: "art/reunion-cg.webp", alt: "晚霞下，凛花把夹着旧车票的红色硬壳书递给陽彩", label: "海边车站 · 黄昏", kind: "cg" },
  boardwalk: { src: "art/boardwalk.webp", alt: "沿海步道绕过山脚，蓝紫色海浪拍打岩岸", label: "海边步道 · 蓝调时刻" },
  waiting: { src: "art/waiting-room.webp", alt: "木窗外是入夜的海岸，候车室亮着琥珀色的吊灯", label: "临海候车室 · 入夜" },
  "coast-cg": { src: "art/coast-cg.webp", alt: "陽彩把录音机朝向海面，翠葉倚着栏杆听浪", label: "海边步道 · 海浪的声音", kind: "cg" },
  "waiting-cg": { src: "art/waiting-cg.webp", alt: "凛花俯身在旧车票的背面写字，陽彩在旁看着", label: "临海候车室 · 车票背面", kind: "cg" },
};
const story = {
  arrival: {
    view: "day",
    text: "下行列车还有十七分钟。海风先到了，吹得木棚下的玻璃风铃一声接一声。",
    next: "voice",
  },
  voice: {
    view: "day", hiiro: "base", speaker: "hiiro",
    text: "风铃还在老地方。等一下……凛花？",
    next: "reunion",
  },
  reunion: {
    view: "day", hiiro: "surprise", rinka: "base", speaker: "hiiro",
    text: "我以为你已经坐上一班车走了。",
    next: "book",
  },
  book: {
    view: "day", hiiro: "base", rinka: "serious", speaker: "rinka",
    text: "本来是那样打算的。可你的书还在我这里。",
    next: "hesitation",
  },
  hesitation: {
    view: "day", hiiro: "shy", rinka: "serious", speaker: "hiiro",
    text: "上次走得太急了。我有句话……一直没来得及说。",
    next: "choice",
  },
  choice: {
    view: "day", hiiro: "shy", rinka: "base",
    text: "陽彩把手里的录音机握紧了一点。",
    choices: [
      { label: "你一直带着这本书吗？", next: "kept" },
      { label: "再陪我等一班车吧。", next: "wait" },
    ],
  },
  kept: {
    view: "day", hiiro: "shy", rinka: "moved", speaker: "rinka",
    text: "嗯。每次路过这里，我都会顺手把它带上。今天总算没白带。",
    next: "sunset",
  },
  wait: {
    view: "day", hiiro: "shy", rinka: "warm", speaker: "rinka",
    text: "可以。那就坐长椅吧，我还记得你最喜欢靠窗的那一头。",
    next: "sunset",
  },
  sunset: {
    view: "dusk", hiiro: "base", rinka: "base",
    text: "她们坐到了下一班车也开走。风渐渐凉了，海面上最后一层蓝退成浅金。",
    next: "ticket",
  },
  ticket: {
    view: "dusk", hiiro: "surprise", rinka: "moved", speaker: "rinka",
    text: "书里夹着那天的车票。其实我想还给你的，是那张。",
    next: "promise",
  },
  promise: {
    view: "dusk", hiiro: "relief", rinka: "base", speaker: "hiiro",
    text: "那就先夹回去。下次我们一起走，我还想再录一次这里的风声。",
    next: "answer",
  },
  answer: {
    view: "dusk", hiiro: "base", rinka: "warm", speaker: "rinka",
    text: "好。下次见面，你直接喊我的名字就行。",
    next: "hand-off",
  },
  "hand-off": {
    view: "cg",
    text: "凛花把书递过来，陽彩伸手接住。旧车票还夹在原来的那一页。",
    next: "ending",
  },
  ending: {
    view: "cg",
    text: "风铃又响了一声。这一次，谁都没有急着赶车。",
    next: "branch-choice",
  },
  "branch-choice": {
    view: "dusk",
    text: "候车室亮了灯。离末班车还有一点时间，站外的小路也还看得见。",
    choices: [
      { label: "沿海边步道走走", next: "coast-arrive" },
      { label: "和凛花去候车室", next: "waiting-arrive" },
    ],
  },
  "coast-arrive": {
    view: "boardwalk", hiiro: "base", suiha: "listen", speaker: "suiha",
    text: "嘘。浪退下去的时候，你仔细听，石子会响。",
    next: "coast-recorder",
  },
  "coast-recorder": {
    view: "boardwalk", hiiro: "base", suiha: "surprise", speaker: "hiiro",
    text: "我带了录音机。翠葉，你要不要听听它收进去的声音？",
    next: "coast-laugh",
  },
  "coast-laugh": {
    view: "boardwalk", hiiro: "relief", suiha: "smile", speaker: "suiha",
    text: "原来连我的笑也会录进去。那你留着吧，下次放给我听。",
    next: "coast-end",
  },
  "coast-end": {
    view: "coast-cg",
    text: "陽彩把录音机转向海面。等下一道浪退去，翠葉才在她耳边小声说，听，就是这个。",
    next: "branch-choice", button: "回到分岔",
  },
  "waiting-arrive": {
    view: "waiting", hiiro: "base", rinka: "serious", speaker: "rinka",
    text: "坐这儿吧，灯底下亮一点。你把车票翻过来看看。",
    next: "waiting-ticket",
  },
  "waiting-ticket": {
    view: "waiting", hiiro: "surprise", rinka: "base", speaker: "hiiro",
    text: "原来背面还是空的。要把下次的日期写上去吗？",
    next: "waiting-promise",
  },
  "waiting-promise": {
    view: "waiting", hiiro: "shy", rinka: "warm", speaker: "rinka",
    text: "日期慢慢定。我先写一件已经说好的事。",
    next: "waiting-end",
  },
  "waiting-end": {
    view: "waiting-cg",
    text: "凛花只写了五个字。下次一起走。墨水干了，陽彩才把票夹回书里。",
    next: "branch-choice", button: "回到分岔",
  },
};

const stage = document.querySelector("#stage");
const scenery = document.querySelector("#scenery");
const place = document.querySelector("#place");
const dialogue = document.querySelector("#dialogue");
const speaker = document.querySelector("#speaker");
const line = document.querySelector("#line");
const choices = document.querySelector("#choices");
const next = document.querySelector("#next");
const hide = document.querySelector("#hide");
const restart = document.querySelector("#restart");
const actors = {
  hiiro: document.querySelector("#hiiro"),
  rinka: document.querySelector("#rinka"),
  suiha: document.querySelector("#suiha"),
};

let current = "arrival";
let hidden = false;

function spritePath(actor, expression) {
  return "art/sprites/" + actor + "/" + expression + ".webp";
}

function setActor(actor, expression, active) {
  const image = actors[actor];
  image.hidden = !expression;
  if (!expression) return;
  const source = spritePath(actor, expression);
  if (image.getAttribute("src") !== source) image.src = source;
  image.classList.toggle("listening", !active);
}

function setHidden(value) {
  hidden = value;
  dialogue.hidden = value;
  stage.classList.toggle("clean-view", value);
  hide.textContent = value ? "显示对话" : "隐藏对话";
  hide.setAttribute("aria-pressed", String(value));
}

function show(id, focusChoice = false) {
  const entry = story[id];
  current = id;
  stage.dataset.view = entry.view;
  stage.dataset.speaker = entry.speaker || "narrator";
  const bg = backgrounds[entry.view];
  stage.dataset.kind = bg.kind || "background";
  if (scenery.getAttribute("src") !== bg.src) scenery.src = bg.src;
  scenery.alt = bg.alt;
  place.textContent = bg.label;
  speaker.textContent = names[entry.speaker] || "旁白";
  line.textContent = entry.text;
  for (const actor of Object.keys(actors)) setActor(actor, entry[actor], actor === entry.speaker);

  choices.replaceChildren();
  choices.hidden = !entry.choices;
  next.hidden = Boolean(entry.choices);
  next.textContent = entry.button || "继续";
  if (entry.choices) {
    for (const choice of entry.choices) {
      const option = document.createElement("button");
      option.className = "option";
      option.type = "button";
      option.textContent = choice.label;
      option.addEventListener("click", () => {
        show(choice.next);
        next.focus();
      });
      choices.appendChild(option);
    }
    if (focusChoice) choices.querySelector("button").focus();
  }
}

function advance() {
  if (hidden || story[current].choices) return;
  show(story[current].next, true);
}

next.addEventListener("click", advance);
hide.addEventListener("click", () => setHidden(!hidden));
restart.addEventListener("click", () => {
  setHidden(false);
  show("arrival");
});
document.addEventListener("keydown", (event) => {
  if (event.altKey || event.ctrlKey || event.metaKey || event.repeat) return;
  if (event.key.toLowerCase() === "h") {
    setHidden(!hidden);
  } else if (event.key === "ArrowRight") {
    event.preventDefault();
    advance();
  } else if ((event.key === " " || event.key === "Enter") &&
             !(event.target instanceof HTMLElement && event.target.closest("a, button"))) {
    event.preventDefault();
    advance();
  } else if ((event.key === "1" || event.key === "2") && !hidden && story[current].choices) {
    choices.children[Number(event.key) - 1]?.click();
  }
});

show("arrival");
window.addEventListener("load", () => {
  const art = new Set(Object.values(backgrounds).map(({ src }) => src));
  for (const entry of Object.values(story)) {
    for (const actor of Object.keys(actors)) {
      if (entry[actor]) art.add(spritePath(actor, entry[actor]));
    }
  }
  for (const source of art) {
    const image = new Image();
    image.src = source;
  }
}, { once: true });
