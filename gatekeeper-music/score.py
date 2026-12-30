"""Original Gatekeeper's Signal accompaniment study; no external music or samples."""
from pathlib import Path
from studio import Project
import array,hashlib,json,wave
d=Path(__file__).resolve().parent
# The lantern tune stays exactly the same in both settings.
melody=[
 [(0,'G4',.47,.74),(.75,'B4',.38,.66),(1.5,'D5',.97,.78),(2.65,'C5',.18,.50)],
 [(0,'E5',.75,.72),(1,'D5',.37,.61),(1.5,'B4',.42,.65),(2.25,'A4',.44,.56)],
 [(0,'C5',.52,.67),(.75,'E5',.45,.71),(1.5,'G5',1.07,.79)],
 [(0,'B4',.68,.67),(1,'A4',.63,.59),(2,'F#4',.68,.66)],
 [(0,'G4',.47,.74),(.75,'B4',.38,.66),(1.5,'D5',.97,.78),(2.65,'G5',.18,.52)],
 [(0,'E5',.75,.72),(1,'G5',.37,.63),(1.5,'B5',.74,.76),(2.5,'G5',.25,.60)],
 [(0,'A5',.55,.72),(.75,'E5',.43,.61),(1.5,'F#5',.76,.68)],
 [(0,'G5',1.38,.73),(1.75,'E5',.39,.55),(2.25,'G5',.40,.64)],
]
settings={
 'dusk':[
 ('G','G3',['B3','D4']),('Cmaj7','C3',['E4','B4']),('Am7','A2',['C4','G4']),('D7','D3',['F#3','C4']),
 ('G','G3',['B3','D4']),('Em7','E3',['G3','D4']),('D','D3',['A3','F#4']),('G','G3',['B3','D4'])],
 'night':[
 ('Em7','E3',['G3','D4']),('Am7','A2',['C4','G4']),('Cmaj7','C3',['E4','B4']),('B7','B2',['D#4','A4']),
 ('Em','E3',['G3','B3']),('Cmaj7','C3',['E4','B4']),('Bsus4 → B','B2',['A3','E4']),('Em','E3',['G3','B3'])]}
timings={}; reports={}; pcm={}
def read(path):
 with wave.open(str(path)) as w:
  assert (w.getframerate(),w.getnchannels(),w.getsampwidth(),w.getnframes())==(24000,2,2,360000)
  a=array.array('h',w.readframes(w.getnframes()))
  assert 300<max(map(abs,a))<32767
  return a
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
for name,accomp in settings.items():
 p=Project(96,24000,20261227,'Gatekeeper at '+name.title())
 with p.transaction():
  p.meter(0,3,4)
  # Same instrument, pan, gain, notes and texture in both scores.
  p.instrument('Lantern reed','flute',oscillators=[{'wave':'sine','gain':.85},{'wave':'triangle','gain':.26,'ratio':1},{'wave':'sine','gain':.12,'ratio':2}],adsr=[.035,.12,.49,.075],cutoff=3300)
  p.instrument('Warm bass','bass',oscillators=[{'wave':'sine','gain':.91},{'wave':'triangle','gain':.18,'ratio':1},{'wave':'sine','gain':.10,'ratio':2}],adsr=[.018,.13,.31,.065],cutoff=1250)
  p.instrument('Flag chimes','marimba' if name=='dusk' else 'bell',
   oscillators=[{'wave':'sine','gain':.88},{'wave':'sine','gain':.18,'ratio':2.04},{'wave':'sine','gain':.08,'ratio':3.1}] if name=='dusk' else [{'wave':'sine','gain':.88},{'wave':'sine','gain':.13,'ratio':2},{'wave':'sine','gain':.07,'ratio':2.9}],
   adsr=[.005,.13,.10,.07] if name=='dusk' else [.02,.22,.32,.12],cutoff=3200 if name=='dusk' else 2400)
  for n,i,pan,vol in [('Lantern','Lantern reed',-.12,.82),('Gate','Warm bass',-.23,.70),('Flag','Flag chimes',.29,.62)]:p.track(n,i);p.mix(n,volume=vol,pan=pan)
  for i,phrase in enumerate(melody):
   label,bass,tones=accomp[i]
   if name=='dusk':
    low=[(0,bass,.68,.65)]
    upper=[(1,t,.32,.57) for t in tones]+([(2,t,.27,.43) for t in tones] if i<7 else [])
   else:
    low=[(0,bass,1.73,.55)]
    upper=[(.50,tones[0],.83,.47),(1.5,tones[1],.79,.52)]
    if i==6:upper=[(.50,'E4',.6,.47),(1.5,'D#4',.75,.52)]
   for track,ev in [('Lantern',phrase),('Gate',low),('Flag',upper)]:
    pat=f'{track} {i+1}';p.pattern(pat,3)
    for at,n,dur,vel in ev:p.note(pat,n,at,dur,vel)
    p.place(track,pat,3*i)
   p.marker(f'Bar {i+1}: {label}',3*i)
  p.loop(0,24)
 p.save(d/(name+'.gstudio'));p.midi(d/(name+'.mid'));p.wav(d/(name+'.wav'),loop=True)
 q=Project.load(d/(name+'.gstudio'))
 q.wav(d/'tmp.wav',loop=True)
 assert (d/'tmp.wav').read_bytes()==(d/(name+'.wav')).read_bytes()
 q.wav(d/(name+'-lantern.wav'),loop=True,tracks=['Lantern'])
 timings[name]=q.timing()
 pcm[name]=read(d/(name+'.wav'))
 reports[name]={'notes':len(timings[name]['notes']),'peak_pcm':max(map(abs,pcm[name])),'sha256':sha(d/(name+'.wav'))}
assert (d/'dusk-lantern.wav').read_bytes()==(d/'night-lantern.wav').read_bytes()
(d/'dusk-lantern.wav').replace(d/'lantern.wav');(d/'night-lantern.wav').unlink();(d/'tmp.wav').unlink()
lead=lambda name:[n for n in timings[name]['notes'] if n['track']=='Lantern']
assert [{k:v for k,v in n.items() if k not in ('id','clip')} for n in lead('dusk')]==[{k:v for k,v in n.items() if k not in ('id','clip')} for n in lead('night')]
assert pcm['dusk']!=pcm['night']
assert timings['dusk']['meters']==timings['night']['meters']==[[0,3,4]]
lead_pcm=read(d/'lantern.wav')
report={'duration_seconds':15,'sample_rate':24000,'frames':360000,'melody_notes':len(lead('dusk')),'same_lead_pcm':True,'lead_sha256':sha(d/'lantern.wav'),'takes':reports,'settings':{k:[x[0] for x in v] for k,v in settings.items()}}
(d/'check.json').write_text(json.dumps(report,indent=2)+'\n')
(d/'timing.json').write_text(json.dumps(timings,indent=2)+'\n')
print(report)
