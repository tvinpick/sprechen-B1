"""Draws the pictures for the task "describe the picture": study/scenes/ID.svg. Everything here is our own drawing.

  python3 tools/scenes.py [ID ...]
Every detail named in study/scenes.txt has to be visible: who stands left and right, what they hold and do."""
from pathlib import Path
from math import hypot,sqrt
import re,sys
INK,CHALK,STEEL,SAND,COPPER,BRICK,MOSS,NAVY,SLATE,GREY='#23282b','#ece6d8','#768d97','#c6b591','#bf7a45','#96493a','#717c55','#33495c','#4a565d','#9aa09c'
SKIN=dict(a='#e8bb97',b='#d39d73',c='#a86f4a',d='#7b4c33');HAIR=dict(black='#26211f',brown='#54382a',red='#97502c',blond='#c39a58',grey='#a5a49c')
def mix(c,k,to='#15181a'):
    a,b=([int(x[i:i+2],16) for i in (1,3,5)] for x in (c,to));return '#'+''.join(f'{round(p+(q-p)*k):02x}' for p,q in zip(a,b))
def n(v):return f'{v:.1f}'.rstrip('0').rstrip('.')
def path(d,fill='none',stroke=None,w=0,cap='round',o=1,more=''):
    d=re.sub(r'-?\d+\.\d+',lambda m:n(float(m[0])),d)
    return f'<path d="{d}" fill="{fill}"'+(f' stroke="{stroke}" stroke-width="{n(w)}" stroke-linecap="{cap}" stroke-linejoin="round"' if stroke else '')+(f' opacity="{o}"' if o!=1 else '')+more+'/>'
def pts(*p,close=False):return 'M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in p)+('Z' if close else '')
def poly(fill,*p,o=1):return path(pts(*p,close=True),fill,o=o)
def line(color,w,*p,cap='round'):return path(pts(*p),'none',color,w,cap)
def rect(x,y,w,h,fill,r=0,o=1):return f'<rect x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" fill="{fill}"'+(f' rx="{n(r)}"' if r else '')+(f' opacity="{o}"' if o!=1 else '')+'/>'
def oval(x,y,rx,ry=None,fill=INK,o=1):return f'<ellipse cx="{n(x)}" cy="{n(y)}" rx="{n(rx)}" ry="{n(ry or rx)}" fill="{fill}"'+(f' opacity="{o}"' if o!=1 else '')+'/>'
def word(x,y,t,size,fill=CHALK,anchor='middle'):return f'<text x="{n(x)}" y="{n(y)}" font-family="Arial Narrow,Roboto Condensed,sans-serif" font-weight="700" font-size="{size}" fill="{fill}" text-anchor="{anchor}">{t}</text>'
def joint(a,b,l1,l2,bend,out=0):
    """Elbow or knee between two points; the far point comes closer when it is out of reach.
    Without a bend the elbow hangs down and a little outwards; 0 is a straight leg."""
    dx,dy=b[0]-a[0],b[1]-a[1];d=hypot(dx,dy) or 1;m=(l1+l2)*.995
    if d>m:b=(a[0]+dx*m/d,a[1]+dy*m/d);dx,dy=b[0]-a[0],b[1]-a[1];d=m
    d=max(d,abs(l1-l2)+1);k=(l1*l1-l2*l2+d*d)/(2*d);h=sqrt(max(0,l1*l1-k*k))
    two=[(a[0]+dx*k/d-dy*h/d*g,a[1]+dy*k/d+dx*h/d*g) for g in(1,-1)]
    if bend is None:return max(two,key=lambda p:p[1]+(p[0]-a[0])*out*.7),b
    return ((two[0][0]+two[1][0])/2,(two[0][1]+two[1][1])/2) if not bend else two[0 if bend>0 else 1],b
clip=[0]
def head(x,y,s,skin,hair,d=0,mood='calm',tilt=0,extra=''):
    """x,y is the middle of the head; d from -1 (looks left) to 1 (looks right)."""
    sk=SKIN[skin];style,color=hair;h=HAIR[color];dk=mix(sk,.28);f=d*6;back=-1 if d>=0 else 1
    P=lambda t,**k:path(t,**k)
    o=''
    if style in('bob','long'):
        e=24 if style=='bob' else 50
        o+=P(f'M-27 -4 C-30 -38 30 -38 27 -4 L{27+(3 if style=="long" else 1)} {e-6} Q26 {e} 18 {e} L-18 {e} Q-26 {e} -28 {e-6}Z',fill=mix(h,.18))
    if style=='bun':o+=oval(back*13,-31,11,10,h)
    if style=='tail':o+=P(f'M{back*14} -16 Q{back*40} -14 {back*34} 22 Q{back*28} 30 {back*25} 20 Q{back*28} -2 {back*14} -2Z',fill=mix(h,.15))
    if style=='curly':o+=''.join(oval(a,b,12,12,h) for a,b in((-18,-14),(-10,-25),(3,-29),(15,-23),(21,-11),(-22,-1),(23,2)))
    if abs(d)<.95:o+=oval(back*21.5,1,4.5,6.5,dk)
    o+=P('M-21.5 -8 C-22 -31 22 -31 21.5 -8 C21.5 9 13 26 0 26.5 C-13 26 -21.5 9 -21.5 -8Z',fill=sk)
    if style=='beard' or extra=='beard':o+=P(f'M-21.4 -3 C-21 14 -13 29 0 29.5 C13 29 21 14 21.4 -3 L17 4 C14 9 8 8 {f*.6} 7.5 C-8 8 -14 9 -17 4Z',fill=h)
    # Eyes, brows, nose, mouth
    for k in(-1,1):o+=oval(f+k*8.2,-3,1.7,2.2,'#2a2422')+P(f'M{f+k*8.2-4} {-10.5+(1.5 if mood=="ill" and k==-1 else 0)} L{f+k*8.2+4} {-10.5+(1.5 if mood=="ill" and k==1 else 0)}',stroke=mix(h,.1),w=2.2)
    o+=P(f'M{f+d*1.5} -2 L{f+(d or .6)*5} 6 L{f+d} 7',stroke=dk,w=1.8)
    m={'calm':(f'M{f-5} 14 Q{f} 16.5 {f+5.5} 13.5','none'),'laugh':(f'M{f-7.5} 11.5 Q{f} 14 {f+7.5} 11.5 Q{f+5} 20 {f} 20 Q{f-5} 20 {f-7.5} 11.5Z','#fff'),'smile':(f'M{f-7} 12.5 Q{f} 19 {f+7} 12.5','none'),'ill':(f'M{f-5} 16.5 Q{f} 12.5 {f+5} 16.5','none'),'talk':(f'M{f-4} 13 Q{f} 11.5 {f+4.5} 13 Q{f} 20 {f-4} 13Z','#6e332a')}[mood]
    o+=P(m[0],fill=m[1],stroke='#6e332a',w=1.8)
    # Hair in front
    if style in('short','beard'):o+=P(f'M-23.5 {1 if back<0 else -6} C-28 -36 28 -38 23.5 {1 if back>0 else -6} L20 -11 C{12+f} -19 {-8+f} -21 -20 -12Z',fill=h)
    if style in('bob','long','tail','bun'):o+=P(f'M-24 6 C-30 -38 30 -38 24 6 L20.5 -4 C19 -14 {10+f} -20 {f+back*6} -21 C{-8+f} -18 -18 -13 -20.5 -3Z',fill=h)
    if style=='curly':o+=''.join(oval(a,b,9,9,h) for a,b in((-14,-20),(-3,-24),(9,-22),(17,-15)))
    if style=='bald':o+=P('M-22 -2 L-22.5 -12 L-18 -8 L-19 2Z M22 -2 L22.5 -12 L18 -8 L19 2Z',fill=h)
    if extra=='glasses':o+=''.join(f'<circle cx="{n(f+k*8.4)}" cy="-2.5" r="6.4" fill="none" stroke="{INK}" stroke-width="1.8"/>' for k in(-1,1))+P(f'M{f-2} -3 L{f+2} -3',stroke=INK,w=1.8)
    return f'<g transform="translate({n(x)} {n(y)}) rotate({n(tilt)}) scale({n(s*100)}e-2)">{o}</g>'
