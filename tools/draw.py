"""People, rooms and things for tools/scenes.py. Everything is our own drawing, made of simple SVG shapes.

A person is placed by the middle of the hips. Hands are given on the picture (L, R) or from the hips (l, r); elbows are found
by themselves. Things take the point where they stand: the middle of their lower edge."""
from math import hypot,sqrt,atan2,degrees,cos,sin,pi
import re
INK,CHALK,STEEL,SAND,COPPER,BRICK,MOSS,NAVY,SLATE,GREY='#23282b','#ece6d8','#768d97','#c6b591','#bf7a45','#96493a','#717c55','#33495c','#4a565d','#9aa09c'
WOOD,DARKWOOD,PALE,SKY,GOLD,RED,PLUM,TEAL,ROSE='#87664a','#6b4e38','#d9d2c1','#b7c9cb','#d9ab4c','#b5402f','#6d4a5c','#4b7272','#c08a7c'
SKIN=dict(a='#e8bb97',b='#d39d73',c='#a86f4a',d='#7b4c33',e='#efc9a9')
HAIR=dict(black='#26211f',brown='#54382a',red='#97502c',blond='#c39a58',grey='#a5a49c',white='#d3d0c6',dark='#3a2a22')
def mix(c,k,to='#15181a'):
    a,b=([int(x[i:i+2],16) for i in (1,3,5)] for x in (c,to));return '#'+''.join(f'{round(p+(q-p)*k):02x}' for p,q in zip(a,b))
def lite(c,k=.2):return mix(c,k,'#fffaf0')
def n(v):return f'{v:.1f}'.rstrip('0').rstrip('.') if abs(v)>.05 else '0'
# The picture itself says: no fill, round ends and corners of lines
def path(d,fill='none',stroke=None,w=0,cap='round',o=1,more=''):
    d=re.sub(r'-?\d+\.\d+(e-?\d+)?',lambda m:n(float(m[0])),d)
    return f'<path d="{d}"'+(f' fill="{fill}"' if fill!='none' else '')+(f' stroke="{stroke}" stroke-width="{n(w)}"'+(f' stroke-linecap="{cap}"' if cap!='round' else '') if stroke else '')+(f' opacity="{o}"' if o!=1 else '')+more+'/>'
def pts(*p,close=False):return 'M'+' '.join(f'{x:.1f} {y:.1f}' for x,y in p)+('Z' if close else '')
def poly(fill,*p,o=1):return path(pts(*p,close=True),fill,o=o)
def line(color,w,*p,cap='round',o=1):return path(pts(*p),'none',color,w,cap,o)
def rect(x,y,w,h,fill,r=0,o=1):return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" fill="{fill}"'+(f' rx="{n(r)}"' if r else '')+(f' opacity="{o}"' if o!=1 else '')+'/>'
def oval(x,y,rx,ry=None,fill=INK,o=1):return f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(rx)}" ry="{n(ry or rx)}" fill="{fill}"'+(f' opacity="{o}"' if o!=1 else '')+'/>'
def ring(x,y,r,w,c):return f'<circle cx="{n(x)}" cy="{n(y)}" r="{n(r)}" stroke="{c}" stroke-width="{n(w)}"/>'
def word(x,y,t,size,fill=CHALK,anchor='middle'):return f'<text x="{n(x)}" y="{n(y)}" font-family="Arial Narrow,Roboto Condensed,sans-serif" font-weight="700" font-size="{size}" fill="{fill}"'+(f' text-anchor="{anchor}"' if anchor!='start' else '')+f'>{t}</text>'
def at(x,y,s,o,turn=0):return f'<g transform="translate({n(x)} {n(y)})'+(f' rotate({n(turn)})' if turn else '')+(f' scale({s if isinstance(s,str) else f"{s:.3f}"})' if s!=1 else '')+f'">{o}</g>'
count=[0]
def clipped(shape,o):
    """shape is an SVG shape; o is only visible inside it."""
    count[0]+=1;c=f'c{count[0]}';return f'<clipPath id="{c}">{shape}</clipPath><g clip-path="url(#{c})">{o}</g>'
def fade(x1,y1,x2,y2,*stops,box=(0,0,900,600)):
    """A rectangle with a gradient; stops are (offset, colour, opacity)."""
    count[0]+=1;c=f'g{count[0]}'
    return f'<linearGradient id="{c}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'+''.join(f'<stop offset="{a}" stop-color="{b}" stop-opacity="{o}"/>' for a,b,o in stops)+f'</linearGradient>'+rect(*box,f'url(#{c})')
def rnd(seed):
    """The same numbers for the same seed, so a picture never changes by itself."""
    v=[seed*7919+13]
    def f(a=0,b=1):v[0]=(v[0]*48271+11)%2147483647;return a+(b-a)*(v[0]%10007)/10007
    return f
def joint(a,b,l1,l2,bend=None,out=0):
    """Elbow between shoulder and hand; the hand comes closer when it is out of reach.
    Without a bend the elbow hangs down and a little outwards."""
    dx,dy=b[0]-a[0],b[1]-a[1];d=hypot(dx,dy) or 1;m=(l1+l2)*.995
    if d>m:b=(a[0]+dx*m/d,a[1]+dy*m/d);dx,dy=b[0]-a[0],b[1]-a[1];d=m
    d=max(d,abs(l1-l2)+1);k=(l1*l1-l2*l2+d*d)/(2*d);h=sqrt(max(0,l1*l1-k*k))
    two=[(a[0]+dx*k/d-dy*h/d*g,a[1]+dy*k/d+dx*h/d*g) for g in(1,-1)]
    if bend is None:return max(two,key=lambda p:p[1]+(p[0]-a[0])*out*.7),b
    return two[0 if bend>0 else 1],b
def part(a,b,t):return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)

# ---- People
def head(x,y,s,skin='a',hair=('short','brown'),d=0,mood='calm',tilt=0,extra='',man=True):
    """x,y is the middle of the head; d from -1 (looks left) to 1 (looks right)."""
    sk=SKIN[skin];style,color=hair;h=HAIR.get(color,color);dk=mix(sk,.28);f=d*6;back=-1 if d>=0 else 1;P=path;ex=extra.split();hl=lite(h,.17);hd=mix(h,.3);o=''
    if style in('bob','long','braid'):
        e={'bob':24,'long':52,'braid':20}[style]
        o+=P(f'M-27 -4 C-30 -38 30 -38 27 -4 L{27+(3 if style=="long" else 1)} {e-6} Q26 {e} 18 {e} L-18 {e} Q-26 {e} -28 {e-6}Z',fill=mix(h,.2))+P(f'M-22 0 L-22 {e-6} M22 0 L22 {e-6}',stroke=hd,w=1.4)
        if style=='braid':o+=P(f'M{back*20} 8 Q{back*30} 26 {back*24} 52',stroke=h,w=11)+''.join(P(f'M{back*(18+a*.3)} {16+a*9} l{back*12} 4',stroke=hd,w=1.6) for a in range(4))+oval(back*24,56,5,5,BRICK)
    if style=='bun':o+=oval(back*13,-31,11,10,h)+P(f'M{back*7} -34 Q{back*14} -41 {back*20} -32',stroke=hl,w=1.5)
    if style=='tail':o+=P(f'M{back*14} -16 Q{back*40} -14 {back*34} 22 Q{back*28} 30 {back*25} 20 Q{back*28} -2 {back*14} -2Z',fill=mix(h,.15))+P(f'M{back*22} -10 Q{back*34} 0 {back*30} 20',stroke=hl,w=1.4)
    if style=='curly':o+=''.join(oval(a,b,12,12,h) for a,b in((-18,-14),(-10,-25),(3,-29),(15,-23),(21,-11),(-22,-1),(23,2)))
    if style=='afro':o+=oval(0,-12,35,32,mix(h,.1))+''.join(oval(33*cos(a/9*pi*2),-12+30*sin(a/9*pi*2),8,8,mix(h,.1)) for a in range(9) if sin(a/9*pi*2)<.6)
    if style=='hijab':
        o+=P('M-28 0 C-32 -42 32 -42 28 0 C30 24 26 40 34 58 L-34 58 C-26 40 -30 24 -28 0Z',fill=h)
    if abs(d)<.95 and style!='hijab':o+=oval(back*21.5,1,4.5,6.5,dk)+P(f'M{back*22} -2 q{back*2} 3 0 6',stroke=mix(sk,.45),w=1.1)
    face='M-21.5 -8 C-22 -31 22 -31 21.5 -8 C21.5 9 13 26 0 26.5 C-13 26 -21.5 9 -21.5 -8Z'
    o+=P(face,fill=sk)+P(f'M{-back*21.5} -8 C{-back*21.5} 9 {-back*13} 26 0 26.5 C{-back*7} 20 {-back*14} 8 {-back*15} -10Z',fill=dk,o=.28)
    for k in(-1,1):o+=oval(f+k*11.5,6,4.2,2.8,'#c4573f',.17)
    if style=='beard' or 'beard' in ex:o+=P(f'M-21.4 -3 C-21 14 -13 29 0 29.5 C13 29 21 14 21.4 -3 L17 4 C14 9 8 8 {f*.6} 7.5 C-8 8 -14 9 -17 4Z',fill=h)+P(f'M-15 9 Q-11 20 -4 25 M15 9 Q11 20 4 25 M{f-9} 9.5 Q{f} 7.5 {f+9} 9.5',stroke=hl,w=1.1,o=.7)
    if 'stubble' in ex:o+=P(f'M-20.5 0 C-19 14 -12 26 0 26.5 C12 26 19 14 20.5 0 L15 7 C9 9 -9 9 -15 7Z',fill=h,o=.22)
    if 'old' in ex:o+=P(f'M{f-10} -15.5 q9 -2 19 0 M{f-14} 3.5 q3 2 6 1 M{f+8} 4.5 q3 1 6 -1 M{f-9} 9 q-3 3 -2 7 M{f+9} 9 q3 3 2 7',stroke=dk,w=1.1)
    for k in(-1,1):
        q=f+k*8.2;up=1.5 if (mood in('ill','sad') and k*(1 if mood=='sad' else -1)==(1 if mood=='sad' else 1)) else 0
        if mood=='sleep' or mood=='bliss':o+=P(f'M{q-4} -3 q4 {3 if mood=="sleep" else -3.5} 8 0',stroke='#2a2422',w=1.7)
        else:o+=oval(q,-3,2,2.5,'#2a2422')+oval(q+.7,-3.8,.7,.7,'#fff')+P(f'M{q-4} -5 q4 -2.6 8 0',stroke=mix(sk,.55),w=1.2)+('' if man else P(f'M{q+k*3.4} -5.4 l{k*2} -1.4',stroke='#2a2422',w=1.3))
        a,b=(-10.5,-11.8) if k==-1 else (-11.8,-10.5)
        if mood in('ill','sad'):a,b=(-9.6,-13) if k==-1 else (-13,-9.6)
        if mood=='angry':a,b=(-12.6,-9) if k==-1 else (-9,-12.6)
        if mood=='wow':a,b=a-2.5,b-2.5
        o+=P(f'M{q-4.5} {a} Q{q} {min(a,b)-1} {q+4.5} {b}',stroke=hd if color not in('grey','white','blond') else mix(h,.35),w=2.3 if man else 1.8)
    o+=P(f'M{f+d*1.5} -2 L{f+(d or .6)*5} 6 L{f+d} 7',stroke=dk,w=1.8)
    lip='#6e332a' if man else '#a2473a'
    m={'calm':(f'M{f-5} 14 Q{f} 16.5 {f+5.5} 13.5','none'),'laugh':(f'M{f-7.5} 11.5 Q{f} 14 {f+7.5} 11.5 Q{f+5} 20 {f} 20 Q{f-5} 20 {f-7.5} 11.5Z','#fff'),'smile':(f'M{f-7} 12.5 Q{f} 19 {f+7} 12.5','none'),'ill':(f'M{f-5} 16.5 Q{f} 12.5 {f+5} 16.5','none'),'talk':(f'M{f-4} 13 Q{f} 11.5 {f+4.5} 13 Q{f} 20 {f-4} 13Z','#6e332a'),
       'sleep':(f'M{f-3} 15 Q{f} 16.5 {f+3} 15','none'),'wow':(f'M{f-3} 12 Q{f} 10 {f+3} 12 Q{f+3.5} 19 {f} 19 Q{f-3.5} 19 {f-3} 12Z','#6e332a')}
    m.update(sad=m['ill'],angry=(f'M{f-5} 15.5 Q{f} 13.5 {f+5} 15.5','none'),bliss=m['smile']);o+=P(m[mood][0],fill=m[mood][1],stroke=lip,w=1.8)
    if mood in('calm','smile'):o+=P(f'M{f-2} 20 q2 1.2 4 0',stroke=dk,w=1.1)
    # Hair in front
    if style in('short','beard','side'):
        o+=P(f'M-23.5 {1 if back<0 else -6} C-28 -36 28 -38 23.5 {1 if back>0 else -6} L20 -11 C{12+f} -19 {-8+f} -21 -20 -12Z',fill=h)
        o+=P(f'M{-14+f} -20 Q{-6} -29 {8} -29 M{-4+f} -19.5 Q4 -27 15 -25 M{8+f} -18 Q13 -23 19 -20',stroke=hl,w=1.5)
        if style=='side':o+=P(f'M{f-12} -20 C{f-4} -36 24 -34 24 -8 L19 -12 Q10 -20 {f-12} -20Z',fill=mix(h,.12))
    if style in('bob','long','tail','bun','braid'):
        o+=P(f'M-24 6 C-30 -38 30 -38 24 6 L20.5 -4 C19 -14 {10+f} -20 {f+back*6} -21 C{-8+f} -18 -18 -13 -20.5 -3Z',fill=h)
        o+=P(f'M{f+back*5} -22 Q{-12} -26 -21 -10 M{f+back*6} -22 Q14 -28 22 -9 M{f+back*4} -24 Q-4 -31 -15 -25 M{f+back*8} -24 Q8 -32 16 -25',stroke=hl,w=1.4)
    if style=='curly' or style=='afro':
        o+=''.join(oval(a,b,9,9,h if i%2 else mix(h,.07)) for i,(a,b) in enumerate(((-14,-20),(-3,-24),(9,-22),(17,-15))))+''.join(P(f'M{a} {b} q4 -5 8 0',stroke=hl,w=1.4) for a,b in((-18,-22),(-6,-28),(6,-26),(12,-17)))
    if style=='bald':o+=P('M-22 -2 L-22.5 -12 L-18 -8 L-19 2Z M22 -2 L22.5 -12 L18 -8 L19 2Z',fill=h)+P(f'M{f-8} -22 q6 -4 12 -2',stroke='#fff',w=2,o=.35)
    if style=='hijab':o+=P('M-22 6 C-24 -36 24 -36 22 6 L18 -8 C10 -22 -10 -22 -18 -8Z',fill=h)+P('M-22 6 C-20 22 -8 31 0 31 C8 31 20 22 22 6 C26 30 14 40 0 40 C-14 40 -26 30 -22 6Z',fill=lite(h,.08))+P('M-14 36 Q4 44 26 32 M-8 -26 Q8 -32 20 -18',stroke=hd,w=1.3)
    if 'mustache' in ex:o+=P(f'M{f-9} 12 Q{f-4} 7.5 {f} 9 Q{f+4} 7.5 {f+9} 12 Q{f+4} 12.5 {f} 11 Q{f-4} 12.5 {f-9} 12Z',fill=h)
    if 'glasses' in ex:o+=''.join(f'<circle cx="{n(f+k*8.6)}" cy="-2.5" r="6.8" fill="#fff" fill-opacity=".16" stroke="{INK}" stroke-width="1.8"/>' for k in(-1,1))+P(f'M{f-2} -3 L{f+2} -3 M{f-back*-15.4} -3 L{back*21} -4',stroke=INK,w=1.8)
    if 'sun' in ex:o+=''.join(rect(f+k*8.6-6.8,-8,13.6,10,INK,3) for k in(-1,1))+P(f'M{f-3} -5 L{f+3} -5',stroke=INK,w=2)
    if 'earring' in ex:o+=oval(back*21.5,10,2,2,GOLD)
    if 'cap' in ex:o+=P('M-24 -9 C-26 -38 26 -38 24 -9Z',fill=BRICK)+P(f'M{f-4 if d>=0 else f+4} -12 L{(1 if d>=0 else -1)*39} -8 Q{(1 if d>=0 else -1)*36} -14 {(1 if d>=0 else -1)*22} -15Z',fill=mix(BRICK,.3))+P('M0 -31 Q-10 -24 -11 -10',stroke=mix(BRICK,.3),w=1.3)
    if 'helmet' in ex:o+=P('M-26 -8 C-30 -44 30 -44 26 -8 Q0 -16 -26 -8Z',fill=CHALK)+P('M-14 -14 Q-12 -32 -4 -37 M0 -15 L2 -38 M14 -14 Q14 -30 8 -36',stroke=SLATE,w=3)+P('M-22 -8 L-12 25 M22 -8 L12 25',stroke=INK,w=1.6)
    if 'hat' in ex:o+=oval(0,-15,40,8,SAND)+P('M-20 -16 C-20 -44 20 -44 20 -16Z',fill=SAND)+P('M-20 -18 Q0 -12 20 -18',stroke=BRICK,w=4,cap='butt')
    if 'beanie' in ex:o+=P('M-24 -8 C-28 -42 28 -42 24 -8Z',fill=BRICK)+rect(-25,-15,50,10,lite(BRICK,.12),4)+oval(0,-37,7,7,CHALK)
    if 'cook' in ex:o+=P('M-20 -14 V-34 Q-32 -38 -24 -50 Q-12 -62 0 -54 Q14 -62 25 -49 Q32 -38 20 -34 V-14Z',fill=CHALK)+P('M-20 -20 H20 M-8 -34 V-24 M6 -36 V-24',stroke=mix(CHALK,.2),w=1.6)
    if 'phones' in ex:o+=P('M-25 -2 C-28 -44 28 -44 25 -2',stroke=INK,w=5)+rect(-30,-8,10,19,BRICK,4)+rect(20,-8,10,19,BRICK,4)
    if 'grad' in ex:o+=P('M-22 -14 V-26 H22 V-14 Q0 -20 -22 -14Z',fill=INK)+poly(mix(INK,.2,'#ffffff'),(-40,-32),(0,-44),(40,-32),(0,-21))+P('M34 -32 V-10',stroke=GOLD,w=2.4)+rect(31,-12,6,10,GOLD)
    if 'crown' in ex:o+=''.join(oval(a,b,5,5,c)+oval(a,b,2,2,GOLD) for a,b,c in((-18,-22,CHALK),(-8,-29,ROSE),(4,-30,CHALK),(15,-25,ROSE)))
    if 'veil' in ex:o=P('M-24 -20 C-44 10 -44 70 -50 120 L-14 110 L14 110 L50 120 C44 70 44 10 24 -20Z',fill='#f3efe6',o=.8)+o+''.join(oval(a,-28+abs(a)*.25,4.5,4.5,CHALK) for a in(-16,-8,0,8,16))
    return at(x,y,s,o,tilt)
