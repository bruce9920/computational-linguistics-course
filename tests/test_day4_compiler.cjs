"use strict";
const assert = require("node:assert/strict");
require("../docs/javascripts/text-mini-compiler.js");
const {run, compile} = globalThis.TextMiniCompiler;
const source = [
  'raw = "ＡＩ研究生命起源，AI研究生命。"',
  'clean = normalize(raw)',
  'parts = extract(clean)',
  'words = ["研究", "生命", "起源"]',
  'tokens = segment(parts, words)',
  'print(tokens)',
  'print(count(tokens, "生命"))',
  'print(length(tokens))'
].join("\n");
assert.deepEqual(run(source).output, [
  '["AI", "研究", "生命", "起源", "AI", "研究", "生命"]', "2", "7"
]);
const changed = source.replace('"起源"]', '"起源", "研究生"]');
assert.equal(run(changed).output[1], "0");
assert.deepEqual(run('raw = "AI-2026：研究生命！"\nprint(extract(raw))').output,
  ['["AI", "2026", "研究生命"]']);
assert.throws(() => compile('x = unknown("a")'), /第 1 行/);
assert.throws(() => run('print(missing)'), /第 1 行：变量 missing 尚未赋值/);
assert.throws(() => compile('x = [1]'), /第 1 行/);
assert.throws(() => compile('x = ' + "a".repeat(2001)), /最多 2000/);
console.log("Day 04 compiler checks passed");