def body(x,y,s=1,man=True,skin='a',hair=('short','brown'),top=NAVY,kind='shirt',legs=INK,L=None,R=None,lf=None,rf=None,lb=0,rb=0,le=None,re_=None,lean=0,d=0,mood='calm',tilt=0,extra='',short=False,shoes='#1b1f21',over='',held='',arms='lr',front='lr',sit=False,k=1,drop=0,slim=1):
    """x,y is the middle of the hips; L and R are the hands on the left and right of the picture, lf and rf the feet.
    le, re_, lb, rb say to which side elbows and knees bend. over lies on the chest, held is drawn before the front arms."""
    sk=SKIN[skin];dark=mix(top,.3);cut=mix(top,.45);w=(47 if man else 39)*s*slim;hip=(33 if man else 35)*s*slim;waist=(36 if man else 29)*s*slim;t=148*s*k
    N=(x+lean*s,y-t);sl,sr=(N[0]-w+9*s*slim,N[1]+15*s),(N[0]+w-9*s*slim,N[1]+15*s)
    if lf is None and not sit:lf=(x-20*s,y+190*s)
    if rf is None and not sit:rf=(x+20*s,y+190*s)
    o=''
    def arm(a,h,bend,out):
        e,h=joint(a,h,70*s*k,66*s*k,bend,out);aw=(25 if man else 21)*s*slim;cu=(h[0]+(e[0]-h[0])*.06,h[1]+(e[1]-h[1])*.06)
        a2=(a[0]+(e[0]-a[0])*.3,a[1]+(e[1]-a[1])*.3);c=line(dark,aw+3.5*s,a2,e,cu,cap='butt') if not short else line(mix(sk,.3),aw*.72+3*s,(a[0]+(e[0]-a[0])*.6,a[1]+(e[1]-a[1])*.6),e,h)+line(dark,aw+3.5*s,a2,(a[0]+(e[0]-a[0])*.8,a[1]+(e[1]-a[1])*.8),cap='butt')
        c=c if not short else line(mix(sk,.3),aw*.72+3*s,(a[0]+(e[0]-a[0])*.6,a[1]+(e[1]-a[1])*.6),e,h)+line(sk,aw*.72,(a[0]+(e[0]-a[0])*.6,a[1]+(e[1]-a[1])*.6),e,h)+line(dark,aw+3.5*s,a2,(a[0]+(e[0]-a[0])*.8,a[1]+(e[1]-a[1])*.8),cap='butt')
        c+=line(top,aw,a,(a[0]+(e[0]-a[0])*.72,a[1]+(e[1]-a[1])*.8),cap='butt')+oval(*a,aw/2,None,top) if short else line(top,aw,a,e,cu,cap='butt')+oval(*a,aw/2,None,top)
        ux,uy=(h[0]-e[0])/(66*s*k),(h[1]-e[1])/(66*s*k)
        return line(mix(sk,.22),(17 if man else 15)*s+2.4*s,(h[0]+ux*2*s,h[1]+uy*2*s),(h[0]+ux*8*s,h[1]+uy*8*s))+line(sk,(17 if man else 15)*s,h,(h[0]+ux*8*s,h[1]+uy*8*s))+c
    def leg(a,f,bend):
        kn,f=joint(a,f,97*s*k,95*s*k,bend);lw=(33 if man else 30)*s*slim;toe=1 if d>=0 else -1
        bare=kind=='dress';c=legs
        r=line(mix(c,.35),lw+3*s,a,kn)+line(mix(c,.35),lw*.82+3*s,kn,(f[0],f[1]-2*s),cap='butt') if not bare else ''
        return path(f'M{f[0]-toe*11*s:.1f} {f[1]-6*s:.1f} h{toe*18*s:.1f} q{toe*16*s:.1f} {2*s:.1f} {toe*17*s:.1f} {16*s:.1f} h{-toe*35*s:.1f}Z',shoes)+r+line(c,lw,a,kn)+oval(*kn,lw*.41,None,c)+line(c,lw*.82,kn,(f[0],f[1]-2*s),cap='butt')
    H={'l':(sl,L or (sl[0]-14*s,y+2*s),le,-1),'r':(sr,R or (sr[0]+14*s,y+2*s),re_,1)}
    for q in arms:
        if q not in front:o+=arm(*H[q])
    if lf:o+=leg((x-15*s,y),lf,lb)
    if rf:o+=leg((x+15*s,y),rf,rb)
    lo=y+(14 if kind!='coat' else 92)*s+drop*s;hw=hip if kind!='coat' else hip*1.18
    if kind=='dress':lo=y+78*s;hw=hip*1.5
    T=f'M{N[0]-11*s:.1f} {N[1]-1*s:.1f} C{N[0]-26*s:.1f} {N[1]+3*s:.1f} {N[0]-w:.1f} {N[1]+2*s:.1f} {N[0]-w:.1f} {N[1]+24*s:.1f} L{(N[0]+x)/2-waist:.1f} {y-55*s*k:.1f} L{x-hw:.1f} {lo:.1f} L{x+hw:.1f} {lo:.1f} L{(N[0]+x)/2+waist:.1f} {y-55*s*k:.1f} L{N[0]+w:.1f} {N[1]+24*s:.1f} C{N[0]+w:.1f} {N[1]+2*s:.1f} {N[0]+26*s:.1f} {N[1]+3*s:.1f} {N[0]+11*s:.1f} {N[1]-1*s:.1f}Z'
    clip[0]+=1;c=clip[0]
    o+=f'<clipPath id="c{c}"><path d="{re.sub(r"-?[0-9]+[.][0-9]+",lambda m:n(float(m[0])),T)}"/></clipPath>'+path(T,top)
    q=lambda a,b:(N[0]+a*s,N[1]+b*s);inner=poly(cut,(x+hw*.25,y-t-10),(x+w*1.6,y-t-10),(x+hw*1.8,lo+5),(x+hw*.55,lo+5),o=.28)
    if kind in('suit','coat'):
        sh=CHALK if kind=='suit' else STEEL
        inner+=poly(sh,q(-13,-4),q(13,-4),q(0,62))+(poly(BRICK,q(-4,4),q(4,4),q(6,46),q(0,56),q(-6,46)) if kind=='suit' and man else '')
        inner+=line(cut,2.4*s,q(-13,-3),q(0,62),(x,lo))+line(cut,2.4*s,q(13,-3),q(0,62))
    if kind=='shirt':inner+=line(cut,2*s,q(0,14),(x,lo))
    if kind=='jacket':inner+=line(cut,3*s,q(0,10),(x,lo))+rect(x-hip,lo-8*s,hip*2,8*s,cut)
    o+=f'<g clip-path="url(#c{c})">{inner}{over}</g>'
    hx,hy=N[0]+d*5*s+tilt*.35*s,N[1]-(43)*s
    o+=path(pts((N[0],N[1]+4*s),(hx,hy+8*s)),stroke=mix(sk,.16),w=19*s,cap='butt')+(poly(mix(sk,.16),q(-10,0),q(10,0),q(0,16)) if kind in('tee','shirt','dress') else '')
    if kind=='shirt':o+=poly(mix(top,.25,'#ffffff'),q(-12,-6),q(0,12),q(-14,17))+poly(mix(top,.25,'#ffffff'),q(12,-6),q(0,12),q(14,17))
    if kind=='jacket':o+=path(pts(q(-14,-4),q(0,8),q(14,-4)),stroke=cut,w=8*s)
    o+=head(hx,hy,s*(1 if k==1 else 1.0),skin,hair,d,mood,tilt,extra)+held
    for a in front:
        if a in arms:o+=arm(*H[a])
    return o
