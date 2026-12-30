"""Original cover illustration for the seven-eighth pond chorus."""
from pathlib import Path
from gpt_paint import Canvas
import random
D=Path(__file__).resolve().parent
c=Canvas(320,240,"#233347");c.set_quality(1)
c.add_layer("Dawn sky")
c.gradient((0,0),(0,84),("#24314b","#ad9290"))
c.ellipse((217,33,257,73),"#f2cf92")
for x,y in [(14,16),(56,35),(177,11),(277,20),(307,33)]:
    c.rectangle((x,y,x+1,y+1),"#e5e6b8")
c.add_layer("Far bank")
c.polygon([(0,65),(28,57),(65,67),(98,48),(131,62),(160,58),(193,72),(226,62),(265,55),(297,65),(320,59),(320,84),(0,84)],"#344e52")
c.polygon([(0,75),(30,68),(60,74),(85,65),(118,75),(166,67),(199,75),(227,70),(267,67),(294,75),(320,72),(320,90),(0,90)],"#3b635e")
for x in range(5,320,13):
    y=73+(x*17)%9
    c.stroke([(x,y),(x-2,y-6-(x%5))],"#426f65",width=1)
c.add_layer("Pond water")
for y in range(80,240):
    t=(y-80)/159
    col="#"+"".join(f"{round(a+(b-a)*t):02x}" for a,b in zip((78,117,128),(23,47,68)))
    c.rectangle((0,y,320,y+1),col)
rng=random.Random(77)
for _ in range(82):
    x=rng.randrange(0,316);y=rng.randrange(87,237)
    w=rng.randrange(3,16)
    c.stroke([(x,y),(min(319,x+w),y)],rng.choice(("#547e83","#38596c","#577b7e","#759291")),width=1)
for y in range(83,135,7):
    w=20+(y-83)//2
    c.stroke([(237-w,y),(237+w,y)],"#d7b784",width=1)
c.add_layer("Seven lily pads")
PADS=[(48,110,24,10),(98,110,23,9),(148,111,24,10),(176,153,35,14),(252,153,32,15),(73,194,37,17),(165,194,40,17)]
for i,(x,y,w,h) in enumerate(PADS):
    c.ellipse((x-w-4,y-h+5,x+w+4,y+h+8),"#223d4b")
    c.ellipse((x-w,y-h,x+w,y+h),"#254b43",outline="#163b3a",width=1)
    c.ellipse((x-w+1,y-h-3,x+w-1,y+h-3),"#608e62",outline="#254f49",width=1)
    # The group starts are picked out with a lighter leaf rim, not additional pads.
    c.stroke([(x-w+6,y-h+1),(x-4,y-h-3),(x+w-7,y-h+1)],"#c6cf8a" if i in (0,3,5) else "#8bb07a",width=2)
    c.polygon([(x,y-3),(x+w+1,y-h-1),(x+w+2,y+4)],"#3c6270")
    c.stroke([(x,y-3),(x-w+8,y+3)],"#426e56",width=1)
    c.stroke([(x,y-3),(x+5,y+h-6)],"#426e56",width=1)
    c.stroke([(x-w+4,y+h+4),(x-5,y+h+6)],"#8daca2",width=1)
# Characters stand on distinct pads, different silhouettes.
c.add_layer("Pond croak frog")
x,y=48,99
c.ellipse((x-13,y-12,x+14,y+10),"#314f50")
c.ellipse((x-15,y-15,x+15,y+7),"#77ae74",outline="#284c49",width=1)
c.ellipse((x-12,y-24,x-1,y-11),"#83bd79",outline="#2d5351",width=1)
c.ellipse((x+2,y-24,x+13,y-11),"#83bd79",outline="#2d5351",width=1)
for xx in (x-6,x+8):
    c.ellipse((xx-3,y-21,xx+3,y-15),"#f4d991")
    c.ellipse((xx-1,y-20,xx+1,y-16),"#263747")
