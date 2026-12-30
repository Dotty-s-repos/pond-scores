const fs=require('fs'),vm=require('vm'),assert=require('assert/strict');let checks=0;const eq=(a,b)=>{assert.deepEqual(a,b);checks++};
const e={};for(let i=1;i<=4;i++){e['a'+i]={currentTime:0,paused:true,ended:false,events:{},addEventListener(k,f){this.events[k]=f},play(){this.paused=false;this.ended=false;this.events.play()},pause(){this.paused=true;this.events.pause()}};e['c'+i]={dataset:{}};e['time'+i]={textContent:''}}
const html=fs.readFileSync('listen.html','utf8');
vm.runInNewContext(html.match(/<script>([\s\S]*?)<\/script>/)[1],{document:{getElementById:id=>e[id]}});
for(let i=1;i<=4;i++){
 let a=e['a'+i],off=[0,3,6,0][i-1],duration=i===4?12:6;
 for(let j=0;j<=duration*100;j++){a.currentTime=j/100;a.events.timeupdate();eq(e['time'+i].textContent,'Garden time: '+(off+j/100).toFixed(2)+' s')}
 a.currentTime=2;a.play();eq(e['c'+i].dataset.playing,'true');
 for(let j=1;j<=4;j++)if(j!==i){eq(e['a'+j].paused,true);eq(e['c'+j].dataset.playing,'false')}
 if(i>1)eq(e['a'+(i-1)].currentTime,2);
}
e.a4.ended=true;e.a4.paused=true;e.a4.currentTime=12;e.a4.events.ended();eq(e.c4.dataset.playing,'false');eq(e.time4.textContent,'Garden time: 12.00 s');
const embeds=[...html.matchAll(/src="data:[^;]+;base64,([^"]+)"/g)].map(m=>Buffer.from(m[1],'base64'));
const files=['postcard-1.png','window-1.wav','postcard-2.png','window-2.wav','postcard-3.png','window-3.wav','garden.png','garden-waltz.wav'];eq(embeds.length,8);embeds.forEach((b,i)=>eq(b,fs.readFileSync(files[i])));
console.log(checks,'inline UI and exact embedded asset checks passed');
