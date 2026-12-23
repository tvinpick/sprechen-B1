"""Makes study/art from the 3D set of https://github.com/microsoft/fluentui-emoji (MIT).

  python3 tools/pictures.py PATH_TO_CLONE
Takes every picture named in study/pictures.txt, covers.txt and ui.txt, builds groups of people
and the six scenes for "describe the picture". Needs Pillow."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter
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
    if n not in groups:save(pic(n,184),slug(n))
for k,parts in groups.items():
    im=Image.new('RGBA',(368,368))
    for n,x,y,s in parts:
        a=pic(n,int(368*s));im.alpha_composite(a,(int(368*x),int(368*y)))
    save(im.resize((184,184),Image.LANCZOS),k)

W,H=1200,800
class Scene:
    def __init__(s,wall,floor,line=560):
        s.im=Image.new('RGBA',(W,H),wall);s.d=ImageDraw.Draw(s.im);s.d.rectangle((0,line,W,H),fill=floor)
    def box(s,xy,fill,r=0,shadow=0):
        if shadow:
            m=Image.new('RGBA',(W,H));ImageDraw.Draw(m).rounded_rectangle((xy[0],xy[1]+shadow,xy[2],xy[3]+shadow),r,fill=(20,40,40,70))
            s.im.alpha_composite(m.filter(ImageFilter.GaussianBlur(shadow)));s.d=ImageDraw.Draw(s.im)
        s.d.rounded_rectangle(xy,r,fill=fill)
    def put(s,name,x,y,size,flip=False,shadow=True):
        a=pic(name,size,flip)
        if shadow:
            m=Image.new('RGBA',(W,H));black=Image.new('RGBA',a.size,(20,40,40,0));black.putalpha(a.getchannel('A').point(lambda v:v*70//255))
            m.paste(black,(x+4,y+10),black);s.im.alpha_composite(m.filter(ImageFilter.GaussianBlur(9)))
        t=Image.new('RGBA',(W,H));t.paste(a,(x,y),a);s.im.alpha_composite(t);s.d=ImageDraw.Draw(s.im)
    def done(s,name):save(s.im.convert('RGB').resize((900,600),Image.LANCZOS),'scene-'+name,82)

s=Scene('#e4f3ec','#cfe3da',700)
for y in (90,250,410):
    s.box((40,y+118,740,y+136),'#b98a63',4,6)
    for i,n in enumerate(('Lotion bottle','Pill','Test tube','Lotion bottle','Adhesive bandage','Pill','Lotion bottle')):
        k=(i+y//160)%7;s.put(('Lotion bottle','Pill','Test tube','Lotion bottle','Adhesive bandage','Pill','Baby bottle')[k],56+i*97,y+22,98)
s.box((860,60,1060,260),'#17a673',34,10);s.box((935,90,985,230),'#fff',8);s.box((890,135,1030,185),'#fff',8)
s.put('Woman health worker',590,210,440)
s.box((420,600,1200,800),'#8f6242',0,14);s.box((400,570,1200,616),'#c79166',10,6)
s.put('Package',560,455,140);s.put('Receipt',1030,450,130)
s.put('Woman facepalming',30,340,480);s.done('pharmacy')

s=Scene('#dbeaf6','#d9b98f',620)
s.put('Window',70,50,260);s.put('Framed picture',900,60,190);s.put('Balloon',760,70,150)
s.put('Person in bed',372,205,720);s.put('Woman tipping hand',0,268,560)
s.box((1040,430,1190,740),'#a8744a',14,8);s.put('Teacup without handle',1035,320,130);s.put('Thermometer',1105,362,90)
s.put('Teddy bear',985,600,190);s.done('sick')

s=Scene('#bfe3f7','#8bc17d',330)
s.put('Cloud',150,20,190,shadow=False);s.put('Cloud',760,40,230,shadow=False);s.put('Sun',1010,20,140,shadow=False)
s.put('Houses',420,130,230);s.put('House with garden',90,140,210);s.put('School',720,90,270);s.put('Deciduous tree',310,150,190);s.put('Deciduous tree',1010,150,200)
s.box((0,350,W,640),'#6b7680');s.box((0,345,W,362),'#d9dde0');s.box((0,628,W,800),'#d5d0c6')
for x in range(560,900,74):s.box((x,366,x+44,626),'#f7f7f2',3)
for x in (20,170,320,980,1110):s.box((x,488,x+90,500),'#eceade',4)
s.put('Automobile',40,330,330,True)
s.put('Horizontal traffic light',930,205,150);s.box((1000,330,1012,650),'#56606a',4)
s.put('Person standing',560,500,270);s.put('Backpack',500,640,120);s.done('road')

s=Scene('#d8c9b8','#b9b3a9',690)
for y in range(0,690,46):
    for x in range(-60 if y//46%2 else 0,620,122):s.box((x+3,y+3,x+118,y+42),'#cfb9a2',5)
s.box((620,0,W,690),'#c5e6f7');s.put('Cityscape',640,230,300,shadow=False);s.put('Deciduous tree',980,300,240);s.box((620,520,W,690),'#6b7680');s.put('Automobile',880,450,260)
s.box((90,70,500,720),'#1f5fa8',30,14);s.box((120,240,470,470),'#0e2f57',16);s.box((140,260,450,450),'#9fe0ff',10);s.put('Atm sign',225,82,140,shadow=False)
for i in range(3):
    for j in range(3):s.box((150+j*62,500+i*48,198+j*62,536+i*48),'#dfe7ef',8)
s.box((350,520,450,540),'#0b2138',6);s.box((350,570,450,630),'#0b2138',8)
s.put('Woman tipping hand',470,268,560);s.put('Euro banknote',835,350,175);s.done('atm')

s=Scene('#fdf0d8','#e6c79c',700)
for x in range(0,W,80):
    for y in range(280,560,70):s.box((x+3,y+3,x+77,y+67),'#fff8e8',6)
s.box((0,0,W,70),'#7fb8a4');s.box((0,70,380,230),'#93c9b5',16,8);s.box((820,70,W,230),'#93c9b5',16,8);s.put('Window',470,60,230)
s.put('Man cook',60,150,430);s.put('Woman cook',760,150,430)
s.box((0,570,W,800),'#fff',0,10);s.box((0,560,W,600),'#b98a63')
s.box((60,600,420,800),'#59636b',10);s.box((95,640,385,770),'#2f373d',14)
s.put('Pot of food',130,390,220);s.put('Tomato',800,470,110);s.put('Tomato',880,480,110);s.put('Kitchen knife',980,470,130);s.put('Green salad',660,460,130)
s.put('Man tipping hand',360,378,450);s.put('Spaghetti',620,420,180);s.done('family')

s=Scene('#e8e4f6','#cbb89c',640)
s.put('Window',90,60,250);s.put('Window',860,60,250);s.put('Bar chart',500,60,170)
for x,y in ((20,40),(1080,30),(700,40)):s.put('Balloon',x,y,170)
s.put('Woman office worker',30,240,400);s.put('Woman raising hand',790,240,400);s.put('Man office worker',560,210,360)
s.box((0,640,W,800),'#a8744a',0,12);s.box((0,620,W,660),'#c79166',8)
s.put('Laptop',60,500,190);s.put('Wrapped gift',940,520,170);s.put('Potted plant',1090,500,130)
s.put('Man tipping hand',250,318,510);s.put('Birthday cake',545,345,220)
s.put('Clapping hands',190,470,130);s.put('Clapping hands',700,470,130);s.done('office_party')
f=sorted(out.glob('*.webp'));print(len(f),'pictures',sum(x.stat().st_size for x in f)//1024,'KB')
