"""Original pixel animation, one 6/8 bar per six winter steps."""
from pathlib import Path
from gpt_paint import Canvas
from PIL import Image
import hashlib,json,random
D=Path(__file__).resolve().parent
W,H=240,160
POSES=[('First sole',-4,0,-4,False),('Lift',-2,-4,-1,False),('Coast',2,-6,3,False),
       ('Second sole',4,0,4,True),('Lift again',2,-3,1,True),('Settle',-1,-1,-2,False)]
def draw(pose):
 name,dx,dy,lean,swap=pose
 c=Canvas(W,H,'#243856');c.set_quality(1)
 c.add_layer('Winter dusk')
 c.gradient((0,0),(0,124),('#233651','#818d9f'))
 c.ellipse((181,14,208,41),'#e6e1bc');c.ellipse((190,10,209,33),'#304760')
 rng=random.Random(8)
 for i in range(30):
  x=rng.randrange(5,235);y=rng.randrange(7,87);c.rectangle((x,y,x+1,y+1),rng.choice(('#afc6d0','#7897aa','#d6ded4')))
 c.add_layer('Pines and frozen shore')
 c.polygon([(0,91),(26,76),(49,82),(85,64),(118,84),(166,76),(211,93),(240,83),(240,160),(0,160)],'#466777')
 for x in (13,32,57,188,215,232):
  y=88+(x%7);c.rectangle((x-1,y-15,x+1,y+1),'#526c7b')
  for h in (0,6,12):c.polygon([(x,y-38+h),(x-8-h//2,y-18+h),(x+8+h//2,y-18+h)],'#354f60')
 c.polygon([(0,111),(35,107),(72,113),(117,105),(163,112),(206,105),(240,112),(240,160),(0,160)],'#c7d4d4')
 c.polygon([(0,130),(32,124),(84,129),(138,119),(191,130),(240,122),(240,160),(0,160)],'#b1c8ca')
 c.stroke([(0,142),(45,137),(80,142),(130,134),(177,139),(240,132)],'#dce7dd',width=2)
 c.add_layer('Tracks and shadow')
 x=118+dx;y=105+dy
 c.ellipse((x-32,121,x+33,132),'#829da7')
 for sx,sy in [(72,128),(58,131),(43,135),(168,128),(184,131),(199,135)]:
  c.ellipse((sx-3,sy-1,sx+2,sy+1),'#91adb6')
 c.add_layer('Flippers')
 fl='#66889a';edge='#385766'
 if swap:
  c.polygon([(x-21,y-8),(x-43,y-20),(x-44,y-15),(x-27,y+1)],fl,outline=edge,width=1)
  c.polygon([(x+19,y-8),(x+44,y+1),(x+39,y+5),(x+23,y+2)],fl,outline=edge,width=1)
 else:
  c.polygon([(x-20,y-7),(x-45,y+1),(x-40,y+5),(x-23,y+2)],fl,outline=edge,width=1)
  c.polygon([(x+17,y-9),(x+41,y-20),(x+43,y-15),(x+26,y+1)],fl,outline=edge,width=1)
 c.add_layer('Hand-knitted mitten')
 red='#ae4355';light='#d16069';dark='#6f3b4c';cream='#eee5ce';mint='#85bfb2'
 c.polygon([(x-22,y-12),(x+21,y-12),(x+26,y+10),(x+17,y+23),(x-22,y+23),(x-34,y+16),(x-35,y+8),(x-27,y+4)],red,outline=dark,width=1)
 c.ellipse((x-33,y+3,x-15,y+22),mint,outline=dark,width=1)
 c.rectangle((x-21,y-15,x+20,y-7),cream,outline='#ab9692',width=1)
 for xx in range(x-18,x+18,10):
  c.polygon([(xx,y-3),(xx+3,y+1),(xx,y+5),(xx-3,y+1)],cream)
 c.stroke([(x-22,y+8),(x+19,y+8)],light,width=2)
 c.add_layer('Seal face')
 cx=x+lean;cy=y-27
 c.ellipse((cx-24,cy-20,cx+23,cy+22),'#94b3bf',outline=edge,width=1)
 c.ellipse((cx-20,cy-17,cx+17,cy+15),'#b8cbd1')
 c.ellipse((cx-15,cy+2,cx+14,cy+18),'#e8dfcf')
 for ex in (cx-10,cx+10):
  c.ellipse((ex-3,cy-6,ex+3,cy+0),'#233d50')
  c.rectangle((ex-1,cy-5,ex,cy-4),'#eae7d6')
 c.ellipse((cx-3,cy+3,cx+3,cy+6),'#2f4759')
 c.stroke([(cx-5,cy+8),(cx,cy+10),(cx+5,cy+8)],'#536575',width=1)
 for sign in (-1,1):
  c.stroke([(cx+sign*10,cy+7),(cx+sign*26,cy+6)],'#e8e4cd',width=1)
  c.stroke([(cx+sign*10,cy+10),(cx+sign*26,cy+12)],'#e8e4cd',width=1)
 c.add_layer('Two snow accents')
 i=POSES.index(pose)
 if i in (0,3):
  for px,py in [(x-30,120),(x+28,121),(x-24,115),(x+35,116)]:
   c.stroke([(px-2,py),(px+2,py)],'#f7efd9',width=1);c.stroke([(px,py-2),(px,py+2)],'#f7efd9',width=1)
 c.add_layer('Caption')
 c.text(9,7,'STOCKING SHUFFLE','#f5ecd0',2)
 c.text(10,24,'A little winter waddle','#d5e3de',1)
 for i in range(6):
  color='#f3d69b' if i==POSES.index(pose) else '#839fab'
  c.ellipse((92+i*10,146,97+i*10,151),color)
 return c
def main():
 master=Canvas(W,H,'#243856');master.set_quality(1);meta=[]
 for j,pose in enumerate(POSES):
  c=draw(pose);master.layers=c.layers;master.active=c.active;master.add_frame(250,capture=True)
  meta.append({'name':pose[0],'startMs':250*j,'durationMs':250,'hash':hashlib.sha256(c.render()).hexdigest()})
  c.export(D/f'pose-{j}.png')
 master.layers=draw(POSES[0]).layers;master.active=0;master.set_loop(0)
 master.save(D/'shuffle.gpaint');master.contact_sheet(D/'poses.png',columns=3);master.export_animation(D/'shuffle.apng')
 v=Canvas.load(D/'shuffle.gpaint')
 for j,info in enumerate(meta):
  assert v.frames[j]['duration']==250
  assert hashlib.sha256(v.frame_image(j)).hexdigest()==info['hash']
  assert len(v.open_frame(j).layers)==9
 with Image.open(D/'shuffle.apng') as im:
  assert im.n_frames==6
  for j in range(6):
   im.seek(j);assert round(im.info['duration'])==250
   assert im.convert('RGBA').tobytes()==Image.open(D/f'pose-{j}.png').convert('RGBA').tobytes()
 assert len(set(x['hash'] for x in meta))==6
 # Cross-check each 6/8 bar's pose markers against the actual native score.
 tim=json.loads((D/'score-timing.json').read_text())
 bar_samples=[round(b['beat']*24000*60/120) for b in tim['bars']]
 brush_start={round(n['at']*24000*60/120) for n in tim['notes'] if n['track']=='Soft brush'}
 starts=[b+delta for b in bar_samples for delta in (0,18000)]
 assert all(t in brush_start for t in starts)
 (D/'animation.json').write_text(json.dumps({'cels':meta,'loopMs':1500,'accentSamples':starts,'cycles':12,'scoreFrames':432000},indent=2)+'\n')
 print('6 distinct 250 ms cels, 9 layers each; 24 accent sample positions match actual score')
if __name__=='__main__':main()
