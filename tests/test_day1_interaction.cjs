"use strict";
// Functional DOM-level test, with no external npm dependencies.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const path = require("node:path");
const rootDir = path.resolve(__dirname, "..");

class ClassList {
  constructor(init=[]) { this.names=new Set(init); }
  toggle(name,on) {
    if(on===undefined) on=!this.names.has(name);
    if(on) this.names.add(name); else this.names.delete(name);
    return on;
  }
  contains(name) { return this.names.has(name); }
}
class Node {
  constructor(data={}) {
    this.dataset=data.dataset||{};
    this.textContent="";
    this.classList=new ClassList(data.classes||[]);
    this.events={};
    this.attributes={};
  }
  addEventListener(type,fn) { (this.events[type] ||= []).push(fn); }
  click() { for(const fn of this.events.click || []) fn(); }
  setAttribute(name,value) { this.attributes[name]=String(value); }
}
function fixture() {
  const unmatched=new Node({dataset:{clDesign:"unmatched"},classes:["is-active"]});
  const matched=new Node({dataset:{clDesign:"matched"}});
  const fields={};
  for(const s of ["counts","museum-a","museum-b","diff","explain"]) {
    fields["[data-cl-design-"+s+"]"]=new Node();
  }
  const container=new Node();
  container.querySelector=selector=>selector==="[data-cl-design]"?unmatched:fields[selector]||null;
  container.querySelectorAll=selector=>selector==="[data-cl-design]"?[unmatched,matched]:[];
  return {container, unmatched, matched, fields};
}

let current=fixture();
let subscriber;
const doc={querySelectorAll:selector=>
  selector==='[data-cl-widget="day1-design"]'?[current.container]:[]};
const win={document$:{subscribe(fn){subscriber=fn;fn();}}};
const filename=path.join(rootDir,"docs/javascripts/course-interactions.js");
vm.runInNewContext(fs.readFileSync(filename,"utf8"),{window:win,document:doc},{filename});

function check(field,value) {
  assert.equal(current.fields["[data-cl-design-"+field+"]"].textContent,value);
}
check("museum-a","14.4");
check("museum-b","23.6");
check("diff","+9.2");
assert.equal(current.unmatched.attributes["aria-pressed"],"true");
assert.equal(current.matched.attributes["aria-pressed"],"false");

current.matched.click();
check("museum-a","18.0");
check("museum-b","20.0");
check("diff","+2.0");
assert.equal(current.matched.classList.contains("is-active"),true);
assert.equal(current.unmatched.classList.contains("is-active"),false);
assert.equal(current.matched.attributes["aria-pressed"],"true");

current.unmatched.click();
check("diff","+9.2");

// Material's instant navigation inserts fresh DOM and re-emits the page update.
current=fixture();
subscriber();
current.matched.click();
check("diff","+2.0");

const markdown=fs.readFileSync(path.join(rootDir,"docs/01-introduction.md"),"utf8");
assert.match(markdown,/cl-button-row cl-design-switch/);
assert.match(markdown,/data-cl-design="unmatched"/);
assert.match(markdown,/data-cl-design="matched"/);
console.log("Day 01 design switch: initial values, both clicks and page navigation passed.");
