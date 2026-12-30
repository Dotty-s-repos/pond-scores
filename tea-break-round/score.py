"""An original two-voice tea break miniature; no borrowed scores or samples."""
from pathlib import Path
import json, wave, array, hashlib
from studio import Project
d=Path(__file__).resolve().parent
p=Project(120,24000,27127,'Tea Break Round')
# Four bars of a D-major pentatonic tune. The cup answers exactly one bar later, an octave lower.
phrase=[(0,'D5',.48,.77),(.75,'F#5',.29,.64),(1.5,'A5',.55,.72),(2.5,'E5',.42,.59),(3.25,'F#5',.35,.65),
 (4,'A5',.63,.73),(5.25,'B5',.34,.67),(6,'F#5',.5,.71),(7,'D5',.65,.63),
 (8,'F#5',.4,.72),(8.75,'A5',.39,.64),(9.5,'E5',.45,.65),(10.75,'D5',.44,.71),(11.5,'E5',.28,.55),
 (12,'A5',.50,.76),(13,'F#5',.4,.66),(14,'E5',.47,.61),(15,'D5',.60,.74)]
def octave_down(n):return n[:-1]+str(int(n[-1])-1)
with p.transaction():
 p.meter(0,4,4)
 p.instrument('Paper stamp','marimba',oscillators=[{'wave':'sine','gain':.87},{'wave':'sine','gain':.18,'ratio':2.04},{'wave':'sine','gain':.09,'ratio':4.3}],adsr=[.004,.12,.08,.075],cutoff=4300)
 p.instrument('Tea cup','bell',oscillators=[{'wave':'sine','gain':.88},{'wave':'sine','gain':.22,'ratio':2},{'wave':'sine','gain':.10,'ratio':3.6}],adsr=[.007,.21,.16,.11],cutoff=3100)
 for name,inst,pan,vol,delay,convert in [('Stamp','Paper stamp',-.36,.94,0,lambda x:x),('Cup','Tea cup',.34,.89,4,octave_down)]:
  p.track(name,inst);p.mix(name,volume=vol,pan=pan)
  pat=name+' subject';p.pattern(pat,16)
  for at,n,dur,vel in phrase:p.note(pat,convert(n),at,dur,vel)
  p.place(name,pat,delay)
  pat=name+' closing';p.pattern(pat,4)
  ending=[(0,'F#5',.43,.63),(1,'E5',.48,.57),(2,'D5',1.05,.70)] if name=='Stamp' else [(0,'A3',.74,.63),(2,'D4',1.05,.72)]
  for at,n,dur,vel in ending:p.note(pat,n,at,dur,vel)
  p.place(name,pat,20)
 p.marker('First stamp',0);p.marker('Cup answers',4);p.marker('Cup alone',16);p.marker('Tea together',20);p.loop(0,24)
p.save(d/'tea-break-round.gstudio');p.midi(d/'tea-break-round.mid')
for name,tracks in [('round',None),('stamp',['Stamp']),('cup',['Cup'])]:
 p.wav(d/(name+'.wav'),loop=True,tracks=tracks)
q=Project.load(d/'tea-break-round.gstudio')
timing=q.timing();print(timing['notes'][0])
(d/'timing.json').write_text(json.dumps(timing,indent=2)+'\n')
def pcm(name):
 with wave.open(str(d/(name+'.wav'))) as w:
  assert (w.getframerate(),w.getnchannels(),w.getsampwidth(),w.getnframes())==(24000,2,2,288000)
  s=array.array('h',w.readframes(288000))
  assert max(map(abs,s))<32767 and not any(s[-2000:])
  return s
a,b,c=map(pcm,['round','stamp','cup'])
assert not any(c[:96000]) and not any(b[384000:480000])
assert any(b[:96000]) and any(c[384000:480000])
err=max(abs(x-y-z) for x,y,z in zip(a,b,c));assert err<=2,err
for name,tracks in [('round',None),('stamp',['Stamp']),('cup',['Cup'])]:
 q.wav(d/'rebuild.wav',loop=True,tracks=tracks)
 assert (d/'rebuild.wav').read_bytes()==(d/(name+'.wav')).read_bytes()
(d/'rebuild.wav').unlink()
report={'duration_seconds':12,'frames_per_take':288000,'notes':len(timing['notes']),'subject_notes_each':len(phrase),'entry_delay_seconds':2,'peak_pcm':max(map(abs,a)),'max_sum_difference_pcm':err,'take_sha256':{k:hashlib.sha256((d/(k+'.wav')).read_bytes()).hexdigest() for k in ['round','stamp','cup']}}
(d/'check.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