def hand(a,b,k,sk,side,mode='open'):
    """At the end b of a forearm that comes from a."""
    t=atan2(b[1]-a[1],b[0]-a[0]);flip=-1 if (cos(t)<-.3 or abs(cos(t))<=.3 and side=='r') else 1;dk=mix(sk,.3)
    if mode=='open':o=path('M3 -6 Q7 -14 14 -13.5 Q17 -11 13 -8 L9 -4Z',sk,dk,1)+path('M-3 -7.5 C6 -9 13 -8.5 19 -6.5 Q24 -5 22.5 -2 Q25 0 22.5 2.6 Q22 6 17 7 Q10 9 -3 7.5Z',sk,dk,1)+path('M13 -2.6 L22 -2 M13 1.2 L22 2.4 M12 4.8 L17 5.6',stroke=dk,w=1)
    else:o=(path('M10 -7 L25 -7.6 Q29 -6 25 -3.4 L10 -2Z',sk,dk,1) if mode=='point' else '')+path('M-3 -7.5 Q8 -10 13 -8 Q18 -4 17 2 Q16 8 10 8.8 Q4 9 -3 7.5Z',sk,dk,1)+path('M15.5 -3.6 L9 -3.6 M17 .4 L10 .4 M15.6 4.6 L10 4.4',stroke=dk,w=1)+path('M2 -7 Q9 -8 11 -3 Q8 0 4 -2Z',sk,dk,1)
    return f'<g transform="translate({n(b[0])} {n(b[1])}) rotate({n(degrees(t))}) scale({k:.2f} {k*flip:.2f})">{o}</g>'
# Knee and foot of both legs, from the hips
LEGS=dict(stand=((-19,96),(-20,190),(19,96),(20,190)),front=((-27,34),(-28,126),(27,34),(28,126)),right=((84,14),(84,108),(94,6),(98,98)),left=((-94,6),(-98,98),(-84,14),(-84,108)),
 walk=((-14,94),(-46,178),(34,90),(38,188)),walkl=((-34,90),(-38,188),(14,94),(46,178)),run=((-22,88),(-92,112),(58,62),(52,152)),runl=((-58,62),(-52,152),(22,88),(92,112)),
 kneel=((-52,58),(-40,98),(48,24),(52,98)),kneell=((-48,24),(-52,98),(52,58),(40,98)),lotus=((-84,18),(6,34),(84,18),(-6,34)),back=((-19,92),(-40,176),(19,92),(4,186)))
def body(x,y,s=1,man=True,skin='a',hair=('short','brown'),top=NAVY,kind='shirt',legs=INK,L=None,R=None,lf=None,rf=None,lb=None,rb=None,le=None,re_=None,lean=0,d=0,mood='calm',tilt=0,extra='',short=False,shoes=None,over='',held='',arms='lr',front='lr',sit=None,k=1,drop=0,slim=1,l=None,r=None,pattern='',hl='open',hr='open',li=None,ri=None,kid=False,shadow=True,trim=None,tk=0):
    """L, R: hands on the picture, l, r: hands from the hips. sit: name of a pose in LEGS or '' for no legs. li, ri: things in the hands.
    over lies on the chest, held is drawn before the front arms. pattern: stripes, checks, dots, knit."""
    if sit is True:sit=''
    if l:L=(x+l[0]*s,y+l[1]*s)
    if r:R=(x+r[0]*s,y+r[1]*s)
    sk=SKIN[skin];dark=mix(top,.3);cut=mix(top,.42);hi=lite(top,.14);w=(47 if man else 39)*s*slim;hip=(33 if man else 35)*s*slim;waist=(36 if man else 29)*s*slim;t=148*s*k
    N=(x+lean*s,y-t);sl,sr=(N[0]-w+9*s*slim,N[1]+15*s),(N[0]+w-9*s*slim,N[1]+15*s);trim=trim or CHALK;o='';low=''
    def arm(a,h,bend,out,side,mode,thing):
        e,h=joint(a,h,70*s*k,66*s*k,bend,out);aw=(25 if man else 21)*s*slim;cu=part(h,e,.05);c=''
        if thing:c+=thing(h[0]+(h[0]-e[0])/(66*s*k)*11*s,h[1]+(h[1]-e[1])/(66*s*k)*11*s,s)
        c+=hand(e,h,(1 if man else .88)*s*(.86 if kid else 1)*(1.0),sk,side,mode)
        a2=part(a,e,.3)
        if short:
            a8=part(a,e,.82);c+=line(mix(sk,.3),aw*.72+2.6*s,part(a,e,.6),e,h,cap='butt')+line(sk,aw*.72,part(a,e,.6),e,h,cap='butt')+oval(*e,aw*.36,None,sk)+line(dark,aw+3*s,a2,a8,cap='butt')+line(top,aw,a,a8,cap='butt')+oval(*a,aw/2,None,top)+line(cut,aw+.5*s,part(a,e,.76),a8,cap='butt',o=.55)
        else:
            c+=line(dark,aw+3.2*s,a2,e,cu,cap='butt')+line(top,aw,a,e,cu,cap='butt')+oval(*a,aw/2,None,top)
            if pattern=='stripes':c+=''.join(line(trim,3.2*s,*[(q[0]+v*(b[1]-a_[1])/(70*s*k)*aw*.5,q[1]-v*(b[0]-a_[0])/(70*s*k)*aw*.5) for v in(-1,1)],cap='butt') for a_,b,ts in((a,e,(.25,.55,.85)),(e,cu,(.2,.5,.78))) for q in(part(a_,b,z) for z in ts))
            ux,uy=(cu[0]-e[0])/(66*s*k),(cu[1]-e[1])/(66*s*k);band=trim if kind in('suit','coat') else lite(top,.12) if kind in('sweater','hoodie') else cut
            c+=line(band,aw+(1.5 if kind in('sweater','hoodie','jacket') else .6)*s,part(e,cu,.88),cu,cap='butt')
            vx,vy=-(e[1]-a[1]),(e[0]-a[0]);g=hypot(vx,vy) or 1;vx,vy=vx/g*aw*.42,vy/g*aw*.42;m=1 if (h[0]-a[0])*vx+(h[1]-a[1])*vy>0 else -1
            for z in(.82,.95):
                q=part(a,e,z);c+=line(cut,1.5*s,(q[0]+vx*m,q[1]+vy*m),(q[0]+vx*m*.1,q[1]+vy*m*.1),o=.75)
            q=part(e,cu,.14);c+=line(cut,1.5*s,(q[0]+vx*m,q[1]+vy*m),(q[0],q[1]),o=.6)
        return c
    bare=kind=='dress' or legs=='bare' or str(legs).startswith('skirt');lc=mix(sk,.05) if bare else legs;lk=.8 if kid else 1
    def leg(a,kn,f,toe):
        lw=(33 if man else 30)*s*slim*(.72 if bare else 1);sh=shoes or ('#e6e0d2' if kid else '#1b1f21');c=''
        u=(f[0]-kn[0],f[1]-kn[1]);g=hypot(*u) or 1
        flat=abs(u[0])>abs(u[1])*1.2
        shoe=path('M-11 -8 H9 Q24 -6 26 7 H-12Z',sh)+path('M-12.5 6 H27 V10 H-12.5Z',mix(sh,.4) if sh[1]!='1' else '#4a4f52')+path('M6 -5 L11 -2 M9 -7 L14 -3.6',stroke=lite(sh,.4),w=1.4)
        c+=at(f[0],f[1],f'{s*toe:.2f} {s:.2f}',shoe,(degrees(atan2(u[1],u[0]))-90)*.8 if flat else 0)
        c+=line(mix(lc,.35),lw+3*s,a,kn)+line(mix(lc,.35),lw*.82+3*s,kn,part(kn,f,1-3*s/g),cap='butt') if not bare else ''
        end=part(kn,f,1-3*s/g);c+=line(lc,lw,a,kn)+oval(*kn,lw*.41,None,lc)+line(lc,lw*.82,kn,end,cap='butt')
        if not bare:
            v=(-u[1]/g*lw*.36,u[0]/g*lw*.36);z=part(kn,f,.08);c+=line(mix(lc,.4),1.5*s,(z[0]+v[0],z[1]+v[1]),(z[0]-v[0]*.1,z[1]-v[1]*.1),o=.8);z=part(a,kn,.9);c+=line(mix(lc,.4),1.5*s,(z[0]-v[0],z[1]-v[1]),z,o=.7)+line(mix(lc,.3),lw*.84,part(kn,f,.93-3*s/g),end,cap='butt',o=.6)
        return c
    pose=LEGS.get(sit if sit else 'stand') if sit!='' else None
    if lf or rf:
        def kn(a,f,b):
            j,f=joint(a,f,97*s*k,95*s*k,b or 1);j2,_=joint(a,f,97*s*k,95*s*k,-(b or 1));return (j if b else ((j[0]+j2[0])/2,(j[1]+j2[1])/2)),f
        A,B=(x-15*s,y),(x+15*s,y);ka,lf=kn(A,lf or (x-20*s,y+190*s),lb);kb,rf=kn(B,rf or (x+20*s,y+190*s),rb);pose=((ka[0]-x)/s,(ka[1]-y)/s),((lf[0]-x)/s,(lf[1]-y)/s),((kb[0]-x)/s,(kb[1]-y)/s),((rf[0]-x)/s,(rf[1]-y)/s)
    H={'l':(sl,L or (sl[0]-12*s,y+4*s),le,-1,'l',hl,li),'r':(sr,R or (sr[0]+12*s,y+4*s),re_,1,'r',hr,ri)}
    toe=1 if d>=0 else -1
    if pose:
        q=[(x+a*s*(lk if kid else 1),y+b*s*(lk if kid else 1)) for a,b in pose];g=max(q[1][1],q[3][1])
        if shadow:o+=oval((q[1][0]+q[3][0])/2+4*s*toe,g+8*s,(abs(q[3][0]-q[1][0])/2+34*s)*(.8 if kid else 1),7*s,'#15181a',.2)
    for q_ in arms:
        if q_ not in front:o+=arm(*H[q_])
    if pose:
        t1=t2=toe
        if sit in('front',None,'stand') and abs(d)<.35:t1,t2=-1,1
        a,b=(x-15*s*slim,y),(x+15*s*slim,y)
        o+=leg(a,q[0],q[1],t1)+leg(b,q[2],q[3],t2)
        if str(legs).startswith('skirt'):
            c=legs.split(':')[1] if ':' in legs else NAVY
            zz=[(x-hip,y-6*s),(x+hip,y-6*s)];o+=path(f'M{x-hip:.1f} {y-8*s:.1f} L{min(q[0][0]-20*s,x-hip*1.25):.1f} {q[0][1]+4*s:.1f} Q{x:.1f} {max(q[0][1],q[2][1])+14*s:.1f} {max(q[2][0]+20*s,x+hip*1.25):.1f} {q[2][1]+4*s:.1f} L{x+hip:.1f} {y-8*s:.1f}Z',c,mix(c,.3),2*s)+line(mix(c,.3),1.6*s,(x-6*s,y+14*s),(part(q[0],q[2],.4)[0],q[0][1]))+line(mix(c,.3),1.6*s,(x+12*s,y+14*s),(part(q[0],q[2],.7)[0],q[2][1]))
    lo=y+(14 if kind!='coat' else 92*(1 if sit is None else .2))*s+drop*s;hw=hip if kind!='coat' else hip*(1.18 if sit is None else 1.02)
    if kind=='dress':lo=y+(78 if sit is None else 22)*s;hw=hip*(1.5 if sit is None else 1.12)
    if kind in('tee','sweater','hoodie','polo'):lo=y+10*s
    T=f'M{N[0]-11*s:.1f} {N[1]-1*s:.1f} C{N[0]-26*s:.1f} {N[1]+3*s:.1f} {N[0]-w:.1f} {N[1]+2*s:.1f} {N[0]-w:.1f} {N[1]+24*s:.1f} L{(N[0]+x)/2-waist:.1f} {y-55*s*k:.1f} L{x-hw:.1f} {lo:.1f} L{x+hw:.1f} {lo:.1f} L{(N[0]+x)/2+waist:.1f} {y-55*s*k:.1f} L{N[0]+w:.1f} {N[1]+24*s:.1f} C{N[0]+w:.1f} {N[1]+2*s:.1f} {N[0]+26*s:.1f} {N[1]+3*s:.1f} {N[0]+11*s:.1f} {N[1]-1*s:.1f}Z'
    Tn=re.sub(r"-?[0-9]+[.][0-9]+",lambda m:n(float(m[0])),T)
    q=lambda a,b:(N[0]+a*s*slim,N[1]+b*s*k);v=lambda a,b:(x+a*s*slim,y+b*s);inner='';u=t+16*s
    if pattern=='stripes':inner+=''.join(line(trim,5*s,(x-w*1.5,y-t+z*s),(x+w*1.5,y-t+z*s),cap='butt') for z in range(22,int(u/s)+10,15))
    if pattern=='checks':inner+=''.join(line(dark,3*s,(x-w*1.5,y-t+z*s),(x+w*1.5,y-t+z*s),cap='butt',o=.6) for z in range(12,int(u/s)+10,18))+''.join(line(trim,1.6*s,(x+z*s,y-t),(x+z*s,lo+4),cap='butt',o=.5) for z in range(-44,50,17))
    if pattern=='dots':inner+=''.join(oval(x+(a*15+(b%2)*7)*s,y-t+(b*13+16)*s,2.2*s,None,trim) for a in range(-4,5) for b in range(int((lo-y+t)/s/13)+1))
    if pattern=='knit':inner+=''.join(path(' '.join(f'M{x+a*s:.1f} {y-t+b*s:.1f} l{4*s:.1f} {5*s:.1f} l{4*s:.1f} {-5*s:.1f}' for a in range(-45,46,14)),stroke=dark,w=1.4*s,o=.55) for b in range(26,int(u/s),14))
    inner+=poly(cut,(x+hw*.25,y-t-10),(x+w*1.6,y-t-10),(x+hw*1.8,lo+5),(x+hw*.55,lo+5),o=.25)
    # Folds
    inner+=''.join(line(cut,1.6*s,*z,o=.6) for z in((q(-w/s/slim+7,40),q(-24,48)),(q(w/s/slim-7,40),q(25,50)),((x-hw,y-14*s),(x-hw*.35,y-20*s)),((x-hw,y-30*s),(x-hw*.5,y-31*s)),((x+hw,y-20*s),(x+hw*.4,y-13*s)),((x+hw,y-38*s),(x+hw*.6,y-34*s))))
    if kind in('suit','coat'):
        sh=CHALK if kind=='suit' else STEEL
        inner+=poly(sh,q(-13,-4),q(13,-4),q(0,62))+(poly(trim if trim!=CHALK else BRICK,q(-4,4),q(4,4),q(6,46),q(0,56),q(-6,46))+poly(mix(trim if trim!=CHALK else BRICK,.25),q(-5,2),q(5,2),q(3,10),q(-3,10)) if kind=='suit' and man else '')
        inner+=poly(hi,q(-14,-4),q(-24,12),q(-17,20),q(-20,26),q(0,64),q(-2,56))+poly(hi,q(14,-4),q(24,12),q(17,20),q(20,26),q(0,64),q(2,56))
        inner+=line(cut,2.4*s,q(-13,-3),q(0,62),(x,lo))+line(cut,2.4*s,q(13,-3),q(0,62))+''.join(oval(x+4*s,y-t+z*s*k,2.2*s,None,cut) for z in(72,96)+((120,144) if kind=='coat' else ()))
        inner+=line(cut,2*s,v(-28,-22),v(-10,-22))+line(cut,2*s,v(12,-22),v(29,-22))+(poly(CHALK,q(19,36),q(31,34),q(30,42),q(20,43)) if kind=='suit' else line(cut,2*s,q(16,40),q(34,40))+line(BRICK,2.4*s,q(22,40),q(22,31))+line(NAVY,2.4*s,q(27,40),q(27,33)))
    if kind=='shirt':inner+=line(cut,2*s,q(0,14),(x,lo))+line(hi,1.4*s,(q(0,14)[0]-5*s,q(0,14)[1]),(x-5*s,lo))+''.join(oval(part(q(0,14),(x,lo),z)[0]+.2,part(q(0,14),(x,lo),z)[1],1.9*s,None,lite(top,.55)) for z in(.12,.32,.52,.72,.9))+(path(pts(q(14,36),q(31,36),q(31,52),q(22.5,57),q(14,52),close=True),'none',cut,1.6*s)+line(cut,1.6*s,q(14,41),q(31,41)) if man else '')
    if kind=='polo':inner+=line(cut,2*s,q(0,12),q(0,44))+''.join(oval(*q(0,z),1.7*s,None,lite(top,.6)) for z in(22,34))+oval(*q(23,38),3*s,None,trim)
    if kind=='jacket':inner+=line(cut,3.4*s,q(0,10),(x,lo))+line(hi,1.2*s,(q(0,10)[0]+3*s,q(0,10)[1]),(x+3*s,lo))+rect(q(0,34)[0]-2*s,q(0,34)[1],4*s,8*s,GREY)+rect(x-hip*1.1,lo-9*s,hip*2.2,9*s,cut)+line(cut,2.2*s,v(-30,-34),v(-18,-16))+line(cut,2.2*s,v(30,-34),v(18,-16))+line(cut,1.6*s,q(-w/s/slim,46),q(-3,52),o=.7)+line(cut,1.6*s,q(w/s/slim,46),q(3,52),o=.7)
    if kind in('sweater','hoodie'):inner+=rect(x-hip*1.1,lo-11*s,hip*2.2,11*s,lite(top,.1))+''.join(line(dark,1.2*s,(x+z*s,lo-10*s),(x+z*s,lo),cap='butt',o=.6) for z in range(-32,36,6))
    if kind=='hoodie':inner+=path(pts(v(-22,-10),v(-15,-38),v(15,-38),v(22,-10)),'none',cut,2*s)+line(trim,2*s,q(-7,12),q(-9,38))+line(trim,2*s,q(7,12),q(8,34))
    if kind=='tee' and pattern=='print':inner+=oval(*q(0,58),13*s,None,trim)+path(pts(q(-7,60),q(-1,52),q(3,57),q(8,50)),'none',top,2.4*s)
    if kind=='dress' and sit is None:inner+=''.join(line(cut,1.6*s,(x+a*s,y-18*s),(x+a*1.9*s,lo),o=.6) for a in(-18,-5,9,21))
    if kind in('dress','tee') and not man:inner+=''
    belt=''
    if pose and kind in('shirt','polo','suit') and not bare and man:belt=rect(x-hip,lo-1*s,hip*2,7*s,'#3b2c22')+rect(x-6*s,lo-1.6*s,11*s,8*s,GOLD,1.5)
    if pose and not bare and not belt and kind in('tee','sweater','hoodie','jacket'):belt=line(mix(lc,.35),1.6*s,(x,lo),(x,lo+18*s),o=.7)
    o+=belt
    count[0]+=1;c=f'c{count[0]}';o+=f'<clipPath id="{c}"><path d="{Tn}"/></clipPath>'+f'<path d="{Tn}" fill="{top}"/>'+f'<g clip-path="url(#{c})">{inner}{over}</g>'
    hx,hy=N[0]+d*5*s+tilt*.35*s,N[1]-43*s
    neck=mix(sk,.2);collar=''
    if kind=='hoodie':o+=path(pts(q(-27,8),q(-22,-14),q(22,-14),q(27,8)),mix(top,.2),None)
    o+=path(pts((N[0],N[1]+4*s),(hx,hy+8*s)),stroke=neck,w=19*s,cap='butt')+oval(hx-1*s,hy+24*s,11*s,5*s,mix(sk,.42),.45)
    if kind in('tee','shirt','dress','polo','sweater'):o+=path(pts(q(-10,-1),q(10,-1),q(0,16 if kind!='sweater' else 7),close=True),neck)
    if kind=='tee':o+=path(pts(q(-12,-2),q(0,17),q(12,-2)),'none',cut,2.4*s)
    if kind=='sweater':o+=path(f'M{q(-13,-3)[0]:.1f} {q(-13,-3)[1]:.1f} Q{q(0,16)[0]:.1f} {q(0,16)[1]:.1f} {q(13,-3)[0]:.1f} {q(13,-3)[1]:.1f}','none',lite(top,.14),6*s)
    if kind=='dress':o+=path(pts(q(-11,-2),q(0,17),q(11,-2)),'none',trim,2.2*s)
    if kind in('shirt','polo'):cc=lite(top,.22);o+=path(pts(q(-12,-6),q(0,12),q(-15,18),close=True),cc,cut,1)+path(pts(q(12,-6),q(0,12),q(15,18),close=True),cc,cut,1)
    if kind=='jacket':o+=path(pts(q(-15,-5),q(0,9),q(15,-5)),'none',cut,9*s)+path(pts(q(-15,-8),q(0,6),q(15,-8)),'none',hi,2*s)
    if kind=='hoodie':o+=path(f'M{q(-22,-6)[0]:.1f} {q(-22,-6)[1]:.1f} Q{q(0,26)[0]:.1f} {q(0,26)[1]:.1f} {q(22,-6)[0]:.1f} {q(22,-6)[1]:.1f}','none',lite(top,.1),8*s)
    if 'scarf' in extra:sc=trim if trim!=CHALK else GOLD;o+=path(pts(q(-17,-3),q(0,6),q(17,-3)),'none',sc,14*s)+path(pts(q(9,4),q(14,50)),'none',mix(sc,.12),12*s,cap='butt')+''.join(line(mix(sc,.35),1.5*s,q(z,44),q(z+1,54)) for z in(10,14,18))
    if 'necklace' in extra:o+=path(pts(q(-10,2),q(0,20),q(10,2)),'none',GOLD,1.6*s)
    if 'straps' in extra:sc=trim if trim!=CHALK else BRICK;o+=line(mix(sc,.3),9*s,q(-26,4),q(-25,66))+line(mix(sc,.3),9*s,q(26,4),q(25,66))+line(lite(sc,.1),3*s,q(-26,4),q(-25,66))+line(lite(sc,.1),3*s,q(26,4),q(25,66))
    if 'apron' in extra:ac=trim if trim!=CHALK else SAND;o+=path(pts(q(-15,-2),q(-17,34),q(17,34),q(15,-2)),'none',mix(ac,.25),4*s)+path(pts(q(-19,34),q(19,34),v(27,-46),v(30,min(lo-y,40*s)/s+34),v(-30,min(lo-y,40*s)/s+34),v(-27,-46),close=True),ac,mix(ac,.25),1.6*s)+path(pts(v(-16,-22),v(-16,2),v(16,2),v(16,-22)),'none',mix(ac,.3),2*s)
    if 'badge' in extra:o+=rect(*q(14,44),15*s,20*s,CHALK,2)+rect(q(17,47)[0],q(17,47)[1],8*s,7*s,STEEL)+line(NAVY,1.6*s,q(12,2),q(20,44))
    o+=head(hx,hy,s,skin,hair,d,mood,tilt,extra,man)+held
    for a in front:
        if a in arms:o+=arm(*H[a])
    return o
