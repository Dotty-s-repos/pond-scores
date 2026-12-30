const fs=require('fs'),vm=require('vm'),assert=require('assert/strict');let n=0;const eq=(a,b)=>{assert.equal(a,b);n++};
const elements={},buttons=[0,2,8,10].map(t=>({dataset:{t},addEventListener(k,f){this.fn=f}}));
for(let i=0;i<3;i++){
 elements['a'+i]={currentTime:0,paused:true,ended:false,events:{},addEventListener(k,f){this.events[k]=f},play(){this.paused=false;this.ended=false;this.events.play()},pause(){this.paused=true;this.events.pause()}};
 elements['card'+i]={dataset:{}};
}
elements.time={textContent:''};elements.cursor={attrs:{},setAttribute(k,v){this.attrs[k]=v}};
const html=fs.readFileSync('listen.html','utf8');
vm.runInNewContext(html.match(/<script>([\s\S]*?)<\/script>/)[1],{document:{getElementById:id=>elements[id],querySelectorAll:()=>buttons}});
for(let i=0;i<3;i++){
 const a=elements['a'+i];a.play();
 for(let j=0;j<3;j++)eq(elements['card'+j].dataset.playing,String(i===j));
 for(let k=0;k<=1200;k++){
  const t=k/100;a.currentTime=t;a.events.timeupdate();
  eq(elements.time.textContent,['Both together','Stamp alone','Cup alone'][i]+' · '+t.toFixed(2)+' s · '+(t>=10?'Closing cadence':t>=8?'Cup alone':t>=2?'Cup answers':'First stamp'));
  eq(Number(elements.cursor.attrs.x1),74+52*t);eq(elements.cursor.attrs.x1,elements.cursor.attrs.x2);
 }
 a.pause();for(const b of buttons){b.fn();eq(a.currentTime,b.dataset.t);eq(a.paused,true);}
}
const timing=JSON.parse(fs.readFileSync('timing.json','utf8')).notes;
const a=timing.filter(n=>n.pattern==='Stamp subject'),b=timing.filter(n=>n.pattern==='Cup subject');
eq(a.length,18);eq(b.length,18);a.forEach((x,i)=>{eq(b[i].at-x.at,4);eq(b[i].pitch-x.pitch,-12);eq(b[i].duration,x.duration);eq(b[i].velocity,x.velocity)});
const files=['tea.png','round.wav','stamp.wav','cup.wav'],embeds=[...html.matchAll(/src="data:[^;]+;base64,([^"]+)"/g)];eq(embeds.length,4);files.forEach((f,i)=>eq(Buffer.from(embeds[i][1],'base64').equals(fs.readFileSync(f)),true));
console.log(n,'checks passed');
