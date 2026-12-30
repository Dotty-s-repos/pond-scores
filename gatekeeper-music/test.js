const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const read=f=>fs.readFileSync(path.join(__dirname,f)),html=read('listen.html').toString(),r=JSON.parse(read('check.json')),timing=JSON.parse(read('timing.json'));let count=0;
const eq=(a,b)=>{assert.deepEqual(a,b);count++};
const elements={},buttons=Array.from({length:8},(_,i)=>({dataset:{t:i*1.875},attrs:{},addEventListener(k,f){this.fn=f},setAttribute(k,v){this.attrs[k]=v}}));
for(let i=0;i<3;i++){
 elements['a'+i]={currentTime:0,paused:true,ended:false,events:{},addEventListener(k,f){this.events[k]=f},play(){this.paused=false;this.ended=false;this.events.play()},pause(){this.paused=true;this.events.pause()}};
 elements['card'+i]={dataset:{}};
}
elements.time={textContent:''};elements.cursor={attrs:{},setAttribute(k,v){this.attrs[k]=v}};
vm.runInNewContext(html.match(/<script>([\s\S]*?)<\/script>/)[1],{document:{getElementById:id=>elements[id],querySelectorAll:()=>buttons}});
const names=['Dusk','Night','Lantern alone'];
for(let i=0;i<3;i++){
 const a=elements['a'+i];a.play();for(let j=0;j<3;j++)eq(elements['a'+j].paused,i!==j);
 for(let k=0;k<=1500;k++){
  const t=k/100,bar=Math.min(7,Math.floor(t/1.875));a.currentTime=t;a.events.timeupdate();
  eq(elements.time.textContent,names[i]+' · '+t.toFixed(2)+' s · Bar '+(bar+1)+' · '+(i===2?'No accompaniment':r.settings[names[i].toLowerCase()][bar]));
  eq(Number(elements.cursor.attrs.x1),40+t*(640/15));eq(elements.cursor.attrs.x1,elements.cursor.attrs.x2);
  eq(buttons.filter(b=>b.attrs['aria-current']==='true').length,1);eq(buttons[bar].attrs['aria-current'],'true');
 }
 // Jump while paused, then switch and verify no rewind.
 a.pause();for(const b of buttons){b.fn();eq(a.currentTime,b.dataset.t);eq(a.paused,true)}
 a.play();const t=a.currentTime;elements['a'+((i+1)%3)].play();eq(a.paused,true);eq(a.currentTime,t);elements['a'+((i+1)%3)].pause();
}
const lead=n=>timing[n].notes.filter(x=>x.track==='Lantern').map(({id,clip,...v})=>v);
eq(lead('dusk'),lead('night'));eq(lead('dusk').length,28);
const files=['dusk.png','dusk.wav','night.png','night.wav','lantern.wav'],embeds=[...html.matchAll(/src="data:[^;]+;base64,([^"]+)"/g)];
eq(embeds.length,5);files.forEach((f,i)=>eq(Buffer.from(embeds[i][1],'base64').equals(read(f)),true));
eq((html.match(/<button data-t=/g)||[]).length,8);eq((html.match(/<tr><th scope="row">/g)||[]).length,8);
console.log(count,'checks passed');
