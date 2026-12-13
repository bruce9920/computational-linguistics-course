"use strict";
// Dependency-free DOM behavior tests for the Day 03 lesson.
// These tests execute the real course-interactions.js in Node's VM.

const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const rootDir = path.resolve(__dirname, "..");
const scriptPath = path.join(rootDir, "docs/javascripts/course-interactions.js");

class FakeElement {
  constructor({tagName="DIV", dataset={}, classes=[], value="", text=""}={}) {
    this.tagName = tagName.toUpperCase();
    this.dataset = {...dataset};
    this.value = value;
    this.disabled = false;
    this.hidden = false;
    this.style = {};
    this.attributes = {};
    this.listeners = {};
    this.children = [];
    this.parentNode = null;
    this._text = String(text);
    this._classes = new Set(classes);
    this.classList = {
      add: (...names) => names.forEach(name => this._classes.add(name)),
      remove: (...names) => names.forEach(name => this._classes.delete(name)),
      contains: name => this._classes.has(name),
      toggle: (name, force) => {
        const shouldAdd = force === undefined ? !this._classes.has(name) : Boolean(force);
        if (shouldAdd) this._classes.add(name);
        else this._classes.delete(name);
        return shouldAdd;
      }
    };
  }

  get className() { return [...this._classes].join(" "); }
  set className(value) { this._classes = new Set(String(value).split(/\s+/).filter(Boolean)); }

  get textContent() {
    return this._text + this.children.map(child => child.textContent).join("");
  }
  set textContent(value) {
    this._text = String(value ?? "");
    this.children.forEach(child => { child.parentNode = null; });
    this.children = [];
  }

  append(...nodes) {
    for (const node of nodes) {
      const child = typeof node === "string" ? new FakeElement({tagName:"#text", text:node}) : node;
      child.parentNode = this;
      this.children.push(child);
    }
  }
  appendChild(node) { this.append(node); return node; }
  replaceChildren(...nodes) {
    this.children.forEach(child => { child.parentNode = null; });
    this._text = "";
    this.children = [];
    this.append(...nodes);
  }

  setAttribute(name, value) { this.attributes[name] = String(value); }
  getAttribute(name) { return Object.prototype.hasOwnProperty.call(this.attributes, name) ? this.attributes[name] : null; }
  removeAttribute(name) { delete this.attributes[name]; }

  addEventListener(type, handler) {
    (this.listeners[type] ||= []).push(handler);
  }
  dispatch(type) {
    const event = {type, target:this, currentTarget:null};
    let node = this;
    while (node) {
      event.currentTarget = node;
      for (const handler of node.listeners[type] || []) handler(event);
      node = node.parentNode;
    }
  }
  click() {
    // Native disabled buttons do not dispatch click events.
    if (this.disabled) return;
    this.dispatch("click");
  }
  change() { this.dispatch("change"); }

  contains(candidate) {
    for (let node = candidate; node; node = node.parentNode) {
      if (node === this) return true;
    }
    return false;
  }