def child(x,y,s=.62,**k):return body(x,y,s,**{'k':.84,'slim':.8,**k})

# ---- Things and places
def window(x,y,w,h,sky='#a9c0c7',view=''):return rect(x-9,y-9,w+18,h+18,CHALK)+rect(x,y,w,h,sky)+view+rect(x+w/2-4,y,8,h,CHALK)+rect(x-16,y+h+9,w+32,11,mix(CHALK,.15))
def houses(x,y,sizes,colors):
    o=''
    for i,(w,h) in enumerate(sizes):
        c=colors[i%len(colors)];o+=poly(mix(BRICK,.25),(x-5,y-h),(x+w/2,y-h-w*.42),(x+w+5,y-h))+rect(x,y-h,w,h,c)
        for a in range(2,int(w)-20,34):
            for b in range(16,int(h)-34,46):o+=rect(x+a+10,y-h+b,17,25,mix(c,.55))
        x+=w
    return o
def tree(x,y,s=1):return rect(x-8*s,y-90*s,16*s,90*s,'#5b4534')+''.join(oval(x+a*s,y-b*s,r*s,None,c) for a,b,r,c in((-32,112,40,mix(MOSS,.22)),(30,108,42,mix(MOSS,.12)),(0,152,48,MOSS)))
def car(x,y,s=1,color=BRICK,left=False):
    k=-1 if left else 1;P=lambda *p:[(x+a*k*s,y+b*s) for a,b in p]
    return poly(color,*P((-125,-18),(-125,-62),(-88,-70),(-52,-112),(38,-112),(82,-70),(128,-56),(130,-18)))+poly('#a9c0c7',*P((-74,-70),(-46,-102),(-8,-102),(-8,-70)))+poly('#a9c0c7',*P((4,-70),(4,-102),(34,-102),(64,-70)))+rect(x-130*s,y-26*s,260*s,9*s,mix(color,.4))+''.join(oval(x+a*s*k,y-16*s,25*s,None,INK)+oval(x+a*s*k,y-16*s,11*s,None,GREY) for a in(-74,76))+oval(*P((122,-46))[0],7*s,None,'#f2dca0')
def plant(x,y,s=1):return ''.join(path(f'M{x} {y-40*s} Q{x+a*s} {y-b*s} {x+c*s} {y-d*s} Q{x+a*.4*s} {y-b*.7*s} {x} {y-40*s}Z',MOSS if i%2 else mix(MOSS,.25)) for i,(a,b,c,d) in enumerate(((-50,110,-52,140),(50,110,56,132),(-70,70,-74,84),(66,74,76,88),(-8,130,4,172))))+poly(COPPER,(x-26*s,y-46*s),(x+26*s,y-46*s),(x+19*s,y),(x-19*s,y))
def shelf(x,y,w,rows,seed=3,h=54,colors=(BRICK,STEEL,CHALK,MOSS,NAVY,COPPER),box=False,wood='#7a5a41'):
    o=''
    for r in range(rows):
        a=x+8;b=y+r*(h+12);o+=rect(x,b,w,h+12,mix(wood,.45))
        while a<x+w-22:
            seed=(seed*73+41)%997;bw=(24+seed%20 if box else 9+seed%9);bh=h*(.5 if box else .68)+seed%int(h*.26);bw=min(bw,x+w-8-a)
            o+=rect(a,b+h-bh,bw,bh,colors[seed%len(colors)])+(rect(a+4,b+h-bh*.62,bw-8,5,mix(CHALK if colors[seed%len(colors)]!=CHALK else STEEL,.05)) if box else '');a+=bw+(4 if box else 1.5)
        o+=rect(x-4,b+h,w+8,12,wood)
    return o
