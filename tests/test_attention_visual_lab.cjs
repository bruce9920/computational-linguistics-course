"use strict";
// No browser package needed. Test the equations independently, then exercise the shipped controls.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");
const docs = path.join(__dirname, "..", "docs");
const script = path.join(docs, "javascripts/attention-visual-lab.js");
const page = fs.readFileSync(path.join(docs, "attention-visual-lab.md"), "utf8");
const {inspect, softmax} = require(script);
const close = (a, b) => assert.ok(Math.abs(a - b) < 1e-12, a + " != " + b);
const policies = ["causal", "zero", "open", "local"];
const initial = inspect("causal", false);
assert.deepEqual(initial.map(r => r.scores), [[0, 0, 0], [1, -1, 0], [0, 0, 1]]);
assert.deepEqual(softmax([1000, -1000, 1000], [true, true, true]), [.5, 0, .5]);
assert.deepEqual(softmax([-1000, 1000], [true, false]), [1, 0]);
assert.throws(() => softmax([1, 0], [false, false]), /可见/);
assert.throws(() => softmax([1, 0], [true]), /可见/);
assert.throws(() => inspect("other", false), /未知/);

for (const strong of [false, true]) {
  for (const mode of policies) {
    const e = Math.E;
    const expected = [
      [1, 1, 1],
      [e, 1 / e, strong ? e * e : 1],
      [1, 1, e],
    ];
    if (mode === "causal" || mode === "local") {
      expected[0] = [1, 0, 0];
      expected[1][2] = 0;
    }
    if (mode === "local") expected[2][0] = 0;
    inspect(mode, strong).forEach((r, i) => {
      const row = expected[i], d = row.reduce((a, b) => a + b);
      close(r.denominator, d);
      close(r.weights.reduce((a, b) => a + b), 1);
      r.weights.forEach((x, j) => {
        assert.equal(r.visible[j], row[j] > 0);
        close(x, row[j] / d);
      });
      close(r.output[0], row[0] / d);
      close(r.output[1], mode === "zero" ? 0 : 2 * row[2] / d);
    });
  }
}
assert.deepEqual(inspect("causal", true)[1].output, initial[1].output);
assert.notDeepEqual(inspect("zero", true)[1].output, inspect("zero", false)[1].output);
assert.deepEqual(inspect("zero", true)[1].weights, inspect("open", true)[1].weights);

// The non-JS table must carry the same labels and numerical starting point.
assert.deepEqual(Array.from(page.matchAll(/<option value="(\w+)">/g), m => m[1]), policies);
const offline = Array.from(page.matchAll(/<td[^>]*><span>([^<]+)<\/span><strong>([^<]+)<\/strong>/g),
  m => [m[1], m[2]]);
assert.deepEqual(offline, initial.flatMap(r => r.scores.map((s, j) =>
  r.visible[j] ? [String(s).replace("-", "−"), r.weights[j].toFixed(4)] : ["−∞", "遮 0"])));
assert.match(page, /纸笔版/);
assert.match(page, /0.8808, 0.0000/);

function el(children = {}) {
  const listeners = {}, attributes = {};
  return {
    hidden: true, dataset: {}, style: {setProperty() {}}, classList: {toggle() {}},
    querySelector: k => children[k], querySelectorAll: k => children[k],
    addEventListener(k, f) { assert.ok(!listeners[k]); listeners[k] = f; },
    setAttribute(k, v) { attributes[k] = v; }, getAttribute: k => attributes[k],
    click: () => listeners.click(), change: () => listeners.change(),
  };
}
const three = f => Array.from({length: 3}, f);
const buttons = three(() => el()), rows = three(() => el({td: three(() => el({span:el(), strong:el()}))}));
const steps = three(() => el({"[data-key]":el(), "[data-value]":el(), "[data-weight]":el()}));
const mode = el(), key = el(), reset = el();
const nodes = {"[data-av-mode]":mode, "[data-av-key]":key, "[data-av-reset]":reset,
  "[data-av-weights]":rows, "[data-av-query]":buttons, "[data-av-step]":steps,
  "[data-av-controls]":[...buttons, el()]};
for (const [, name] of page.matchAll(/data-av="(\w+)"/g)) nodes["[data-av=" + name + "]"] = el();
const lab = el(nodes);
const document = {querySelectorAll: () => [lab]};
mode.value = "causal";
key.checked = false;
vm.runInNewContext(fs.readFileSync(script, "utf8"), {document, window:{}});
assert.equal(lab.dataset.avReady, "true");
assert.ok(buttons.every(b => !b.hidden));
const shown = k => nodes["[data-av=" + k + "]"].textContent;
for (const p of policies) {
  mode.value = p;
  mode.change();
  for (const strong of [true, false]) {
    key.checked = strong;
    key.change();
    inspect(p, strong).forEach((r, i) => {
      buttons[i].click();
      assert.equal(buttons[i].getAttribute("aria-pressed"), "true");
      assert.equal(buttons.filter(b => b.getAttribute("aria-pressed") === "true").length, 1);
      assert.ok(shown("output").includes(r.output.map(x => x.toFixed(4)).join(", ")));
      assert.ok(shown("denominator").endsWith(r.denominator.toFixed(4)));
      rows[i].querySelectorAll("td").forEach((cell, j) => {
        assert.equal(cell.querySelector("strong").textContent, r.visible[j] ? r.weights[j].toFixed(4) : "遮 0");
        assert.ok(steps[j].querySelector("[data-value]").textContent.includes(r.contributions[j].map(x => x.toFixed(4)).join(", ")));
      });
    });
  }
}
key.checked = true;
key.change();
reset.click();
assert.equal(mode.value, "causal");
assert.equal(key.checked, false);
assert.equal(buttons[1].getAttribute("aria-pressed"), "true");
assert.match(shown("output"), /0.8808, 0.0000/);
console.log("Attention heatmap: 24 cases, reference math, fallback, perturbation and reset passed.");