def child(x,y,s=.62,**k):return body(x,y,s,**{'k':.84,'slim':.8,'kid':True,**k})

# ---- Rooms
def wall(c,floor='#8f8674',y=470,kind='planks',skirt=None):
    """The back wall and a floor of planks, tiles, carpet or nothing."""
    o=rect(0,0,900,600,c)+fade(0,0,1,.6,(0,'#fff6df',.3),(.7,'#fff6df',0),box=(0,0,900,y))+rect(0,y,900,600-y,floor);d=mix(floor,.22);r=rnd(len(c)+y)
    if kind=='planks':
        ys=[y+a for a in(26,56,92)]
        o+=''.join(rect(0,v,900,2,d) for v in ys)+''.join(line(d,2,(x,u),(x+(x-450)*.05,v),cap='butt') for u,v,off in((y,y+26,0),(y+26,y+56,90),(y+56,y+92,30),(y+92,600,150)) for x in range(-20+off,960,190))+''.join(path(f'M{r(0,860):.0f} {y+r(8,120):.0f} q{r(14,30):.0f} 3 {r(40,70):.0f} 0',stroke=d,w=1.2,o=.6) for _ in range(16))
    if kind=='tiles':o+=''.join(line(d,2,(450+(x-450)*.86,y),(450+(x-450)*1.35,600),cap='butt') for x in range(-300,1210,90))+''.join(rect(0,y+v,900,2,d) for v in(20,46,80,122))
    if kind=='carpet':o+=''.join(oval(r(0,900),r(y+6,598),1.6,1.1,d,.7) for _ in range(150))
    if skirt is not False:o+=rect(0,y-13,900,13,skirt or lite(c,.35))+rect(0,y-14,900,1.6,mix(c,.25))+rect(0,y,900,3,'#15181a',0,.2)
    return o
def panels(y,h,c,step=90):return rect(0,y,900,h,c)+rect(0,y,900,6,lite(c,.25))+''.join(path(f'M{x+10} {y+18} h{step-20} v{h-36} h{-step+20}Z',stroke=mix(c,.2),w=2) for x in range(0,900,step))
def tiles(x,y,w,h,c,a=42,b=30):
    d=mix(c,.14);return rect(x,y,w,h,c)+''.join(rect(x,v,w,1.6,d) for v in range(int(y),int(y+h),b))+''.join(rect(x+u+(a/2 if i%2 else 0),v,1.6,min(b,y+h-v),d) for i,v in enumerate(range(int(y),int(y+h),b)) for u in range(0,int(w-a/2),a))+rect(x+a*1.5,y+b,a,b,lite(c,.2),0,.6)+rect(x+w-a*2.5,y+b*2,a,b,lite(c,.2),0,.6)
def window(x,y,w,h,sky=SKY,view='',curtain=None,cross=True):
    o=rect(x-11,y-11,w+22,h+22,mix(CHALK,.12))+rect(x-8,y-8,w+16,h+16,CHALK)+clipped(rect(x,y,w,h,'#000'),rect(x,y,w,h,sky)+view+poly('#ffffff',(x+w*.08,y+h),(x+w*.5,y),(x+w*.66,y),(x+w*.24,y+h),o=.16)+rect(x,y,w,5,'#15181a',0,.18)+rect(x,y,5,h,'#15181a',0,.12))
    if cross:o+=rect(x+w/2-4,y,8,h,CHALK)+rect(x,y+h*.33-3,w,6,CHALK)+rect(x+w/2+4,y,1.5,h,mix(CHALK,.25))+rect(x+w/2-9,y+h*.55,4,14,GREY,2)
    o+=rect(x-18,y+h+10,w+36,12,CHALK)+rect(x-18,y+h+20,w+36,4,mix(CHALK,.25))
    if curtain:
        d=mix(curtain,.2);o+=rect(x-44,y-30,w+88,6,DARKWOOD,3)+oval(x-46,y-27,6,None,DARKWOOD)+oval(x+w+46,y-27,6,None,DARKWOOD)
        for a,k in((x-36,1),(x+w+36,-1)):o+=path(f'M{a} {y-24} h{k*50} q{-k*2} {h*.45} {-k*18} {h*.62} q{-k*2} {h*.3} {k*4} {h*.42+44} h{-k*36}Z',curtain)+''.join(path(f'M{a+k*b} {y-22} q{-k*1} {h*.5} {-k*b*.35} {h*1.02+40}',stroke=d,w=2.2) for b in(11,23,35))+path(f'M{a} {y+h*.6} q{k*18} 9 {k*33} -2',stroke=lite(curtain,.3),w=5)
    return o
def beam(x,y,w,h,k=90):return poly('#fff3d0',(x,y),(x+w,y),(x+w+k,y+h),(x+k,y+h),o=.16)
def radiator(x,y,w=130,h=62):return rect(x,y,w,h,mix(CHALK,.06),4)+''.join(rect(x+6+i*14,y+6,8,h-12,mix(CHALK,.17),3) for i in range(int((w-8)/14)))+rect(x+w,y+h-14,12,7,GREY)+rect(x+8,y+h,6,10,GREY)+rect(x+w-14,y+h,6,10,GREY)
def frame(x,y,w,h,kind=0,c=DARKWOOD):
    v=[lambda:rect(0,0,w,h,'#b9c8c4')+path(f'M0 {h} L{w*.3} {h*.4} L{w*.5} {h*.7} L{w*.7} {h*.35} L{w} {h}Z',MOSS)+path(f'M{w*.3} {h*.4} l{w*.08} {h*.13} l{-w*.05} {h*.04} l{-w*.08} {-h*.01}Z',CHALK)+oval(w*.78,h*.22,h*.1,None,GOLD),
       lambda:rect(0,0,w,h,CHALK)+rect(w*.18,h*.18,w*.36,h*.44,COPPER)+oval(w*.62,h*.58,w*.2,None,STEEL,.9)+line(INK,3,(w*.2,h*.82),(w*.8,h*.76)),
       lambda:rect(0,0,w,h,'#cfc4aa')+oval(w*.35,h*.42,w*.12,None,SKIN['b'])+oval(w*.65,h*.42,w*.12,None,SKIN['a'])+path(f'M{w*.12} {h} Q{w*.35} {h*.4} {w*.55} {h}Z',NAVY)+path(f'M{w*.45} {h} Q{w*.65} {h*.42} {w*.88} {h}Z',BRICK)+path(f'M{w*.24} {h*.4} q{w*.1} {-h*.2} {w*.22} 0Z M{w*.54} {h*.42} q{w*.1} {-h*.24} {w*.22} 0Z',INK),
       lambda:rect(0,0,w,h,'#d8ccb2')+path(f'M{w*.5} {h*.9} V{h*.45} M{w*.5} {h*.7} q{-w*.2} {-h*.05} {-w*.24} {-h*.24} M{w*.5} {h*.62} q{w*.2} {-h*.05} {w*.24} {-h*.24}',stroke=MOSS,w=4)+oval(w*.5,h*.36,w*.13,None,BRICK)+oval(w*.5,h*.36,w*.05,None,GOLD)][kind%4]()
    return rect(x-3,y+4,w+8,h+6,'#15181a',0,.16)+rect(x-7,y-7,w+14,h+14,c)+rect(x-4,y-4,w+8,h+8,lite(c,.25))+at(x,y,1,clipped(rect(0,0,w,h,'#000'),v))