  matches(selector) {
    if (selector === "button") return this.tagName === "BUTTON";
    if (selector === "section") return this.tagName === "SECTION";
    if (selector.startsWith(".")) return this._classes.has(selector.slice(1));
    const dataMatch = selector.match(/^\[data-([a-z0-9-]+)(?:="([^"]*)")?\]$/i);
    if (dataMatch) {
      const key = dataMatch[1].replace(/-([a-z])/g, (_, letter) => letter.toUpperCase());
      if (!Object.prototype.hasOwnProperty.call(this.dataset, key)) return false;
      return dataMatch[2] === undefined || String(this.dataset[key]) === dataMatch[2];
    }
    return false;
  }

  closest(selector) {
    for (let node = this; node; node = node.parentNode) {
      if (node.matches(selector)) return node;
    }
    return null;
  }

  querySelectorAll(selector) {
    const found = [];
    const visit = node => {
      for (const child of node.children) {
        if (child.matches(selector)) found.push(child);
        visit(child);
      }
    };
    visit(this);
    return found;
  }
  querySelector(selector) { return this.querySelectorAll(selector)[0] || null; }
}

function makeDocument(roots) {
  return {
    currentScript: null,
    querySelectorAll(selector) { return roots.filter(root => root.matches(selector)); },
    createElement(tagName) { return new FakeElement({tagName}); },
    createTextNode(text) { return new FakeElement({tagName:"#text", text}); }
  };
}

function makeSamplingWidget() {
  const root = new FakeElement({dataset:{clWidget:"day3-sampling"}});
  const select = new FakeElement({tagName:"SELECT", dataset:{clSampleChoice:""}, value:"convenience"});
  const bars = new FakeElement({dataset:{clSampleBars:""}});
  const feedback = new FakeElement({dataset:{clSampleResult:""}});
  root.append(select, bars, feedback);
  return {root, select, bars, feedback};
}

function makeAgreementWidget() {
  const root = new FakeElement({dataset:{clWidget:"day3-agreement"}});
  const grid = new FakeElement({dataset:{clAgreementTable:""}});
  const po = new FakeElement({dataset:{clPo:""}});
  const pe = new FakeElement({dataset:{clPe:""}});
  const kappa = new FakeElement({dataset:{clKappa:""}});
  const notice = new FakeElement({dataset:{clAgreementNotice:""}});
  const reset = new FakeElement({tagName:"BUTTON", dataset:{clAgreementReset:""}});
  root.append(grid, po, pe, kappa, notice, reset);
  return {root, grid, po, pe, kappa, notice, reset};
}

function makeDrawWidget() {
  const root = new FakeElement({dataset:{clWidget:"day3-draw"}});
  const count = new FakeElement({tagName:"SELECT", dataset:{clDrawCount:""}, value:"2"});
  const seed = new FakeElement({tagName:"INPUT", dataset:{clDrawSeed:""}, value:"2026"});
  const run = new FakeElement({tagName:"BUTTON", dataset:{clDrawRun:""}});
  const results = new FakeElement({dataset:{clDrawResults:""}});
  root.append(count, seed, run, results);
  return {root, count, seed, run, results};
}

function makeQuizWidget() {
  const root = new FakeElement({dataset:{clQuiz:""}});
  const correct = ["B", "C", "D", "B", "C"];
  const questions = correct.map(answer => {
    const question = new FakeElement({
      tagName:"SECTION",
      dataset:{correct:answer},
      classes:["cl-question"]
    });
    const options = ["A","B","C","D"].map(option => {
      const button = new FakeElement({tagName:"BUTTON", dataset:{option}});
      button.textContent = option;
      question.append(button);
      return button;
    });
    const explanation = new FakeElement({tagName:"P", classes:["cl-explanation"]});
    explanation.hidden = true;
    question.append(explanation);
    root.append(question);
    return {question, options, explanation};
  });
  const check = new FakeElement({tagName:"BUTTON", dataset:{clCheck:""}});
  const reset = new FakeElement({tagName:"BUTTON", dataset:{clReset:""}});
  const feedback = new FakeElement({dataset:{clFeedback:""}});
  root.append(check, reset, feedback);
  return {root, questions, check, reset, feedback};
}

const sampling = makeSamplingWidget();
const agreement = makeAgreementWidget();
const draw = makeDrawWidget();
const quiz = makeQuizWidget();
const roots = [sampling.root, agreement.root, draw.root, quiz.root];
const document = makeDocument(roots);
const window = {
  document$: {
    subscribe(callback) { callback(); }
  }
};
const source = fs.readFileSync(scriptPath, "utf8");
vm.runInNewContext(source, {window, document}, {filename:scriptPath});

function sampleCounts(widget) {
  return widget.bars.children.map(item => {
    const title = item.children[0].textContent;
    return Number(title.match(/·\s*(\d+)/)[1]);
  });
}
function extractIds(element) {
  return element.textContent.match(/\b[NAS]\d{2}\b/g) || [];
}

// 1. Sampling strategy selector updates all three visual bars and the result.
assert.deepEqual(sampleCounts(sampling), [12,0,0]);
assert.equal(sampling.bars.children[0].children[1].children[0].style.width, "100%");
assert.match(sampling.feedback.textContent, /新闻 12，学术 0，社交 0/);

sampling.select.value = "proportional";
sampling.select.change();
assert.deepEqual(sampleCounts(sampling), [6,3,3]);
assert.deepEqual(
  sampling.bars.children.map(item => item.children[1].children[0].style.width),
  ["50%","25%","25%"]
);
assert.match(sampling.feedback.textContent, /新闻 6，学术 3，社交 3/);

sampling.select.value = "balanced";
sampling.select.change();
assert.deepEqual(sampleCounts(sampling), [4,4,4]);
assert.deepEqual(
  sampling.bars.children.map(item => item.children[1].children[0].style.width),
  ["33.33333333333333%","33.33333333333333%","33.33333333333333%"]
);
assert.match(sampling.feedback.textContent, /新闻 4，学术 4，社交 4/);

// 2. Cohen's kappa recomputes after every label change; toggle semantics are exposed.
assert.equal(agreement.po.textContent, "0.750");
assert.equal(agreement.pe.textContent, "0.531");
assert.equal(agreement.kappa.textContent, "0.467");
let agreementButtons = agreement.grid.querySelectorAll("button");
assert.equal(agreementButtons.length, 16);
assert.equal(agreementButtons[0].getAttribute("aria-pressed"), "true");
assert.match(agreementButtons[0].getAttribute("aria-label"), /当前标签 POS/);
agreementButtons[0].click();
assert.equal(agreementButtons[0].textContent, "NEG");
assert.equal(agreementButtons[0].getAttribute("aria-pressed"), "false");
assert.match(agreementButtons[0].getAttribute("aria-label"), /当前标签 NEG/);
assert.equal(agreement.po.textContent, "0.625");
assert.equal(agreement.pe.textContent, "0.500");
assert.equal(agreement.kappa.textContent, "0.250");

// All-POS edge case: Po=1 and Pe=1, so kappa must be shown as undefined.
agreementButtons = agreement.grid.querySelectorAll("button");
for (const button of agreementButtons) {
  if (button.textContent === "NEG") button.click();
}
assert.equal(agreement.po.textContent, "1.000");
assert.equal(agreement.pe.textContent, "1.000");
assert.equal(agreement.kappa.textContent, "未定义");
assert.match(agreement.notice.textContent, /分母为零/);

agreement.reset.click();
assert.equal(agreement.po.textContent, "0.750");
assert.equal(agreement.pe.textContent, "0.531");
assert.equal(agreement.kappa.textContent, "0.467");
agreementButtons = agreement.grid.querySelectorAll("button");
assert.equal(agreementButtons[0].getAttribute("aria-pressed"), "true");
assert.equal(agreementButtons[0].textContent, "POS");

// 3. Seeded stratified sampling: count, seed, repeatability, and invalid inputs.
assert.equal(extractIds(draw.results).length, 6);
assert.match(draw.results.textContent, /已抽取 6 \/ 12 篇/);
const firstDraw = extractIds(draw.results);
assert.equal(new Set(firstDraw).size, 6);
draw.run.click();
assert.deepEqual(extractIds(draw.results), firstDraw, "same seed and count must reproduce the same sample");

draw.seed.value = "2027";
draw.seed.change();
const secondDraw = extractIds(draw.results);
assert.equal(secondDraw.length, 6);
assert.notDeepEqual(secondDraw, firstDraw, "the selected seed must affect the sample");
assert.equal(draw.seed.getAttribute("aria-invalid"), "false");

draw.count.value = "1";
draw.count.change();
assert.equal(extractIds(draw.results).length, 3);
assert.match(draw.results.textContent, /已抽取 3 \/ 12 篇/);

draw.count.value = "4";
draw.count.change();
assert.equal(extractIds(draw.results).length, 12);
assert.equal(new Set(extractIds(draw.results)).size, 12);
assert.match(draw.results.textContent, /已抽取 12 \/ 12 篇/);

for (const invalidSeed of ["", "-1", "1000000", "1.5", "1e2"]) {
  draw.seed.value = invalidSeed;
  draw.seed.change();
  assert.equal(draw.seed.getAttribute("aria-invalid"), "true", "seed should be marked invalid: " + invalidSeed);
  assert.match(draw.results.textContent, /0–999999/);
  assert.equal(draw.results.children.length, 0, "invalid input must clear stale sampled IDs");
}

draw.seed.value = "2026";
draw.seed.change();
assert.equal(draw.seed.getAttribute("aria-invalid"), "false");
assert.equal(extractIds(draw.results).length, 12);

draw.count.value = "5";
draw.count.change();
assert.equal(draw.count.getAttribute("aria-invalid"), "true");
assert.match(draw.results.textContent, /1–4 篇/);
assert.equal(draw.results.children.length, 0);

draw.count.value = "2";
draw.count.change();
assert.equal(draw.count.getAttribute("aria-invalid"), "false");
assert.equal(extractIds(draw.results).length, 6);

// 4. Quiz lifecycle: incomplete warning, score, disabled answers, explanations, reset.
quiz.check.click();
assert.match(quiz.feedback.textContent, /还有 5 道题未作答/);
assert.equal(quiz.questions.flatMap(q => q.options).some(option => option.disabled), false);

const answers = ["B","A","D","B","C"]; // One deliberate wrong answer.
quiz.questions.forEach((q, index) => {
  const selected = q.options.find(option => option.dataset.option === answers[index]);
  selected.click();
  assert.equal(selected.getAttribute("aria-pressed"), "true");
});
quiz.check.click();
assert.match(quiz.feedback.textContent, /本次得分：4 \/ 5/);
assert.equal(quiz.root.classList.contains("is-submitted"), true);
assert.equal(quiz.questions.every(q => q.options.every(option => option.disabled)), true);
assert.equal(quiz.questions.every(q => q.explanation.hidden === false), true);
assert.equal(quiz.questions[1].question.classList.contains("is-wrong"), true);
assert.equal(quiz.questions[0].question.classList.contains("is-correct"), true);
const lockedSelection = quiz.questions[0].question.dataset.selected;
quiz.questions[0].options.find(option => option.dataset.option === "A").click();
assert.equal(quiz.questions[0].question.dataset.selected, lockedSelection, "disabled answers must not change after submission");

quiz.reset.click();
assert.equal(quiz.root.classList.contains("is-submitted"), false);
assert.equal(quiz.questions.every(q => q.question.dataset.selected === undefined), true);
assert.equal(quiz.questions.every(q => q.options.every(option => !option.disabled)), true);
assert.equal(quiz.questions.every(q => q.explanation.hidden === true), true);
assert.equal(quiz.questions.every(q => q.options.every(option => option.getAttribute("aria-pressed") === "false")), true);
assert.equal(quiz.feedback.textContent, "已答题目：0 / 5");

// 5. The actual published lesson markup must contain the tested controls and limits.
const markdown = fs.readFileSync(path.join(rootDir, "docs/03-corpus-design.md"), "utf8");
for (const widget of ["day3-sampling","day3-agreement","day3-draw"]) {
  assert.match(markdown, new RegExp('data-cl-widget="' + widget + '"'));
}
assert.match(markdown, /min="0" max="999999" step="1" value="2026" data-cl-draw-seed/);
assert.equal((markdown.match(/class="cl-question"/g) || []).length, 5);
assert.match(markdown, /data-cl-check/);
assert.match(markdown, /data-cl-reset/);
assert.match(markdown, /data-cl-agreement-reset/);

console.log("Day 03 interaction tests passed: sampling, kappa controls/accessibility, seeded draw validation/reproducibility, and quiz lifecycle.");
