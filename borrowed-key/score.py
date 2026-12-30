"""Original score: two desk clerks trade parts at the midpoint."""
from pathlib import Path
from studio import Project
import array,hashlib,json,wave
d=Path(__file__).resolve().parent
# Lead and reply are independent original lines, never derived from an existing work.
lead=[
 [(0,'D5',.45,.70),(.5,'F5',.43,.63),(1,'A5',1.08,.74),(2.5,'G5',.33,.58),(3,'E5',.66,.59)],
 [(0,'D5',.66,.65),(1,'Bb4',.46,.61),(1.5,'D5',.41,.57),(2,'G5',1.28,.72)],
 [(0,'A5',.45,.64),(.5,'G5',.39,.60),(1,'E5',.79,.68),(2.25,'C5',.60,.58),(3,'F5',.55,.69)],
 [(0,'E5',.95,.65),(1.25,'C#5',.48,.64),(2,'Bb4',.42,.58),(2.5,'A4',.82,.63)],
 [(0,'D5',.45,.70),(.5,'F5',.45,.64),(1,'E5',.67,.67),(2,'A5',1.26,.76)],
 [(0,'Bb5',.63,.76),(1,'F5',.48,.66),(1.5,'D5',.78,.65),(2.5,'C5',.42,.58),(3,'F5',.60,.63)],
 [(0,'G5',.65,.72),(1,'D5',.41,.64),(1.5,'Bb4',.40,.55),(2.25,'E5',.46,.64),(3,'C#5',.56,.64)],
 [(0,'D5',1.52,.72),(2,'A4',.35,.53),(2.5,'D5',.54,.64)]
]
reply=[
 [(.75,'A3',.44,.53),(1.5,'E4',.37,.51),(2,'F4',.66,.60),(3,'A4',.40,.53)],
 [(.5,'G3',.43,.51),(1.25,'D4',.65,.60),(2.5,'E4',.35,.50),(3,'Bb3',.44,.52)],
 [(.75,'C4',.61,.55),(1.75,'A3',.46,.51),(2.5,'E4',.40,.53),(3,'A4',.42,.59)],
 [(.5,'E4',.45,.56),(1.5,'G4',.40,.54),(2.5,'C#4',.65,.60)],
 [(.75,'A3',.44,.53),(1.5,'F4',.42,.54),(2,'E4',.44,.52),(3,'F4',.54,.59)],
 [(.5,'D4',.41,.55),(1.25,'F4',.68,.59),(2.5,'A4',.40,.63),(3,'Bb3',.50,.52)],
 [(.5,'Bb3',.49,.51),(1.25,'D4',.49,.53),(2,'G4',.44,.57),(3,'E4',.57,.58)],
 [(.5,'F4',.72,.59),(1.5,'E4',.41,.50),(2.5,'D4',.54,.60)]
]
bass=[('Dm9','D3','A2'),('Gm6','G2','D3'),('Fmaj7','F2','C3'),('A7b9','A2','E3'),('Dm9','D3','A2'),('Bbmaj7','Bb2','F3'),('Gm → A7','G2','A2'),('Dm','D3','D3')]
timing={};reports={}
def read(f):
 with wave.open(str(f)) as w:
  assert (w.getnchannels(),w.getsampwidth(),w.getframerate(),w.getnframes())==(2,2,24000,384000)
  a=array.array('h',w.readframes(w.getnframes()));assert 100<max(map(abs,a))<32767
  return a
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
for name in ['stay','trade']:
 p=Project(120,24000,20261227,'The Bell and the Borrowed Key · '+name)
 with p.transaction():
  p.meter(0,4,4)
  p.instrument('Little bell','marimba',oscillators=[{'wave':'sine','gain':.9},{'wave':'sine','gain':.18,'ratio':2.02},{'wave':'sine','gain':.075,'ratio':3.06}],adsr=[.004,.14,.16,.065],cutoff=3500)
  p.instrument('Breezy reed','flute',oscillators=[{'wave':'sine','gain':.8},{'wave':'triangle','gain':.26},{'wave':'sine','gain':.085,'ratio':2}],adsr=[.035,.085,.57,.055],cutoff=3000)
  p.instrument('Desk bass','bass',oscillators=[{'wave':'sine','gain':.88},{'wave':'triangle','gain':.20},{'wave':'sine','gain':.10,'ratio':2}],adsr=[.015,.12,.25,.065],cutoff=1000)
  for n,inst,pan,vol in [('Bell','Little bell',-.30,.74),('Reed','Breezy reed',.30,.64),('Bass','Desk bass',0,.64)]:
   p.track(n,inst);p.mix(n,volume=vol,pan=pan)
  for i in range(8):
   swap=name=='trade' and i>=4
   harmony,root,fifth=bass[i]
   bottom=[(0,root,1.08,.63),(2,fifth,.68 if i<7 else .83,.50)] if i<7 else [(0,root,2.99,.66)]
   for track,ev in [('Bell',reply[i] if swap else lead[i]),('Reed',lead[i] if swap else reply[i]),('Bass',bottom)]:
    pat=f'{track} bar {i+1}';p.pattern(pat,4)
    for at,n,dur,vel in ev:p.note(pat,n,at,dur,vel)
    p.place(track,pat,4*i)
   p.marker(f'Bar {i+1}: {harmony}',4*i)
  p.loop(0,32)
 p.save(d/(name+'.gstudio'));p.midi(d/(name+'.mid'));p.wav(d/(name+'.wav'),loop=True)
 q=Project.load(d/(name+'.gstudio'));q.wav(d/'reopened.wav',loop=True)
 assert (d/'reopened.wav').read_bytes()==(d/(name+'.wav')).read_bytes();(d/'reopened.wav').unlink()
 q.wav(d/(name+'-bass.wav'),loop=True,tracks=['Bass'])
 timing[name]=q.timing()
 a=read(d/(name+'.wav'))
 reports[name]={'notes':len(timing[name]['notes']),'peak_pcm':max(map(abs,a)),'rms_pcm':round((sum(x*x for x in a)/len(a))**.5,3),'sha256':sha(d/(name+'.wav'))}
# Comparison excludes instrument assignment, which is the actual experimental change.
def events(name,scope='all'):
 return sorted((v['at'],v['duration'],v['pitch'],v['velocity']) for v in timing[name]['notes'] if scope=='all' or v['track']==scope)
assert events('stay')==events('trade')
assert events('stay','Bass')==events('trade','Bass')
assert (d/'stay-bass.wav').read_bytes()==(d/'trade-bass.wav').read_bytes();(d/'stay-bass.wav').replace(d/'bass.wav');(d/'trade-bass.wav').unlink()
a,b=read(d/'stay.wav'),read(d/'trade.wav')
# Both arrangements are identical through the first eight seconds.
split=8*24000*2
assert a[:split]==b[:split] and a[split:]!=b[split:]
assert not any(a[-1000:]) and not any(b[-1000:])
report={'duration':16,'sample_rate':24000,'frames':384000,'shared_frames':192000,'same_note_events':True,'same_bass':True,'bass_sha256':sha(d/'bass.wav'),'takes':reports,'chords':[x[0] for x in bass]}
(d/'check.json').write_text(json.dumps(report,indent=2)+'\n')
(d/'timing.json').write_text(json.dumps(timing,indent=2)+'\n')
print(report)
