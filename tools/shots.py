"""Turns the drawings of study/scenes into pictures of 1080 pixels in study/shots.
A phone shows them several times faster than drawings of hundreds of shapes.

  python3 tools/shots.py        what changed since the last run
  python3 tools/shots.py all    everything
Needs: pip install playwright pillow. study/shots/list.txt remembers which drawing every picture was made from."""
from pathlib import Path
import hashlib,io,sys
from PIL import Image
from playwright.sync_api import sync_playwright
src,out=Path('study/scenes'),Path('study/shots');out.mkdir(exist_ok=True);notes=out/'list.txt'
mark=lambda f:hashlib.sha1(f.read_bytes()).hexdigest()[:12]
if __name__=='__main__':
    known=dict(l.split() for l in notes.read_text().splitlines()) if notes.exists() and 'all' not in sys.argv else {}
    now={f.stem:mark(f) for f in sorted(src.glob('*.svg'))};local=Path('local/headless')
    for f in out.glob('*.webp'):
        if f.stem not in now:f.unlink()
    with sync_playwright() as pw:
        b=pw.chromium.launch(executable_path=str(local) if local.exists() else None,args=['--no-sandbox','--font-render-hinting=none']);p=b.new_page(viewport={'width':1080,'height':720})
        for k,m in now.items():
            if known.get(k)==m and (out/(k+'.webp')).exists():continue
            p.set_content('<style>body{margin:0}svg{width:1080px;height:720px;display:block}</style>'+(src/(k+'.svg')).read_text())
            Image.open(io.BytesIO(p.screenshot())).convert('RGB').save(out/(k+'.webp'),quality=80,method=6,use_sharp_yuv=True);print(k,end=' ')
    notes.write_text(''.join(f'{k} {m}\n' for k,m in now.items()))