def floor(y,c,wall):return rect(0,0,900,600,wall)+rect(0,y,900,600-y,c)+rect(0,y-8,900,8,mix(wall,.3))
def screen(x,y,s=1,back=False):return rect(x-52*s,y-86*s,104*s,68*s,INK if not back else SLATE)+(rect(x-46*s,y-80*s,92*s,56*s,STEEL) if not back else '')+rect(x-7*s,y-18*s,14*s,14*s,INK)+rect(x-26*s,y-6*s,52*s,6*s,INK)
def plate(x,y,s=1):return oval(x,y,46*s,11*s,CHALK)+oval(x,y-2*s,33*s,7*s,mix(CHALK,.12))+''.join(path(f'M{x-24*s+i*7*s} {y-3*s} q{10*s} {-22*s} {20*s} {-2*s}',stroke='#dcb25c',w=3.4*s) for i in range(5))+oval(x+2*s,y-14*s,11*s,6*s,BRICK)
def glass(x,y,s=1,c='#c9a64e'):return path(f'M{x-11*s} {y-46*s} L{x+11*s} {y-46*s} L{x+8*s} {y} L{x-8*s} {y}Z','#dfe6e4',o=.75)+path(f'M{x-10*s} {y-32*s} L{x+10*s} {y-32*s} L{x+8*s} {y} L{x-8*s} {y}Z',c)
def chair(x,y,s=1,c='#6b4e38',right=True):
    k=1 if right else -1;return rect(x-40*s,y,80*s,11*s,c)+line(c,9*s,(x-k*37*s,y-118*s),(x-k*37*s,y+96*s))+line(c,9*s,(x+k*34*s,y+8*s),(x+k*34*s,y+96*s))+rect(min(x-k*37*s,x-k*33*s)-4*s,y-118*s,11*s,70*s,c)
def bag(x,y,s=1,c=COPPER):return path(f'M{x-20*s} {y+6*s} Q{x} {y-44*s} {x+20*s} {y+6*s}',stroke=mix(c,.4),w=6*s)+poly(c,(x-34*s,y),(x+34*s,y),(x+40*s,y+72*s),(x-40*s,y+72*s))
def ball(x,y,r):return oval(x,y,r,None,CHALK)+path(f'M{x-r*.9} {y-r*.35} Q{x} {y+r*.2} {x+r*.9} {y-r*.35} M{x-r*.2} {y-r*.95} Q{x-r*.5} {y} {x} {y+r*.97}',stroke=BRICK,w=r*.24)
def round_(color,x,y,r):return oval(x,y,r,None,color)+oval(x-r*.3,y-r*.35,r*.28,r*.2,mix(color,.45,'#ffffff'))
SKINB={}
def pharmacy():
    o=floor(470,'#8f8674','#c9c1ae')+shelf(440,40,430,4,5,62,(CHALK,STEEL,MOSS,COPPER,'#d7cbb0',BRICK),True)
    o+=rect(70,50,190,120,MOSS)+rect(147,66,36,88,CHALK)+rect(121,92,88,36,CHALK)+plant(330,470,1.1)
    o+=body(660,430,1.22,False,'b',('bun','black'),CHALK,'coat',L=(528,300),R=(748,386),d=-.75,mood='talk',held=rect(488,262,62,46,CHALK)+rect(488,262,62,13,BRICK)+rect(498,286,34,6,STEEL),over=rect(686,318,30,8,MOSS))
    o+=rect(390,384,510,20,'#6b4e38')+rect(410,404,490,196,'#87664a')+rect(440,430,190,150,mix('#87664a',.14))+rect(660,430,210,150,mix('#87664a',.14))
    o+=rect(790,344,66,40,STEEL)+rect(800,322,46,24,INK)
    return o+body(215,478,1.32,False,'a',('long','brown'),COPPER,'jacket',NAVY,L=(172,212),R=(312,478),d=.7,mood='ill',tilt=-5)+bag(316,500,1.05,BRICK)
def sick():
    o=floor(500,'#8d7a63','#9fb0b2')+window(90,70,190,190,'#c6d3d2',tree(140,262,.8))+shelf(650,60,200,2,7,58)+car(745,126,.27,BRICK)+round_(COPPER,682,190-8+56-52,0.1)
    o+=rect(330,70,120,92,CHALK)+path('M345 146 L375 104 L398 130 L416 112 L436 146Z',MOSS)+oval(420,92,10,None,'#dcb25c')
    o+=rect(846,300,26,230,'#6b4e38')+rect(300,352,26,178,'#6b4e38')+rect(318,440,540,62,'#87664a')+rect(318,410,536,40,CHALK)
    o+=path('M690 414 Q690 352 770 350 Q846 352 846 414Z','#ddd5c4')
    o+=body(560,430,1.16,False,'a',('tail','brown'),MOSS,'tee',L=(480,400),R=(742,322),d=.85,mood='calm',tilt=9,lean=22,arms='l',sit=True)
    o+=head(748,372,1.0,'a',('short','brown'),-.3,'ill',76)
    o+=path('M322 456 L322 392 Q420 352 540 376 Q640 366 700 392 L716 456Z',NAVY)+path('M700 392 L716 456 L676 456 L664 380Z',STEEL)
    k=joint((612,282),(752,338),81,77,None)
    o+=line(mix(MOSS,.3),28,(620,290),k[0],(738,332),cap='butt')+line(mix(SKIN['a'],.25),19,(738,332),(768,346))+line(SKIN['a'],16.5,(738,332),(768,346))+line(MOSS,24,(612,282),k[0],(738,332),cap='butt')+oval(612,282,12,None,MOSS)
    o+=rect(120,400,120,12,'#6b4e38')+rect(132,412,10,110,'#6b4e38')+rect(218,412,10,110,'#6b4e38')+rect(158,364,36,36,BRICK)+path('M194 372 q16 2 12 14 q-4 8 -12 6',stroke=BRICK,w=6)+path('M168 354 q-6 -10 2 -18 M184 354 q-6 -10 2 -18',stroke=CHALK,w=3)
    return o+round_(COPPER,430,560,24)+car(560,578,.34,MOSS)
