"use strict";
// Run the shipped script and markup without browser or npm dependencies.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const docs = path.resolve(__dirname, "../docs");
const source = path.join(docs, "javascripts/model-visual-lab.js");
const page = fs.readFileSync(path.join(docs, "model-visual-lab.md"), "utf8");
const {forward, oneStep, classify} = require(source);
const close = (a, b) => assert.ok(Math.abs(a - b) < 1e-6, a + " != " + b);

const step = oneStep(1, .2);
assert.equal(step.before.p, .5);
assert.deepEqual(step.grad, [-.25, -.25, -.25, -.25, -.5]);
assert.deepEqual(step.next, [1.05, -.95, .05, 2.05, -.9]);
close(step.after.p, .550262);
close(step.after.losses[1], .59736);
close(step.after.losses[0], .799091);
close(oneStep(0, .2).after.p, .450664);
for (const y of [0, 1]) {
  assert.deepEqual(oneStep(y, 0).after, step.before);
  const w = [.8, -.6, .2, 1.1, -.8], x = [0, 1];
  oneStep(y, .2, w, x).grad.forEach((g, i) => {
    const loss = delta => forward(w.map((v, j) => i === j ? v + delta : v), x).losses[y];
    close(g, (loss(.00001) - loss(-.00001)) / .00002);
  });
}
assert.throws(() => classify(["办证"]), /宽 2/);
assert.deepEqual(classify(["暂停","不"]).two.activations, [0]);
assert.deepEqual(classify(["办证","不","再","暂停"]).two.scores, [-1,0,0]);

// Only the small DOM surface the widgets need. Read the actual inputs from the lesson.
function element(dataset = {}) {
  const attrs = {}, listeners = {};
  return {
    dataset, classList: {toggle() {}},
    addEventListener(key, callback) { assert.ok(!listeners[key]); listeners[key] = callback; },
    setAttribute(k, v) { attrs[k] = v; },
    getAttribute(k) { return attrs[k]; },
    replaceChildren(...kids) { this.kids = kids; },
    click() { listeners.click(); },
    change() { listeners.change(); },
  };
}
function widget(name) {
  const root = element({mvLab: name});
  const block = page.split('data-mv-lab="' + name + '"')[1].split("\n</div>")[0];
  assert.match(block, /data-controls hidden/);
  const nodes = {}, controls = element(), buttons = [], stages = [];
  for (const [, key] of block.matchAll(/data-mv="(\w+)"/g)) nodes["[data-mv=" + key + "]"] = element();
  for (const [, tag, action] of block.matchAll(/<button([^>]*?)data-action="(\w+)"/g)) {
    const b = element({action});
    nodes['[data-action="' + action + '"]'] = b;
    buttons.push(b);
    if (tag.includes("data-stage-choice")) stages.push(b);
  }
  for (const [, id, body] of block.matchAll(/<select id="([^"]+)">([\s\S]+?)<\/select>/g)) {
    const opts = Array.from(body.matchAll(/<option value="([^"]+)"(?: data-gold="(\d)")?>/g),
      ([, value, gold]) => ({value, dataset: {gold}}));
    const select = nodes["#" + id] = element();
    select.selectedIndex = 0;
    select.options = opts;
    Object.defineProperties(select, {
      value: {get() {return opts[this.selectedIndex].value;},
        set(v) {this.selectedIndex = opts.findIndex(o => o.value === v);}},
      selectedOptions: {get() {return [opts[this.selectedIndex]];}},
    });
  }
  root.querySelector = s => nodes[s];
  root.querySelectorAll = s => ({"[data-controls]":[controls], button:buttons, "[data-stage-choice]":stages})[s];
  root.field = k => root.querySelector("[data-mv=" + k + "]");
  root.action = k => root.querySelector('[data-action="' + k + '"]').click();
  return root;
}
const mlp = widget("mlp"), cnn = widget("cnn");
const document = {querySelectorAll: () => [mlp, cnn], createElement: () => element()};
vm.runInNewContext(fs.readFileSync(source, "utf8"), {document, window:{}});
mlp.action("back");
assert.equal(mlp.field("w1").textContent, "g(w₁)=−0.25");
mlp.action("update");
mlp.action("update");
assert.equal(mlp.field("prob").textContent, "0.550262");
const sentence = mlp.querySelector("#mv-sentence"), rate = mlp.querySelector("#mv-rate");
sentence.value = "0";
sentence.change();
assert.equal(mlp.field("prob").textContent, "0.500000");
mlp.action("update");
assert.equal(mlp.field("prob").textContent, "0.450664");
rate.value = "0";
rate.change();
assert.equal(mlp.field("prob").textContent, "0.500000");
mlp.action("reset");
assert.equal(sentence.value, "1");
assert.equal(rate.value, "0.2");
const preset = cnn.querySelector("#mv-example");
const cases = [
  [[0,1], "0.1192", "0"], [[0], "0.8808", "1"], [[0,0,0], "0.8808", "0"],
  [[0,1,0,0,0], "0.1192", "0"], [[0,0,0,0,1], "0.1192", "1"], [[0,1,0,0,0,1], "0.1192", "0"],
];
assert.equal(preset.options.length, cases.length);
for (const i of [0, 5, 1, 2, 3, 4]) {
  preset.selectedIndex = i;
  preset.change();
  const [expected, p, gold] = cases[i];
  assert.equal(preset.selectedOptions[0].dataset.gold, gold);
  const result = cnn.field("prediction").textContent;
  assert.ok(result.includes(p));
  assert.equal(result.includes("误判"), i === 2 || i === 4);
  assert.deepEqual(cnn.field("pair").kids.map(k => k.textContent), expected);
  cnn.action("prev");
  assert.match(cnn.field("window").textContent, /^第 1 /);
  for (let j = 1; j <= expected.length; j++) {
    assert.ok(cnn.field("window").textContent.startsWith("第 " + j + " / " + expected.length));
    cnn.action("next");
    assert.equal(cnn.field("prediction").textContent, result);
  }
  assert.ok(cnn.field("window").textContent.startsWith("第 " + expected.length + " /"));
}
cnn.action("reset");
assert.equal(preset.selectedIndex, 0);
assert.match(cnn.field("window").textContent, /^第 1 \/ 2/);
console.log("MLP gradients, one-step controls, CNN maps, pooling, boundaries and resets passed.");
