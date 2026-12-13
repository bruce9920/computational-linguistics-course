"use strict";
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const {spawnSync} = require("node:child_process");
const path = require("node:path");
const root = path.resolve(__dirname, "..");
const context = {window: {}};
vm.runInNewContext(fs.readFileSync(path.join(root,"docs/javascripts/day4-examples.js"),"utf8"),context);
const examples = context.window.Day4Examples;
for (const [name, source] of Object.entries(examples)) {
  const result = spawnSync("python", ["-c", source], {encoding:"utf8"});
  assert.equal(result.status, 0, name + ": " + result.stderr);
  if (name === "segment") {
    assert.match(result.stdout, /生命词频： 2/);
    assert.match(result.stdout, /词次： 7/);
  }
  if (name === "challenge") assert.match(result.stdout, /生命词频： 0/);
  if (name === "normalize") assert.match(result.stdout, /规范化后的 ID： 2/);
  if (name === "extract") assert.match(result.stdout, /研究生命起源/);
}
console.log("Day 04 Python examples passed");