def road():
    o=rect(0,0,900,600,'#b7c6c6')+houses(0,300,((130,170),(110,210),(150,150),(120,200),(140,170),(110,220),(150,160)),(SAND,STEEL,'#b98c66',GREY,'#a9a28e'))
    o+=rect(0,300,900,46,'#a49d8e')+rect(0,346,900,150,'#4a5053')+rect(0,340,900,8,'#d5cfc0')+''.join(rect(a,417,60,6,CHALK) for a in(10,110,210,310))+''.join(poly(CHALK,(420+i*56,352),(452+i*56,352),(440+i*66,490),(400+i*66,490)) for i in range(6))
    o+=rect(0,496,900,104,'#b5ad9c')+rect(0,490,900,12,'#d5cfc0')+car(190,462,1.12,COPPER)
    o+=rect(846,150,14,400,INK)+rect(828,130,50,122,INK)+oval(853,158,14,None,BRICK)+oval(853,191,14,None,'#5d5a45')+oval(853,224,14,None,'#4d5a48')
    return o+rect(664,318,62,86,BRICK,12)+child(690,452,1.0,skin='a',hair=('short','blond'),top=NAVY,kind='jacket',legs=SLATE,d=-.9,mood='calm',lf=(672,570),rf=(706,574))+line(mix(BRICK,.3),8,(666,322),(668,372))+line(mix(BRICK,.3),8,(712,322),(710,372))
def atm():
    o=rect(0,0,900,600,'#b7c6c6')+houses(430,360,((120,190),(100,240),(130,170),(140,220)),(SAND,'#b98c66',STEEL,GREY))+rect(0,360,900,60,'#a49d8e')+rect(380,420,520,70,'#4a5053')+car(750,474,.8,STEEL,True)+rect(0,486,900,114,'#b5ad9c')+tree(560,372,.8)
    o+=rect(0,0,390,540,'#8a8577')+''.join(rect(0,y,390,3,mix('#8a8577',.2)) for y in(100,320,430))+rect(50,110,270,400,NAVY)+rect(50,110,270,62,mix(NAVY,.4))+word(185,152,'Geldautomat',33)
    o+=rect(82,196,206,120,INK)+rect(92,206,186,100,STEEL)+rect(108,222,96,12,CHALK)+rect(108,246,140,8,CHALK,o=.7)+rect(108,264,120,8,CHALK,o=.7)+rect(82,336,120,86,GREY)+''.join(rect(92+c*36,344+r*19,28,13,CHALK) for r in range(4) for c in range(3))+rect(222,344,66,14,INK)+rect(222,378,66,20,INK)+rect(232,386,46,26,'#a9b48e')
    note=lambda a,c:f'<g transform="rotate({a} 505 372)">'+rect(470,296,60,72,c)+rect(478,306,44,30,mix(c,.18))+'</g>'
    return o+body(500,470,1.34,False,'a',('bob','red'),BRICK,'jacket',INK,L=(470,362),R=(536,362),d=-.35,mood='calm',tilt=-3,held=note(-16,'#a9b48e')+note(2,'#c9a26a')+note(20,'#a9b48e'))
def family():
    o=rect(0,0,900,600,'#c9c1ae')+''.join(rect(0,y,900,2,'#b5ad9a') for y in range(190,400,42))+''.join(rect(x,190,2,210,'#b5ad9a') for x in range(20,900,62))
    o+=rect(0,0,110,170,NAVY)+rect(300,0,200,170,NAVY)+rect(506,0,200,170,NAVY)+rect(712,0,188,170,NAVY)+''.join(rect(x,120,6,34,SAND) for x in(480,522,730))+poly(GREY,(140,0),(270,0),(296,130),(114,130))
    o+=body(205,440,1.22,True,'b',('beard','black'),STEEL,'shirt',L=(150,362),R=(292,350),d=.3,mood='smile',held='')
    o+=body(480,440,1.18,False,'a',('tail','brown'),BRICK,'tee',L=(446,392),R=(540,384),d=.3,mood='smile')
    o+=child(735,452,1.02,skin='a',hair=('curly','brown'),top=COPPER,kind='tee',L=(690,330),R=(782,392),d=-.5,mood='laugh',held=''.join(line('#dcb25c',3,(690+a*.3,344),(690+a,232)) for a in(-26,-19,-12,-5,2,9,16,23)))
    o+=rect(0,412,900,22,CHALK)+rect(0,434,900,166,NAVY)+''.join(rect(x,434,4,166,mix(NAVY,.35)) for x in(330,600,760))+rect(60,434,250,166,GREY)+rect(84,470,202,100,INK)+''.join(oval(100+i*42,452,8,None,INK) for i in range(5))
    o+=rect(80,340,110,66,mix(GREY,.35))+rect(72,334,126,10,INK)+rect(66,352,14,9,INK)+rect(190,352,14,9,INK)+path('M110 326 q-10 -16 2 -30 M138 326 q-10 -16 2 -30',stroke=CHALK,w=4,o=.8)+oval(286,404,46,9,INK)+line(INK,8,(322,402),(372,398))+line('#87664a',6,(292,352),(276,398))
    o+=rect(410,402,160,12,'#87664a')+''.join(round_('#b5402f',x,392,13) for x in(426,452,560))+oval(496,398,15,7,'#b5402f')+oval(496,397,10,4,'#d9826d')+line('#dfe6e4',8,(536,372),(506,396))+oval(640,406,40,10,CHALK)+oval(640,400,30,9,MOSS)
    return o
