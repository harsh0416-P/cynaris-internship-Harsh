/* Node logic harness: exercises the real dashboard script without a browser. */
const fs=require("node:fs"), vm=require("node:vm"), assert=require("node:assert/strict");
const path=require("node:path");
class Element {
  constructor(tag="div"){this.tag=tag;this.children=[];this.attrs={};this.style={};this.value="All";this.textContent="";this.events={};}
  setAttribute(k,v){this.attrs[k]=v;}
  appendChild(x){this.children.push(x);return x;}
  append(...a){this.children.push(...a);}
  replaceChildren(...a){this.children=a;}
  addEventListener(name,fn){this.events[name]=fn;}
  setPointerCapture(){}
  getBoundingClientRect(){return {width:620,height:360};}
}
const els=new Map(), document={getElementById(id){if(!els.has(id))els.set(id,new Element());return els.get(id)},createElement:t=>new Element(t),createElementNS:(_,t)=>new Element(t)};
const code=fs.readFileSync(path.join(__dirname,"outputs","dashboard.html"),"utf8").match(/<script>([\s\S]*?)<\/script>/)[1];
vm.runInNewContext(code,{document,console});
const get=id=>document.getElementById(id), checks=[];
function check(name,fn){fn();checks.push({test:name,status:"PASS"});console.log("PASS:",name);}
function points(){return get("map").children.filter(c=>c.tag==="circle"&&c.attrs.tabindex===0)}
check("Initial 4500 transactions and three market rows",()=>{assert.equal(get("count").textContent,"4,500");assert.equal(points().length,4500);assert.equal(get("table").children.length,3)});
check("Baner filter",()=>{get("market").value="Baner";get("market").onchange();assert.equal(get("count").textContent,"1,477");assert.equal(points().length,1477);assert.equal(get("table").children.length,1)});
check("Kharadi filter",()=>{get("market").value="Kharadi";get("market").onchange();assert.equal(get("count").textContent,"1,504")});
check("Wakad filter",()=>{get("market").value="Wakad";get("market").onchange();assert.equal(get("count").textContent,"1,519")});
check("Year filter updates points, table and trend",()=>{get("year").value="2026";get("year").onchange();assert(points().length>0&&points().length<1519);assert.equal(get("trend").children.filter(c=>c.tag==="polyline").length,1)});
check("Hover/click detail",()=>{points()[0].events.pointerenter();assert.match(get("detail").textContent,/Wakad.*2026.*INR/);points()[0].events.click();assert.match(get("detail").textContent,/sq ft/)});
check("Zoom operates and reset restores coordinate",()=>{let x=points()[0].attrs.cx;get("plus").onclick();assert.notEqual(points()[0].attrs.cx,x);get("resetMap").onclick();assert.equal(points()[0].attrs.cx,x)});
check("Pan changes mapped coordinate",()=>{let x=points()[0].attrs.cx;get("map").events.pointerdown({clientX:20,clientY:20,pointerId:1});get("map").events.pointermove({clientX:40,clientY:30});get("map").events.pointerup();assert.notEqual(points()[0].attrs.cx,x)});
check("Reset restores all markets, data and trend",()=>{get("reset").onclick();assert.equal(get("count").textContent,"4,500");assert.equal(points().length,4500);assert.equal(get("trend").children.filter(c=>c.tag==="polyline").length,3)});
fs.writeFileSync(path.join(__dirname,"outputs","dashboard_logic_tests.json"),JSON.stringify({method:"Node VM with DOM test doubles; not a browser screenshot or browser UX certification",checks},null,2));
console.log(checks.length+" dashboard logic checks passed");
