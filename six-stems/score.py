"""Six Stems / Seven Spaces, an original rotating-ensemble miniature."""
from pathlib import Path
from studio import Project
import json, math, wave, hashlib, array
root=Path(__file__).resolve().parent
bpm=96; rate=24000
# One bar is a generation. The outgoing voice makes room for the previous silence.
# Harmonic progression and separate motifs are original.
bars=[
 ('Dm9', ['D3','A3','F4','A4','E5','D5','F5']),
 ('Bbmaj7',['Bb2','F3','D4','A4','F5','C5','D5']),
 ('Gm9',['G2','D3','Bb3','A4','D5','Bb4','F5']),
 ('A7sus4',['A2','E3','D4','G4','E5','A4','D5']),
 ('Dm(add9)',['D3','A3','F4','A4','E5','C5','A5']),
 ('Fmaj7',['F2','C3','A3','E4','A4','C5','G5']),
 ('C(add9)',['C3','G3','E4','G4','D5','E5','G5']),
 ('Bbmaj7',['Bb2','F3','D4','A4','F5','D5','C5']),
 ('Gm7',['G2','D3','Bb3','F4','D5','Bb4','G5']),
 ('Dm/A',['A2','D3','F4','A4','D5','E5','F5']),
 ('Fmaj7',['F2','C3','A3','E4','C5','A4','G5']),
 ('Gm9',['G2','D3','Bb3','A4','F5','D5','Bb5']),
 ('A7',['A2','E3','C#4','G4','E5','C#5','A5']),
 ('Dm',['D3','A3','F4','A4','D5','F5','A5'])
]
names=['Root','Wood','Reed','Glass','Pizzicato','Petal','Dew']
roles=[
 ('Root','root','bass',[{'wave':'sine','gain':.84},{'wave':'triangle','gain':.20}],[.045,.15,.53,.12],850,0,.68),
 ('Wood','wood','marimba',[{'wave':'sine','gain':.85},{'wave':'sine','gain':.13,'ratio':2.01},{'wave':'sine','gain':.05,'ratio':3.02}],[.004,.15,.18,.10],2200,-.24,.57),
 ('Reed','reed','flute',[{'wave':'sine','gain':.78},{'wave':'triangle','gain':.24}],[.09,.12,.55,.12],2300,.20,.60),
 ('Glass','glass','marimba',[{'wave':'sine','gain':.7},{'wave':'sine','gain':.19,'ratio':2.76},{'wave':'sine','gain':.08,'ratio':4.04}],[.008,.28,.16,.14],5100,-.40,.45),
 ('Pizzicato','string','pluck',[{'wave':'triangle','gain':.55},{'wave':'sine','gain':.44}],[.008,.17,.21,.08],3000,.36,.52),
 ('Petal','petal','flute',[{'wave':'sine','gain':.8},{'wave':'sine','gain':.12,'ratio':2},{'wave':'triangle','gain':.12}],[.055,.10,.46,.12],3700,-.16,.55),
 ('Dew','dew','marimba',[{'wave':'sine','gain':.78},{'wave':'sine','gain':.17,'ratio':2},{'wave':'sine','gain':.06,'ratio':3.11}],[.004,.18,.18,.10],5500,.26,.43)
]
p=Project(bpm,rate,20261229,'Six Stems / Seven Spaces')
receipt=[]
with p.transaction():
 p.meter(0,3,4)
 for name,inst,preset,osc,adsr,cutoff,pan,vol in roles:
  p.instrument(inst,preset,oscillators=osc,adsr=adsr,cutoff=cutoff)
  p.track(name,inst);p.mix(name,volume=vol,pan=pan)
 for b,(chord,notes) in enumerate(bars):
  rest=b%7; newborn=(b-1)%7; oldest=(b+1)%7
  p.marker(f'{b+1:02d} {chord} | {names[rest]} rests',b*3)
  state=[]
  for s,name in enumerate(names):
   if s==rest:state.append(dict(name=name,age=None));continue
   age=(b-1-s)%7
   assert 0<=age<=5
   state.append(dict(name=name,age=age))
   # Age affects energy and gate, not pitch; old stems can still sing.
   v=[.57,.65,.75,.73,.65,.52][age]
   gate=[.72,.92,1,1,.9,.75][age]
   if s==0: phr=[(0,notes[0],1.24),(1.75,notes[1],.61)]
   elif s==1: phr=[(.5,notes[1],.45),(1.5,notes[2],.48)]
   elif s==2: phr=[(.20,notes[2],1.48),(1.95,notes[3],.54)]
   elif s==3: phr=[(.75,notes[3],.64),(2.00,notes[4],.44)]
   elif s==4: phr=[(.25,notes[2],.35),(1.25,notes[3],.37),(2.25,notes[4],.31)]
   elif s==5: phr=[(0,notes[5],.72),(1,notes[4],.56),(2,notes[6],.50)] if b<7 else [(0,notes[6],.76),(1.5,notes[5],.93)]
   else: phr=[(.75,notes[6],.38),(2.25,notes[5],.32)]
   if b==13:
    # The last bar relaxes onto the tonic chord. Give the listener a clear tail.
    phr=[(0,notes[[0,1,2,3,4,5,6][s]],1.78 if s in [0,2,5] else .88)]
   pat=f'Generation {b+1:02d} · {name}';p.pattern(pat,3)
   for j,(t,n,d) in enumerate(phr):
    p.note(pat,n,t,round(d*gate,3),round(v*(1-.065*j),3))
   p.place(name,pat,b*3)
  receipt.append({'bar':b+1,'chord':chord,'silent':names[rest],'newborn':names[newborn],'seeding':names[oldest],'voices':state})
 p.effect('master','gain',gain=2.0)
 p.loop(0,len(bars)*3)
p.save(root/'stems.gstudio');p.midi(root/'stems.mid');p.wav(root/'stems.wav',loop=True)
q=Project.load(root/'stems.gstudio');q.wav(root/'reopen.wav',loop=True)
assert (root/'stems.wav').read_bytes()==(root/'reopen.wav').read_bytes()
(root/'reopen.wav').unlink()
timing=q.timing();(root/'timing.json').write_text(json.dumps(timing,indent=2)+'\n')
with wave.open(str(root/'stems.wav')) as w:
 assert (w.getnchannels(),w.getsampwidth(),w.getframerate(),w.getnframes())==(2,2,rate,630000)
 pcm=array.array('h',w.readframes(w.getnframes()))
peak=max(map(abs,pcm)); rms=math.sqrt(sum(x*x for x in pcm)/len(pcm))
assert 100<peak<32767 and 100<rms<16000, (peak,rms)
assert not any(pcm[-600:]), pcm[-30:]
(root/'garden.json').write_text(json.dumps({'title':'Six Stems / Seven Spaces','tempo':bpm,'meter':'3/4','seconds':26.25,'notes':len(timing['notes']),'frames':630000,'peak':peak,'rms':round(rms,2),'sha256':hashlib.sha256((root/'stems.wav').read_bytes()).hexdigest(),'generations':receipt},indent=2)+'\n')
print('14 bars, 84 active voice-bars,',len(timing['notes']),'notes; peak',peak,'RMS',round(rms,2))