def office_party():
    o=floor(470,'#7f7768','#b9bdb6')+window(60,60,230,190,'#a9c0c7',houses(60,250,((80,90),(70,120),(80,70)),(SAND,GREY,STEEL)))+shelf(660,60,200,2,11,66)+rect(384,70,190,110,CHALK)+line(COPPER,5,(400,160),(440,130),(480,142),(556,90))
    o+=body(120,440,1.1,False,'b',('long','black'),MOSS,'shirt',INK,L=(104,320),R=(138,316),d=.6,mood='laugh')
    o+=body(770,440,1.14,True,'c',('short','black'),STEEL,'shirt',INK,L=(752,316),R=(788,320),d=-.6,mood='laugh')
    o+=body(560,450,1.12,False,'a',('bob','blond'),BRICK,'dress',L=(534,312),R=(588,312),d=-.6,mood='laugh')
    o+=body(330,450,1.18,True,'a',('beard','red'),NAVY,'shirt',INK,L=(302,392),R=(428,392),d=.6,mood='laugh')
    o+=oval(368,388,74,12,GREY)+rect(310,322,116,60,'#e2d3b4')+path('M310 322 h116 v18 q-10 14 -19 0 q-10 16 -20 0 q-10 14 -19 0 q-10 16 -20 0 q-10 14 -19 0 q-10 14 -19 0Z',BRICK)+''.join(rect(x,292,6,30,CHALK)+path(f'M{x+3} 274 q8 12 0 17 q-8 -5 0 -17Z','#e8a53f') for x in(326,348,370,392,410))
    o+=line(SKIN['a'],19,(306,392),(320,394))+line(SKIN['a'],19,(414,394),(430,392))
    return o+rect(0,500,900,18,'#87664a')+rect(0,518,900,82,'#6b4e38')+screen(226,502,1.05,True)+rect(690,476,120,24,CHALK)+rect(700,464,100,12,STEEL)+rect(560,462,30,38,COPPER)+rect(610,470,28,30,CHALK)
def market():
    o=rect(0,0,900,600,'#b7c6c6')+houses(0,330,((140,190),(120,230),(150,180),(130,220),(140,190),(120,230),(120,180)),('#b98c66',SAND,GREY,STEEL,'#a9a28e'))+rect(0,330,900,270,'#a49d8e')
    o+=rect(380,90,12,420,'#6b4e38')+rect(872,90,12,420,'#6b4e38')
    o+=body(650,420,1.2,True,'b',('beard','grey'),CHALK,'shirt',L=(560,362),R=(748,352),d=-.7,mood='talk',over=rect(590,310,130,150,MOSS))
    o+=''.join(poly(BRICK if i%2 else CHALK,(360+i*54,56),(414+i*54,56),(414+i*54,126),(360+i*54,126))+oval(387+i*54,126,27,15,BRICK if i%2 else CHALK) for i in range(10))+rect(352,46,560,14,'#6b4e38')
    o+=poly('#87664a',(400,410),(872,410),(900,470),(372,470))+rect(372,470,528,130,'#6b4e38')+rect(372,470,528,8,mix('#6b4e38',.3))
    o+=poly(mix('#87664a',.35),(414,404),(556,404),(552,458),(398,458))+''.join(round_('#b5402f',420+i*24+(r%2)*10,408+r*17,14) for r in range(3) for i in range(5))
    o+=poly(mix('#87664a',.35),(570,404),(712,404),(716,458),(566,458))+''.join(path(f'M{580+i*20} 406 l12 0 l-4 46 l-3 0Z','#cf7a2c')+path(f'M{584+i*20} 406 l-4 -14 M{587+i*20} 406 l4 -16',stroke=MOSS,w=4) for i in range(7))
    pep=lambda x,y,c:path(f'M{x-13} {y-8} q13 -9 26 0 q5 22 -8 32 q-5 3 -10 0 q-13 -10 -8 -32Z',c)+line('#4b5a3a',4,(x,y-12),(x+3,y-19))
    o+=poly(mix('#87664a',.35),(726,404),(858,404),(876,458),(730,458))+''.join(pep(748+i*30+(r*8),416+r*22,('#c9a23c','#b5402f',MOSS)[(i+r)%3]) for r in range(2) for i in range(4))
    return o+body(200,478,1.32,False,'a',('bob','brown'),NAVY,'jacket',SLATE,L=(110,470),R=(330,372),d=.75,mood='smile')+bag(108,482,1.15,COPPER)+path('M92 484 q-14 -34 -4 -56 M108 484 q2 -40 12 -54',stroke=MOSS,w=9)
def doctor():
    o=floor(480,'#8f8674','#b4c0bd')+rect(70,60,150,190,CHALK)+word(145,112,'E',50,INK)+word(145,152,'F P',32,INK)+word(145,186,'T O Z',24,INK)+word(145,214,'L P E D',17,INK)+word(145,236,'F E L O P',12,INK)+window(620,56,220,180,'#c6d3d2',tree(680,240,.7))+rect(330,70,110,150,STEEL)+rect(374,92,22,106,CHALK)+rect(332+22,134,66,22,CHALK)
    o+=chair(240,412,1.12)+body(245,400,1.12,True,'a',('short','brown'),COPPER,'shirt',INK,L=(190,212),R=(308,214),d=.7,mood='ill',lf=(346,566),rf=(384,574),lb=-1,rb=-1,lean=10,tilt=8,sit=True)
    o+=rect(640,250,130,170,'#6b4e38',12)+body(700,452,1.16,False,'c',('bun','black'),CHALK,'coat',L=(612,398),R=(764,400),d=-.75,mood='talk',extra='glasses',sit=True,over=path('M672 284 Q664 342 690 358 Q716 352 716 284',stroke=INK,w=5)+oval(690,364,9,None,GREY))
    o+=rect(490,410,410,18,'#87664a')+rect(510,428,390,172,'#6b4e38')+rect(720,446,164,60,mix('#6b4e38',.18))+rect(720,518,164,60,mix('#6b4e38',.18))+rect(784,470,36,7,SAND)+rect(784,542,36,7,SAND)+rect(580,402,80,8,CHALK)+line(NAVY,5,(610,392),(626,404))+f'<g transform="translate(836 0)">{screen(0,410,1.1,True)}</g>'
    return o
