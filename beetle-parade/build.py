from pathlib import Path
import base64,json
s=Path('template.html').read_text()
vals={'IMAGE':base64.b64encode(Path('pond.png').read_bytes()).decode(),'MIX':base64.b64encode(Path('parade.wav').read_bytes()).decode(),'DATA':'const DATA='+json.dumps(json.loads(Path('route.json').read_text()),separators=(',',':'))+';const CHORDS='+json.dumps(json.loads(Path('check.json').read_text())['chords'])+';', 'UI':Path('ui.js').read_text()}
for k,v in vals.items():s=s.replace('@@'+k+'@@',v)
assert '@@' not in s
Path('listen.html').write_text(s)
