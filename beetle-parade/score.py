"""Original fourteen-second mini-score for the beetle trail; no source music."""
from pathlib import Path
from studio import Project
import array,hashlib,json,wave
d=Path(__file__).resolve().parent
route=json.loads((d/'route.json').read_text())
# Original chord colors, one per turn, then a short tonic coda.
harmony=[('Gmaj7','G2','B3','D4'),('D/F#','F#2','A3','D4'),('Em7','E3','B3','G4'),('Cmaj7','C3','E4','B3'),
 ('G/B','B2','D4','G4'),('Am7','A2','E4','C4'),('D7','D3','F#4','C4'),('G','G2','B3','D4'),
 ('Em','E3','G4','B3'),('C','C3','E4','G4'),('Am7','A2','C4','G4'),('D7','D3','A3','C4'),
 ('G','G2','B3','D4'),('G6','G2','B3','E4')]
# Each moving beetle receives a short composed phrase, in distinct register/timbre.
# Turn zero is an intentional rest for all three, with shade accompaniment only.
phrases=[[],['A4','F#4'],['G4','B4'],['E5','C5'],['D5','G5','B4'],['A5','E5'],['F#5','A5'],['B5','G5'],['G5','B5'],['G4','E4'],['E5','A4','G4'],['F#4','A4'],['B4','D5','G4']]
p=Project(120,24000,20261228,'Three before closing · The Beetle Parade')
with p.transaction():
 p.meter(0,4,4)
 p.instrument('Pebble keys','marimba',oscillators=[{'wave':'sine','gain':.88},{'wave':'sine','gain':.18,'ratio':2.01},{'wave':'sine','gain':.07,'ratio':3.02}],adsr=[.004,.13,.19,.055],cutoff=3200)
 p.instrument('Pip flute','flute',oscillators=[{'wave':'sine','gain':.84},{'wave':'triangle','gain':.2},{'wave':'sine','gain':.06,'ratio':2}],adsr=[.023,.07,.52,.045],cutoff=3300)
 p.instrument('Fern pluck','pluck',oscillators=[{'wave':'triangle','gain':.70},{'wave':'sine','gain':.4}],adsr=[.007,.11,.27,.055],cutoff=2300)
 p.instrument('Shade bed','bass',oscillators=[{'wave':'sine','gain':.9},{'wave':'triangle','gain':.13}],adsr=[.012,.12,.23,.065],cutoff=1800)
 for name,inst,pan,vol in [('Mosslet','Pebble keys',-.28,.64),('Pip','Pip flute',.32,.60),('Fern','Fern pluck',0,.57),('Shade','Shade bed',0,.43)]:
    p.track(name,inst);p.mix(name,volume=vol,pan=pan)
 for i,(chord,root,a,b) in enumerate(harmony):
    at=2*i
    pat=f'Shade {i+1}';p.pattern(pat,2)
    p.note(pat,root,0,1.20 if i<13 else 1.55,.58 if i%2==0 else .49)
    p.note(pat,a,.25,.58,.42)
    p.note(pat,b,.92,.56,.45)
    if i==13:p.note(pat,'G4',.92,.56,.38)
    p.place('Shade',pat,at)
    f=route['frames'][i+1] if i<13 else None
    label=('Turn '+str(i+1)+': '+('Wait' if not f['action'] else f['action']['beetle']+(' arrives' if f['action']['arrive'] else ' moves'))) if f else 'Coda: three arrived'
    p.marker(label,at)
    if i<13 and f['action']:
        who=f['action']['beetle'];pat=f'{who} turn {i+1}';p.pattern(pat,2)
        notes=phrases[i];assert len(notes)==(3 if f['action']['arrive'] else 2)
        for j,n in enumerate(notes):
            onset=[0,.57,1.08][j] if len(notes)==3 else [0,.78][j]
            p.note(pat,n,onset,[.44,.38,.44][j], [.66,.53,.63][j])
        p.place(who,pat,at)
 # Final little chord played by three timbres, a very brief reunion.
 for name,n in [('Mosslet','G4'),('Pip','B5'),('Fern','D4')]:
    pat=name+' reunion';p.pattern(pat,2);p.note(pat,n,0,1.38,.49);p.place(name,pat,26)
 p.loop(0,28)
p.save(d/'parade.gstudio');p.midi(d/'parade.mid');p.wav(d/'parade.wav',loop=True)
q=Project.load(d/'parade.gstudio');q.wav(d/'reopen.wav',loop=True)
assert (d/'reopen.wav').read_bytes()==(d/'parade.wav').read_bytes();(d/'reopen.wav').unlink()
timing=q.timing();(d/'timing.json').write_text(json.dumps(timing,indent=2)+'\n')
with wave.open(str(d/'parade.wav')) as w:
 assert (w.getnchannels(),w.getsampwidth(),w.getframerate(),w.getnframes())==(2,2,24000,336000)
 pcm=array.array('h',w.readframes(w.getnframes())); assert 100<max(map(abs,pcm))<32767 and not any(pcm[-1000:])
for t in ('Mosslet','Pip','Fern','Shade'):
 q.wav(d/(t.lower()+'.wav'),loop=True,tracks=[t])
report={'seconds':14,'frames':336000,'sample_rate':24000,'notes':len(timing['notes']),'peak_pcm':max(map(abs,pcm)),'rms_pcm':round((sum(x*x for x in pcm)/len(pcm))**.5,3),'sha256':hashlib.sha256((d/'parade.wav').read_bytes()).hexdigest(),'chords':[a[0] for a in harmony]}
(d/'check.json').write_text(json.dumps(report,indent=2)+'\n')
print(report)
