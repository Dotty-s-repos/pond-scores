import base64,json,hashlib
from pathlib import Path
d=Path(__file__).resolve().parent
files={"fixed.flac":"audio/flac","portal.flac":"audio/flac","fixed.gstudio":"application/json","portal.gstudio":"application/json","fixed.mid":"audio/midi","portal.mid":"audio/midi","fixed-timing.json":"application/json","portal-timing.json":"application/json","compose.py":"text/plain","check.json":"application/json"}
assets={n:{"mime":m,"base64":base64.b64encode((d/n).read_bytes()).decode("ascii")} for n,m in files.items()}
page=(d/"desk-template.html").read_text().replace("__ASSETS__",json.dumps(assets,separators=(",",":"))).replace("__UI__",(d/"desk.js").read_text())
(d/"listen.html").write_text(page)
assert all(base64.b64decode(a["base64"])==(d/n).read_bytes() for n,a in assets.items())
print(len(page.encode()),hashlib.sha256(page.encode()).hexdigest(),len(assets),"exact downloads")
