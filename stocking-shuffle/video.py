"""Render the verified 1.5 s animation cycle over the complete 18 s score."""
from pathlib import Path
import subprocess,json,hashlib
D=Path(__file__).resolve().parent
# Repeated image sequence with each cel held for exactly six 24fps video frames.
frames=D/'video-frames';frames.mkdir(exist_ok=True)
for i in range(432):
 path=frames/f'{i:04d}.png'
 path.write_bytes((D/f'pose-{(i//6)%6}.png').read_bytes())
out=D/'stocking-shuffle.mp4'
subprocess.run(['ffmpeg','-y','-v','error','-framerate','24','-i',str(frames/'%04d.png'),
 '-i',str(D/'stocking-shuffle.wav'),'-vf','scale=720:480:flags=neighbor','-c:v','libx264','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-t','18','-movflags','+faststart',str(out)],check=True)
probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_format','-of','json',str(out)]))
v,a=probe['streams'];assert (v['width'],v['height'],v['avg_frame_rate'],int(v['nb_frames']))==(720,480,'24/1',432)
assert float(v['duration'])==18 and float(a['duration'])==18
# Compare one representative decoded frame for each cel, with downscaled nearest-neighbor
# and tolerant codec error; all elapsed times still derive from exact input frame indices.
from PIL import Image
import numpy as np
raw=subprocess.check_output(['ffmpeg','-v','error','-i',str(out),'-vf','scale=240:160:flags=neighbor','-pix_fmt','rgb24','-f','rawvideo','-'])
actual=np.frombuffer(raw,dtype=np.uint8).reshape(432,160,240,3)
expected=np.stack([np.asarray(Image.open(D/f'pose-{j}.png').convert('RGB'),dtype=np.int16) for j in range(6)])
err=[]
for i,frame in enumerate(actual):
 err.append(float(np.abs(frame.astype(np.int16)-expected[(i//6)%6]).mean()))
assert max(err)<6,max(err)
for path in frames.glob('*.png'):path.unlink()
frames.rmdir()
report={'width':720,'height':480,'fps':24,'frames':432,'duration':18,'cycles':12,'per_cel_frames':6,'all_decoded_frames_checked':len(err),'max_mean_rgb_delta':max(err),'sha256':hashlib.sha256(out.read_bytes()).hexdigest()}
(D/'video-report.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