def clock(x,y,r=30):return oval(x+3,y+5,r+4,None,'#15181a',.15)+oval(x,y,r+4,None,INK)+oval(x,y,r,None,CHALK)+''.join(line(INK,2,(x+cos(a*pi/6)*r*.8,y+sin(a*pi/6)*r*.8),(x+cos(a*pi/6)*r*.92,y+sin(a*pi/6)*r*.92)) for a in range(12))+line(INK,3.4,(x,y),(x-r*.35,y-r*.36))+line(INK,2.4,(x,y),(x+r*.2,y-r*.7))+oval(x,y,3,None,BRICK)
def pendant(x,y,c=COPPER,s=1):return line(INK,3,(x,0),(x,y-40*s))+at(x,y,s,poly(c,(-44,0),(-20,-42),(20,-42),(44,0))+poly(lite(c,.2),(-34,0),(-14,-42),(-4,-42),(-16,0),o=.6)+rect(-8,-50,16,9,INK)+oval(0,2,24,8,'#f6e3ac'))+poly('#ffeebb',(x-40*s,y+2),(x+40*s,y+2),(x+150*s,y+230*s),(x-150*s,y+230*s),o=.09)
def floorlamp(x,y,c=SAND,h=260):return oval(x,y,30,7,INK)+rect(x-3,y-h,6,h,INK)+poly(c,(x-34,y-h+36),(x+34,y-h+36),(x+20,y-h-26),(x-20,y-h-26))+line(mix(c,.2),2,(x-10,y-h-24),(x-16,y-h+34))+line(mix(c,.2),2,(x+10,y-h-24),(x+16,y-h+34))+oval(x,y-h+38,30,5,'#f6e3ac')+oval(x,y-h+20,90,80,'#ffeebb',.12)
def tablelamp(x,y,c=BRICK,s=1):return at(x,y,s,oval(0,-2,18,4,INK)+rect(-3,-44,6,42,GOLD)+poly(c,(-26,-40),(26,-40),(16,-78),(-16,-78))+poly(lite(c,.25),(-18,-40),(-8,-40),(-6,-78),(-11,-78),o=.7)+oval(0,-40,24,4,'#f6e3ac'))
def rug(x,y,w,h,c=BRICK):return oval(x,y,w,h,c)+f'<ellipse cx="{x}" cy="{y}" rx="{w*.86}" ry="{h*.78}" stroke="{lite(c,.45)}" stroke-width="3" stroke-dasharray="10 7"/>'+f'<ellipse cx="{x}" cy="{y}" rx="{w*.6}" ry="{h*.5}" stroke="{mix(c,.3)}" stroke-width="4"/>'
def plant(x,y,s=1,pot=COPPER):
    o=oval(0,0,30,6,'#15181a',.18)
    for i,(a,b,c,d) in enumerate(((-50,110,-52,140),(50,110,56,132),(-70,70,-74,84),(66,74,76,88),(-26,140,-24,170),(24,140,26,160),(-8,130,4,182))):
        o+=path(f'M-3 -40 Q{a-6} {-b} {c} {-d} Q{a*.4+4} {-b*.7} 5 -40Z',MOSS if i%2 else mix(MOSS,.22),mix(MOSS,.4),1)+path(f'M1 -42 Q{a*.72} {-b*.86} {c*.96} {-d*.97}',stroke=lite(MOSS,.3),w=1.2)
    return at(x,y,s,o+poly(pot,(-26,-46),(26,-46),(19,0),(-19,0))+poly(lite(pot,.2),(-22,-40),(-12,-40),(-10,0),(-16,0),o=.6)+rect(-29,-52,58,12,mix(pot,.12))+oval(0,-51,26,4,'#3b2c22'))
def leafy(x,y,s=1,pot=CHALK):
    r=rnd(5);o=oval(0,0,30,6,'#15181a',.18)+line('#5b4534',7,(0,-40),(-2,-120))+line('#5b4534',5,(-1,-90),(22,-140))
    o+=''.join(at(r(-46,48),r(-210,-104),r(.8,1.2),path('M0 0 Q-15 -14 0 -34 Q15 -14 0 0Z',(MOSS,mix(MOSS,.2),lite(MOSS,.14))[i%3])+line(mix(MOSS,.4),1.2,(0,-2),(0,-28)),r(-70,70)) for i in range(26))
    return at(x,y,s,o+path('M-30 -44 H30 L22 0 H-22Z',pot)+path('M-30 -44 H-14 L-12 0 H-22Z',lite(pot,.3),o=.5)+path('M-24 -26 H24',stroke=mix(pot,.2),w=4))
def shelf(x,y,w,rows,seed=3,h=54,colors=(BRICK,STEEL,CHALK,MOSS,NAVY,COPPER,PLUM),box=False,wood='#7a5a41',deco=True):
    o=rect(x-4,y-8,w+8,rows*(h+12)+8,mix(wood,.25));r0=0
    for r in range(rows):
        a=x+8;b=y+r*(h+12);o+=rect(x,b,w,h+12,mix(wood,.5))+rect(x,b,w,7,'#15181a',0,.3)
        while a<x+w-22:
            seed=(seed*73+41)%997;bw=(24+seed%20 if box else 9+seed%9);bh=h*(.5 if box else .68)+seed%max(1,int(h*.26));bw=min(bw,x+w-8-a);c=colors[seed%len(colors)]
            if deco and not box and seed%17==3 and a<x+w-60:
                o+=(at(a+18,b+h,.36,plant(0,0)) if seed%2 else oval(a+16,b+h-12,12,None,GOLD)+oval(a+12,b+h-16,4,3,lite(GOLD,.5)));a+=38;continue
            if not box and seed%11==5 and a<x+w-50:o+=''.join(rect(a+i%2*3,b+h-9*(i+1),40-i*3,8.4,colors[(seed+i)%len(colors)])+rect(a+i%2*3+4,b+h-9*(i+1)+3,8,2,CHALK,0,.7) for i in range(4));a+=46;continue
            o+=rect(a,b+h-bh,bw,bh,c)+rect(a,b+h-bh,2,bh,lite(c,.25))
            if box:o+=rect(a+3,b+h-bh*.68,bw-6,bh*.3,CHALK if c!=CHALK else STEEL,0,.85)+rect(a+5,b+h-bh*.56,bw-14,1.8,INK,0,.6)+rect(a+bw/2-3,b+h-bh+3,6,2.4,BRICK if c!=BRICK else CHALK)
            else:o+=rect(a+2,b+h-bh+6,bw-4,2.4,lite(c,.55),0,.8)+rect(a+2,b+h-10,bw-4,1.6,lite(c,.55),0,.7)+(rect(a+bw/2-1.2,b+h-bh+14,2.4,bh*.32,lite(c,.55),0,.55) if seed%3==0 else '')
            a+=bw+(4 if box else 1.5)
        o+=rect(x-4,b+h,w+8,12,wood)+rect(x-4,b+h,w+8,2.5,lite(wood,.25))+rect(x-4,b+h+11,w+8,1.6,mix(wood,.4))
    return o
def sofa(x,y,w=290,c=NAVY,s=1,cushions=(COPPER,SAND)):
    d=mix(c,.2);l=lite(c,.12);h=w/2
    return at(x,y,s,oval(0,2,h+36,9,'#15181a',.22)+rect(-h+6,-12,12,14,DARKWOOD)+rect(h-18,-12,12,14,DARKWOOD)+rect(-h,-136,w,120,c,14)+rect(-h+8,-128,h-12,64,l,10)+rect(4,-128,h-12,64,l,10)+rect(-h+4,-72,h-6,30,lite(c,.18),8)+rect(2,-72,h-6,30,lite(c,.18),8)+rect(-h,-44,w,32,d,6)+rect(-h-30,-96,46,86,mix(c,.1),14)+rect(h-16,-96,46,86,mix(c,.1),14)+path(f'M{-h-20} -88 q14 -8 28 0 M{h-8} -88 q14 -8 28 0',stroke=l,w=4)+''.join(at(-h+44+i*(w-88),-68,1,path('M-26 -4 Q-30 -26 -24 -46 Q0 -52 24 -46 Q30 -26 26 -4 Q0 2 -26 -4Z',q)+path('M-18 -38 L18 -12 M18 -38 L-18 -12',stroke=mix(q,.18),w=2),-8+i*16) for i,q in enumerate(cushions)))
def armchair(x,y,c=MOSS,s=1):return at(x,y,s,oval(0,2,76,8,'#15181a',.22)+rect(-52,-14,10,16,DARKWOOD)+rect(42,-14,10,16,DARKWOOD)+path('M-50 -20 V-128 Q-46 -160 0 -160 Q46 -160 50 -128 V-20Z',c)+path('M-34 -70 V-124 Q-30 -144 0 -144 Q30 -144 34 -124 V-70Z',lite(c,.12))+rect(-38,-78,76,30,lite(c,.2),9)+rect(-66,-92,30,80,mix(c,.12),12)+rect(36,-92,30,80,mix(c,.12),12)+rect(-40,-50,80,36,mix(c,.18)))
def table(x,y,w,h=130,c=WOOD,cloth=None,legs=True):
    """x is the middle, y the floor; the top is at y-h."""
    o=oval(x,y+2,w/2,8,'#15181a',.16)
    if legs:o+=''.join(poly(mix(c,.3),(x+k*(w/2-14),y-h+12),(x+k*(w/2-32),y-h+12),(x+k*(w/2-26),y),(x+k*(w/2-16),y)) for k in(-1,1))+rect(x-w/2+16,y-h+14,w-32,13,mix(c,.22))
    o+=rect(x-w/2,y-h,w,15,c,3)+rect(x-w/2,y-h,w,4,lite(c,.25),2)+''.join(path(f'M{x-w/2+a} {y-h+9} q18 2 40 0',stroke=mix(c,.2),w=1.4) for a in range(20,int(w)-50,80))
    if cloth:o+=path(f'M{x-w/2-6} {y-h-2} H{x+w/2+6} L{x+w/2+12} {y-h+58} '+' '.join(f'q{-(w+24)/16} {12 if i%2 else -2} {-(w+24)/8} 0' for i in range(8))+'Z',cloth)+rect(x-w/2-6,y-h-3,w+12,6,lite(cloth,.3))+''.join(line(mix(cloth,.13),2,(x-w/2+a,y-h+8),(x-w/2+a*1.02-3,y-h+52)) for a in range(28,int(w),46))
    return o
def desk(x,y,w,h=130,c=WOOD,front=True):return oval(x,y+2,w/2+8,8,'#15181a',.16)+rect(x-w/2+8,y-h+12,w-16,h-12,mix(c,.25))+(rect(x+w/2-118,y-h+24,96,42,mix(c,.12),2)+rect(x+w/2-118,y-h+74,96,42,mix(c,.12),2)+rect(x+w/2-82,y-h+42,24,6,GOLD,2)+rect(x+w/2-82,y-h+92,24,6,GOLD,2) if front else '')+rect(x-w/2,y-h,w,15,c,2)+rect(x-w/2,y-h,w,4,lite(c,.25),2)+''.join(path(f'M{x-w/2+a} {y-h+9} q18 2 40 0',stroke=mix(c,.2),w=1.4) for a in range(20,int(w)-50,90))
def chair(x,y,s=1,c=DARKWOOD,right=True,pad=BRICK):
    """x,y is the middle of the seat; the back is on the left when the person looks right."""
    k=1 if right else -1;return at(x,y,f'{k*s:.2f} {s:.2f}',oval(0,98,56,7,'#15181a',.18)+line(mix(c,.2),8,(-30,8),(-34,96))+line(mix(c,.2),8,(28,8),(30,96))+line(c,9,(-37,-120),(-40,96))+line(c,9,(35,8),(38,96))+line(mix(c,.25),5,(-38,52),(36,52))+rect(-44,2,86,10,c,3)+rect(-41,-7,80,12,pad,5)+rect(-43,-122,12,64,c,4)+rect(-42,-112,3,44,lite(c,.25)))
def bed(x,y,w=420,c=NAVY,s=1):
    """Head end on the right."""
    return at(x,y,s,rect(w/2-14,-170,22,172,DARKWOOD,4)+rect(-w/2-10,-104,20,106,DARKWOOD,4)+rect(-w/2,-62,w,42,WOOD)+rect(-w/2,-62,w,5,lite(WOOD,.25))+rect(-w/2+2,-96,w-10,38,CHALK,8)+path(f'M{w/2-150} -92 Q{w/2-158} -140 {w/2-90} -142 Q{w/2-18} -146 {w/2-18} -96Z','#ddd5c4')+path(f'M{w/2-140} -112 q40 -14 100 -4',stroke=mix(CHALK,.2),w=2))
def fridge(x,y,s=1,c='#c9ccc6'):return at(x,y,s,rect(-52,-250,104,250,c,6)+rect(-52,-160,104,4,mix(c,.35))+rect(34,-236,6,54,GREY,3)+rect(34,-144,6,70,GREY,3)+rect(-46,-244,10,238,lite(c,.4),4,.6)+rect(-30,-226,26,20,GOLD)+rect(-2,-216,22,26,CHALK)+rect(-26,-196,20,24,BRICK)+line(NAVY,1.6,(2,-208),(16,-208))+line(NAVY,1.6,(2,-201),(13,-201))+oval(-17,-226,3,None,BRICK)+oval(9,-216,3,None,NAVY))
def counter(y=412,c=NAVY,top=CHALK,stove=None,x=0,w=900,doors=150):
    o=rect(x,y+12,w,600-y,c)+''.join(path(f'M{a+9} {y+44} h{doors-18} v{600-y-64} h{-doors+18}Z',mix(c,.08),mix(c,.3),2)+rect(a+doors/2-16,y+54,32,5,GOLD,2)+path(f'M{a+13} {y+48} h{doors-26}',stroke=lite(c,.15),w=2) for a in range(int(x)+4,int(x+w)-20,doors))
    if stove is not None:o+=rect(stove-78,y+12,156,600-y,'#aeb2ad')+rect(stove-62,y+52,124,96,INK,6)+rect(stove-54,y+60,108,74,'#3a3a36',4)+poly('#e8a53f',(stove-50,y+130),(stove+50,y+130),(stove+40,y+96),(stove-40,y+96),o=.22)+rect(stove-54,y+40,108,6,GREY,3)+''.join(oval(stove-50+i*25,y+27,7,None,INK)+line(CHALK,2,(stove-50+i*25,y+27),(stove-50+i*25,y+22)) for i in range(5))
    return o+rect(x,y-6,w,20,top)+rect(x,y-6,w,4,lite(top,.5))+rect(x,y+14,w,5,'#15181a',0,.25)
def cupboards(y=0,h=170,c=NAVY,gap=(130,290)):
    o='';x=0
    while x<900:
        if gap and gap[0]-40<x<gap[1]-10:x=gap[1];continue
        w=min(118,900-x) if not gap or x>gap[0] or x+118<gap[0] else gap[0]-x
        o+=rect(x,y,w,h,c)+path(f'M{x+9} {y+10} h{w-18} v{h-22} h{-w+18}Z',mix(c,.08),mix(c,.3),2)+rect(x+(w-20 if int(x/118)%2 else 14),y+h-46,5,28,GOLD,2)+rect(x+w-2,y,2,h,mix(c,.45));x+=w
    return o+rect(0,y+h,900,5,'#15181a',0,.22)
def hood(x,y=0,h=130):return rect(x-28,y,56,h*.45,GREY)+poly('#b4b9b4',(x-34,y+h*.4),(x+34,y+h*.4),(x+80,y+h),(x-80,y+h))+poly(lite(GREY,.35),(x-30,y+h*.4),(x-14,y+h*.4),(x-46,y+h),(x-70,y+h),o=.6)+rect(x-84,y+h-4,168,13,mix(GREY,.2))+oval(x-20,y+h+3,4,None,'#f6e3ac')+oval(x+20,y+h+3,4,None,'#f6e3ac')
def board(x,y,w,h,o='',c='#3d5147',wood=DARKWOOD):return rect(x-10,y-10,w+20,h+20,wood)+rect(x-10,y-10,w+20,4,lite(wood,.2))+rect(x,y,w,h,c)+path(f'M{x+20} {y+h-20} q{w*.3} -26 {w*.55} -6',stroke='#fff',w=14,o=.05)+o+rect(x+10,y+h+6,w-20,9,mix(wood,.2))+rect(x+w*.3,y+h+2,26,5,CHALK)+rect(x+w*.3+32,y+h+2,16,5,GOLD)+rect(x+w*.7,y+h-2,34,9,SLATE,2)
def screenw(x,y,w,h,o=''):return rect(x-9,y-9,w+18,h+18,INK,4)+rect(x,y,w,h,CHALK)+o
def tv(x,y,w=190,h=112,o=None,stand=True):return rect(x-w/2-5,y-h-5,w+10,h+10,INK,5)+clipped(rect(x-w/2,y-h,w,h,'#000'),at(x-w/2,y-h,1,o or rect(0,0,w,h,STEEL)))+poly('#fff',(x-w/2+10,y),(x-w/2+60,y-h),(x-w/2+84,y-h),(x-w/2+34,y),o=.12)+(rect(x-8,y+5,16,14,INK)+rect(x-40,y+18,80,6,INK,3) if stand else '')
def poster(x,y,w,h,c,o='',turn=0):return at(x,y,1,rect(3,4,w,h,'#15181a',0,.16)+rect(0,0,w,h,c)+o+oval(w/2,5,3,None,BRICK),turn)
def notes(x,y,seed=1,k=9,w=150,h=100):
    r=rnd(seed);return rect(x-8,y-8,w+16,h+16,WOOD)+rect(x,y,w,h,'#b58d63')+''.join(at(r(x+4,x+w-34),r(y+4,y+h-34),1,rect(0,0,r(20,32),r(20,30),(CHALK,GOLD,'#c9d3c6',ROSE,SAND)[i%5])+line(SLATE,1.4,(4,8),(17,8))+line(SLATE,1.4,(4,13),(14,13))+oval(11,2,2.4,None,BRICK),r(-9,9)) for i in range(k))
def garland(x1,y1,x2,y2,k=9,c=(BRICK,GOLD,MOSS,STEEL,COPPER)):
    m=((x1+x2)/2,max(y1,y2)+60);q=lambda t:((1-t)**2*x1+2*t*(1-t)*m[0]+t*t*x2,(1-t)**2*y1+2*t*(1-t)*m[1]+t*t*y2);o=path(f'M{x1} {y1} Q{m[0]} {m[1]} {x2} {y2}',stroke=INK,w=2)
    for i in range(k):a,b=q((i+.5)/k);o+=poly(c[i%len(c)],(a-11,b),(a+11,b),(a,b+24))+line(mix(c[i%len(c)],.3),1,(a-11,b),(a+11,b))
    return o
