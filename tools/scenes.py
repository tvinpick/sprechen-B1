"""Draws the scene of every topic (study/art/stage-ID.webp) and the pictures for "describe the picture" (scene-ID.webp).

  python3 tools/scenes.py PATH_TO_CLONE [ID ...]
Figures and things come from https://github.com/microsoft/fluentui-emoji (MIT), backgrounds are drawn here.
study/stages.txt: id|background|things behind|people|things in front; *1.4 changes the size. Needs Pillow."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter
from functools import lru_cache
import re,sys
repo=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.');only=set(sys.argv[2:]);out=Path('study/art');out.mkdir(exist_ok=True)
W,H=1200,800
people=dict(m='Man',mb='Man beard',mr='Man red hair',mc='Man curly hair',ml='Man blonde hair',mw='Man white hair',w='Woman',wr='Woman red hair',wc='Woman curly hair',wl='Woman blonde hair',ww='Woman white hair',wh='Woman with headscarf',
 b='Boy',g='Girl',om='Old man',ow='Old woman',mo='Man office worker',wo='Woman office worker',mt='Man teacher',wt='Woman teacher',ms='Man student',ws='Woman student',mk='Man cook',wk='Woman cook',mx='Man technologist',wx='Woman technologist',mz='Man shrugging',wz='Woman shrugging')
# The set has only heads for these people, so they get a body in one of the shirt colours
heads={'Man','Man beard','Man red hair','Man curly hair','Man blonde hair','Man white hair','Woman','Woman red hair','Woman curly hair','Woman blonde hair','Woman white hair','Boy','Girl','Child','Old man','Old woman'}
shirts=('#3f7fd1','#e2703a','#2f9d7b','#9c6ade','#d94f70','#e3a72f','#3aa3b8','#6b7fd7')
whole={'Man climbing','Woman surfing','Man biking','Woman biking','Robot'}
small={'Boy':.86,'Girl':.86,'Robot':.85,'Old woman':.95}
@lru_cache(None)
def source(name):
    d=repo/'assets'/name;f=sorted(d.glob('3D/*.png')) or sorted(d.glob('Default/3D/*.png'))
    if not f:raise SystemExit('No picture '+name)
    f=f[0]
    im=Image.open(f).convert('RGBA');box=im.getbbox()
    return im,box
@lru_cache(None)
def body(name,shirt):
    S=600;im=Image.new('RGBA',(S,S));m=Image.new('L',(S,S));d=ImageDraw.Draw(m)
    d.rounded_rectangle((52,372,S-52,S+230),170,fill=255);d.rounded_rectangle((180,340,S-180,460),50,fill=255)
    dark=Image.composite(Image.new('L',(S,S),0),Image.new('L',(S,S),95),m).filter(ImageFilter.GaussianBlur(34))
    base=Image.new('RGBA',(S,S),shirt)
    light=Image.new('L',(S,S));ImageDraw.Draw(light).ellipse((90,360,360,560),fill=80);light=light.filter(ImageFilter.GaussianBlur(50))
    base=Image.composite(Image.new('RGBA',(S,S),(20,20,50,255)),base,dark);base=Image.composite(Image.new('RGBA',(S,S),(255,255,255,255)),base,light)
    im.paste(base,(0,0),m)
    ImageDraw.Draw(im).rounded_rectangle((238,300,362,440),58,fill='#f0a92c')
    head,box=source(name);head=head.crop(box);k=372/head.height if head.height>=head.width else 372/head.width;head=head.resize((round(head.width*k),round(head.height*k)),Image.LANCZOS)
    im.alpha_composite(head,((S-head.width)//2,max(0,376-head.height)));return im,im.getbbox()
def used():
    names=set()
    for l in Path('study/stages.txt').read_text().strip().splitlines():
        _,_,back,who,front=l.split('|')
        names|={re.sub(r'\*[\d.]+$','',x) for x in (back+','+front).split(',') if x}|{people.get(x,x) for x in who.split(',')}
    return names|set(re.findall(r"put\('([^']+)'",Path(__file__).read_text()))|{'Cloud','Bell pepper','Tomato','Carrot','Canned food','Beverage box','Lotion bottle','Package','Red apple','Bread','Books','Shopping bags','Crescent moon','Window','Deciduous tree','Houses','Office building','Mountain','Evergreen tree','Palm tree','Potted plant'}
class Scene:
    def __init__(s,wall,floor,line=560):
        s.im=Image.new('RGBA',(W,H),wall);s.d=ImageDraw.Draw(s.im);s.d.rectangle((0,line,W,H),fill=floor)
    def shade(s,mask,x,y,k=70,blur=9):
        # The shadow is soft, so a quarter of the size is enough
        a=mask.resize((max(1,mask.width//4),max(1,mask.height//4)));m=Image.new('L',(W//4,H//4));m.paste(a.point(lambda v:v*k//255),((x+4)//4,(y+10)//4))
        m=m.filter(ImageFilter.GaussianBlur(blur/4)).resize((W,H),Image.BILINEAR);s.im.paste(Image.new('RGBA',(W,H),(20,40,40,255)),(0,0),m);s.d=ImageDraw.Draw(s.im)
    def box(s,xy,fill,r=0,shadow=0):
        xy=[int(v) for v in xy]
        if shadow:
            m=Image.new('L',(xy[2]-xy[0],xy[3]-xy[1]));ImageDraw.Draw(m).rounded_rectangle((0,0,m.width-1,m.height-1),r,fill=255);s.shade(m,xy[0]-4,xy[1]+shadow-10,70,shadow)
        s.d.rounded_rectangle(xy,r,fill=fill)
    def put(s,name,x,y,size,flip=False,shadow=True,crop=False,shirt=None):
        im,box=body(name,shirt or shirts[len(name)%8]) if name in heads else source(name)
        if crop:im=im.crop(box);k=size/max(im.size);a=im.resize((round(im.width*k),round(im.height*k)),Image.LANCZOS)
        else:a=im.resize((size,size),Image.LANCZOS)
        if flip:a=a.transpose(Image.FLIP_LEFT_RIGHT)
        if shadow:s.shade(a.getchannel('A'),int(x),int(y))
        s.im.paste(a,(int(x),int(y)),a);s.d=ImageDraw.Draw(s.im);return a.size
    def stand(s,name,cx,bottom,size,**k):
        im,b=body(name,shirts[0]) if name in heads else source(name);w,h=b[2]-b[0],b[3]-b[1];q=size/max(w,h);s.put(name,cx-w*q/2,bottom-h*q,size,crop=True,**k)
    def done(s,name,size=(900,600),q=82):s.im.convert('RGB').resize(size,Image.LANCZOS).save(out/(name+'.webp'),'WEBP',quality=q,method=5)

# Backgrounds: (scene, height where back things hang, table colour or None for ground)
def room(wall,floor,rug):
    s=Scene(wall,floor,600);s.box((0,588,W,602),'#ffffff')
    s.d.ellipse((180,650,1020,860),fill=rug);return s
def sky(top,ground,line):
    s=Scene(top,ground,line)
    for x,y,z in ((120,40,170),(820,70,210)):s.put('Cloud',x,y,z,shadow=False)
    return s
def background(kind):
    kind,_,colour=kind.partition(':')
    if kind=='room':return room('#dcebf5','#dcbf98','#f3e3cb'),'#c79166'
    if kind=='warm':return room('#fbe6d2','#cfa67a','#f0cfa8'),'#b87b4f'
    if kind=='office':
        s=room('#e4e6f4','#c9c3d6','#dcd7e8');s.put('Potted plant',1060,440,170);return s,'#d9a877'
    if kind=='kitchen':
        s=Scene('#fdf0d8','#e6c79c',640)
        for x in range(0,W,80):
            for y in range(270,610,70):s.box((x+3,y+3,x+77,y+67),'#fff8e8',6)
        s.box((0,0,W,60),'#7fb8a4');s.box((0,60,330,210),'#93c9b5',16,8);s.box((870,60,W,210),'#93c9b5',16,8);s.put('Window',480,50,230);return s,'#c79166'
    if kind=='class':
        s=Scene('#f3ecd9','#d8b98f',620);s.box((250,60,950,400),'#a8744a',18,10);s.box((270,80,930,380),'#2f6b57',10)
        for x,y,w in ((310,130,210),(310,180,150),(310,230,190)):s.box((x,y,x+w,y+9),'#cfe5da',4)
        return s,'#c79166'
    if kind=='shop':
        s=Scene('#e8f3ee','#cfdcd5',640)
        for y in (120,290,460):
            s.box((40,y+110,W-40,y+128),'#b98a63',4,6)
            for i in range(11):
                n=('Canned food','Beverage box','Lotion bottle','Package','Red apple','Bread','Books','Shopping bags')[(i*3+y//170)%8];s.put(n,60+i*100,y+18,92)
        return s,'#c79166'
    if kind=='market':
        s=sky('#cfeaf8','#e2d3b5',600)
        for i in range(15):s.d.polygon([(i*80,0),(i*80+80,0),(i*80+80,150),(i*80+40,190),(i*80,150)],fill='#e2574c' if i%2 else '#fff7ec')
        s.box((40,150,62,640),'#a8744a');s.box((1138,150,1160,640),'#a8744a');return s,'#c79166'
    if kind=='city':
        s=sky('#c3e6f8','#cfc9bd',590)
        for n,x,y,z in (('Houses',-20,330,280),('Office building',260,250,340),('Houses',610,320,290),('Deciduous tree',900,330,250),('Deciduous tree',215,400,190)):s.put(n,x,y,z)
        s.box((0,600,W,612),'#fff');return s,None
    if kind=='night':
        s=Scene('#26315c','#39406b',600)
        for x,y in ((90,90),(250,50),(420,130),(700,60),(860,150),(1010,70),(1130,210),(580,190),(60,260)):s.d.ellipse((x,y,x+9,y+9),fill='#ffe9a8')
        s.put('Crescent moon',960,40,150,shadow=False)
        return s,'#5a4a72'
    if kind in('park','nature'):
        s=sky('#bfe6f8','#8fcb7f',500)
        s.d.ellipse((-200,400,700,800),fill='#9ed58c');s.d.ellipse((520,430,1500,860),fill='#83c274')
        for n,x,y,z in ((('Deciduous tree',20,240,280),('Deciduous tree',930,220,300),('Evergreen tree',800,300,200)) if kind=='park' else (('Evergreen tree',10,300,220),('Deciduous tree',990,280,230))):s.put(n,x,y,z)
        return s,None
    if kind=='mountain':
        s=sky('#c9e8fa','#8fcb7f',560);s.put('Snow-capped mountain',60,130,560);s.put('Mountain',620,190,480);s.d.ellipse((-200,520,1400,1000),fill='#8fcb7f')
        for x in (20,1030):s.put('Evergreen tree',x,350,200)
        return s,None
    if kind=='beach':
        s=sky('#bfe9fb','#f5dda6',560);s.box((0,430,W,580),'#4fb4dd');s.box((0,560,W,584),'#d9f3fb');s.put('Sailboat',520,300,170);s.put('Palm tree',-20,180,330);return s,None
    if kind=='plain':
        s=Scene(colour,colour,H);light='#ffffff'
        m=Image.new('RGBA',(W,H));d=ImageDraw.Draw(m);d.ellipse((-150,-200,520,470),fill=(255,255,255,90));d.ellipse((760,260,1420,920),fill=(255,255,255,80));d.ellipse((330,330,870,870),fill=(255,255,255,70));s.im.alpha_composite(m);s.d=ImageDraw.Draw(s.im);return s,None
    raise SystemExit('Unknown background '+kind)
def split(row):
    for x in row.split(','):
        if x:n,_,k=x.partition('*');yield n,float(k or 1)
def stage(id,kind,back,who,front):
    s,table=background(kind);board=kind=='class'
    back=list(split(back));who=who.split(',');front=list(split(front))
    spots={1:[600] if board else [980 if len(who)>1 else 960],2:[215,985]}.get(len(back),[200,600,1000])
    if len(who)==1 and len(back)==2:spots=[210,990]
    if board and len(back)==1:spots=[760]
    if len(who)==2 and len(back)==1 and not board:spots=[600]
    for (n,k),x in zip(back,spots):s.stand(n,x,(330 if board else 300 if k<=1 else 430),int(190*k),shadow=not kind.startswith('night'))
    n=len(who);gap={1:0,2:520,3:370,4:285}[n];size={1:560,2:520,3:450,4:400}[n];base=700 if table else 830 if n<3 else 800
    for i,p in enumerate(who):
        name=people.get(p,p);s.stand(name,600+(i-(n-1)/2)*gap,(720 if name in whole and not table else base-(0 if table else int(300*(1-small.get(name,1)))))+(10 if i%2 else 0),int(size*small.get(name,1)),flip=i>=n/2 and name not in('Man teacher','Woman teacher'),shirt=shirts[(sum(map(ord,id))+i*3)%8])
    if table:s.box((-20,650,W+20,H+20),table,0,14);s.box((-20,640,W+20,672),'#ffffff40' if False else table,0);s.d.rectangle((0,640,W,650),fill='#ffffff')
    total=sum(k for _,k in front);width=min(1000,190*total+60*(len(front)-1));x=600-width/2;scale=width/(total+.3*(len(front)-1))
    for n,k in front:
        z=min((170 if table else 150)*k,scale*k);s.stand(n,x+scale*k/2,770 if table else 792,int(z));x+=scale*(k+.3)
    s.done('stage-'+id,(780,520),80)

def photos():
    s=Scene('#e4f3ec','#cfe3da',700)
    for y in (90,250,410):
        s.box((40,y+118,740,y+136),'#b98a63',4,6)
        for i,n in enumerate(('Lotion bottle','Pill','Test tube','Lotion bottle','Adhesive bandage','Pill','Lotion bottle')):
            k=(i+y//160)%7;s.put(('Lotion bottle','Pill','Test tube','Lotion bottle','Adhesive bandage','Pill','Baby bottle')[k],56+i*97,y+22,98)
    s.box((860,60,1060,260),'#17a673',34,10);s.box((935,90,985,230),'#fff',8);s.box((890,135,1030,185),'#fff',8)
    s.put('Woman health worker',590,210,440)
    s.box((420,600,1200,800),'#8f6242',0,14);s.box((400,570,1200,616),'#c79166',10,6)
    s.put('Package',560,455,140);s.put('Receipt',1030,450,130)
    s.put('Woman facepalming',30,340,480);s.done('scene-pharmacy')

    s=Scene('#dbeaf6','#d9b98f',620)
    s.put('Window',70,50,260);s.put('Framed picture',900,60,190);s.put('Balloon',760,70,150)
    s.put('Person in bed',372,205,720);s.put('Woman tipping hand',0,268,560)
    s.box((1040,430,1190,740),'#a8744a',14,8);s.put('Teacup without handle',1035,320,130);s.put('Thermometer',1105,362,90)
    s.put('Teddy bear',985,600,190);s.done('scene-sick')

    s=Scene('#bfe3f7','#8bc17d',330)
    s.put('Cloud',150,20,190,shadow=False);s.put('Cloud',760,40,230,shadow=False);s.put('Sun',1010,20,140,shadow=False)
    s.put('Houses',420,130,230);s.put('House with garden',90,140,210);s.put('School',720,90,270);s.put('Deciduous tree',310,150,190);s.put('Deciduous tree',1010,150,200)
    s.box((0,350,W,640),'#6b7680');s.box((0,345,W,362),'#d9dde0');s.box((0,628,W,800),'#d5d0c6')
    for x in range(560,900,74):s.box((x,366,x+44,626),'#f7f7f2',3)
    for x in (20,170,320,980,1110):s.box((x,488,x+90,500),'#eceade',4)
    s.put('Automobile',40,330,330,True)
    s.put('Horizontal traffic light',930,205,150);s.box((1000,330,1012,650),'#56606a',4)
    s.put('Person standing',560,500,270);s.put('Backpack',500,640,120);s.done('scene-road')

    s=Scene('#d8c9b8','#b9b3a9',690)
    for y in range(0,690,46):
        for x in range(-60 if y//46%2 else 0,620,122):s.box((x+3,y+3,x+118,y+42),'#cfb9a2',5)
    s.box((620,0,W,690),'#c5e6f7');s.put('Cityscape',640,230,300,shadow=False);s.put('Deciduous tree',980,300,240);s.box((620,520,W,690),'#6b7680');s.put('Automobile',880,450,260)
    s.box((90,70,500,720),'#1f5fa8',30,14);s.box((120,240,470,470),'#0e2f57',16);s.box((140,260,450,450),'#9fe0ff',10);s.put('Atm sign',225,82,140,shadow=False)
    for i in range(3):
        for j in range(3):s.box((150+j*62,500+i*48,198+j*62,536+i*48),'#dfe7ef',8)
    s.box((350,520,450,540),'#0b2138',6);s.box((350,570,450,630),'#0b2138',8)
    s.put('Woman tipping hand',470,268,560);s.put('Euro banknote',835,350,175);s.done('scene-atm')

    s=Scene('#fdf0d8','#e6c79c',700)
    for x in range(0,W,80):
        for y in range(280,560,70):s.box((x+3,y+3,x+77,y+67),'#fff8e8',6)
    s.box((0,0,W,70),'#7fb8a4');s.box((0,70,380,230),'#93c9b5',16,8);s.box((820,70,W,230),'#93c9b5',16,8);s.put('Window',470,60,230)
    s.put('Man cook',60,150,430);s.put('Woman cook',760,150,430)
    s.box((0,570,W,800),'#fff',0,10);s.box((0,560,W,600),'#b98a63')
    s.box((60,600,420,800),'#59636b',10);s.box((95,640,385,770),'#2f373d',14)
    s.put('Pot of food',130,390,220);s.put('Tomato',800,470,110);s.put('Tomato',880,480,110);s.put('Kitchen knife',980,470,130);s.put('Green salad',660,460,130)
    s.put('Man tipping hand',360,378,450);s.put('Spaghetti',620,420,180);s.done('scene-family')

    s=Scene('#e8e4f6','#cbb89c',640)
    s.put('Window',90,60,250);s.put('Window',860,60,250);s.put('Bar chart',500,60,170)
    for x,y in ((20,40),(1080,30),(700,40)):s.put('Balloon',x,y,170)
    s.put('Woman office worker',30,240,400);s.put('Woman raising hand',790,240,400);s.put('Man office worker',560,210,360)
    s.box((0,640,W,800),'#a8744a',0,12);s.box((0,620,W,660),'#c79166',8)
    s.put('Laptop',60,500,190);s.put('Wrapped gift',940,520,170);s.put('Potted plant',1090,500,130)
    s.put('Man tipping hand',250,318,510);s.put('Birthday cake',545,345,220)
    s.put('Clapping hands',190,470,130);s.put('Clapping hands',700,470,130);s.done('scene-office_party')
    s=background('market')[0]
    s.put('Woman',90,250,480);s.put('Man farmer',650,230,480,True)
    s.box((330,600,W,800),'#a8744a',0,12);s.box((310,575,W,620),'#c79166',8)
    for i,n in enumerate(('Tomato','Tomato','Carrot','Carrot','Bell pepper','Bell pepper','Tomato')):s.put(n,350+i*118,478+(i%2)*14,135)
    s.put('Handbag',60,560,210);s.done('scene-market')

    s=Scene('#e3f1f3','#cfd9d3',640)
    s.put('Window',470,70,230);s.box((830,70,1060,330),'#fff',10,8);s.put('Lungs',860,90,170,shadow=False);s.put('Clipboard',150,110,150)
    s.put('Man facepalming',50,270,520);s.put('Woman health worker',700,210,480,True)
    s.box((480,600,W,800),'#c79166',0,12);s.box((460,580,W,624),'#d9a877',8);s.put('Desktop computer',500,400,220);s.put('Stethoscope',1040,480,130);s.done('scene-doctor')

    s=background('park')[0];s.put('Sun',540,20,170,shadow=False)
    s.put('Playground slide',640,250,330);s.put('Child',120,470,300);s.put('Girl',380,480,290);s.put('Soccer ball',330,660,120)
    s.put('Woman',790,390,420);s.done('scene-playground')

    s=Scene('#f6dcc2','#b98a63',640);s.put('Framed picture',120,90,190);s.put('Framed picture',890,90,190)
    for x in (380,600,820):s.box((x-4,0,x+4,90),'#6b4a35');s.d.ellipse((x-52,70,x+52,150),fill='#ffd977')
    s.put('Man in tuxedo',400,170,420);s.put('Woman red hair',40,250,460);s.put('Man blonde hair',720,250,460,True)
    s.d.ellipse((150,600,1050,900),fill='#fffaf2');s.put('Spaghetti',480,560,230);s.put('Wine glass',330,540,150);s.put('Wine glass',740,540,150);s.put('Memo',690,400,110);s.done('scene-restaurant')

    s=background('city')[0];s.box((0,640,W,800),'#6b7680');s.box((0,632,W,644),'#e8e4da')
    s.box((70,190,730,214),'#4b5a66',6,8)
    for x in (90,700):s.box((x,200,x+14,700),'#4b5a66')
    s.put('Bus stop',20,60,150);s.put('Woman curly hair',40,340,350);s.put('Old man',270,350,340);s.put('Man tipping hand',470,320,410);s.put('Watch',735,395,120)
    s.put('Oncoming bus',850,370,370);s.done('scene-busstop')

    s=Scene('#e4e6f4','#c9c3d6',640);s.box((640,50,1120,400),'#fff',12,10);s.put('Chart increasing',760,80,280,shadow=False);s.put('Window',60,60,240)
    s.put('Woman tipping hand',420,110,420)
    s.put('Man office worker',20,330,400);s.put('Woman office worker',430,370,390);s.put('Man curly hair',800,330,400,True)
    s.box((0,660,W,800),'#c79166',0,12);s.box((0,640,W,680),'#d9a877',8);s.put('Memo',930,560,150);s.put('Laptop',220,560,170);s.put('Hot beverage',640,580,120);s.done('scene-meeting')

    s=background('class')[0];s.put('Man',470,130,420);s.put('Open book',610,430,150)
    s.put('Person raising hand',60,330,430);s.put('Woman raising hand',710,330,430)
    for x in (20,640):
        s.box((x,690,x+540,800),'#a8744a',0,10);s.box((x-10,670,x+550,708),'#c79166',8);s.put('Books',x+60,560,140);s.put('Notebook',x+350,575,125)
    s.done('scene-lesson')

    s=background('room')[0];s.put('Window',800,60,330);s.put('Framed picture',110,90,190);s.put('Couch and lamp',400,270,330)
    s.put('Man',20,300,460);s.put('Broom',330,440,320);s.put('Woman',790,250,440);s.put('Sponge',760,290,120);s.put('Bubbles',930,150,130)
    s.put('Girl',520,520,270);s.put('Teddy bear',700,630,150);s.put('Basket',420,640,150);s.done('scene-cleaning')

if __name__=='__main__':
    if '--names' in sys.argv:print('\n'.join(sorted(used())));sys.exit()
    for l in Path('study/stages.txt').read_text().strip().splitlines():
        id,*rest=l.split('|')
        if not only or id in only:stage(id,*rest)
    if not only or 'photos' in only:photos()
    f=sorted(out.glob('s*-*.webp'));print(len(f),'scenes',sum(x.stat().st_size for x in f)//1024,'KB')
