const fs=require('fs'),vm=require('vm'),assert=require('assert/strict');
const html=fs.readFileSync('listen.html','utf8'),timing=JSON.parse(fs.readFileSync('timing.json')),r=JSON.parse(fs.readFileSync('check.json'));
let tests=0;function check(a,b){assert.deepEqual(a,b);tests++}
const players=[],cards=[],buttons=[],cursors=[];
for(let i=0;i<2;i++){
 const el={_t:0,paused:true,ended:false,events:{},addEventListener(k,f){this.events[k]=f},play(){this.paused=false;this.ended=false;this.events.play()},pause(){this.paused=true;this.events.pause()},get currentTime(){return this._t},set currentTime(v){this._t=v;this.events.seeking()}};
 players.push(el);cards.push({dataset:{}});cursors.push({attrs:{},setAttribute(k,v){this.attrs[k]=v}})
}
for(let i=0;i<8;i++)buttons.push({dataset:{bar:String(i)},attrs:{},addEventListener(k,f){this.fn=f},setAttribute(k,v){this.attrs[k]=v}});
const status={textContent:''},doc={getElementById(id){return id==='status'?status:id.startsWith('card')?cards[Number(id.slice(4))]:players[Number(id.slice(1))]},querySelectorAll(s){return s==='.cursor'?cursors:buttons}};
vm.runInNewContext(html.match(/<script>([\s\S]*?)<\/script>/)[1],{document:doc});
for(let i=0;i<2;i++){
 const a=players[i];a.play();check(players[1-i].paused,true);
 for(let k=0;k<=1600;k++){
  let t=k/100,bar=Math.min(7,Math.floor(t/2));a._t=t;a.events.timeupdate();
  check(status.textContent,(i?'Borrow my key':'Keep your key')+' · '+t.toFixed(2)+' s · Bar '+(bar+1)+' · '+r.chords[bar]+(i&&bar>=4?' · Reed leads':' · Bell leads'));
  for(let cursor of cursors){check(Number(cursor.attrs.x1),40+t*40);check(cursor.attrs.x1,cursor.attrs.x2)}
  check(buttons.filter(b=>b.attrs['aria-current']==='true').length,1);check(buttons[bar].attrs['aria-current'],'true')
 }
 a.pause();a.events.focusin();for(const b of buttons){
  b.fn();for(const x of players){check(x.currentTime,2*Number(b.dataset.bar));check(x.paused,true)}
  // model delayed seek event from either player; selection should stay stable
  for(const x of players)x.events.seeking();
  check(cards[i].dataset.active,'true')
 }
 a.play();buttons[4].fn();check(a.currentTime,8);check(players[1-i].currentTime,8);check(a.paused,false);check(players[1-i].paused,true);
 players[1-i].play();check(a.paused,true);check(players[1-i].currentTime,8);players[1-i].pause()
}
const files=['stay.wav','trade.wav'];const embeds=[...html.matchAll(/src="data:audio\/wav;base64,([^"]+)"/g)];check(embeds.length,2);for(let i=0;i<2;i++)check(Buffer.from(embeds[i][1],'base64').equals(fs.readFileSync(files[i])),true);
const map=(name)=>timing[name].notes.map(x=>[x.at,x.duration,x.pitch,x.velocity,x.track]).sort();
const old=map('stay').map(a=>a[0]>=16&&a[4]!=='Bass'?[...a.slice(0,4),a[4]==='Bell'?'Reed':'Bell']:a).sort();
check(old,map('trade'));
check(r.shared_frames,192000);check(r.same_bass,true);check(r.same_note_events,true);
check((html.match(/data-bar="/g)||[]).length,8);
console.log(tests,'mock and structure checks passed');
fs.writeFileSync('ui-check.json',JSON.stringify({checks:tests},null,2)+'\n');