def playground():
    o=rect(0,0,900,600,'#b9cdd0')+oval(790,82,42,None,'#e3b95a')+''.join(path(f'M{790+60*a} {82+60*b} L{790+80*a} {82+80*b}',stroke='#e3b95a',w=6) for a,b in((1,0),(-1,0),(0,1),(.7,.7),(-.7,.7),(.7,-.7),(-.7,-.7)))+rect(0,300,900,300,'#8f9a6c')+path('M0 310 Q220 270 460 300 T900 296 V340 H0Z','#8f9a6c')
    o+=tree(90,330,1.35)+tree(470,320,1.05)+tree(620,325,1.2)+path('M0 480 Q300 430 900 470 V600 H0Z','#c6b591')
    o+=rect(150,214,14,250,'#6b4e38')+rect(216,214,14,250,'#6b4e38')+''.join(rect(150,y,80,9,'#6b4e38') for y in(270,310,350,390,430))+rect(140,206,112,14,BRICK)+rect(140,150,8,60,BRICK)+rect(140,150,100,8,BRICK)+path('M236 210 C300 250 320 430 400 446',stroke=mix(STEEL,.3),w=34,cap='butt')+path('M236 206 C300 246 320 424 400 440',stroke=STEEL,w=26,cap='butt')
    o+=child(400,464,.86,skin='a',hair=('short','blond'),top=BRICK,kind='tee',short=True,legs=NAVY,d=.8,mood='laugh',L=(330,330),R=(470,340),lf=(376,570),rf=(424,556))+child(590,470,.84,man=False,skin='c',hair=('tail','black'),top=COPPER,kind='tee',short=True,legs=SLATE,d=-.8,mood='laugh',L=(520,350),R=(656,360),lf=(572,566),rf=(612,574))+ball(496,318,24)
    o+=rect(700,388,190,12,'#6b4e38')+rect(700,362,190,12,'#6b4e38')+body(790,446,1.0,False,'a',('long','brown'),MOSS,'shirt',NAVY,L=(748,440),R=(812,438),d=-.8,mood='smile',lf=(716,574),rf=(740,582),lb=1,rb=1,sit=True)+rect(690,452,64,11,'#6b4e38')+rect(822,452,72,11,'#6b4e38')+rect(702,463,12,112,INK)+rect(868,463,12,112,INK)
    return o
def restaurant():
    o=floor(500,'#5e4a3b','#7d5a48')+shelf(60,60,200,2,9,70,(MOSS,'#4d5a3c',BRICK,SAND),False)+window(620,60,210,170,'#3f5160',houses(620,230,((70,80),(70,110),(70,70)),(SLATE,INK,SLATE)))
    o+=body(450,430,1.18,True,'b',('short','black'),CHALK,'shirt',INK,L=(424,322),R=(486,316),d=-.2,mood='smile',tilt=-3,over=poly(INK,(396,262),(436,250),(450,330),(464,250),(504,262),(510,460),(390,460))+poly(BRICK,(438,262),(462,268),(462,258),(438,268)),held='')+rect(420,296,56,42,INK)+rect(425,300,46,33,CHALK)+line(COPPER,5,(486,300),(464,322))+line(SKIN['b'],17,(480,316),(488,312))
    o+=chair(150,448,1.15)+body(170,438,1.14,False,'a',('bun','red'),MOSS,'tee',NAVY,L=(236,400),R=(286,398),d=.85,mood='laugh',lf=(270,594),rf=(300,598),lb=-1,rb=-1,sit=True)
    o+=chair(750,448,1.15,right=False)+body(728,438,1.16,True,'c',('beard','black'),STEEL,'shirt',INK,L=(612,398),R=(690,402),d=-.85,mood='laugh',lf=(600,596),rf=(630,600),lb=1,rb=1,sit=True)
    o+=path('M236 404 H664 L684 520 Q450 548 216 520Z',CHALK)+path('M236 404 H664 L668 424 H232Z',mix(CHALK,.1))+plate(352,408,1.12)+glass(268,412,1.1,BRICK)+glass(630,412,1.1,BRICK)+glass(560,414,1.0,BRICK)+rect(470,378,18,34,CHALK)+path('M479 352 q9 14 0 24 q-9 -10 0 -24Z','#e8a53f')
    return o+line(INK,4,(450,0),(450,60))+poly(COPPER,(410,100),(430,56),(470,56),(490,100))+oval(450,102,22,8,'#f2dca0')
def busstop():
    o=rect(0,0,900,600,'#b7c6c6')+houses(-20,330,((140,200),(120,240),(150,180),(130,230),(150,190),(120,240),(150,190)),(STEEL,SAND,'#b98c66',GREY,'#a9a28e'))+rect(0,330,900,140,'#4a5053')+rect(0,464,900,136,'#b5ad9c')+rect(0,458,900,10,'#d5cfc0')
    o+=rect(-60,196,330,226,COPPER)+rect(-60,350,330,14,mix(COPPER,.35))+''.join(rect(x,226,78,84,'#a9c0c7') for x in(-54,34,122))+rect(212,214,52,150,'#a9c0c7')+rect(150,202,106,20,INK)+word(203,218,'12  Bahnhof',16,'#e8a53f')+oval(20,424,32,None,INK)+oval(20,424,14,None,GREY)+oval(204,424,32,None,INK)+oval(204,424,14,None,GREY)+oval(256,386,8,None,'#f2dca0')
    o+=rect(790,130,12,420,GREY)+oval(796,112,46,None,MOSS)+oval(796,112,38,None,'#dcb25c')+word(796,132,'H',56,MOSS)+rect(762,190,68,90,CHALK)+''.join(rect(770,y,52,6,STEEL) for y in range(202,272,14))
    o+=body(700,420,.98,False,'d',('curly','black'),BRICK,'jacket',INK,L=(664,428),R=(736,424),d=-.8,mood='calm')+bag(738,436,.72,SAND)
    o+=body(380,420,1.0,True,'a',('bald','grey'),MOSS,'jacket',SLATE,L=(346,428),R=(414,424),d=-.8,extra='glasses',mood='calm')
    return o+body(548,424,1.08,True,'b',('short','brown'),NAVY,'suit',INK,L=(556,322),R=(612,436),d=-.5,mood='ill',tilt=-5)+rect(596,440,62,46,'#6b4e38')+path('M612 440 v-9 h30 v9',stroke='#6b4e38',w=6)+f'<g transform="rotate(8 541 326)">{rect(534,314,13,22,INK)}{oval(541,325,9,None,CHALK)}</g>'+line(INK,2,(541,325),(541,319))+line(INK,2,(541,325),(545,327))
