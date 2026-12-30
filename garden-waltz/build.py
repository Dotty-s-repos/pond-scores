from pathlib import Path
import base64
s=Path('template.html').read_text()
files=[('PIC1','postcard-1.png','image/png'),('PIC2','postcard-2.png','image/png'),('PIC3','postcard-3.png','image/png'),('FULLPIC','garden.png','image/png'),('AUDIO1','window-1.wav','audio/wav'),('AUDIO2','window-2.wav','audio/wav'),('AUDIO3','window-3.wav','audio/wav'),('FULLAUDIO','garden-waltz.wav','audio/wav')]
for token,file,mime in files:
 s=s.replace('src="'+token+'"','src="data:'+mime+';base64,'+base64.b64encode(Path(file).read_bytes()).decode()+'"')
Path('listen.html').write_text(s)