def balloon(x,y,c=BRICK,s=1,h=120):return path(f'M{x} {y+34*s} q8 {h*.4} -4 {h}',stroke=INK,w=1.4)+at(x,y,s,path('M0 34 C-30 16 -28 -30 0 -30 C28 -30 30 16 0 34Z',c)+oval(-10,-12,5,9,lite(c,.5),.8)+poly(c,(-5,39),(5,39),(0,32)))
# ---- Outdoors
def sky(c=SKY,sun=None,clouds=((180,90,1),(560,60,.8)),ground=None,y=330):
    o=rect(0,0,900,600,c)+fade(0,0,0,1,(0,'#ffffff',0),(1,'#fff1d6',.55),box=(0,0,900,y+10))
    if sun:x,q,r=sun;o+=oval(x,q,r*2.1,None,'#ffe9b0',.25)+oval(x,q,r*1.5,None,'#ffe9b0',.35)+oval(x,q,r,None,'#ecc266')
    for x,q,s in clouds:o+=at(x,q,s,path('M-70 14 Q-84 -8 -52 -14 Q-42 -42 -8 -32 Q16 -54 40 -26 Q78 -28 72 4 Q72 14 56 14Z','#f4efe3',o=.85)+path('M-60 13 Q-20 2 40 13Z',mix('#f4efe3',.1),o=.7))
    return o+(rect(0,y,900,600-y,ground) if ground else '')
def birds(*p):return path(' '.join(f'M{x-10} {y} q5 -7 10 0 q5 -7 10 0' for x,y in p),stroke=SLATE,w=2)
def houses(x,y,sizes,colors,seed=2):
    o='';r=rnd(seed)
    for i,(w,h) in enumerate(sizes):
        c=colors[i%len(colors)];rf=(mix(BRICK,.2),mix(BRICK,.34),mix(COPPER,.4))[i%3];d=mix(c,.3)
        o+=(rect(x+w*.7,y-h-w*.34,13,30,mix(BRICK,.45))+rect(x+w*.7-2,y-h-w*.34,17,5,mix(BRICK,.6)) if i%2==0 else '')+poly(rf,(x-6,y-h),(x+w/2,y-h-w*.42),(x+w+6,y-h))+clipped(f'<path d="M{x-6} {y-h}L{x+w/2} {y-h-w*.42:.1f} {x+w+6} {y-h}Z"/>',''.join(rect(x-6,y-h-a,w+12,1.6,mix(rf,.3),0,.7) for a in range(9,int(w*.42),10)))+rect(x,y-h,w,h,c)+rect(x-4,y-h,w+8,5,lite(c,.3))+rect(x+w-9,y-h,9,h,'#15181a',0,.12)
        nx=max(1,int((w-14)/34));gx=(w-nx*20)/(nx+1)
        for a in range(nx):
            for b in range(16,int(h)-44,44):
                X,Y=x+gx+a*(20+gx),y-h+b+4;on=r()<.16
                o+=rect(X-2,Y-2,24,30,lite(c,.4))+rect(X,Y,20,26,'#e8c57a' if on else mix(STEEL,.42))+rect(X+9,Y,2,26,lite(c,.4))+rect(X,Y+9,20,2,lite(c,.4))+(rect(X-3,Y+26,26,5,mix(COPPER,.2))+''.join(oval(X+2+z*5,Y+24,3.2,None,(MOSS,RED,MOSS,GOLD)[z%4]) for z in range(4)) if r()<.18 else '')
        if h>120:
            X=x+w*.36;o+=path(f'M{X} {y} V{y-32} Q{X+13} {y-42} {X+26} {y-32} V{y}Z',mix(BRICK if i%2 else NAVY,.25),lite(c,.4),2)+oval(X+20,y-16,1.8,None,GOLD)
        x+=w
    return o
def shop(x,y,w,h,c,name,aw=(BRICK,CHALK),o='',s=1):
    """A shop front with an awning; x,y is the lower left corner."""
    k=int(w/26);u=w/k
    return rect(x,y-h,w,h,c)+rect(x,y-h,w,34,mix(c,.35))+word(x+w/2,y-h+25,name,22)+rect(x+12,y-h+66,w*.6,h-94,'#cfd9d4')+clipped(rect(x+12,y-h+66,w*.6,h-94,'#000'),at(x+12,y-28,1,o)+poly('#fff',(x+20,y),(x+70,y-h),(x+100,y-h),(x+50,y),o=.2))+path(f'M{x+12} {y-h+66} h{w*.6} v{h-94} h{-w*.6}Z',stroke=mix(c,.4),w=4)+rect(x+w*.6+26,y-h+66,w*.4-40,h-66,mix(c,.4))+rect(x+w*.6+33,y-h+74,w*.4-54,h-96,'#a9c0c7')+rect(x+w*.6+38,y-h*.36,4,24,GOLD)+''.join(poly(aw[i%2],(x+i*u,y-h+34),(x+(i+1)*u,y-h+34),(x+(i+1)*u,y-h+62),(x+i*u,y-h+62))+oval(x+(i+.5)*u,y-h+62,u/2,8,aw[i%2]) for i in range(k))+rect(x,y-h+34,w,5,'#15181a',0,.25)
def street(y=330,road=(346,486),near='#b5ad9c',far='#a49d8e',mark=True):
    a,b=road;o=rect(0,y,900,a-y,far)+''.join(line(mix(far,.15),1.6,(x,y),(x-14,a)) for x in range(20,920,58))+rect(0,a-6,900,8,'#d5cfc0')+rect(0,a+1,900,b-a,'#4a5053')+(''.join(rect(x,(a+b)/2-3,60,6,CHALK,0,.85) for x in range(10,900,110)) if mark else '')+rect(0,b-4,900,12,'#d5cfc0')+rect(0,b+7,900,3,'#15181a',0,.2)+rect(0,b+8,900,600-b,near);r=rnd(b)
    return o+''.join(rect(0,v,900,1.8,mix(near,.16)) for v in range(b+34,600,34))+''.join(line(mix(near,.16),1.8,(x+(30 if i%2 else 0),v),(x+(30 if i%2 else 0)-5,min(600,v+34)),cap='butt') for i,v in enumerate(range(b+8,600,34)) for x in range(10,920,64))+''.join(path(f'M{r(0,900):.0f} {r(a+10,b-8):.0f} h{r(6,18):.0f}',stroke='#5c6366',w=1.6) for _ in range(22))
def tree(x,y,s=1,c=MOSS):
    r=rnd(int(x)+3);o=oval(0,2,46,8,'#15181a',.18)+path('M-9 0 Q-5 -50 -8 -92 L8 -92 Q6 -50 11 0Z','#5b4534')+path('M-2 -60 L-26 -104 M3 -70 L28 -108',stroke='#5b4534',w=6)+path('M-3 -8 V-60 M4 -20 V-70',stroke='#453427',w=1.6)
    o+=''.join(oval(a,-b,q,None,mix(c,k)) for a,b,q,k in((-34,112,38,.24),(32,108,40,.16),(-12,92,30,.3),(0,152,46,.02),(-26,146,28,.1),(26,146,30,.05)))
    return at(x,y,s,o+''.join(path(f'M{r(-52,50):.0f} {-r(92,186):.0f} q5 -7 10 0',stroke=lite(c,.22),w=2) for _ in range(16))+''.join(path(f'M{r(-44,48):.0f} {-r(84,130):.0f} q5 6 10 0',stroke=mix(c,.42),w=2) for _ in range(7)))
def pine(x,y,s=1,c='#4d5f4a'):return at(x,y,s,oval(0,0,30,5,'#15181a',.18)+rect(-5,-20,10,20,'#5b4534')+''.join(poly(mix(c,.06*i),(-44+i*8,-18-i*36),(44-i*8,-18-i*36),(0,-88-i*34))+poly(lite(c,.14),(-44+i*8,-18-i*36),(-26+i*6,-18-i*36),(0,-88-i*34),o=.5) for i in range(4)))
def bush(x,y,s=1,c=MOSS,flowers=None):
    r=rnd(int(x)+7);return at(x,y,s,oval(0,0,60,7,'#15181a',.16)+''.join(oval(a,-b,q,None,mix(c,k)) for a,b,q,k in((-36,18,24,.2),(36,18,24,.22),(-14,30,28,.08),(16,32,28,.04),(0,16,30,.12)))+''.join(path(f'M{r(-50,46):.0f} {-r(10,50):.0f} q4 -5 8 0',stroke=lite(c,.22),w=1.8) for _ in range(9))+(''.join(oval(r(-46,46),-r(8,52),4,None,flowers)+oval(r(-46,46),-r(8,52),4,None,lite(flowers,.3)) for _ in range(8)) if flowers else ''))
def grass(y,c='#8f9a6c',seed=1,k=60,o_=1):
    r=rnd(seed);return ''.join(path(f'M{a:.0f} {b:.0f} l-3 -9 M{a+3:.0f} {b:.0f} l0 -12 M{a+6:.0f} {b:.0f} l4 -8',stroke=mix(c,.2) if i%2 else lite(c,.2),w=1.6,o=.8) for i in range(k) for a,b in((r(0,900),r(y,596)),))
def flowers_(y,seed=4,k=24,c=(RED,GOLD,CHALK,PLUM)):
    r=rnd(seed);return ''.join(line(mix(MOSS,.2),1.6,(a,b),(a+1,b-12))+oval(a+1,b-14,3.6,None,c[i%len(c)])+oval(a+1,b-14,1.3,None,GOLD) for i in range(k) for a,b in((r(0,900),r(y,592)),))
def hill(y,h,c,seed=1):
    r=rnd(seed);return path(f'M0 {y} Q{r(120,220):.0f} {y-h} {r(400,480):.0f} {y-h*.3:.0f} T900 {y-h*.5:.0f} V600 H0Z',c)
def mountains(y,h=230,c='#7f8f93'):
    o=''
    for i,(x,w,k) in enumerate(((60,300,.8),(300,420,1),(560,360,.86),(800,340,.92))):
        a=h*k;o+=poly(mix(c,.06*i),(x-w/2,y),(x,y-a),(x+w/2,y))+poly(mix(c,.25),(x,y-a),(x+w/2,y),(x+w*.12,y),(x+w*.05,y-a*.45),o=.55)+poly('#eeece4',(x-w*.115,y-a*.77),(x,y-a),(x+w*.115,y-a*.77),(x+w*.05,y-a*.7),(x+w*.01,y-a*.78),(x-w*.05,y-a*.69))
    return o
def sea(y,h,c='#6f97a0'):
    r=rnd(8);return rect(0,y,900,h,c)+fade(0,0,0,1,(0,'#ffffff',.25),(1,'#ffffff',0),box=(0,y,900,h))+''.join(path(f'M{r(0,860):.0f} {r(y+8,y+h-6):.0f} q10 -5 20 0 q10 5 20 0',stroke=lite(c,.5),w=2,o=.7) for _ in range(28))
def fence(x,y,w,h=60,c=CHALK):return rect(x,y-h*.72,w,6,mix(c,.12))+rect(x,y-h*.3,w,6,mix(c,.12))+''.join(poly(c,(a,y),(a,y-h),(a+6,y-h-9),(a+12,y-h),(a+12,y))+rect(a+10,y-h,2,h,mix(c,.2)) for a in range(int(x),int(x+w)-8,24))
def bench(x,y,s=1,c=WOOD):return at(x,y,s,oval(0,0,110,7,'#15181a',.18)+''.join(path(f'M{k*78} 0 V-46 M{k*78} -46 V-98 M{k*62} 0 L{k*62} -44',stroke=INK,w=7) for k in(-1,1))+''.join(rect(-100,-98+i*16,200,11,c,3)+rect(-100,-98+i*16,200,3,lite(c,.25),2) for i in range(3))+rect(-104,-52,208,11,lite(c,.06),3)+rect(-104,-52,208,3,lite(c,.3),2)+rect(-104,-40,208,7,mix(c,.25),3))
def streetlamp(x,y,h=260):return oval(x,y,14,4,INK)+rect(x-4,y-h,8,h,INK)+rect(x-8,y-40,16,40,INK,2)+path(f'M{x} {y-h} q0 -26 26 -26',stroke=INK,w=6)+poly(INK,(x+12,y-h-26),(x+44,y-h-26),(x+38,y-h-38),(x+18,y-h-38))+oval(x+28,y-h-24,13,6,'#f6e3ac')
def light3(x,y,h=380,on=0):return rect(x-6,y-h,12,h,INK)+oval(x,y,16,5,INK)+rect(x-26,y-h-24,52,126,INK,7)+rect(x-23,y-h-20,4,118,lite(INK,.2),2)+''.join(oval(x,y-h+4+i*34,14,None,c if i==on else mix(c,.65))+(oval(x-4,y-h-1+i*34,4,3,'#fff',.6) if i==on else '')+path(f'M{x-16} {y-h+i*34} q16 -20 32 0',stroke='#101314',w=4) for i,c in enumerate(('#c8402f','#e0a93c','#5f9a5b')))
def signpost(x,y,t,c=NAVY,h=170,w=110,k=1):return rect(x-4,y-h,8,h,GREY)+''.join(rect(x-w/2,y-h+i*36,w,30,c,3)+path(f'M{x-w/2+4} {y-h+4+i*36} h{w-8} v22 h{-w+8}Z',stroke=CHALK,w=1.6)+word(x,y-h+21+i*36,z,17) for i,z in enumerate(t if isinstance(t,(list,tuple)) else [t]))
def car(x,y,s=1,color=BRICK,left=False):
    k=-1 if left else 1;d=mix(color,.3);l=lite(color,.22)
    return at(x,y,f'{k*s:.2f} {s:.2f}',oval(0,8,140,9,'#15181a',.25)+path('M-126 -18 L-127 -58 Q-126 -64 -116 -66 L-88 -70 L-54 -110 Q-50 -114 -42 -114 H32 Q40 -114 46 -108 L82 -70 L120 -60 Q130 -57 131 -46 V-18Z',color)+path('M-124 -52 H128 V-46 H-124Z',l,o=.7)+path('M-76 -71 L-48 -104 H-8 V-71Z','#a9c0c7')+path('M2 -71 V-104 H32 L64 -71Z','#a9c0c7')+path('M-60 -73 L-36 -102 H-26 L-50 -73Z M20 -73 V-102 H28 L36 -73Z','#fff',o=.3)+path('M-3 -70 V-22 M-82 -68 Q-88 -40 -70 -22 M66 -68 V-24',stroke=d,w=2)+rect(-26,-60,15,4,d,2)+rect(26,-60,15,4,d,2)+rect(-131,-26,264,10,d,4)+rect(124,-52,9,14,'#f6e3ac',3)+rect(-128,-54,7,14,'#a33a2c',2)+path('M66 -74 l12 -8 h6 v10Z',d)+rect(98,-34,30,9,CHALK,2)+''.join(oval(a,-16,26,None,INK)+oval(a,-16,16,None,GREY)+''.join(line(SLATE,3,(a,-16),(a+12*cos(z*pi/3),-16+12*sin(z*pi/3))) for z in range(6))+oval(a,-16,4,None,INK) for a in(-76,78)))
def bus(x,y,s=1,c=COPPER,t='12  Bahnhof',tram=False):
    """x,y is the front right wheel side; the bus stands to the left of it."""
    d=mix(c,.3);o=oval(-170,6,200,9,'#15181a',.22)+rect(-340,-226,340,212,c,16)+rect(-340,-90,340,14,CHALK,0,.85)+rect(-340,-40,340,26,d,6)+''.join(rect(-330+i*66,-196,58,82,'#a9c0c7',5)+path(f'M{-322+i*66} -118 L{-300+i*66} -194 h12 L{-310+i*66} -118Z','#fff',o=.25) for i in range(4))
    o+=''.join(oval(-300+i*66,-136,10,None,SKIN[q])+path(f'M{-318+i*66} -114 q18 -26 36 0Z',z)+path(f'M{-311+i*66} -138 q11 -18 22 0Z',INK) for i,q,z in((0,'b',MOSS),(2,'a',BRICK)))
    o+=rect(-62,-196,54,160,'#8fa9b1',4)+rect(-36,-196,3,160,d)+rect(-120,-222,112,20,INK,3)+word(-64,-207,t,15,'#e8a53f')+rect(-6,-66,8,20,'#f6e3ac',3)+rect(-2,-190,8,34,INK,3)
    o+=''.join(oval(a,-14,30,None,INK)+oval(a,-14,17,None,GREY)+oval(a,-14,6,None,INK) for a in(-272,-88)) if not tram else path('M-190 -226 L-160 -254 L-130 -226 M-180 -256 H-130',stroke=INK,w=4)+rect(-330,-20,320,14,INK,4)+''.join(oval(a,-6,13,None,SLATE) for a in(-290,-250,-90,-50))
    return at(x,y,s,o)
