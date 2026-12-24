"""Makes study/signs/*.svg: one-colour signs in the manner of door plates and road signs.

  python3 tools/signs.py PATH_TO_CLONE
Things come from the High Contrast set of https://github.com/microsoft/fluentui-emoji (MIT). People are drawn here,
without faces. The page uses a sign as a mask, so it takes the colour of the text around it."""
from pathlib import Path
import re,sys
repo=Path(sys.argv[1]);out=Path('study/signs');out.mkdir(exist_ok=True)
def slug(n):return n.lower().replace(' ','-')
# --- People on a 32x32 plate. A figure is (solid parts, holes)
BODY='<path d="M4 31v-5.6l5.2-6.4h13.6l5.2 6.4V31z"/>'
FACE='<ellipse cx="16" cy="10.6" rx="4.3" ry="5"/>'
SHORT='<path d="M9.2 10.4V8.6L12 3.6h8.2l2.6 3.6v3.2l-1.5.2-1-3.4-6.6.9-2.6-.6-.6 3.3z"/>'
BOB='<path fill-rule="evenodd" d="M8 17.6V9l3.2-5.4h9.6L24 9v8.6h-3.4V10l-2-2.6h-5.2l-2 2.6v7.6z"/>'
LONG='<path fill-rule="evenodd" d="M7.6 21V9l3.4-5.4h10L24.4 9v12l-3.6-2.4V10l-2-2.6h-5.6l-2 2.6v8.6z"/>'
CAP='<path d="M16 1l12.4 4.7L16 10.4 3.6 5.7z"/><path d="M26 6.6h1.6V14H26z"/>'
def g(s,x=0,y=0,k=1):return f'<g transform="translate({x} {y}) scale({k})">{s}</g>' if (x,y,k)!=(0,0,1) else s
def hole(shape,holes,n=[0]):
    n[0]+=1;return f'<mask id="h{n[0]}" maskUnits="userSpaceOnUse" x="-40" y="-40" width="120" height="120"><rect x="-40" y="-40" width="120" height="120" fill="#fff"/><g fill="#000" stroke="#000">{holes}</g></mask><g mask="url(#h{n[0]})">{shape}</g>'
def halo(s,w=2.6):return f'<g stroke-width="{w}" stroke-linejoin="miter">{s}</g>'
man=SHORT+FACE+BODY;woman=BOB+FACE+BODY
MAN,WOMAN=hole(FACE,halo(SHORT,1.5))+SHORT+BODY,BOB+FACE+BODY
CHILD=g(MAN,3.2,6.4,.8);GIRL=hole(FACE,halo(SHORT,1.5))+SHORT+'<path d="M8 8.4l-3.4 1.2.6 5.6 2.8-.8zM24 8.4l3.4 1.2-.6 5.6-2.8-.8z"/>'+BODY
def cap(p):return hole(p,halo(CAP,2))+CAP
def row(*parts):
    """Back to front; every figure in front cuts a gap into those behind it."""
    s=''
    for i,(p,x,y,k,solid) in enumerate(parts):
        front=''.join(g(halo(q[4],2.8/q[3]),*q[1:4]) for q in parts[i+1:])
        s+=hole(g(p,x,y,k),front) if front else g(p,x,y,k)
    return s
