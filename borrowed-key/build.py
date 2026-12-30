from pathlib import Path
import base64,json
d=Path(__file__).resolve().parent
s=(d/'template.html').read_text()
r=json.loads((d/'check.json').read_text())
timing=json.loads((d/'timing.json').read_text())
grid=['<rect x="40" y="16" width="640" height="192" fill="#f3edde"/>']
for i in range(9):
 x=40+i*80;grid.append(f'<line x1="{x}" x2="{x}" y1="16" y2="208" stroke="#84978a" stroke-dasharray="{5 if i==4 else 0} 3" stroke-width="{3 if i==4 else 1}"/>')
 if i<8:grid.append(f'<text x="{x+40}" y="226" font-size="13" text-anchor="middle" fill="#22372f">{i+1}</text>')
notes={}
for name in ['stay','trade']:
 s=s.replace('src="'+name.upper()+'"','src="data:audio/wav;base64,'+base64.b64encode((d/(name+'.wav')).read_bytes()).decode()+'"')
 rects=[]
 for n in timing[name]['notes']:
  x=40+n['seconds']*40;y=199-(n['pitch']-41)*4.2;w=(n['end_seconds']-n['seconds'])*40
  assert y>=16 and y+4<=208 and x+w<=680.01
  c={'Bell':'#ad671d','Reed':'#167b80','Bass':'#80658d'}[n['track']]
  rects.append(f'<rect x="{x:.3f}" y="{y:.3f}" width="{w:.3f}" height="4" rx="1.5" fill="{c}"/>')
 notes[name]=''.join(rects)
for k,v in [('GRID',''.join(grid)),('STAYNOTES',notes['stay']),('TRADENOTES',notes['trade']),('CHORDS',json.dumps(r['chords'])),('BUTTONS',''.join(f'<button data-bar="{i}">Bar {i+1}{" · trade" if i==4 else ""}</button>' for i in range(8)))]:s=s.replace(k,v)
(d/'listen.html').write_text(s)