def meeting():
    o=floor(480,'#7f7768','#b9bdb6')+rect(60,50,390,250,INK)+rect(70,60,370,230,CHALK)+line(GREY,4,(100,90),(100,262),(414,262))+''.join(rect(120+i*50,262-h,32,h,c) for i,(h,c) in enumerate(((50,STEEL),(82,STEEL),(70,STEEL),(118,COPPER),(150,COPPER))))+line(BRICK,6,(130,196),(184,160),(238,174),(292,126),(350,92))
    o+=window(680,60,170,170,'#a9c0c7',houses(680,230,((60,90),(60,120),(60,70)),(SAND,GREY,STEEL)))+plant(620,480,1.2)
    o+=body(520,430,1.18,False,'a',('bob','black'),BRICK,'suit',INK,L=(338,214),R=(562,400),d=-.3,mood='talk')
    o+=poly('#87664a',(40,470),(860,470),(900,540),(0,540))+rect(0,540,900,60,'#6b4e38')
    o+=body(150,498,1.05,True,'c',('short','black'),STEEL,'shirt',L=(96,498),R=(196,500),d=.8,mood='smile')
    o+=body(330,500,1.02,False,'a',('tail','blond'),MOSS,'shirt',L=(284,504),R=(372,504),d=.8,mood='calm')
    o+=body(752,502,1.1,True,'b',('beard','brown'),NAVY,'shirt',L=(690,510),R=(790,508),d=-.8,mood='calm',extra='glasses',tilt=-5)
    o+=poly('#87664a',(24,500),(876,500),(900,540),(0,540))+rect(0,538,900,62,'#6b4e38')
    o+=poly(CHALK,(640,506),(742,506),(750,532),(630,532))+''.join(line(STEEL,3,(652,512+i*7),(700+i*6,512+i*7)) for i in range(3))+line(INK,5,(694,480),(706,516))+line(SKIN['b'],18,(690,504),(700,502))
    return o+rect(210,486,24,28,CHALK)+rect(440,496,110,30,INK)+rect(446,500,98,22,STEEL)+line(SKIN['c'],18,(96,504),(112,508))+line(SKIN['c'],18,(188,508),(200,506))+line(SKIN['a'],16,(290,508),(302,510))+line(SKIN['a'],16,(362,510),(374,508))
def lesson():
    o=floor(490,'#8d7a63','#c9c1ae')+rect(50,56,480,262,'#6b4e38')+rect(62,68,456,238,'#3d5147')+word(160,128,'der Baum',34,CHALK)+word(160,176,'die Blume',34,CHALK)+word(160,224,'das Haus',34,CHALK)+path('M300 262 v-60 M300 206 q-44 -10 -26 -50 q20 -40 52 0 q22 40 -26 50',stroke=CHALK,w=4)+rect(62,306,456,12,mix('#6b4e38',.2))+window(690,60,150,170,'#c6d3d2',tree(740,234,.7))
    o+=body(440,440,1.18,True,'a',('short','grey'),NAVY,'jacket',SLATE,L=(334,226),R=(508,414),d=.75,mood='smile',extra='glasses')
    o+=child(650,470,1.0,man=False,skin='a',hair=('tail','brown'),top=COPPER,kind='tee',short=True,L=(588,262),R=(688,458),d=-.85,mood='laugh')
    o+=child(822,474,1.02,skin='c',hair=('short','black'),top=MOSS,kind='tee',short=True,L=(762,262),R=(860,460),d=-.85,mood='smile')
    o+=rect(556,462,344,18,'#a07a56')+rect(570,480,14,120,INK)+rect(730,480,14,120,INK)+rect(876,480,14,120,INK)
    book=lambda x,c:poly(CHALK,(x-44,452),(x,456),(x+44,452),(x+50,464),(x,468),(x-50,464))+line(c,4,(x-50,466),(x,470),(x+50,466))+line(STEEL,2,(x-34,457),(x-8,459))+line(STEEL,2,(x+34,457),(x+8,459))
    return o+book(652,BRICK)+book(816,NAVY)+rect(712,446,48,16,STEEL)+rect(716,438,42,9,COPPER)
def cleaning():
    o=floor(450,'#a07a56','#b7b9ab')+''.join(rect(0,y,900,2,'#8c6a4a') for y in(486,526,566))+window(80,50,240,230,'#a9c0c7',tree(130,282,.9)+tree(270,282,.7))+rect(490,70,140,96,CHALK)+path('M502 154 L540 104 L566 132 L588 112 L618 154Z',STEEL)
    o+=rect(440,300,290,120,NAVY,10)+rect(416,340,60,120,mix(NAVY,.2),10)+rect(694,340,60,120,mix(NAVY,.2),10)+rect(470,370,230,64,mix(NAVY,.1),8)+rect(486,322,64,54,COPPER,6)+rect(790,190,10,250,INK)+poly(SAND,(764,190),(826,190),(812,130),(778,130))+oval(795,442,34,8,INK)
    o+=body(190,424,1.1,False,'a',('tail','black'),MOSS,'tee',SLATE,short=True,L=(118,398),R=(262,168),d=.5,mood='smile')+poly('#dcb25c',(244,136),(284,132),(288,172),(250,178))+line(SKIN['a'],16,(258,166),(268,158))
    o+=rect(60,408,56,60,STEEL)+path('M60 410 q28 -44 56 0',stroke=INK,w=4)
    o+=body(470,424,1.14,True,'b',('beard','brown'),STEEL,'tee',INK,short=True,L=(428,352),R=(502,420),d=.6,mood='calm',lean=8)
    o+=line(GREY,9,(420,336),(620,548))+line(SKIN['b'],19,(426,352),(434,350))+line(SKIN['b'],19,(502,421),(511,430))+poly(INK,(590,540),(660,540),(676,560),(586,560))+path('M420 336 C330 330 300 480 372 536',stroke=INK,w=8)+rect(326,526,104,48,BRICK,16)+oval(350,574,14,None,INK)+oval(408,574,14,None,INK)
    o+=child(770,520,.86,skin='a',hair=('curly','blond'),top=COPPER,kind='tee',short=True,legs=NAVY,L=(700,500),R=(812,496),d=-.7,mood='smile',lf=(742,584),rf=(808,584),lb=1,rb=-1,k=.8,sit=True)
    return o+poly('#87664a',(800,508),(892,508),(884,584),(808,584))+rect(796,502,100,12,'#6b4e38')+ball(850,494,18)+car(690,528,.3,MOSS)+round_(COPPER,722,578,0.1)
if __name__=='__main__':
    out=Path('study/scenes');out.mkdir(exist_ok=True);todo=sys.argv[1:] or 'pharmacy sick road atm family office_party market doctor playground restaurant busstop meeting lesson cleaning'.split()
    for k in todo:
        clip[0]=0;s=globals()[k]();(out/(k+'.svg')).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 600">{s}</svg>')
    print(len(todo),'scenes',sum(f.stat().st_size for f in out.glob('*.svg'))//1024,'KB')
