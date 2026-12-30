"""Original seven miniature cues for the Nearly Museum, composed in GPT Studio."""
from pathlib import Path
from studio import Project
import array, hashlib, json, sys, wave, math
root=Path(__file__).resolve().parent
# All times in quarter-note beats. Four 3/4 bars per miniature.
# The same two-note question returns in different rhythm/colors; no source music is used.
cues=[
 ('foyer','The Label That Fell','A businesslike little march with an awkward gap.', [('C3','G3','E4'),('A2','E3','C4'),('D3','A3','F4'),('G2','D3','E4')], [
  [(0,'E5',.38),(.5,'G5',.32),(1,'F5',.65),(2.25,'C5',.33)],[(0,'D5',.55),(1,'A4',.3),(1.5,'C5',.7)],[(0,'F5',.38),(.5,'A5',.4),(1.25,'G5',.5),(2,'E5',.55)],[(0,'D5',.57),(1,'B4',.45),(2,'C5',.49)]], 'Keys'),
 ('map','The Road to Upper Boot','A map unrolls in soft plucked steps.', [('A2','E3','C4'),('F2','C3','A3'),('C3','G3','E4'),('G2','D3','B3')], [
  [(0,'A4',.6),(.75,'C5',.35),(1.5,'G4',.88)],[(0,'F4',.3),(.5,'A4',.3),(1,'D5',.72),(2.25,'C5',.36)],[(0,'E5',.47),(1,'D5',.4),(1.5,'G4',.65)],[(0,'B4',.55),(1.25,'G4',.45),(2,'A4',.52)]], 'Strings'),
 ('bell','Someone Invents an Answer','Two little brass calls and a woody reply.', [('D3','A3','F4'),('G2','D3','B3'),('E3','B3','G4'),('A2','E3','C4')], [
  [(0,'F5',.65),(1.5,'A5',.55)],[(.25,'E5',.45),(1.25,'B4',.45),(2,'G5',.47)],[(0,'G5',.36),(.5,'B5',.63),(2,'E5',.5)],[(0,'C5',.75),(1.5,'E5',.45),(2.25,'A4',.26)]], 'Bell'),
 ('cup','Tea Is Not Required','Small starlike phrases float above gentle roots.', [('F3','C4','A4'),('D3','A3','F4'),('Bb2','F3','D4'),('C3','G3','E4')], [
  [(0,'A5',.45),(.75,'C6',.4),(1.5,'G5',.79)],[(0,'F5',.8),(1.25,'D5',.46),(2,'A5',.5)],[(.25,'Bb5',.45),(1,'F5',.38),(1.5,'D5',.77)],[(0,'E5',.55),(1,'G5',.5),(2,'F5',.53)]], 'Reed'),
 ('open','The Museum of Next Tries','A buoyant ending that points to tomorrow.', [('C3','G3','E4'),('D3','A3','F4'),('G2','D3','B3'),('C3','G3','E4')], [
  [(0,'E5',.35),(.5,'G5',.34),(1,'C6',.7),(2.25,'B5',.32)],[(0,'A5',.43),(.75,'F5',.55),(1.75,'G5',.67)],[(0,'B5',.38),(.5,'D6',.44),(1.5,'G5',.7)],[(0,'E5',.37),(.5,'G5',.44),(1.5,'C6',.92)]], 'Keys'),
 ('borrow','The Museum That Left the Building','A walking phrase passed from strings to reed.', [('E3','B3','G4'),('A2','E3','C4'),('D3','A3','F4'),('G2','D3','B3')], [
  [(0,'G4',.35),(.5,'B4',.4),(1,'A4',.63),(2.25,'E4',.34)],[(0,'C5',.55),(.75,'A4',.32),(1.5,'E5',.74)],[(0,'F5',.42),(.5,'A5',.44),(1.25,'D5',.65),(2.3,'G5',.26)],[(0,'B4',.52),(1,'D5',.5),(2,'G5',.53)]], 'Strings'),
 ('rest','The Museum of Enough','A slow-feeling, settled cadence with room to breathe.', [('F3','C4','A4'),('C3','G3','E4'),('G2','D3','B3'),('C3','G3','E4')], [
  [(0,'A4',.73),(1,'C5',.55),(2,'G4',.55)],[(0,'E4',.63),(1.25,'G4',.8)],[(0,'D5',.5),(1,'B4',.7)],[(0,'G4',.52),(1,'E4',.52),(2,'C4',.55)]], 'Reed'),
]
rate=24000; bpm=144; frames_per_cue=120000
p=Project(bpm,rate,20261229,'Seven Miniatures for a Nearly Museum')
with p.transaction():
 p.meter(0,3,4)
 p.instrument('Ticket wood','marimba',oscillators=[{'wave':'sine','gain':.85},{'wave':'sine','gain':.19,'ratio':2.01},{'wave':'sine','gain':.07,'ratio':3.03}],adsr=[.003,.12,.15,.065],cutoff=3300)
 p.instrument('Map strings','pluck',oscillators=[{'wave':'triangle','gain':.53},{'wave':'sine','gain':.56},{'wave':'sine','gain':.10,'ratio':2}],adsr=[.009,.10,.29,.065],cutoff=2500)
 p.instrument('Brass chime','marimba',oscillators=[{'wave':'sine','gain':.78},{'wave':'sine','gain':.25,'ratio':2.55},{'wave':'sine','gain':.10,'ratio':4.15}],adsr=[.003,.18,.19,.085],cutoff=6000)
 p.instrument('Paper reed','flute',oscillators=[{'wave':'sine','gain':.88},{'wave':'triangle','gain':.15},{'wave':'sine','gain':.08,'ratio':2}],adsr=[.035,.06,.55,.065],cutoff=3200)
 p.instrument('Floor bass','bass',oscillators=[{'wave':'sine','gain':.88},{'wave':'triangle','gain':.14}],adsr=[.014,.09,.28,.065],cutoff=1400)
 for name,inst,pan,vol in [('Keys','Ticket wood',-.29,.65),('Strings','Map strings',.20,.62),('Bell','Brass chime',-.18,.57),('Reed','Paper reed',.31,.60),('Bass','Floor bass',0,.52)]:
  p.track(name,inst);p.mix(name,volume=vol,pan=pan)
 for i,(slug,title,desc,roots,melody,lead) in enumerate(cues):
  p.marker(title,12*i)
  for j,((bass,lower,upper),phrase) in enumerate(zip(roots,melody)):
   at=12*i+3*j
   # Let the miniature's final beat clear before the next cue begins.
   track='Reed' if slug=='borrow' and j>=2 else lead
   pat=f'{slug} lead {j+1}';p.pattern(pat,3)
   for k,(start,note,dur) in enumerate(phrase):
    assert start+dur<=2.70
    p.note(pat,note,start,dur,[.68,.56,.62,.50][k])
   p.place(track,pat,at)
   pat=f'{slug} bass {j+1}';p.pattern(pat,3)
   p.note(pat,bass,0,1.08 if j%2==0 else .88,.58 if j%2==0 else .52)
   p.place('Bass',pat,at)
   track2='Strings' if track!='Strings' else 'Keys'
   if slug=='bell': track2='Keys'
   pat=f'{slug} background {j+1}';p.pattern(pat,3)
   p.note(pat,lower,.75,.46,.41)
   if slug!='rest' or j%2==0: p.note(pat,upper,1.75,.43,.36)
   p.place(track2,pat,at)
 p.effect("master","gain",gain=4.0)
 p.loop(0,12*len(cues))