def fig(*p,w=2.4,extra=''):return ''.join(f'<path d="{d}" fill="none" stroke="#000" stroke-width="{w}" stroke-linecap="square" stroke-linejoin="miter"/>' for d in p)+extra
def dot(x,y,r=3):return f'<circle cx="{x}" cy="{y}" r="{r}"/>'
QUESTION='<path d="M23.4 5.2V3.6L25 2h3.4L30 3.6v3L27.4 9v2.2" fill="none" stroke="#000" stroke-width="2.2"/><path d="M26.2 13.2h2.4v2.4h-2.4z"/>'
own={
 'man':MAN,'woman':WOMAN,'boy':CHILD,'child':CHILD,'girl':g(GIRL,3.2,6.4,.8),
 'man-student':cap(FACE+BODY),'student':cap(FACE+BODY),'woman-student':cap('<path fill-rule="evenodd" d="M8 19.4V8h16v11.4h-3.4V9h-9.2v10.4z"/>'+FACE+BODY),
 'teacher':hole('<path fill-rule="evenodd" d="M1 2h30v20H1zM3.4 4.4v15.2h25.2V4.4z"/>',halo(g(woman,3.8,5.2,.76),3.4))+g(WOMAN,3.8,5.2,.76),
 'cook':hole(FACE+BODY,'<path stroke-width="1.4" d="M9 8.4h14"/>')+'<path d="M8 7.6V4L10.4 1h11.2L24 4v3.6z"/>',
 'health-worker':hole(WOMAN,'<path stroke="none" d="M14.8 21.4h2.4v2.2h2.2V26h-2.2v2.2h-2.4V26h-2.2v-2.4h2.2z"/>'),
 'office-worker':hole(MAN,'<path stroke="none" d="M14.2 19h3.6l-.8 2.4 1.4 6L16 30l-2.4-2.6 1.4-6z"/>'),
 'old-man':'<path d="M10 9.4L12.4 4h7.2L22 9.4l-2.4-1.6h-7.2z"/><path d="M11.4 12.4h9.2l-1 5.4-3.6 1.4-3.6-1.4z"/><path d="M12.6 9.4h6.8v1.6h-6.8z"/>'+BODY,
 'old-woman':dot(16,2.8,2.6)+g(WOMAN,.8,2.2,.95),
 'baby':'<path d="M4 15h22a11 9.4 0 0 1-22 0z"/><path d="M14 13V2.6A10.4 10.4 0 0 0 4 13z"/>'+fig('M25 14l3-7.4h2.6',w=2.4)+fig('M10 23.4L8.4 27','M20 23.4l1.6 3.6',w=2)+dot(8.2,27.8,2.8)+dot(21.8,27.8,2.8),
 'man-feeding-baby':hole(MAN,halo(dot(20.5,21.5,3.6)+'<path d="M12 25h14v6H12z"/>',2))+dot(20.5,21.5,3.6)+'<path d="M12 26.6h14V31H12z"/>',
 'thinking-face':g(MAN,-3,3,.9)+QUESTION,'person-shrugging':g(WOMAN,-3,3,.9)+QUESTION,
 'parents':row((MAN,-3.4,2,.88,man),(WOMAN,9.4,5.4,.78,woman)),
 'people-hugging':row((MAN,-2.4,2,.88,man),(WOMAN,8,5.4,.78,woman)),
 'kids':dot(10,5.6,3.4)+dot(23,9.4,3)+fig('M10 11.6v7.6','M10 19l-3.4 5.4-4.4 3.4','M10.4 19l3.2 5.4-.4 5.4','M9.6 12.4l-5.8 4.4','M10.6 12.6l6 4.6',w=3.2)+fig('M23 14.6v3.6','M22.4 14.8l-5.8 2.6','M23.4 15l4.6 3.6','M21.4 24.6l-3.4 5.2','M24.4 24.6l2.6 5.2',w=2.6)+'<path d="M21.4 16h3.2l3 9H18.4z"/>',
 'family':row((MAN,-4.4,.6,.8,man),(WOMAN,10.8,2.6,.74,woman),(MAN,8.4,14.4,.55,man)),
 'friends':row((MAN,-4.6,1,.74,man),(WOMAN,12.8,1,.74,woman),(MAN,4.2,8.6,.74,man)),
 'people':row((WOMAN,-4.6,1,.74,woman),(MAN,12.8,1,.74,man),(WOMAN,4.2,8.6,.74,woman)),
 # Building blocks instead of a toy bear
 'teddy-bear':'<path fill-rule="evenodd" d="M2 18h13v12H2zM5 21v6h7v-6z"/><path d="M17 18h13v12H17z"/><path d="M9.5 16V7h13v9zM16 0l8 5.4H8z"/>',
 'person-standing':dot(16,4.4)+'<path d="M10.6 9h10.8v11h-2.2v11h-2.6V21h-1.2v10h-2.6V20h-2.2z"/>',
 'man-walking':dot(18,4.4)+fig('M17 10l-1 9.4','M16 19.4l5 4.4 1.4 6.4','M15.6 19.4l-2.4 5-4.6 5','M17 11.4l5.2 4.4 4 .6','M16.6 11.4l-5 3-1.4 5',w=2.7),
 'man-climbing':'<path d="M22 1h9v30H14l4-9-1-6 5-6z"/>'+dot(9.6,7.4,2.8)+fig('M9.8 13l1.4 7.4','M10.6 13.4l6-4','M9.8 14l5 2.4','M11.4 20.4l4.4 1.4','M11 20.4l-2.4 5 1.6 4',w=2.4),
 'man-swimming':dot(23.6,11.4,3)+fig('M3 21.4L14 13l-4-5 8-2.6','M14 13l6 6.4',w=2.7)+fig('M1.6 25.4l4.8-2 4.8 2 4.8-2 4.8 2 4.8-2 4.8 2','M1.6 30l4.8-2 4.8 2 4.8-2 4.8 2 4.8-2 4.8 2',w=2),
 'man-gesturing-no':'<path fill-rule="evenodd" d="M16 1.6a14.4 14.4 0 1 0 0 28.8 14.4 14.4 0 0 0 0-28.8zM6.4 13.4h19.2v5.2H6.4z"/>',
 'smiling-face-with-smiling-eyes':dot(16,7)+fig('M12.4 14.4h7.2v6h-7.2z','M13 13.6L6 3','M19 13.6L26 3','M13.4 20l-2.6 10','M18.6 20l2.6 10',w=2.8),'star-struck':'star','worried-face':'warning','yawning-face':'crescent-moon',
 'sleeping-face':fig('M3 14h9L3 25h9',w=3)+fig('M15 5h7l-7 9h7',w=2.6)+fig('M24.6 2.4h4.8l-4.8 6h4.8',w=2),
 'shushing-face':'<path d="M2 11h6l8-7v24l-8-7H2z"/>'+fig('M20.4 12l8 8','M28.4 12l-8 8',w=2.8),
 'exploding-head':'<path d="M19 1L5 18h8l-3 13 17-18h-9z"/>',
 'face-with-thermometer':'<path fill-rule="evenodd" d="M12 5l2-3h4l2 3v14.4a7 7 0 1 1-8 0zM14.6 6v14.6l-1.2 1a4.2 4.2 0 1 0 5.2 0l-1.2-1V6z"/><path d="M15 12h2v9.2a3 3 0 1 1-2 0z"/>'+fig('M23 6h4','M23 11h3','M23 16h4',w=1.8),
}
def write(name,inner,box='0 0 32 32'):
    n={}
    inner=re.sub(r'(id="|url\(#)([\w-]+)',lambda m:m[1]+n.setdefault(m[2],'abcdefghijklmnopqrstuvwxyz'[len(n)]),inner)
    inner=re.sub(r'\d+\.\d{3,}',lambda m:f'{float(m[0]):.2f}'.rstrip('0').rstrip('.'),inner)
    (out/(name+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}">{inner}</svg>')
def thing(name):
    d=repo/'assets'/name;f=next(iter(sorted((d/'High Contrast').glob('*.svg')) or sorted((d/'Default'/'High Contrast').glob('*.svg'))),None)
    if not f:raise SystemExit('No sign '+name)
    s=f.read_text();box=re.search(r'viewBox="([^"]+)"',s)[1];s=re.sub(r'^.*?<svg[^>]*>|</svg>\s*$','',s,flags=re.S)
    return re.sub(r'\s+',' ',re.sub(r' fill="#\w+"','',s)).strip(),box
names=set()
for f in ('pictures','covers','ui'):
    for l in Path(f'study/{f}.txt').read_text().strip().splitlines():
        p=l.split('|');names|=set(p[1:] if f=='covers' else p[:1])
real={slug(d.name):d.name for d in (repo/'assets').iterdir()}
for n in sorted(slug(x) for x in names):
    o=own.get(n)
    if o and not o.startswith('<'):n2,o=o,None
    else:n2=n
    if o:write(n,o)
    else:write(n,*thing(real[n2]))
for f in out.glob('*.svg'):
    if f.stem not in {slug(x) for x in names}:f.unlink()
f=sorted(out.glob('*.svg'));print(len(f),'signs',sum(x.stat().st_size for x in f)//1024,'KB')
