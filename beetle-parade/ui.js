const $=id=>document.getElementById(id),mix=$("mix"),frames=DATA.frames,rows=DATA.rows;
const coord=p=>String.fromCharCode(65+p[0])+(p[1]+1);
const same=(a,b)=>a&&b&&a[0]===b[0]&&a[1]===b[1];
const label={".":"Leaf",a:"A",b:"B",P:"Pond","#":"Rock"},klass={".":"leaf",a:"a",b:"b",P:"pond","#":"rock"};
const buttons=[],cells=[];
for(let i=0;i<14;i++){const b=document.createElement("button");b.type="button";b.innerHTML=i===13?"Coda<small>13s</small>":"Turn "+(i+1)+"<small>"+i+"s</small>";b.addEventListener("click",()=>{mix.currentTime=i;update()});buttons.push(b);$("cues").append(b)}
for(let i=0;i<16;i++){const v=document.createElement("div");cells.push(v);$("board").append(v)}
function update(){
 const time=Math.max(0,Math.min(14,Number(mix.currentTime)||0)),i=Math.min(13,Math.floor(time)),f=frames[Math.min(i+1,13)],a=i===13?null:f.action;
 $("progress").style.width=100*time/14+"%";$("time").textContent=time.toFixed(2)+" / 14.00 s · "+(i===13?"Coda":"Turn "+(i+1));
 buttons.forEach((b,j)=>b.setAttribute("aria-pressed",String(i===j)));
 $("turn").textContent=i===13?"Three arrived":f.action?"Turn "+(i+1)+" · "+a.beetle+(a.arrive?" arrives":" moves"):"Turn 1 · Wait";
 $("change").textContent=i===13?"The pond is full.":(a?coord(a.from)+" → "+coord(a.to)+". ":"No beetle moves. ")+"Shade: "+(f.phase===0?"B → A":"A → B")+".";
 $("positions").textContent=Object.entries(f.positions).map(([n,p])=>n+": "+(p?coord(p):"at pond")).join(" · ");
 $("chord").textContent="Chord color: "+CHORDS[i]+(a?" · "+a.beetle+" plays":i===13?" · all three play":" · shade alone");
 for(let j=0;j<16;j++){const x=j%4,y=Math.floor(j/4),p=[x,y],t=rows[y][x],who=Object.keys(f.positions).find(n=>same(f.positions[n],p));const v=cells[j];
   v.className="cell "+klass[t]+((t==="a"||t==="b")&&t!=="ab"[f.phase]?" dim":"")+(a&&same(a.from,p)?" from":"")+(a&&same(a.to,p)?" to":"");
   v.innerHTML=(who?'<span class="token '+who.toLowerCase()+'">'+who[0]+'</span>':"")+'<small>'+label[t]+'</small>';v.setAttribute("aria-label",coord(p)+": "+label[t]+(who?", "+who:"")+(a&&same(a.from,p)?", origin":"")+(a&&same(a.to,p)?", destination":""));}
}
for(const e of ["timeupdate","seeking","seeked","loadedmetadata","ended","pause"])mix.addEventListener(e,update);
update();
