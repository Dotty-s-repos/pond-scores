const fs=require('node:fs');const vm=require('node:vm');const assert=require('node:assert/strict');
const ids={};
class Element{
 constructor(){this.textContent="";this.value="0";this.attrs={};this.disabled=false;this.children=[];this.classList={toggle:(k,v)=>{this[k]=v}};}
 setAttribute(k,v){this.attrs[k]=v}removeAttribute(k){delete this.attrs[k]}appendChild(c){this.children.push(c)}
 addEventListener(k,fn){this[k]=fn}
}
const el=id=>ids[id]??=(new Element());
const html=fs.readFileSync('listen.html','utf8');
el('assets').textContent=html.match(/<script id="assets" type="application\/json">(.*?)<\/script>/s)[1];
const data=JSON.parse(el('assets').textContent);
for(const [n,a] of Object.entries(data))assert(Buffer.from(a.base64,'base64').equals(fs.readFileSync(n)));
const srcs=[],gains=[],frames=new Map();let frame=0,context;
class BufferMock{
 constructor(ch,l,sr){this.numberOfChannels=ch;this.length=l;this.sampleRate=sr;this.duration=l/sr;this.ch=Array.from({length:ch},()=>new Float32Array(l));}
 getChannelData(i){return this.ch[i]}
}
class Ctx{
 constructor(){context=this;this.currentTime=10;this.destination={};this.decodes=0}
 async resume(){}
 async decodeAudioData(a){assert(a.byteLength>200000);const b=new BufferMock(2,30,2);b.ch[0][0]=.5;b.ch[1][0]=.25;b.ch[0][1]=-.25;b.ch[1][1]=.75;this.decodes++;return b;}
 createBuffer(ch,l,sr){return new BufferMock(ch,l,sr)}
 createBufferSource(){let s={connect:g=>{s.g=g},disconnect:()=>{s.disconnected=true},start:(t,o)=>{s.time=t;s.offset=o},stop:()=>{s.stopped=true}};srcs.push(s);return s;}
 createGain(){let g={gain:{value:0,cancelScheduledValues(){},setValueAtTime(v){this.value=v},linearRampToValueAtTime(v){this.value=v}},connect(){},disconnect(){this.disconnected=true}};gains.push(g);return g}
}
vm.runInNewContext(fs.readFileSync('desk.js','utf8'),{
 document:{getElementById:el,createElement:()=>new Element()},
 window:{AudioContext:Ctx},Blob,Uint8Array,atob,URL:{createObjectURL:()=> 'blob:mock'},requestAnimationFrame:f=>{frames.set(++frame,f);return frame;},cancelAnimationFrame:i=>frames.delete(i)
});
function eq(a,b){assert.deepEqual(a,b)}
(async()=>{
 assert.equal(el('downloads').children.length,10);
 assert.equal(el('mode-portal').attrs['aria-pressed'],'true');
 assert.equal(el('left').textContent,'Cyan');
 await el('play').onclick();
 assert.equal(context.decodes,2);assert.equal(srcs.length,3);
 eq(srcs.map(s=>s.time),[10.04,10.04,10.04]);eq(srcs.map(s=>s.offset),[0,0,0]);
 eq(gains.map(g=>g.gain.value),[0,1,0]);assert.equal(srcs[2].buffer.ch[0][0],.375);assert.equal(srcs[2].buffer.ch[1][0],.375);
 context.currentTime=14.5;[...frames.values()].at(-1)();
 assert.equal(el('left').textContent,'Violet');assert.equal(el('cue-1').attrs['aria-current'],'true');
 el('mode-fixed').onclick();eq(gains.map(g=>g.gain.value),[1,0,0]);assert.equal(srcs.length,3);assert.equal(el('left').textContent,'Cyan');
 el('mode-mono').onclick();eq(gains.map(g=>g.gain.value),[0,0,1]);assert.equal(el('left').textContent,'Both');assert.equal(srcs.length,3);
 el('pause').onclick();assert(srcs.every(s=>s.stopped));assert.equal(el('time').textContent,'4.46 / 15.00 s');
 el('cue-3').onclick();assert.equal(el('time').textContent,'11.25 / 15.00 s');await el('play').onclick();
 assert.equal(srcs.length,6);assert.equal(context.decodes,2);eq(srcs.slice(3).map(s=>s.offset),[11.25,11.25,11.25]);assert.equal(el('time').textContent,'11.25 / 15.00 s');
 context.currentTime=15;el('seek').input({target:{value:'7.50'}});assert.equal(srcs.length,9);eq(srcs.slice(6).map(s=>s.offset),[7.5,7.5,7.5]);
 srcs[3].onended();assert.equal(el('pause').disabled,false);
 srcs[6].onended();assert.equal(el('status').textContent,'Finished.');assert.equal(el('time').textContent,'15.00 / 15.00 s');assert.equal(el('pause').disabled,true);
 await el('play').onclick();eq(srcs.slice(9).map(s=>s.offset),[0,0,0]);
 el('reset').onclick();eq(srcs.slice(12).map(s=>s.offset),[0,0,0]);
 el('pause').onclick();el('reset').onclick();assert.equal(el('time').textContent,'0.00 / 15.00 s');
 console.log('10 embedded downloads byte match; shared start/offset; switching without restart; decoded mono math; pause, seek, cue, stale onended, replay and restart all passed.');
})().catch(e=>{console.error(e);process.exitCode=1});
