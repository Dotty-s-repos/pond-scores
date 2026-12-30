from pathlib import Path
import json,base64,html
d=Path(__file__).resolve().parent;s=(d/'template.html').read_text()
for token,f,m in [('DUSKART','dusk.png','image/png'),('NIGHTART','night.png','image/png'),('DUSK','dusk.wav','audio/wav'),('NIGHT','night.wav','audio/wav'),('LEAD','lantern.wav','audio/wav')]:
 s=s.replace('src="'+token+'"','src="data:'+m+';base64,'+base64.b64encode((d/f).read_bytes()).decode()+'"')
ticks=[];notes=[];buttons=[];rows=[]
report=json.loads((d/'check.json').read_text());chords=[report['settings']['dusk'],report['settings']['night']]
for i in range(9):
 x=40+i*80;ticks.append(f'<path d="M{x} 25V199" stroke="#657d80"/>')
 if i<8:
  ticks.append(f'<text x="{x+40}" y="217" fill="#e6e0c4" font-size="13" text-anchor="middle">{i+1}</text>')
  buttons.append(f'<button data-t="{i*1.875}">Bar {i+1}</button>')
  rows.append(f'<tr><th scope="row">{i+1}</th><td>{html.escape(chords[0][i])}</td><td>{html.escape(chords[1][i])}</td></tr>')
for n in json.loads((d/'timing.json').read_text())['dusk']['notes']:
 if n['track']!='Lantern':continue
 x=40+n['seconds']*640/15;y=185-(n['pitch']-64)*7.3;w=(n['end_seconds']-n['seconds'])*640/15
 assert 25<=y<=189 and x+w<=680
 notes.append(f'<rect x="{x:.4f}" y="{y:.4f}" width="{w:.4f}" height="10" rx="3" fill="#ffd284"/>')
for token,value in [('TICKS',''.join(ticks)),('NOTES',''.join(notes)),('BUTTONS',''.join(buttons)),('ROWS',''.join(rows)),('CHORDS',json.dumps(chords,ensure_ascii=False))]:s=s.replace(token,value)
(d/'listen.html').write_text(s)