def train(x,y,s=1,c=BRICK):
    """The nose is on the right."""
    d=mix(c,.3);return at(x,y,s,rect(-620,-6,660,8,'#15181a',0,.25)+path('M-620 -20 V-190 H-70 Q-10 -186 24 -110 Q40 -70 36 -20Z',CHALK)+path('M-620 -64 H34 Q38 -40 36 -20 H-620Z',c)+rect(-620,-76,652,8,SLATE)+path('M-52 -176 Q-14 -168 10 -112 H-40 Q-52 -114 -52 -124Z','#5a7480')+path('M-44 -170 Q-26 -164 -14 -146 L-34 -122Z','#fff',o=.25)+''.join(rect(-606+i*92,-160,66,56,'#5a7480',7)+path(f'M{-598+i*92} -106 l24 -52 h12 l-24 52Z','#fff',o=.2) for i in range(6) if i!=3)+rect(-326,-168,58,144,mix(CHALK,.12),4)+rect(-298,-160,3,130,GREY)+rect(-316,-154,16,46,'#5a7480',3)+rect(-292,-154,16,46,'#5a7480',3)+oval(26,-50,8,None,'#f6e3ac')+rect(-620,-22,656,12,INK)+''.join(oval(a,-8,12,None,SLATE) for a in(-560,-520,-240,-200,-60,-20)))
def bike(x,y,s=1,c=BRICK,left=False,bag_=False):
    k=-1 if left else 1;W=lambda a:ring(a,-38,36,5,INK)+ring(a,-38,31,1.6,GREY)+''.join(line(GREY,1.2,(a,-38),(a+31*cos(z*pi/5),-38+31*sin(z*pi/5))) for z in range(10))+oval(a,-38,4,None,INK)
    return at(x,y,f'{k*s:.2f} {s:.2f}',oval(0,1,100,6,'#15181a',.2)+W(-58)+W(58)+path('M-58 -38 L-26 -92 L34 -92 L0 -36 L-58 -38 M-26 -92 L0 -36 M34 -92 L58 -38 M34 -92 L30 -110',stroke=c,w=6)+path('M-26 -92 L-30 -108',stroke=INK,w=5)+path('M-46 -110 h28 q6 6 -2 8 h-18Z',INK)+path('M30 -112 q-2 -12 14 -10 l10 4',stroke=INK,w=5)+oval(0,-36,10,None,INK)+line(GREY,4,(0,-36),(10,-22))+rect(6,-22,16,4,INK)+path('M-90 -58 q14 -26 40 -20',stroke=INK,w=3)+(rect(-86,-84,34,34,mix(COPPER,.1),4)+rect(-86,-78,34,5,mix(COPPER,.4)) if bag_ else ''))
def plane(x,y,s=1,c=BRICK,turn=-8):return at(x,y,s,path('M-190 0 Q-200 -26 -170 -28 H120 Q180 -26 200 0 Q180 22 120 24 H-120 Q-180 22 -190 0Z',CHALK)+path('M-190 0 L-226 -74 H-186 L-140 -26Z',c)+path('M-190 2 Q-180 22 -120 24 H120 Q180 22 200 0Z',mix(CHALK,.14))+path('M-10 6 L-84 92 H-46 L66 8Z',STEEL)+path('M-6 -26 L-50 -74 H-26 L46 -27Z',mix(STEEL,.12))+''.join(oval(a,-10,5,6,NAVY) for a in range(-130,130,20))+path('M150 -20 Q176 -14 184 -6 H150Z',NAVY)+oval(-10,50,20,9,SLATE),turn)
def tent(x,y,s=1,c=COPPER):return at(x,y,s,oval(0,2,130,9,'#15181a',.2)+poly(c,(-120,0),(-20,-120),(70,0))+poly(mix(c,.25),(70,0),(-20,-120),(44,-108),(128,0))+poly(INK,(-52,0),(-20,-104),(14,0))+poly(lite(c,.2),(-52,0),(-20,-104),(-30,-60),(-64,0))+line(CHALK,2,(-120,0),(-146,8))+line(CHALK,2,(44,-108),(150,6))+line(mix(c,.4),2,(-20,-120),(44,-108)))
def fire(x,y,s=1):return at(x,y,s,oval(0,0,70,16,'#f0a43c',.18)+line('#5b4534',11,(-34,-2),(28,-14))+line('#6b4e38',11,(34,-2),(-28,-14))+path('M0 -78 Q34 -40 22 -14 Q0 4 -22 -14 Q-32 -34 -12 -48 Q-6 -56 0 -78Z','#d8682c')+path('M2 -48 Q18 -28 10 -12 Q0 -4 -10 -12 Q-14 -26 2 -48Z','#f0b84c')+''.join(oval(a,3,9,5,GREY) for a in(-48,-24,2,26,48)))
def parasol(x,y,s=1,c=(BRICK,CHALK)):return at(x,y,s,rect(-3,-190,6,190,WOOD)+''.join(path(f'M0 -214 Q{-104+i*42} -200 {-110+i*37:.0f} -140 Q{-92+i*37} -150 {-73+i*37:.0f} -140 Q{-62+i*42} -200 0 -214Z',c[i%2]) for i in range(6))+oval(0,-216,5,None,WOOD),7)
# ---- Things. x,y is the middle of the lower edge
def laptop(x,y,s=1,back=False,o='',c='#aab0ae'):return at(x,y,s,oval(0,2,60,5,'#15181a',.2)+(rect(-46,-70,92,62,mix(c,.1),5)+oval(0,-40,6,None,CHALK,.8)+poly(mix(c,.25),(-54,0),(54,0),(46,-9),(-46,-9)) if back else rect(-48,-72,96,64,INK,5)+rect(-43,-67,86,54,'#c9d6d4')+(o or rect(-37,-61,40,6,NAVY)+''.join(rect(-37,-50+i*8,w,3.4,STEEL) for i,w in enumerate((60,68,50,64)))+rect(10,-62,26,10,COPPER))+poly('#fff',(-43,-13),(-20,-67),(-8,-67),(-30,-13),o=.16)+poly(c,(-60,2),(60,2),(48,-9),(-48,-9))+poly(mix(c,.4),(-46,-1),(46,-1),(41,-7),(-41,-7))+rect(-12,-1,24,2.4,mix(c,.2))))
def monitor(x,y,s=1,back=False,o=''):return at(x,y,s,oval(0,1,34,4,'#15181a',.2)+rect(-7,-26,14,22,GREY)+rect(-28,-5,56,6,GREY,3)+(rect(-60,-96,120,74,SLATE,5)+rect(-26,-72,52,28,mix(SLATE,.15),3) if back else rect(-60,-96,120,74,INK,5)+rect(-55,-91,110,62,'#c9d6d4')+(o or rect(-48,-84,46,7,NAVY)+''.join(rect(-48,-70+i*9,w,4,STEEL) for i,w in enumerate((80,92,64)))+rect(14,-86,34,20,COPPER))+poly('#fff',(-55,-29),(-24,-91),(-8,-91),(-38,-29),o=.16)))
def keyboard(x,y,s=1):return at(x,y,s,poly(CHALK,(-40,0),(40,0),(35,-10),(-35,-10))+''.join(line(GREY,2,(-33+i*1.2,-7+i*3),(33+i*1.2-2,-7+i*3)) for i in range(3)))
def mug(x,y,s=1,c=BRICK,steam=True):return at(x,y,s,oval(0,1,17,3,'#15181a',.2)+path('M13 -20 q14 0 10 10 q-3 7 -11 6',stroke=mix(c,.15),w=4.5)+path('M-14 -28 H14 V-5 Q14 0 8 0 H-8 Q-14 0 -14 -5Z',c)+rect(-11,-26,4,22,lite(c,.3),2,.7)+oval(0,-28,14,3.4,'#4a2f22')+(path('M-5 -36 q-6 -8 0 -16 M5 -36 q-6 -8 0 -16',stroke=CHALK,w=2.4,o=.7) if steam else ''))
def glass(x,y,s=1,c='#c9a64e'):return at(x,y,s,oval(0,1,12,2.6,'#15181a',.2)+path('M-11 -46 H11 L8 0 H-8Z','#eaf0ee',o=.6)+path('M-10 -32 H10 L8 -1 H-8Z',c)+oval(0,-32,10,2.4,lite(c,.25))+path('M-7 -42 L-5 -6',stroke='#fff',w=2,o=.6))
def wine(x,y,s=1,c='#7d2f35'):return at(x,y,s,oval(0,1,12,2.6,'#15181a',.2)+oval(0,-1,11,2.6,'#eaf0ee')+rect(-1.2,-24,2.4,24,'#eaf0ee')+path('M-12 -52 Q-14 -24 0 -24 Q14 -24 12 -52Z','#eaf0ee',o=.6)+path('M-12.4 -42 Q-11 -25 0 -25 Q11 -25 12.4 -42Z',c)+path('M-8 -49 Q-9 -36 -5 -30',stroke='#fff',w=1.8,o=.7))
def bottle(x,y,s=1,c='#4d5a3c',label=CHALK):return at(x,y,s,oval(0,1,13,3,'#15181a',.2)+path('M-11 0 V-52 Q-11 -62 -5 -66 V-86 H5 V-66 Q11 -62 11 -52 V0Z',c)+rect(-11,-42,22,26,label)+line(mix(c,.3),1.6,(-6,-34),(6,-34))+line(mix(c,.3),1.6,(-6,-28),(4,-28))+rect(-6,-92,12,9,BRICK,2)+line(lite(c,.4),2,(-7,-54),(-7,-46)))
def plate(x,y,s=1,o='',c=CHALK):return at(x,y,s,oval(0,3,46,11,'#15181a',.16)+oval(0,0,46,11,c)+oval(0,-1.6,34,7.4,mix(c,.1))+oval(0,-1,33,7,lite(c,.4))+o)
def pasta():return ''.join(path(f'M{-25+i*6} -2 q{8+i%3*3} {-20-i%2*5} {20} {1}',stroke='#dcb25c' if i%2 else '#c99d45',w=3.2) for i in range(6))+oval(2,-15,12,6,'#9a3628')+oval(-2,-17,3,2,RED)+path('M4 -19 q6 -6 9 -1 q-5 4 -9 1Z',MOSS)
def salad():return ''.join(path(f'M{a} {b} q-10 -9 1 -15 q12 4 -1 15Z',c,mix(c,.25),1) for a,b,c in((-20,-2,MOSS),(-8,-6,lite(MOSS,.15)),(6,-4,MOSS),(18,-3,lite(MOSS,.2)),(-14,-9,MOSS),(12,-9,mix(MOSS,.1))))+oval(-4,-7,5,4.4,RED)+oval(13,-6,4.6,4,RED)+oval(4,-11,4,2.6,'#e8d9a0')
def steak():return path('M-22 -4 Q-24 -16 -4 -16 Q22 -18 22 -7 Q20 0 -2 -1 Q-20 0 -22 -4Z','#6e3b2a',mix('#6e3b2a',.3),1.4)+path('M-12 -12 l8 9 M-2 -13 l8 9 M8 -13 l7 8',stroke=mix('#6e3b2a',.4),w=1.8)+oval(14,-10,4,2.6,'#e4cfae')
def eggs():return path('M-24 -5 q4 -9 14 -7 q10 -6 16 2 q8 7 -4 9 q-22 4 -26 -4Z','#fffaf0',mix(CHALK,.15),1)+oval(-7,-7,6,4,'#e8a93c')+rect(12,-10,16,8,'#b8643c',3)
def dish(x,y,s=1,c=CHALK,o=''):return at(x,y,s,oval(0,1,34,5,'#15181a',.18)+(o and at(0,-26,1,o))+path('M-38 -28 H38 Q34 0 14 0 H-14 Q-34 0 -38 -28Z',c)+path('M-31 -22 Q-26 -6 -12 -4',stroke=lite(c,.5),w=3)+rect(-38,-30,76,4,mix(c,.12),2))
def round_(color,x,y,r,leaf=True):return oval(x,y,r,None,color)+oval(x-r*.32,y-r*.38,r*.26,r*.18,lite(color,.55))+path(f'M{x-r*.7} {y+r*.55} Q{x} {y+r*1.1} {x+r*.75} {y+r*.45}',stroke=mix(color,.25),w=r*.16)+(path(f'M{x} {y-r*.85} q1 {-r*.4} {r*.3} {-r*.55}',stroke='#4b5a3a',w=max(1.2,r*.16)) if leaf else '')
def fruit(x,y,s=1):return dish(x,y,s,SAND,round_('#b5402f',-18,-8,12)+round_('#d08a35',2,-12,12)+round_('#8a9a4c',20,-8,12)+path('M-30 -8 Q-24 -34 4 -34 Q-14 -28 -20 -6Z','#e0b64e',mix('#e0b64e',.3),1))
def bread(x,y,s=1):return at(x,y,s,oval(0,1,40,4,'#15181a',.18)+path('M-40 0 Q-46 -28 -20 -30 Q0 -36 22 -30 Q46 -28 40 0Z','#b87d45')+path('M-22 -26 l8 14 M-4 -29 l8 14 M14 -28 l8 14',stroke='#e6c793',w=4))
def roll(x,y,s=1):return at(x,y,s,path('M-20 0 Q-22 -17 0 -18 Q22 -17 20 0Z','#c48b50')+path('M-10 -12 Q0 -17 10 -12',stroke='#ead0a0',w=3))
def croissant(x,y,s=1):return at(x,y,s,path('M-26 0 Q-24 -20 0 -21 Q24 -20 26 0 Q14 -8 0 -8 Q-14 -8 -26 0Z','#c78d48',mix('#c78d48',.3),1.2)+path('M-14 -17 L-11 -7 M-3 -21 L-3 -8 M8 -20 L7 -8 M18 -15 L15 -6',stroke=mix('#c78d48',.28),w=1.8))
def burger(x,y,s=1):return at(x,y,s,path('M-24 -20 Q-24 -40 0 -40 Q24 -40 24 -20Z','#c48b50')+''.join(oval(a,b,2,1.3,'#f3e4bd') for a,b in((-12,-32),(-2,-35),(9,-32),(3,-29)))+path('M-27 -20 q5 6 11 0 q5 6 11 0 q5 6 11 0 q5 6 11 0 q5 5 10 0 v-3 h-54Z',MOSS)+rect(-25,-17,50,6,'#6e3b2a',3)+poly('#e8b54c',(-25,-17),(25,-17),(12,-9),(2,-17))+path('M-24 -9 H24 Q24 0 14 0 H-14 Q-24 0 -24 -9Z','#c48b50'))
def fries(x,y,s=1):return at(x,y,s,''.join(line('#e8bd58' if i%2 else '#d9a540',4.6,(-14+i*4,-20),(-19+i*5.4,-46-(i*7)%13),cap='butt') for i in range(8))+path('M-20 -30 Q0 -20 20 -30 L15 0 H-15Z',BRICK)+oval(0,-12,6,None,GOLD))
def cup(x,y,s=1,c=BRICK):return at(x,y,s,rect(1,-66,3,26,CHALK)+rect(-14,-44,28,5,CHALK,2)+poly(c,(-13,-40),(13,-40),(9,0),(-9,0))+poly(lite(c,.3),(-9,-38),(-5,-38),(-4,-2),(-6,-2),o=.7)+rect(-11,-26,21,9,CHALK,0,.8))
def pizza(x,y,s=1,box=False):return at(x,y,s,(poly('#b58d63',(-62,4),(62,4),(54,-20),(-54,-20))+poly('#c9a47a',(-54,-20),(54,-20),(60,-76),(-60,-76))+word(0,-42,'Pizza',20,BRICK) if box else '')+oval(0,-7,48,13,'#c78d48')+oval(0,-8,42,10.5,'#d9a540')+''.join(oval(a,b,6,2.6,RED) for a,b in((-24,-8),(-6,-13),(12,-6),(27,-10),(-10,-4)))+''.join(oval(a,b,3,1.4,MOSS) for a,b in((-15,-12),(5,-9),(20,-14),(-32,-6)))+path('M0 -8 L-38 -13 M0 -8 L36 -15 M0 -8 L6 4',stroke='#b87d3a',w=1.4))
def cake(x,y,s=1,candles=5,c=BRICK,base='#e2d3b4'):
    return at(x,y,s,oval(0,0,74,12,GREY)+oval(0,-2,70,9,lite(GREY,.3))+rect(-58,-62,116,60,base)+rect(-58,-34,116,5,mix(base,.2))+path('M-58 -62 h116 v18 q-10 14 -19 0 q-10 16 -20 0 q-10 14 -19 0 q-10 16 -20 0 q-10 14 -19 0 q-10 14 -19 0Z',c)+rect(-58,-62,116,5,lite(c,.25))+''.join(round_('#b5402f',-44+i*22,-66,6) for i in range(5))+''.join(rect(-41+i*(82/max(1,candles-1))-2.5,-98,5,32,(CHALK,GOLD)[i%2])+path(f'M{-41+i*(82/max(1,candles-1))} -114 q7 11 0 16 q-7 -5 0 -16Z','#e8a53f')+oval(-41+i*(82/max(1,candles-1)),-105,9,None,'#ffe9b0',.35) for i in range(candles)))
