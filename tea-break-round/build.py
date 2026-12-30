import base64,json
from pathlib import Path
d=Path(__file__).resolve().parent
s=(d/'template.html').read_text()
for token,file,mime in [('TEA','tea.png','image/png'),('ROUND','round.wav','audio/wav'),('STAMP','stamp.wav','audio/wav'),('CUP','cup.wav','audio/wav')]:
 s=s.replace('src="'+token+'"','src="data:'+mime+';base64,'+base64.b64encode((d/file).read_bytes()).decode()+'"')
ticks=[]
for t in range(0,13,2):
 x=74+52*t
 ticks.append(f'<path d="M{x} 36V140" stroke="#b8bba3"/><text x="{x}" y="164" text-anchor="middle">{t}s</text>')
notes=[]
data=json.loads((d/'timing.json').read_text())['notes']
for n in data:
 y=43 if n['track']=='Stamp' else 95
 col='#91672b' if n['track']=='Stamp' else '#398271'
 # Preserve onset, duration and pitch within each lane.
 y+=(11-n['pitch']%12)*2.1
 notes.append(f'<rect x="{74+52*n["seconds"]:.3f}" y="{y:.3f}" width="{52*(n["end_seconds"]-n["seconds"]):.3f}" height="11" rx="3" fill="{col}"/>')
s=s.replace('TICKS',''.join(ticks)).replace('NOTES',''.join(notes))
(d/'listen.html').write_text(s)
