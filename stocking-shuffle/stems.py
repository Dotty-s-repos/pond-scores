from pathlib import Path
import json,wave,subprocess,hashlib,numpy as np
from studio import Project
D=Path(__file__).resolve().parent;q=Project.load(D/'stocking-shuffle.gstudio')
def pcm(p):
 with wave.open(str(p)) as w:
  assert (w.getframerate(),w.getnchannels(),w.getsampwidth(),w.getnframes())==(24000,2,2,432000)
  return w.readframes(w.getnframes())
acc=np.zeros(864000,dtype=np.int32);parts={}
for i,n in enumerate(['Sock steps','Seal whistle','Snow bells','Soft brush']):
 path=D/f'part-{i+1}.wav';q.wav(path,loop=True,tracks=[n]);raw=pcm(path);x=np.frombuffer(raw,dtype='<i2').astype(np.int32);acc+=x;assert np.max(np.abs(x))>100
 flac=path.with_suffix('.flac');subprocess.run(['ffmpeg','-y','-v','error','-i',str(path),'-c:a','flac',str(flac)],check=True)
 assert raw==subprocess.check_output(['ffmpeg','-v','error','-i',str(flac),'-f','s16le','-acodec','pcm_s16le','-'])
 parts[n]={'peak':int(np.max(np.abs(x))),'flac_sha256':hashlib.sha256(flac.read_bytes()).hexdigest()}
mix=np.frombuffer(pcm(D/'stocking-shuffle.wav'),dtype='<i2').astype(np.int32)
diff=int(np.max(np.abs(acc-mix)));assert diff<=2
out={'parts':parts,'samples_compared':len(acc),'maximum_pcm_error':diff}
(D/'stems-report.json').write_text(json.dumps(out,indent=2)+'\n')
print(out)
