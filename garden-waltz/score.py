"""Original 8-bar garden waltz, in GPT Studio. No source melodies or samples."""
from pathlib import Path
from studio import Project
import wave,array,json,hashlib
d=Path(__file__).parent
p=Project(120,24000,12627,'One Garden, Three Windows')
# Eight 3/4 bars, with the second phrase answering the first.
melody=[
[(0,'D5',.6,.74),(.75,'F5',.38,.63),(1.5,'A5',.65,.73),(2.35,'G5',.4,.54)],
[(0,'E5',.45,.62),(.5,'G5',.51,.69),(1.25,'C6',.65,.72),(2.25,'A5',.42,.56)],
[(0,'Bb5',.85,.76),(1.25,'G5',.45,.61),(2,'F5',.72,.66)],
[(0,'E5',1.1,.63),(1.5,'A4',.36,.56),(2,'C#5',.62,.7)],
[(0,'D5',.48,.7),(.75,'F5',.4,.62),(1.5,'A5',.56,.76),(2.25,'D6',.48,.59)],
[(0,'C6',.55,.66),(.75,'A5',.43,.63),(1.5,'F5',.9,.67),(2.55,'G5',.18,.49)],
[(0,'Bb5',.48,.71),(.75,'G5',.41,.63),(1.5,'E5',.55,.68),(2.25,'C#5',.52,.64)],
[(0,'D5',1.72,.74),(2,'A4',.43,.51)]]
basses=['D3','C3','Bb2','A2','D3','F3','A2','D3']
chords=[['F4','A4'],['E4','G4'],['D4','F4'],['C#4','E4'],['F4','A4'],['A4','C5'],['G4','C#5'],['F4','A4']]
with p.transaction():
 p.meter(0,3,4)
 p.instrument('Small reed','flute',oscillators=[{'wave':'sine','gain':.9},{'wave':'triangle','gain':.21,'ratio':1},{'wave':'sine','gain':.1,'ratio':2}],adsr=[.055,.09,.46,.09],cutoff=3300)
 p.instrument('Seed shells','marimba',oscillators=[{'wave':'sine','gain':.85},{'wave':'sine','gain':.17,'ratio':3.01},{'wave':'sine','gain':.08,'ratio':6.3}],adsr=[.004,.14,.06,.07],cutoff=3200)
 p.instrument('Warm bass','bass',oscillators=[{'wave':'sine','gain':.9},{'wave':'triangle','gain':.2,'ratio':1},{'wave':'sine','gain':.11,'ratio':2}],adsr=[.014,.10,.18,.075],cutoff=1100)
 for name,inst,pan,vol in [('Reed','Small reed',-.23,.85),('Seed shells','Seed shells',.35,.64),('Bass','Warm bass',-.05,.77)]:
  p.track(name,inst);p.mix(name,volume=vol,pan=pan)
 for i,phrase in enumerate(melody):
  for track,events in [('Reed',phrase),('Bass',[(0,basses[i],.65,.66)]),('Seed shells',[(1,n,.33,.54) for n in chords[i]]+([(2,n,.27,.43) for n in chords[i]] if i<7 else []))]:
   pat=f'{track} {i+1}';p.pattern(pat,3)
   for note in events:p.note(pat,note[1],note[0],note[2],note[3])
   p.place(track,pat,i*3)
 for label,b in [('Garden gate',0),('The snail',6),('A little turning',12),('Home',18)]:p.marker(label,b)
 p.loop(0,24)
p.save(d/'garden-waltz.gstudio');p.wav(d/'garden-waltz.wav',loop=True);p.midi(d/'garden-waltz.mid')
q=Project.load(d/'garden-waltz.gstudio');q.wav(d/'rebuild.wav',loop=True);assert (d/'rebuild.wav').read_bytes()==(d/'garden-waltz.wav').read_bytes();(d/'rebuild.wav').unlink()
assert q.timing()['meters']==[[0,3,4]]
with wave.open(str(d/'garden-waltz.wav')) as w:
 rate=w.getframerate();n=w.getnframes();params=w.getparams();raw=w.readframes(n)
assert (rate,n,params.nchannels,params.sampwidth)==(24000,288000,2,2)
samples=array.array('h',raw);peak=max(map(abs,samples));assert peak<32767 and peak>200
frames=[]
for i,(a,b) in enumerate([(0,6),(3,9),(6,12)]):
 path=d/f'window-{i+1}.wav'
 with wave.open(str(path),'wb') as w:w.setparams(params);w.writeframes(raw[a*rate*4:b*rate*4])
 with wave.open(str(path),'rb') as w:assert w.getnframes()==6*rate;frames.append(w.readframes(w.getnframes()))
assert frames[0][3*rate*4:]==frames[1][:3*rate*4]
assert frames[1][3*rate*4:]==frames[2][:3*rate*4]
assert frames[0]+frames[1][3*rate*4:]+frames[2][3*rate*4:]==raw
report={'rate':rate,'frames':n,'seconds':12,'notes':len(q.timing()['notes']),'peak_pcm':peak,'overlap_frames_each':3*rate,'native_wav_sha256':hashlib.sha256((d/'garden-waltz.wav').read_bytes()).hexdigest()}
(d/'check.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
