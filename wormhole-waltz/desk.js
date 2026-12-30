(() => {
"use strict";
const assets=JSON.parse(document.getElementById("assets").textContent);
const el=id=>document.getElementById(id);
const state={mode:"portal",offset:0,playing:false,loading:false,ctx:null,buffers:null,sources:[],gains:[],startAt:0,session:0,frame:0};
const duration=15,keys=["fixed","portal","mono"],cues=[0,3.75,7.5,11.25];
const from64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
const clock=()=>state.playing?Math.max(0,Math.min(duration,state.offset+Math.max(0,state.ctx.currentTime-state.startAt))):state.offset;
function paint(t=clock()){
 const i=Math.min(3,Math.floor(t/3.75));const swap=state.mode==="portal"&&i%2===1;
 const l=el("left"),r=el("right");
 l.textContent=state.mode==="mono"?"Both":swap?"Violet":"Cyan";r.textContent=state.mode==="mono"?"Both":swap?"Cyan":"Violet";
 l.className=state.mode==="mono"?"":swap?"violet":"cyan";r.className=state.mode==="mono"?"":swap?"cyan":"violet";
 el("time").textContent=t.toFixed(2)+" / 15.00 s";el("seek").value=t.toFixed(2);
 for(let j=0;j<4;j++){el("cue-"+j).classList.toggle("current",i===j);if(i===j)el("cue-"+j).setAttribute("aria-current","true");else el("cue-"+j).removeAttribute("aria-current");}
 for(const k of keys)el("mode-"+k).setAttribute("aria-pressed",String(k===state.mode));
 el("play").disabled=state.playing||state.loading;el("pause").disabled=!state.playing;
}
const status=s=>el("status").textContent=s;
function gainsFor(mode){return keys.map(k=>k===mode?1:0);}
function select(mode){
 state.mode=mode; if(state.playing){const now=state.ctx.currentTime;gainsFor(mode).forEach((v,i)=>{let p=state.gains[i].gain;p.cancelScheduledValues(now);p.setValueAtTime(p.value,now);p.linearRampToValueAtTime(v,now+.012);});}
 status(mode==="mono"?"Shared mono — the same signal at both ears.":mode==="fixed"?"Fixed stereo — Cyan stays left.":"Portal stereo — the sides trade places.");paint();
}
async function load(){
 let C=window.AudioContext||window.webkitAudioContext;if(!C)throw Error("Web Audio unavailable");
 if(!state.ctx)state.ctx=new C();
 await state.ctx.resume();
 if(state.buffers)return;
 const [fixed,portal]=await Promise.all(["fixed.flac","portal.flac"].map(n=>state.ctx.decodeAudioData(from64(assets[n].base64).buffer)));
 if(fixed.numberOfChannels!==2||portal.numberOfChannels!==2||Math.abs(fixed.duration-duration)>.01||Math.abs(portal.duration-duration)>.01||fixed.length!==portal.length)throw Error("Audio lengths or channels do not match");
 const mono=state.ctx.createBuffer(2,fixed.length,fixed.sampleRate);
 const a=fixed.getChannelData(0),b=fixed.getChannelData(1);
 const m=mono.getChannelData(0),n=mono.getChannelData(1);
 for(let i=0;i<a.length;i++)m[i]=n[i]=(a[i]+b[i])*.5;
 state.buffers=[fixed,portal,mono];
}
function stopNodes(){
 ++state.session;cancelAnimationFrame(state.frame);
 for(const s of state.sources){try{s.stop()}catch{}s.disconnect();}
 for(const g of state.gains)g.disconnect();
 state.sources=[];state.gains=[];
}
function start(){
 stopNodes(); if(state.offset>=duration)state.offset=0;
 const token=state.session,when=state.ctx.currentTime+.04;
 state.startAt=when;state.playing=true;
 const v=gainsFor(state.mode);
 state.buffers.forEach((b,i)=>{
  const s=state.ctx.createBufferSource(),g=state.ctx.createGain();s.buffer=b;g.gain.value=v[i];s.connect(g);g.connect(state.ctx.destination);
  s.start(when,state.offset);state.sources.push(s);state.gains.push(g);
 });
 state.sources[0].onended=()=>{if(token!==state.session||!state.playing)return;state.playing=false;state.offset=duration;stopNodes();status("Finished.");paint();};
 function tick(){if(token!==state.session||!state.playing)return;paint();state.frame=requestAnimationFrame(tick);}
 status("Playing "+(state.mode==="mono"?"shared mono":state.mode+" stereo")+".");paint();state.frame=requestAnimationFrame(tick);
}
async function play(){
 if(state.loading||state.playing)return;state.loading=true;let token=++state.session;paint();status("Loading lossless audio…");
 try{await load();if(token!==state.session)return;state.loading=false;start();}
 catch(e){if(token===state.session){state.loading=false;status("Audio could not start: "+e.message);paint();}}
}
function pause(){
 if(!state.playing)return;state.offset=clock();state.playing=false;stopNodes();status("Paused.");paint();
}
function seek(t){
 t=Math.max(0,Math.min(duration,Number(t)||0));const live=state.playing;state.offset=t;
 if(live){state.playing=false;stopNodes();if(t>=duration){status("Finished.");paint();return;}start();}
 else paint(t);
}
function reset(){seek(0);if(!state.playing)status("At the beginning.");}
for(const k of keys)el("mode-"+k).onclick=()=>select(k);
for(let j=0;j<4;j++)el("cue-"+j).onclick=()=>seek(cues[j]);
el("play").onclick=play;el("pause").onclick=pause;el("reset").onclick=reset;
el("seek").addEventListener("input",e=>seek(e.target.value));
for(const [name,asset] of Object.entries(assets)){const a=document.createElement("a");a.href=URL.createObjectURL(new Blob([from64(asset.base64)],{type:asset.mime}));a.download=name;a.textContent=name;a.className="download";el("downloads").appendChild(a);}
paint();
})();