c.ellipse((x-8,y-7,x+8,y+7),"#bad296")
c.stroke([(x-6,y-10),(x,y-8),(x+7,y-10)],"#2f6654",width=2)
c.ellipse((x-17,y+2,x-3,y+8),"#77ae74")
c.ellipse((x+3,y+2,x+18,y+8),"#77ae74")
c.add_layer("Reed whistle bird")
x,y=148,105
c.stroke([(x-3,y),(x-3,y-17)],"#c5b080",width=2)
c.stroke([(x+4,y),(x+4,y-16)],"#c5b080",width=2)
c.ellipse((x-10,y-32,x+9,y-11),"#488a99",outline="#264c5b",width=1)
c.ellipse((x-8,y-38,x+9,y-23),"#83bccc",outline="#315c67",width=1)
c.polygon([(x+8,y-30),(x+21,y-28),(x+8,y-26)],"#f4d489")
c.ellipse((x+2,y-35,x+5,y-31),"#223747")
c.polygon([(x-10,y-22),(x-23,y-19),(x-7,y-13)],"#3f728e")
c.ellipse((x-6,y-28,x+4,y-16),"#6ba2b0")
c.add_layer("Bubble bell sprout")
x,y=176,143
c.ellipse((x-18,y-17,x+18,y+9),"#927ea9",outline="#4e536f",width=1)
c.ellipse((x-9,y-11,x+9,y+7),"#c7b2d6")
for xx in (x-7,x+7):
    c.ellipse((xx-4,y-12,xx+4,y-4),"#e7d9d0")
    c.ellipse((xx-1,y-10,xx+1,y-6),"#354256")
c.stroke([(x-4,y+1),(x+4,y+1)],"#5e5373",width=1)
for bx,by,r in [(x-17,y-28,5),(x+9,y-32,7),(x+24,y-47,8),(x-5,y-46,3)]:
    c.ellipse((bx-r,by-r,bx+r,by+r),"#9bb6cf45",outline="#c0d2d5",width=1)
    c.rectangle((bx-r+2,by-r+2,bx-r+4,by-r+4),"#d9f2e8")
c.add_layer("Lily skin turtle")
x,y=252,142
c.ellipse((x-23,y-5,x+23,y+11),"#597d57",outline="#284f4c",width=1)
c.ellipse((x-19,y-20,x+17,y+6),"#877454",outline="#4e5946",width=1)
c.ellipse((x-10,y-16,x+10,y+2),"#ae9363",outline="#685b46",width=1)
c.stroke([(x-18,y-6),(x+16,y-6)],"#d0b77c",width=2)
c.ellipse((x+14,y-16,x+29,y-2),"#a5ba7b",outline="#375c4f",width=1)
c.ellipse((x+23,y-13,x+26,y-10),"#293b45")
c.stroke([(x-22,y-17),(x-9,y-5)],"#f1cf98",width=2)
c.stroke([(x+12,y-20),(x+3,y-7)],"#f1cf98",width=2)
c.add_layer("Marsh glow firefly")
x,y=165,175
c.ellipse((x-29,y-35,x+29,y+16),"#e8cc5b24")
c.ellipse((x-19,y-28,x+19,y+11),"#e8cc5b32")
c.ellipse((x-18,y-21,x-2,y-4),"#9fbaa963",outline="#bfd5af",width=1)
c.ellipse((x+2,y-21,x+18,y-4),"#9fbaa963",outline="#bfd5af",width=1)
c.ellipse((x-9,y-12,x+9,y+10),"#f5d884",outline="#65785c",width=1)
c.ellipse((x-7,y-23,x+7,y-10),"#567968",outline="#294f4a",width=1)
for xx in (x-3,x+3):c.ellipse((xx-1,y-19,xx+1,y-16),"#f6e9bc")
c.stroke([(x-3,y-21),(x-9,y-28)],"#becfa1",width=1)
c.stroke([(x+3,y-21),(x+9,y-28)],"#becfa1",width=1)
c.add_layer("Foreground reeds")
for xx in (7,13,18,297,304,311,318):
    y=239-(xx*7)%20
    c.stroke([(xx,239),(xx+(xx%5)-2,y-19)],"#305b55",width=2)
    c.stroke([(xx,y-4),(xx-5,y-12)],"#5d8e72",width=1)
c.add_layer("Title")
c.text(12,12,"SEVEN LILY PADS","#122b3b",2)
c.text(13,11,"SEVEN LILY PADS","#ffe2a6",2)
c.text(14,33,"A POND CHORUS IN 7/8","#e9eddb",1)
# Short grouping glyphs; match actual first phrase but not a timeline.
for x,w in [(14,21),(39,14),(57,14)]:
    c.rectangle((x,46,x+w,48),"#f9d999")
c.text(246,224,"DOTTY","#d9d7ab",1)
c.save(D/"cover.gpaint");c.export(D/"cover.png")
q=Canvas.load(D/"cover.gpaint");q.export(D/"repeat.png");assert (D/"repeat.png").read_bytes()==(D/"cover.png").read_bytes();(D/"repeat.png").unlink()
assert len(PADS)==7
print(len(q.layers),"editable layers and seven lily pads, PNG matches native reload.")