p.save(root/'museum.gstudio');p.midi(root/'museum.mid');p.wav(root/'museum.wav',loop=True)
q=Project.load(root/'museum.gstudio');q.wav(root/'check-reopen.wav',loop=True)
assert (root/'museum.wav').read_bytes()==(root/'check-reopen.wav').read_bytes();(root/'check-reopen.wav').unlink()
timing=q.timing();(root/'timing.json').write_text(json.dumps(timing,indent=2)+'\n')
def digest(f):return hashlib.sha256(f.read_bytes()).hexdigest()
with wave.open(str(root/'museum.wav')) as w:
 assert (w.getnchannels(),w.getsampwidth(),w.getframerate(),w.getnframes())==(2,2,rate,frames_per_cue*len(cues))
 raw=w.readframes(w.getnframes())
manifest=[]
for i,(slug,title,desc,_,_,_) in enumerate(cues):
 chunk=raw[i*frames_per_cue*4:(i+1)*frames_per_cue*4]
 pcm=array.array('h',chunk)
 if sys.byteorder=='big':pcm.byteswap()
 peak=max(map(abs,pcm));rms=math.sqrt(sum(x*x for x in pcm)/len(pcm))
 assert 100<peak<32767 and 100<rms<16000
 assert not any(pcm[-600:]), (slug,peak,pcm[-30:])
 path=root/(slug+'.wav')
 with wave.open(str(path),'wb') as w:
  w.setnchannels(2);w.setsampwidth(2);w.setframerate(rate);w.writeframes(chunk)
 with wave.open(str(path)) as w: assert w.readframes(frames_per_cue)==chunk
 manifest.append(dict(id=slug,title=title,description=desc,start=i*5,duration=5,frames=frames_per_cue,peak=peak,rms=round(rms,2),file=path.name,sha256=digest(path)))
assert len({m['sha256'] for m in manifest})==7
(root/'cues.json').write_text(json.dumps(dict(tempo=bpm,meter='3/4',sample_rate=rate,duration=35,notes=len(timing['notes']),suite_sha256=digest(root/'museum.wav'),cues=manifest),indent=2)+'\n')
print('verified',len(manifest),'five-second cues;',len(timing['notes']),'notes;',len(raw)//4,'stereo frames')
