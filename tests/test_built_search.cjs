"use strict";
// Drive Material's actual built search worker, not just string matches in its JSON.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const vm = require("node:vm");

const site = path.resolve(process.argv[2] || "site");
const workers = path.join(site, "assets", "javascripts", "workers");
const [bundle, ...extra] = fs.readdirSync(workers).filter(f => /^search\..+\.min\.js$/.test(f));
assert.ok(bundle && extra.length === 0, "Expected one bundled MkDocs Material search worker");

const index = JSON.parse(fs.readFileSync(path.join(site, "search", "search_index.json"), "utf8"));
const source = fs.readFileSync(path.join(workers, bundle), "utf8");
let onMessage, reply;
const context = {
  console: {
    warn(...args) { throw new Error("Search worker warning: " + args.join(" ")); }
  },
  addEventListener(type, fn) { if (type === "message") onMessage = fn; },
  postMessage(message) { reply = message; },
};
context.self = context;
vm.runInNewContext(source, context, {filename: bundle, timeout: 5000});

async function ask(type, data) {
  reply = undefined;
  await onMessage({data: {type, data}});
  assert.ok(reply, "No response from search worker for message type " + type);
  return reply;
}

async function checkInputBridge() {
  const events = [], fields = {};
  const query = {
    addEventListener(name, listener) { fields[name] = listener; },
    dispatchEvent(event) { events.push([event.type, event.bubbles]); },
  };
  const script = path.join(site, "javascripts", "search-input.js");
  const markup = fs.readFileSync(path.join(site, "index.html"), "utf8");
  assert.ok(markup.includes('src="javascripts/search-input.js"'));
  vm.runInNewContext(fs.readFileSync(script, "utf8"), {
    document: {querySelector: () => query}, Event, queueMicrotask
  });
  fields.input({isComposing: true});
  await Promise.resolve();
  assert.deepEqual(events, [], "Uncommitted phonetic input must not start a lookup");
  fields.compositionend();
  fields.input({isComposing: false});
  await Promise.resolve();
  assert.deepEqual(events, [["keyup", false]], "Only one local notification per commit");
  fields.input({isComposing: false});
  await Promise.resolve();
  assert.deepEqual(events, [["keyup", false], ["keyup", false]], "Paste, clearing and successive input still search");
}

(async () => {
  await checkInputBridge();
  // Material SearchMessageType: SETUP=0, READY=1, QUERY=2, RESULT=3.
  assert.equal((await ask(0, {...index, options: {suggest: true}})).type, 1);
  // These are actual learner queries. Each expected lesson should be above the fold.
  const examples = [
    ["条件概率", "05-probability/", 2],
    ["交叉熵", "06-information-theory/", 2],
    ["困惑度", "06-information-theory/", 3],
    ["平滑", "08-language-model-smoothing/", 2],
    ["发射概率", "09-sequence-labeling/", 2],
    ["词向量", "15-word-embeddings/", 2],
    ["因果掩码", "18-transformer/", 3],
    ["标注一致性", "03-corpus-design/", 3],
    ["证据核查", "evidence-checker/", 2],
    ["Transformer", "18-transformer/", 2],
    ["Viterbi", "09-sequence-labeling/", 2],
    ["N-gram", "07-ngram-language-model/", 3],
    ["CNN", "model-visual-lab/", 2],
    ["Jupyter", "notebooks/", 2],
  ];
  for (const [query, expected, limit] of examples) {
    const result = await ask(2, query);
    assert.equal(result.type, 3);
    const locations = result.data.items.map(group => group[0].location);
    assert.ok(locations.slice(0, limit).some(l => l.startsWith(expected)),
      query + ": expected " + expected + " in top " + limit + ", got " + locations.slice(0, limit).join(", "));
  }

  const empty = await ask(2, "恐龙牙膏");
  assert.equal(empty.type, 3);
  assert.equal(empty.data.items.length, 0);
  console.log("Verified " + examples.length + " course searches and a no-result control with the published search worker.");
})().catch(error => { console.error(error); process.exitCode = 1; });
