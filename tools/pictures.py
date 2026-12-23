"""Makes study/art from the 3D set of https://github.com/microsoft/fluentui-emoji (MIT).

  python3 tools/pictures.py PATH_TO_CLONE
Takes every picture named in study/pictures.txt, covers.txt and ui.txt and builds groups of people. Needs Pillow.
Pictures that exist are kept. tools/scenes.py draws the scenes."""
from pathlib import Path
from PIL import Image
import sys
repo=Path(sys.argv[1]);out=Path('study/art');out.mkdir(exist_ok=True)
groups={'family':[('Man',0,.02,.62),('Woman',.38,.02,.62),('Girl',.24,.42,.56)],'parents':[('Man',0,.16,.68),('Woman',.34,.16,.68)],
 'kids':[('Boy',0,.18,.66),('Girl',.36,.18,.66)],'friends':[('Man beard',0,.04,.6),('Woman red hair',.4,.04,.6),('Person curly hair',.21,.42,.58)],
 'people':[('Woman white hair',0,.04,.6),('Man red hair',.4,.04,.6),('Man bald',.21,.42,.58)]}
def slug(n):return n.lower().replace(' ','-')
def pic(name,size,flip=False):
    d=repo/'assets'/name
    f=next(iter(sorted((d/'3D').glob('*.png')) or sorted((d/'Default'/'3D').glob('*.png'))))
    im=Image.open(f).convert('RGBA')
    if flip:im=im.transpose(Image.FLIP_LEFT_RIGHT)
    return im.resize((size,size),Image.LANCZOS)
def save(im,name,q=86):im.save(out/(name+'.webp'),'WEBP',quality=q,method=6)
names=set()
for f in ('pictures','covers','ui'):
    for l in Path(f'study/{f}.txt').read_text().strip().splitlines():
        p=l.split('|');names|=set(p[1:] if f=='covers' else p[:1])
for n in sorted(names):
    if n not in groups and not (out/(slug(n)+'.webp')).exists():save(pic(n,184),slug(n))
for k,parts in groups.items():
    if (out/(k+'.webp')).exists():continue
    im=Image.new('RGBA',(368,368))
    for n,x,y,s in parts:
        a=pic(n,int(368*s));im.alpha_composite(a,(int(368*x),int(368*y)))
    save(im.resize((184,184),Image.LANCZOS),k)

f=sorted(out.glob('*.webp'));print(len(f),'pictures',sum(x.stat().st_size for x in f)//1024,'KB')
