"use strict";

const names = { hiiro: "天宮 陽彩", rinka: "黒羽 凛花" };
const backgrounds = {
  day: { src: "art/station-day.webp", alt: "白天的海边车站，木棚下挂着玻璃风铃", label: "海边车站 · 午后" },
  dusk: { src: "art/station-dusk.webp", alt: "同一座海边车站入黄昏，海面映着晚霞", label: "海边车站 · 黄昏" },
  cg: { src: "art/reunion-cg.webp", alt: "晚霞下，凛花把夹着旧车票的红色硬壳书递给陽彩", label: "海边车站 · 黄昏" },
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
    end: true,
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
  if (scenery.getAttribute("src") !== bg.src) scenery.src = bg.src;
  scenery.alt = bg.alt;
  place.textContent = bg.label;
  speaker.textContent = names[entry.speaker] || "旁白";
  line.textContent = entry.text;
  for (const actor of Object.keys(actors)) setActor(actor, entry[actor], actor === entry.speaker);

  choices.replaceChildren();
  choices.hidden = !entry.choices;
  next.hidden = Boolean(entry.choices);
  next.textContent = entry.end ? "重新开始" : "继续";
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
  show(story[current].end ? "arrival" : story[current].next, true);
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