def tiercake(x,y,s=1):return at(x,y,s,oval(0,0,66,9,GREY)+''.join(rect(-w/2,-b,w,38,'#f3ecdd')+rect(-w/2,-b,w,4,'#fffdf6')+path(f'M{-w/2} {-b+4} '+' '.join(f'q{w/12} 12 {w/6} 0' for _ in range(6)),stroke=ROSE,w=2.4)+rect(w/2-8,-b,8,38,'#15181a',0,.08) for w,b in((110,38),(78,76),(46,114)))+''.join(oval(a,b,6,None,ROSE)+oval(a,b,2.4,None,GOLD) for a,b in((-30,-40),(-20,-46),(18,-80),(24,-72),(-8,-116)))+path('M-8 -116 v-16 M8 -116 v-16',stroke=INK,w=5)+oval(-8,-138,5,None,SKIN['a'])+oval(8,-138,5,None,SKIN['b'])+poly('#fffdf6',(2,-116),(14,-116),(8,-132)))
def gift(x,y,s=1,c=BRICK,r=GOLD):return at(x,y,s,oval(0,1,34,4,'#15181a',.18)+rect(-28,-42,56,42,c)+rect(-32,-52,64,14,lite(c,.12))+rect(-5,-52,10,52,r)+path('M0 -52 Q-26 -78 -24 -58 Q-22 -50 0 -52 Q26 -78 24 -58 Q22 -50 0 -52Z','none',r,5)+rect(20,-42,8,42,'#15181a',0,.12))
def bouquet(x,y,s=1,c=(BRICK,ROSE,GOLD,CHALK)):
    return at(x,y,s,poly(PALE,(-22,-44),(22,-44),(7,0),(-7,0))+poly(mix(PALE,.12),(4,-44),(22,-44),(7,0),(2,0))+''.join(line(MOSS,2.4,(a*.3,-44),(a,b)) for a,b in((-22,-64),(-8,-74),(8,-76),(22,-64),(0,-58)))+''.join(at(a,b,1,path('M0 0 Q-10 -4 -4 -12 Q4 -14 0 0Z',MOSS),t) for a,b,t in((-28,-52,-50),(28,-52,50),(-14,-62,-20),(16,-64,20)))+''.join(oval(a,b,9,None,c[i%len(c)])+path(f'M{a-5} {b} q5 -7 10 0 q-4 5 -8 1',stroke=mix(c[i%len(c)],.3),w=1.6) for i,(a,b) in enumerate(((-22,-66),(-7,-78),(9,-79),(23,-66),(-12,-60),(13,-61),(0,-67)))) +rect(-13,-28,26,6,BRICK))
def vase(x,y,s=1,c=STEEL):return at(x,y,s,at(0,-26,.8,bouquet(0,0,1))+path('M-13 -40 Q-20 -14 -12 0 H12 Q20 -14 13 -40Z',c)+path('M-9 -34 Q-13 -16 -8 -5',stroke=lite(c,.5),w=3))
def book(x,y,s=1,c=BRICK):return at(x,y,s,oval(0,8,52,4,'#15181a',.16)+poly(c,(-52,6),(0,10),(52,6),(48,-10),(0,-5),(-48,-10))+path('M-46 3 L-43 -13 Q-20 -17 0 -8 Q20 -17 43 -13 L46 3 Q22 -2 0 7 Q-22 -2 -46 3Z','#f6f0e2')+path('M0 -8 V7',stroke=mix(CHALK,.35),w=1.6)+''.join(line(STEEL,1.6,(-37+i,-9+i*3.4),(-9,-7+i*3.6)) for i in range(3))+''.join(line(STEEL,1.6,(9,-7+i*3.6),(37-i,-9+i*3.4)) for i in range(3)))
def books(x,y,s=1,c=(NAVY,BRICK,MOSS,GOLD),k=4):return at(x,y,s,oval(0,1,40,4,'#15181a',.18)+''.join(rect(-36+(i*13)%9,-14*(i+1),68-(i*7)%12,13,c[i%len(c)],2)+rect(-36+(i*13)%9+58-(i*7)%12,-14*(i+1)+2,9,9,CHALK)+rect(-30+(i*13)%9,-14*(i+1)+5,24,2.4,lite(c[i%len(c)],.5)) for i in range(k)))
def paper(x,y,s=1,t=0,c=CHALK,k=4):return at(x,y,s,poly('#15181a',(-22,3),(26,3),(31,-31),(-17,-31),o=.14)+poly(c,(-25,0),(23,0),(28,-34),(-20,-34))+''.join(line(STEEL,1.8,(-17+i*-.9,-28+i*6),(18-(i%3)*7-i*.9,-28+i*6)) for i in range(k)),t)
def pens(x,y,s=1):return at(x,y,s,line(BRICK,4,(-5,-20),(-10,-48))+line(NAVY,4,(0,-20),(2,-52))+line(GOLD,4,(5,-20),(11,-46))+poly(SKIN['a'],(-12,-46),(-8,-47),(-11,-53))+path('M-12 -28 H12 L10 0 H-10Z',SLATE)+rect(-9,-26,3,22,lite(SLATE,.3)))
def box(x,y,s=1,w=90,h=64,c='#b58d63',t='',open_=False):return at(x,y,s,oval(0,1,w/2+6,5,'#15181a',.2)+rect(-w/2,-h,w,h,c)+rect(w/2-w*.22,-h,w*.22,h,'#15181a',0,.1)+(poly(mix(c,.12),(-w/2,-h),(-w/2-22,-h-18),(-6,-h-14),(0,-h))+poly(mix(c,.05),(w/2,-h),(w/2+22,-h-18),(6,-h-14),(0,-h)) if open_ else rect(-8,-h,16,h*.36,lite(c,.35),0,.8)+line(mix(c,.3),1.6,(-w/2,-h+2),(w/2,-h+2)))+(word(0,-h*.32,t,15,mix(c,.6)) if t else path(f'M{-w/2+10} -14 v-14 m-4 5 l4 -5 l4 5 M{-w/2+24} -14 v-14 m-4 5 l4 -5 l4 5',stroke=mix(c,.5),w=1.8)))
def suitcase(x,y,s=1,c=BRICK):return at(x,y,s,oval(0,4,36,5,'#15181a',.22)+path('M-12 -92 V-124 H12 V-92',stroke=GREY,w=4)+rect(-31,-94,62,92,c,8)+''.join(rect(-22+i*13,-86,4,76,mix(c,.2),2) for i in range(4))+rect(-31,-94,8,92,lite(c,.2),4,.5)+oval(-22,1,5,None,INK)+oval(22,1,5,None,INK)+rect(-14,-60,18,12,CHALK,2))
def backpack(x,y,s=1,c=MOSS):return at(x,y,s,oval(0,1,32,5,'#15181a',.2)+path('M-10 -72 q10 -14 20 0',stroke=mix(c,.4),w=5)+path('M-30 0 V-46 Q-30 -74 0 -74 Q30 -74 30 -46 V0 Q0 5 -30 0Z',c)+path('M-22 -4 V-30 H22 V-4Z',mix(c,.16))+path('M-22 -30 H22 M-26 -46 Q0 -38 26 -46',stroke=mix(c,.45),w=2)+rect(-4,-34,8,9,GOLD,2)+rect(-34,-34,8,28,mix(c,.25),3)+rect(26,-34,8,28,mix(c,.25),3))
def bag(x,y,s=1,c=COPPER):return at(x,y,s,path('M-18 6 Q0 -46 18 6',stroke=mix(c,.42),w=6)+path('M-34 0 H34 L40 72 H-40Z',c)+path('M-34 0 H34 L35 9 H-35Z',mix(c,.2))+path('M14 9 L20 72 H40 L35 9Z','#15181a',o=.1)+rect(-13,30,26,15,lite(c,.2),2)+oval(-18,5,2.4,None,GOLD)+oval(18,5,2.4,None,GOLD))
def paperbag(x,y,s=1,o=''):return at(x,y,s,oval(0,1,34,5,'#15181a',.2)+at(0,-60,1,o or line('#c99a5c',13,(-14,6),(-24,-28))+line('#dcb27a',3,(-19,-6),(-15,-10))+path('M10 6 q-10 -34 4 -44 q12 16 4 44Z',MOSS)+round_(RED,-1,-3,11))+path('M-32 0 L-35 -62 l9 5 l9 -5 l9 5 l9 -5 l9 5 l9 -5 l9 5 l7 -5 L32 0Z','#b99467')+path('M12 -58 L16 0 H32 L35 -62 L28 -57Z','#15181a',o=.12)+path('M-20 -40 L-18 -10',stroke=lite('#b99467',.3),w=2))
def basket(x,y,s=1,o='',c='#a67c4c'):return at(x,y,s,oval(0,1,48,6,'#15181a',.2)+path('M-40 -34 Q0 -104 40 -34',stroke=mix(c,.15),w=7)+at(0,-34,1,o)+path('M-48 -40 H48 L38 0 H-38Z',c)+''.join(path(f'M{-45+j*2.4} {-33+j*9} '+' '.join('q5 -4 10 0 q5 4 10 0' for _ in range(4))+f' h{8-j*4}',stroke=mix(c,.28),w=2) for j in range(4))+rect(-50,-43,100,7,lite(c,.16),3))
def stroller(x,y,s=1,c=NAVY,left=False):return at(x,y,f'{-s if left else s:.2f} {s:.2f}',oval(0,1,70,6,'#15181a',.2)+path('M-34 -26 L14 -62 M30 -26 L-16 -62 M-38 -62 L-74 -112 H-90',stroke=INK,w=6)+path('M-44 -66 H50 Q48 -40 20 -40 H-20 Q-40 -42 -44 -66Z',c)+path('M50 -66 Q52 -122 -2 -122 L0 -66Z',lite(c,.12))+path('M24 -67 Q24 -104 -1 -121 M39 -67 Q42 -100 14 -120',stroke=mix(c,.2),w=2.4)+path('M-44 -66 H50',stroke=lite(c,.4),w=5)+''.join(ring(a,-17,16,5,INK)+oval(a,-17,4,None,GREY) for a in(-36,34)))
def baby(x,y,s=1,c=STEEL):return at(x,y,s,path('M-36 -4 Q-44 -34 -8 -34 Q34 -36 38 -14 Q40 2 0 4 Q-30 6 -36 -4Z',c)+path('M-10 -32 Q0 -14 -8 3 M10 -34 Q20 -16 14 2',stroke=mix(c,.2),w=2)+oval(-28,-22,16,15,SKIN['e'])+path('M-42 -26 Q-40 -40 -26 -38 Q-34 -34 -36 -26Z',HAIR['blond'])+path('M-34 -20 q3 2 5 0 M-25 -20 q3 2 5 0',stroke=INK,w=1.6)+path('M-30 -13 q3 2 6 0',stroke='#8a4436',w=1.6)+oval(-36,-15,3,2,'#d9826d',.4)+oval(-20,-15,3,2,'#d9826d',.4))
def ball(x,y,r,c=CHALK,k=INK):return oval(x,y+r,r*.9,r*.16,'#15181a',.18)+oval(x,y,r,None,c)+poly(k,*[(x+r*.34*cos(a*2*pi/5-pi/2),y+r*.34*sin(a*2*pi/5-pi/2)) for a in range(5)])+''.join(line(k,r*.07,(x+r*.34*cos(a*2*pi/5-pi/2),y+r*.34*sin(a*2*pi/5-pi/2)),(x+r*.7*cos(a*2*pi/5-pi/2),y+r*.7*sin(a*2*pi/5-pi/2)))+oval(x+r*.8*cos(a*2*pi/5-pi/2),y+r*.8*sin(a*2*pi/5-pi/2),r*.17,None,k) for a in range(5))+oval(x-r*.3,y-r*.5,r*.22,r*.14,'#fff',.5)
def beachball(x,y,r):return oval(x,y+r,r*.9,r*.16,'#15181a',.18)+oval(x,y,r,None,CHALK)+path(f'M{x} {y-r} Q{x-r*1.1} {y} {x} {y+r} Q{x-r*.3} {y} {x} {y-r}Z',BRICK)+path(f'M{x} {y-r} Q{x+r*.5} {y} {x} {y+r} Q{x+r*1.3} {y} {x} {y-r}Z',STEEL)+oval(x,y-r*.92,r*.16,r*.09,GOLD)
def guitar(x,y,s=1,t=0):return at(x,y,s,path('M0 0 Q-30 2 -30 -26 Q-30 -44 -18 -50 Q-26 -58 -22 -72 Q-16 -86 0 -86 Q16 -86 22 -72 Q26 -58 18 -50 Q30 -44 30 -26 Q30 2 0 0Z','#b8743c','#5b3420',2)+oval(0,-54,10,None,'#3a231a')+rect(-10,-26,20,6,'#3a231a')+rect(-5,-166,10,112,'#4a2f22')+rect(-8,-188,16,26,'#3a231a',2)+''.join(line('#d9d2c1',.9,(-3+i*2,-24),(-3+i*2,-182)) for i in range(4))+''.join(line(GREY,1.2,(-5,-70-i*13),(5,-70-i*13)) for i in range(7)),t)
def piano(x,y,s=1,c='#4a3328'):return at(x,y,s,oval(0,1,128,8,'#15181a',.2)+rect(-116,-176,232,176,c,3)+rect(-122,-184,244,12,lite(c,.12),3)+rect(-104,-164,208,44,mix(c,.2))+rect(-122,-96,244,12,lite(c,.1))+rect(-112,-84,224,12,CHALK)+''.join(rect(-112+i*14,-84,1,12,INK) for i in range(17))+''.join(rect(-104+i*14,-84,7,7,INK) for i in range(16) if i%7 not in(2,6))+rect(-104,-60,208,56,mix(c,.14))+rect(-34,-150,30,38,CHALK)+rect(-2,-150,30,38,CHALK)+''.join(line(INK,1.1,(-30,-142+i*7),(-8,-142+i*7))+line(INK,1.1,(2,-142+i*7),(24,-142+i*7)) for i in range(4))+rect(-10,-10,6,8,GOLD)+rect(4,-10,6,8,GOLD))
def note(x,y,s=1,c=INK):return at(x,y,s,oval(-5,0,7,5,c)+line(c,2.6,(1.4,-1),(1.4,-32))+path('M1.4 -32 q12 4 11 16',stroke=c,w=3.4))
def easel(x,y,s=1,o=''):return at(x,y,s,oval(0,1,56,6,'#15181a',.2)+line(DARKWOOD,7,(-10,-170),(-46,0))+line(DARKWOOD,7,(10,-170),(46,0))+line(DARKWOOD,6,(0,-170),(0,-18))+rect(-50,-150,100,82,CHALK)+rect(-50,-150,100,82,'none')+at(-50,-150,1,o)+rect(-58,-68,116,8,WOOD))
def trophy(x,y,s=1,c=GOLD):return at(x,y,s,oval(0,1,22,4,'#15181a',.2)+rect(-18,-12,36,12,DARKWOOD,2)+rect(-4,-28,8,18,c)+path('M-20 -72 H20 Q20 -28 0 -28 Q-20 -28 -20 -72Z',c)+path('M-20 -66 q-16 0 -12 14 q3 10 16 10 M20 -66 q16 0 12 14 q-3 10 -16 10',stroke=c,w=4)+path('M-13 -66 Q-13 -44 -6 -36',stroke=lite(c,.5),w=4))
def cat(x,y,s=1,c='#b8743c',left=False):return at(x,y,f'{-s if left else s:.2f} {s:.2f}',oval(4,1,36,5,'#15181a',.2)+path('M26 -8 Q56 -10 48 -44 Q46 -54 40 -46 Q44 -24 22 -20Z',c)+path('M-22 0 Q-26 -46 0 -54 Q30 -46 28 0Z',c)+path('M-12 0 Q-14 -30 0 -40 Q8 -26 4 0Z',lite(c,.5))+path('M-26 -58 L-24 -84 L-12 -76 H4 L16 -84 L18 -58 Q14 -42 -4 -42 Q-22 -42 -26 -58Z',c)+poly('#d9a08a',(-22,-76),(-21,-68),(-15,-73))+poly('#d9a08a',(14,-76),(13,-68),(7,-73))+oval(-12,-61,2.6,3.4,INK)+oval(4,-61,2.6,3.4,INK)+path('M-6 -55 h5 l-2.5 3Z','#8a4436')+path('M-3.5 -52 q-4 5 -8 1 M-3.5 -52 q4 5 8 1',stroke=mix(c,.5),w=1.4)+path('M-20 -54 l-14 -3 M-20 -51 l-13 3 M13 -54 l14 -3 M13 -51 l13 3',stroke=CHALK,w=1.1)+path('M14 -40 q8 4 12 14 M18 -26 q6 4 8 10 M-10 -78 l2 8 M-4 -78 v8',stroke=mix(c,.35),w=3))
def dog(x,y,s=1,c='#8a5f3c',left=False,sit=False):
    d=mix(c,.3)
    return at(x,y,f'{-s if left else s:.2f} {s:.2f}',oval(4,1,58,6,'#15181a',.2)+path('M-48 -58 Q-74 -72 -70 -92',stroke=c,w=9)+rect(-46,-40,13,40,d,5)+rect(24,-40,13,40,d,5)+path('M-54 -46 Q-54 -76 -20 -72 L22 -74 Q48 -74 46 -46 Q40 -28 0 -30 Q-46 -26 -54 -46Z',c)+path('M-28 -34 Q4 -26 34 -38 Q20 -28 0 -28Z',lite(c,.45))+rect(-38,-42,14,42,c,5)+rect(30,-42,14,42,c,5)+path('M26 -62 Q22 -108 50 -108 Q66 -108 70 -94 L88 -86 Q92 -74 78 -72 Q62 -66 56 -54Z',c)+path('M42 -106 Q26 -106 28 -76 Q36 -68 44 -82Z',d)+oval(62,-94,2.6,3,INK)+oval(87,-83,5,4,INK)+path('M84 -74 q-8 2 -14 -2',stroke=mix(c,.55),w=1.6)+path('M30 -64 Q44 -52 58 -60',stroke=BRICK,w=6)+oval(45,-54,4,None,GOLD))
