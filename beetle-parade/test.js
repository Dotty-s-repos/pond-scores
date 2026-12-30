const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),data=require('./route.json'),chords=require('./check.json').chords;
const page=fs.readFileSync('listen.html','utf8');let checks=0;
function eq(a,b){assert.deepEqual(a,b);checks++}
eq(Buffer.from(page.match(/data:audio\/wav;base64,([^"]+)/)[1],"base64"),fs.readFileSync("parade.wav"));eq(Buffer.from(page.match(/data:image\/png;base64,([^"]+)/)[1],"base64"),fs.readFileSync("pond.png"));
class E{constructor(){this.style={};this.children=[];this.triggers={};this.attrs={};this.currentTime=0}append(v){this.children.push(v)}addEventListener(n,f){this.triggers[n]=f}fire(n){this.triggers[n]()}setAttribute(k,v){this.attrs[k]=v}}
const els={};const document={getElementById:id=>els[id]??=new E(),createElement:()=>new E()};
vm.runInNewContext(page.match(/<script>([\s\S]*)<\/script>/)[1],{document});
const mix=els.mix,cues=els.cues.children,cells=els.board.children;
const coord=p=>String.fromCharCode(65+p[0])+(p[1]+1);
function expect(time){
 const i=Math.min(13,Math.floor(time)),f=data.frames[Math.min(i+1,13)],a=i===13?null:f.action;
 eq(els.time.textContent,time.toFixed(2)+" / 14.00 s · "+(i===13?"Coda":"Turn "+(i+1)));
 eq(cues.filter(b=>b.attrs['aria-pressed']==='true').length,1);eq(cues[i].attrs['aria-pressed'],'true');
 eq(els.positions.textContent,Object.entries(f.positions).map(([n,p])=>n+": "+(p?coord(p):"at pond")).join(" · "));
 eq(els.chord.textContent.startsWith("Chord color: "+chords[i]),true);
 for(let j=0;j<16;j++){const p=[j%4,Math.floor(j/4)];const who=Object.keys(f.positions).find(n=>JSON.stringify(f.positions[n])===JSON.stringify(p));
 eq(cells[j].innerHTML.includes('class="token'),Boolean(who));eq(cells[j].className.includes(' from'),Boolean(a&&JSON.stringify(a.from)===JSON.stringify(p)));eq(cells[j].className.includes(' to'),Boolean(a&&JSON.stringify(a.to)===JSON.stringify(p)));
 }
}
for(let i=0;i<=1400;i++){mix.currentTime=i/100;mix.fire("timeupdate");expect(i/100)}
for(let i=13;i>=0;i--){cues[i].fire("click");eq(mix.currentTime,i);expect(i)}
for(let e of ["seeking","seeked","loadedmetadata","ended","pause"]){mix.currentTime=8.5;mix.fire(e);expect(8.5)}
console.log(checks,"inline and embedded asset assertions passed")
