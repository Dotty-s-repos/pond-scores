"""Original Stocking Shuffle: a 6/8 winter seal miniature, GPT Studio."""
from pathlib import Path
from studio import Project
import json,hashlib,wave,array,subprocess,re
D=Path(__file__).resolve().parent;RATE=24000;BPM=120;BARS=12;BAR=3;LEN=BAR*BARS
# Each row: bass root/fifth, bell harmony, melody pitches in eighth-note order.
SCORE=[
 ('G2','D3',('B4','D5'),['G4','A4','B4','D5','B4','G4']),
 ('C3','G3',('E5','G5'),['A4','C5','E5','D5','C5','A4']),
 ('D3','A2',('F#4','A4'),['B4','A4','F#4','A4','D5','C5']),
 ('G2','D3',('B4','D5'),['B4','A4','G4',None,'D4','G4']),
 ('E2','B2',('G4','B4'),['E4','G4','B4','E5','D5','B4']),
 ('A2','E3',('C5','E5'),['A4','C5','E5','G5','E5','C5']),
 ('C3','G3',('E5','G5'),['C5','B4','A4','G4','E4','G4']),
 ('D3','A2',('F#4','C5'),['A4','D5','F#5','E5','D5','C5']),
 ('G2','D3',('B4','D5'),['G4','A4','B4','D5','B4','G4']),
 ('C3','G3',('E5','G5'),['A4','C5','E5','D5','C5','A4']),
 ('D3','A2',('F#4','A4'),['F#4','A4','D5','C5','A4','F#4']),
 ('G2','D3',('B4','D5'),['B4','A4','G4',None,None,None])]
TRACKS=[('Sock steps','Sock',.66,-.22),('Seal whistle','Seal',.68,.12),('Snow bells','Snow',.51,.48),('Soft brush','Brush',.48,-.44)]
def make():
 p=Project(BPM,RATE,241223,'Stocking Shuffle');expected=[]
 with p.transaction():
  p.settings(metadata={'composer':'Dotty','description':'Original 6/8 winter miniature; waddle, slip and return. No existing game audio.'})
  p.meter(0,6,8);p.section('Waddle',0,12);p.section('Slippery bridge',12,24);p.section('Waddle home',24,36)
  p.instrument('Sock','bass',oscillators=[{'wave':'triangle','gain':1},{'wave':'sine','gain':.4,'ratio':.5}],adsr=[.01,.12,.36,.07],cutoff=850)
  p.instrument('Seal','flute',oscillators=[{'wave':'sine','gain':1},{'wave':'triangle','gain':.18,'ratio':2},{'wave':'noise','gain':.008}],adsr=[.025,.06,.52,.065],vibrato=.055)
  p.instrument('Snow','bell',oscillators=[{'wave':'sine','gain':1},{'wave':'sine','gain':.24,'ratio':2.72},{'wave':'sine','gain':.10,'ratio':4.2}],adsr=[.002,.16,.05,.08])
  p.instrument('Brush','tom',oscillators=[{'wave':'sine','gain':.70},{'wave':'noise','gain':.27}],adsr=[.002,.08,0,.03],sweep=1.9)
  for n,patch,gain,pan in TRACKS:p.track(n,patch);p.mix(n,volume=gain,pan=pan)
  for b,(root,fifth,bells,tune) in enumerate(SCORE):
   base=b*BAR
   for tr,*_ in TRACKS:p.pattern(f'{tr} {b}',BAR)
   p.marker('Snow turn '+str(b+1),base)
   def add(tr,pitch,start,duration,velocity):
    assert 0<=start<6 and start+duration<=6
    at=start*.5;dur=duration*.5;p.note(f'{tr} {b}',pitch,at,dur,velocity)
    expected.append((tr,round(base+at,8),pitch,round(dur,8)))
   add('Sock steps',root,0,2.25,.75)
   add('Sock steps',fifth,3,2 if b<11 else 1,.58)
   if b in (3,7,11):add('Sock steps',root,5,.6,.49)
   for i,pitch in enumerate(tune):
    if pitch:add('Seal whistle',pitch,i,.82 if b!=11 or i<2 else .93,.79 if i in (0,3) else .63)
   # A responsive counterpoint rather than doubling the whistle in the middle.
   if 4<=b<=7:
    add('Snow bells',bells[0],1,.8,.64);add('Snow bells',bells[1],4,.8,.57)
   else:
    add('Snow bells',bells[0],2,.7,.51);add('Snow bells',bells[1],5,.7,.52)
   for i in (0,3):add('Soft brush','G3' if i==0 else 'D4',i,.35,.55 if i==0 else .42)
   if b%2==1 and b!=11:add('Soft brush','G4',4,.22,.23)
   for tr,*_ in TRACKS:p.place(tr,f'{tr} {b}',base)
  p.loop(0,LEN)
 return p,expected
def midi(name):
 m=re.fullmatch(r'([A-G])([#b]?)([0-9]+)',name);return 12*(int(m[3])+1)+dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)[m[1]]+{'':0,'#':1,'b':-1}[m[2]]
def render():
 p,expected=make();src=D/'stocking-shuffle.gstudio';p.save(src);p.midi(D/'stocking-shuffle.mid')
 q=Project.load(src);tim=q.timing();assert [b['beat'] for b in tim['bars']]==list(range(0,LEN,BAR));assert all(b['meter']==[6,8] for b in tim['bars'])
 want=sorted((tr,at,midi(pt),dur) for tr,at,pt,dur in expected);got=sorted((n['track'],round(n['at'],8),n['pitch'],round(n['duration'],8)) for n in tim['notes'])
 assert want==got
 wav=D/'stocking-shuffle.wav';q.wav(wav,loop=True);p.wav(D/'repeat.wav',loop=True);assert wav.read_bytes()==(D/'repeat.wav').read_bytes();(D/'repeat.wav').unlink()
 with wave.open(str(wav)) as w:
  assert (w.getframerate(),w.getnchannels(),w.getsampwidth(),w.getnframes())==(RATE,2,2,432000)
  pcm=w.readframes(w.getnframes());peak=max(map(abs,array.array('h',pcm)));assert 0<peak<32767
 flac=D/'stocking-shuffle.flac';subprocess.run(['ffmpeg','-y','-v','error','-i',str(wav),'-c:a','flac',str(flac)],check=True)
 assert pcm==subprocess.check_output(['ffmpeg','-v','error','-i',str(flac),'-f','s16le','-acodec','pcm_s16le','-'])
 report={'bpm':BPM,'meter':[6,8],'bars':BARS,'duration':18,'notes':len(expected),'stereo_frames':432000,'peak':peak,'native_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'flac_sha256':hashlib.sha256(flac.read_bytes()).hexdigest(),'wav_sha256':hashlib.sha256(wav.read_bytes()).hexdigest()}
 (D/'report.json').write_text(json.dumps(report,indent=2)+'\n')
 print(json.dumps(report,indent=2))
if __name__=='__main__':render()