def elephant(x,y,s=1,c='#8d9698'):return at(x,y,s,oval(0,2,120,10,'#15181a',.2)+path('M-104 -100 q-16 20 -10 44',stroke=mix(c,.2),w=6)+''.join(rect(a,-60,30,60,mix(c,.16),6) for a in(-64,24))+path('M-106 -84 Q-104 -158 -30 -158 Q60 -160 66 -90 Q66 -46 20 -44 H-70 Q-104 -46 -106 -84Z',c)+''.join(rect(a,-64,32,64,c,6)+''.join(oval(a+7+i*9,-3,4,3,CHALK) for i in range(3)) for a in(-94,-4))+path('M40 -130 Q50 -176 92 -166 Q124 -156 120 -118 Q120 -90 128 -58 Q132 -34 148 -38 Q152 -24 134 -20 Q110 -18 106 -52 Q102 -78 88 -84 Q54 -84 40 -130Z',c)+path('M44 -146 Q20 -176 8 -138 Q2 -90 40 -84 Q64 -92 62 -128Z',mix(c,.12),mix(c,.3),2)+oval(94,-128,3.4,None,INK)+path('M92 -90 q14 14 28 8',stroke='#f1ead8',w=8)+path('M114 -76 h10 M112 -64 h12 M114 -52 h12',stroke=mix(c,.25),w=2))
def giraffe(x,y,s=1,c='#d3a552'):
    d='#8a5a30';return at(x,y,s,oval(0,2,64,7,'#15181a',.2)+''.join(rect(a,-96,11,96,mix(c,.18),4) for a in(-38,22))+path('M-52 -120 Q-50 -146 -10 -144 L26 -152 L48 -262 L70 -258 L58 -130 Q54 -88 20 -90 H-30 Q-54 -92 -52 -120Z',c)+''.join(rect(a,-100,12,100,c,4)+rect(a,-8,12,8,d) for a in(-48,34))+path('M44 -262 Q46 -284 66 -280 L94 -266 Q98 -254 84 -252 L58 -250Z',c)+line(d,4,(56,-280),(54,-294))+line(d,4,(64,-280),(66,-293))+oval(54,-296,4,None,d)+oval(67,-295,4,None,d)+oval(70,-270,2.6,None,INK)+path('M46 -274 l-14 -4 l8 12Z',mix(c,.2))+''.join(poly(d,(a,b),(a+13,b-3),(a+15,b+9),(a+3,b+12),o=.85) for a,b in((-40,-132),(-20,-136),(-32,-114),(-8,-118),(12,-138),(16,-112),(34,-126),(38,-150),(42,-172),(46,-196),(50,-218),(53,-240))))
def robot(x,y,s=1,c=STEEL):return at(x,y,s,oval(0,2,52,6,'#15181a',.2)+rect(-26,-34,18,34,mix(c,.3),4)+rect(8,-34,18,34,mix(c,.3),4)+rect(-62,-108,20,60,mix(c,.18),9)+rect(42,-108,20,60,mix(c,.18),9)+rect(-42,-118,84,88,c,12)+rect(-28,-104,56,40,mix(c,.45),6)+path('M-20 -84 h8 l5 -12 l7 22 l6 -14 l3 4 h10',stroke='#9fd0b0',w=2.6)+''.join(oval(-16+i*16,-50,4.4,None,q) for i,q in enumerate((BRICK,GOLD,MOSS)))+rect(-8,-130,16,14,SLATE)+rect(-38,-186,76,58,lite(c,.12),14)+rect(-28,-174,56,32,INK,10)+oval(-12,-158,6,None,'#9fd6c8')+oval(12,-158,6,None,'#9fd6c8')+line(SLATE,4,(0,-186),(0,-202))+oval(0,-206,6,None,BRICK))
def calendar(x,y,s=1,c=BRICK,mark=(2,3)):return at(x,y,s,rect(-36,-76,76,78,'#15181a',4,.15)+rect(-38,-78,76,78,CHALK,4)+rect(-38,-78,76,20,c,4)+rect(-38,-64,76,6,c)+rect(-24,-86,5,16,INK,2)+rect(19,-86,5,16,INK,2)+''.join(rect(-31+a*13,-51+b*12,9,8,(c if (b,a)==mark else mix(CHALK,.16))) for a in range(5) for b in range(4)))
def euro(x,y,s=1,v='50',c='#c48b4a',t=0):return at(x,y,s,rect(-34,-36,68,36,c,2)+rect(-30,-32,60,28,lite(c,.35),1)+rect(-8,-30,16,24,lite(c,.12))+path('M-6 -6 V-22 Q0 -30 6 -22 V-6',stroke=mix(c,.25),w=2)+word(-20,-14,v,13,mix(c,.5))+oval(21,-18,5,None,mix(c,.18)),t)
def coins(x,y,s=1):return at(x,y,s,''.join(oval(a,b,11,4.4,mix(GOLD,.25))+oval(a,b-2.6,11,4.4,GOLD)+oval(a,b-2.8,7,2.6,lite(GOLD,.3)) for a,b in((-14,0),(-14,-5),(-14,-10),(12,0),(12,-5),(0,5))))
def phone(x,y,s=1,o='',t=0):return at(x,y,s,rect(-12,-24,24,46,INK,5)+rect(-9.6,-20,19.2,38,'#c9d6d4',2)+(o or rect(-7,-16,14,8,COPPER)+''.join(line(STEEL,1.6,(-6,-3+i*5),(6-i*2,-3+i*5)) for i in range(4)))+poly('#fff',(-9,18),(-1,-20),(4,-20),(-4,18),o=.2),t)
def tablet(x,y,s=1,o='',t=0):return at(x,y,s,rect(-34,-24,68,48,INK,5)+rect(-30,-20,60,40,'#c9d6d4',1)+(o or rect(-24,-14,24,16,COPPER)+''.join(line(STEEL,2,(6,-12+i*7),(23-i*3,-12+i*7)) for i in range(4))+oval(-12,12,4,None,BRICK))+poly('#fff',(-28,20),(-8,-20),(4,-20),(-14,20),o=.16),t)
def paperw(x,y,s=1,t=0,o='',c=CHALK):return at(x,y,s,rect(-22,-30,44,60,c)+rect(-22,-30,44,60,'#15181a',0,.0)+(o or rect(-16,-23,20,4,NAVY)+''.join(line(STEEL,1.8,(-16,-12+i*7),(15-(i%3)*6,-12+i*7)) for i in range(5))),t)
def mapw(x,y,s=1,t=0):return at(x,y,s,poly('#e4dcc4',(-52,-28),(-18,-34),(16,-28),(52,-34),(52,28),(16,34),(-18,28),(-52,34))+poly('#15181a',(-18,-34),(16,-28),(16,34),(-18,28),o=.07)+path('M-46 10 Q-20 -14 0 2 T46 -12',stroke=STEEL,w=5)+path('M-40 -16 L-10 14 L30 18 M4 -28 L12 30',stroke=GOLD,w=2.4)+path('M-30 -8 Q-10 -26 18 -10 T40 14',stroke=BRICK,w=2.6,more=' stroke-dasharray="5 6"')+path('M40 14 q-8 -12 0 -18 q8 6 0 18Z',BRICK)+poly(MOSS,(-40,20),(-24,14),(-22,26),(-38,30),o=.6),t)
def key(x,y,s=1,t=0):return at(x,y,s,ring(0,0,9,4.4,GOLD)+line(GOLD,4.4,(9,0),(36,0))+line(GOLD,4,(28,0),(28,8))+line(GOLD,4,(35,0),(35,9)),t)
def card(x,y,s=1,c=NAVY,t=0):return at(x,y,s,rect(-25,-16,50,32,c,4)+rect(-25,-9,50,6,INK)+rect(-19,3,11,8,GOLD,1.5)+line(CHALK,2,(0,7),(17,7)),t)
def terminal(x,y,s=1):return at(x,y,s,rect(-16,-52,32,52,SLATE,5)+rect(-12,-47,24,16,'#c9d6d4',2)+''.join(rect(-11+a*8,-26+b*7,6,5,(CHALK,CHALK,GOLD)[a]) for a in range(3) for b in range(3))+rect(-13,-62,26,12,CHALK))
def till(x,y,s=1):return at(x,y,s,oval(0,1,48,5,'#15181a',.2)+rect(-44,-30,88,30,SLATE,4)+rect(-36,-22,72,14,mix(SLATE,.25),2)+oval(0,-15,4,None,GOLD)+poly(GREY,(-34,-30),(34,-30),(26,-54),(-26,-54))+''.join(rect(-22+a*12,-50+b*7,9,5,CHALK) for a in range(4) for b in range(3))+rect(-2,-86,42,28,INK,3)+rect(2,-82,34,20,'#b9d0c0')+word(19,-67,'9,80',13,INK)+rect(16,-58,6,8,INK)+rect(-30,-68,18,16,CHALK))
def recycle(x,y,s=1,c=MOSS,t=''):return at(x,y,s,oval(0,2,34,5,'#15181a',.2)+path('M-30 -84 H30 L25 0 H-25Z',c)+path('M10 -84 L8 0 H25 L30 -84Z','#15181a',o=.12)+rect(-34,-94,68,13,mix(c,.22),4)+(word(0,-34,t,14) if t else path('M-10 -38 l10 -16 l10 16 M-14 -30 h28',stroke=CHALK,w=3.4))+oval(-20,-2,5,None,INK)+oval(20,-2,5,None,INK))
def wateringcan(x,y,s=1,c=STEEL):return at(x,y,s,oval(0,1,28,4,'#15181a',.2)+path('M-18 -36 H18 V0 H-18Z',c)+path('M18 -10 L46 -40 l5 4 M42 -46 l12 14',stroke=mix(c,.15),w=6)+path('M-18 -30 Q-44 -34 -34 -10 L-18 -6 M-14 -36 Q0 -58 14 -36',stroke=mix(c,.3),w=5)+rect(-14,-32,4,28,lite(c,.35)))
def crate(x,y,s=1,o='',w=100):return at(x,y,s,oval(0,1,w/2+4,5,'#15181a',.2)+at(0,-34,1,o)+rect(-w/2,-36,w,36,WOOD)+rect(-w/2,-36,w,10,lite(WOOD,.12))+rect(-w/2,-22,w,9,lite(WOOD,.05))+rect(-w/2,-26,w,3,mix(WOOD,.45))+rect(-w/2,-12,w,3,mix(WOOD,.45))+rect(-w/2,-36,6,36,mix(WOOD,.2))+rect(w/2-6,-36,6,36,mix(WOOD,.2)))
def tomatoes(k=4,r=11):return ''.join(round_('#b5402f',-r*(k-1)*.95+i*r*1.95,-r*.4,r) for i in range(k))+''.join(round_('#bf4a35',-r*(k-2)*.95+i*r*1.95,-r*1.6,r) for i in range(k-1))
def carrots(k=6):return ''.join(path(f'M{-36+i*14} -2 l11 0 l-3 -26 q-3 -3 -6 0Z','#cf7a2c')+path(f'M{-31+i*14} -28 q-6 -10 -8 -16 M{-31+i*14} -28 v-18 M{-31+i*14} -28 q6 -10 8 -15',stroke=MOSS,w=2.6)+path(f'M{-34+i*14} -12 h5 M{-31+i*14} -20 h4',stroke='#a85f20',w=1.2) for i in range(k))
def pepper(x,y,c):return path(f'M{x-13} {y-8} q6 -7 13 -2 q7 -5 13 2 q5 22 -8 32 q-5 3 -10 0 q-13 -10 -8 -32Z',c)+path(f'M{x} {y-8} q3 16 -1 30 M{x-9} {y-2} q-2 12 3 20',stroke=mix(c,.25),w=1.6)+oval(x-7,y,2.4,4,lite(c,.55))+line('#4b5a3a',4,(x,y-10),(x+3,y-18))
def pot(x,y,s=1,c='#6a7070',steam=True):return at(x,y,s,(path('M-20 -84 q-10 -16 2 -30 M4 -84 q-10 -16 2 -30 M26 -84 q-10 -16 2 -30',stroke=CHALK,w=4,o=.6) if steam else '')+rect(-52,-62,104,62,c,5)+rect(-46,-56,10,50,lite(c,.3),4,.6)+rect(-58,-72,116,11,INK,4)+rect(-8,-81,16,10,INK,3)+rect(-68,-48,16,9,INK,3)+rect(52,-48,16,9,INK,3))
def pan(x,y,s=1,o=''):return at(x,y,s,line(INK,9,(44,-8),(98,-14))+path('M-48 -12 H48 Q44 2 28 2 H-28 Q-44 2 -48 -12Z',INK)+oval(0,-12,48,6,'#3c4245')+(o or ''.join(oval(a,b,6,3,c) for a,b,c in((-24,-13,'#a5673a'),(-8,-15,'#b8743c'),(10,-12,'#a5673a'),(24,-14,MOSS)))))
def weights(x,y,s=1,t=0):return at(x,y,s,rect(-26,-4,52,8,GREY,2)+rect(-40,-16,9,32,INK,3)+rect(-31,-12,7,24,SLATE,3)+rect(31,-16,9,32,INK,3)+rect(24,-12,7,24,SLATE,3),t)
def mat(x,y,w,c=TEAL):return poly(mix(c,.3),(x-w/2,y+5),(x+w/2,y+5),(x+w/2-30,y-24),(x-w/2+30,y-24))+poly(c,(x-w/2,y),(x+w/2,y),(x+w/2-30,y-26),(x-w/2+30,y-26))+line(lite(c,.3),2,(x-w/2+24,y-5),(x+w/2-24,y-5))
def goal(x,y,w=210,h=120):return ''.join(line('#dfe3dc',1.2,(x-w/2+a,y),(x-w/2+a,y-h),o=.7) for a in range(12,w,14))+''.join(line('#dfe3dc',1.2,(x-w/2,y-b),(x+w/2,y-b),o=.7) for b in range(10,h,14))+path(f'M{x-w/2} {y} V{y-h} H{x+w/2} V{y}',stroke=CHALK,w=8)
def sand(x,y,s=1):return at(x,y,s,oval(0,0,60,8,mix(SAND,.15))+path('M-44 0 V-34 h8 v7 h8 v-7 h8 v34 M20 0 V-34 h8 v7 h8 v-7 h8 V0Z M-20 0 V-54 h9 v8 h9 v-8 h9 v8 h9 v-8 h9 V0Z M-44 0 V-34 h8 v7 h8 v-7 h8 V0Z',mix(SAND,.05),mix(SAND,.3),1.4)+path('M-6 0 v-14 q6 -8 12 0 V0Z',mix(SAND,.4))+line(DARKWOOD,2.4,(0,-54),(0,-84))+poly(BRICK,(0,-84),(22,-77),(0,-70)))
def split(a,b,seam='#23282b'):
    """Two opinions: the left half of the picture and the right half."""
    return clipped('<path d="M0 0H466L434 600H0Z"/>',a)+clipped('<path d="M466 0H900V600H434Z"/>',b)+line(seam,9,(466,-5),(434,605),cap='butt')+line(CHALK,2,(466,-5),(434,605),cap='butt')
def speech(x,y,w=70,h=44,c=CHALK,left=True,o=''):
    k=-1 if left else 1;return path(f'M{x-w/2} {y-h} H{x+w/2} V{y} H{x-k*4} L{x+k*w*.34} {y+16} L{x+k*w*.08} {y} H{x-w/2}Z',c,mix(c,.35),2)+(o or ''.join(oval(x-14+i*14,y-h/2,4,None,SLATE) for i in range(3)))
def finish(o,warm=True):
    """Light from the upper left and a slightly darker lower right corner."""
    return o+(fade(0,0,1,1,(0,'#ffefcc',.16),(.5,'#ffefcc',0),(1,'#15181a',.2)) if warm else '')
def picture(o,warm=True):return '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 600" fill="none" stroke-linecap="round" stroke-linejoin="round">'+finish(o,warm)+'</svg>'
