const fs=require('fs'),vm=require('vm'),assert=require('assert');
const html=fs.readFileSync(__dirname+'/index.html','utf8'); const cues=JSON.parse(fs.readFileSync(__dirname+'/cues.json','utf8'));
const players=Array.from({length:8},()=>({paused:true,pauses:0,events:{},addEventListener(e,f){this.events[e]=f},pause(){this.paused=true;this.pauses++},play(){this.paused=false;this.events.play()}}));
assert.equal((html.match(/<audio /g)||[]).length,players.length);
assert(!/\bautoplay\b/.test(html));assert(!/(?:src|href)="https?:/.test(html));
for(const c of cues.cues)assert(html.includes(c.title)&&fs.existsSync(__dirname+'/'+c.file));
const encoded=[...html.matchAll(/src="data:audio\/wav;base64,([^"]+)"/g)].map(m=>Buffer.from(m[1],'base64'));
assert.equal(encoded.length,8);
for(const [i,f] of ['museum.wav',...cues.cues.map(c=>c.file)].entries())assert(encoded[i].equals(fs.readFileSync(__dirname+'/'+f)));
let script=html.match(/<script>([\s\S]*?)<\/script>/)[1];
vm.runInNewContext(script,{document:{querySelectorAll:(s)=>{assert.equal(s,'audio');return players}}});
let checks=0;
for(let i=0;i<players.length;i++)for(let j=0;j<players.length;j++){
 players[i].play();players[j].play();
 assert.deepEqual(players.map(p=>p.paused),players.map((_,k)=>k!==j));checks++;
}
console.log(checks,'pairwise playback exclusivity checks against actual inline script; browser pending');
