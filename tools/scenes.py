"""Draws the picture of every topic: study/scenes/ID.svg. People, rooms and things come from tools/draw.py.

  python3 tools/scenes.py [ID ...]
Every detail named in study/scenes.txt has to be visible in the pictures of the task "describe the picture"."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).parent))
from draw import *
W=False  # a woman
CAST=dict(
 ben=dict(hair=('short','brown'),top=NAVY,kind='shirt',legs=INK),
 emre=dict(skin='b',hair=('beard','black'),top=STEEL,kind='shirt',legs=INK),
 olaf=dict(hair=('side','blond'),top=MOSS,kind='sweater',pattern='knit',legs=SLATE),
 kofi=dict(skin='d',hair=('short','black'),top=TEAL,kind='hoodie',legs=NAVY),
 jan=dict(skin='c',hair=('short','black'),top=COPPER,kind='shirt',pattern='checks',legs=INK),
 hans=dict(hair=('bald','grey'),top=MOSS,kind='jacket',legs=SLATE,extra='old glasses'),
 opa=dict(hair=('side','white'),top=NAVY,kind='sweater',legs='#6b5c4a',extra='old mustache'),
 li=dict(skin='e',hair=('side','black'),top=CHALK,kind='shirt',legs=SLATE,extra='glasses'),
 max=dict(hair=('beard','red'),top=BRICK,kind='hoodie',legs=NAVY),
 paul=dict(hair=('curly','dark'),top=GOLD,kind='tee',pattern='print',trim=NAVY,legs=NAVY),
 anna=dict(man=W,hair=('bob','brown'),top=BRICK,kind='sweater',legs=SLATE,extra='earring'),
 mia=dict(man=W,skin='e',hair=('long','dark'),top=TEAL,kind='shirt',legs=INK),
 olga=dict(man=W,hair=('tail','blond'),top=MOSS,kind='shirt',legs=NAVY),
 amina=dict(man=W,skin='b',hair=('hijab',PLUM),top=SAND,kind='sweater',legs='skirt:'+PLUM),
 zoe=dict(man=W,skin='d',hair=('afro','black'),top=GOLD,kind='sweater',legs=NAVY,extra='earring'),
 lena=dict(man=W,hair=('bun','red'),top=STEEL,kind='tee',pattern='stripes',legs=SLATE),
 sara=dict(man=W,skin='c',hair=('curly','black'),top=ROSE,kind='shirt',legs=INK,extra='necklace'),
 ute=dict(man=W,hair=('bob','black'),top=INK,kind='suit',legs='skirt:'+INK,trim=CHALK),
 oma=dict(man=W,hair=('bun','white'),top=PLUM,kind='sweater',legs='skirt:'+SLATE,extra='old glasses'),
 tim=dict(kid=True,hair=('short','blond'),top=BRICK,kind='tee',short=True,legs=NAVY,pattern='stripes'),
 leo=dict(kid=True,hair=('curly','brown'),top=GOLD,kind='hoodie',legs=SLATE),
 ali=dict(kid=True,skin='c',hair=('short','black'),top=MOSS,kind='tee',short=True,legs=NAVY),
 nina=dict(kid=True,man=W,hair=('tail','brown'),top=COPPER,kind='tee',short=True,legs=SLATE),
 eva=dict(kid=True,man=W,hair=('braid','red'),top=TEAL,kind='dress',pattern='dots'),
 mila=dict(kid=True,man=W,skin='d',hair=('afro','black'),top=ROSE,kind='sweater',legs=NAVY))
def who(name,x,y,s=1,**k):
    a={**CAST[name],**k}
    if 'more' in a:a['extra']=a.get('extra','')+' '+a.pop('more')
    if a.get('kid'):a={'k':.84,'slim':.8,**a}
    return body(x,y,s,**a)
def inh(f,dx=0,dy=0,k=1,*a,**kw):return lambda x,y,s:f(x+dx*s,y+dy*s,s*k,*a,**kw)
def cyclist(name,x,y,b=1.2,left=False,c=BRICK,bag_=False,**k):
    m=-1 if left else 1;a={'d':.8*m,'mood':'smile','more':'helmet',**k}
    return bike(x,y,b,c,left,bag_)+who(name,x-30*b*m,y-118*b,b*.72,lean=34*m,L=(x+(38 if m>0 else -46)*b,y-122*b),R=(x+(46 if m>0 else -38)*b,y-118*b),lf=(x+8*b*m,y-24*b),rf=(x-6*b*m,y-58*b),lb=-m,rb=-m,hl='fist',hr='fist',shadow=False,**a)
# Rooms used by several pictures
def office(c='#b9bdb6',y=470):return wall(c,'#7f8a86',y,'carpet')
def class_(txt=('der Baum','die Blume','das Haus'),w=440,x=60,y=480):return wall('#c9c1ae','#8d7a63',y)+board(x,64,w,230,''.join(word(x+34,64+58+i*48,t,33,CHALK,'start') for i,t in enumerate(txt)))
def kitchen(c=NAVY,stove=200,y=412):return wall('#d3cbb8','#8d7a63',480)+tiles(0,160,900,307,'#d3cbb8')+rect(0,0,900,170,'#c9c1ae')+cupboards(0,166,c,(stove-80,stove+80) if stove else None)+(hood(stove,0,140) if stove else '')
def cafe(c='#7d5a48'):return wall(c,'#5e4a3b',500)+panels(360,140,mix(c,.22))
def exam_room(watch=True):return wall('#c3c2b3','#8d7a63',480)+window(640,70,170,170,view=tree(720,250,.8))+(clock(500,110,32) if watch else '')+poster(80,70,120,150,CHALK,rect(0,0,120,34,NAVY)+word(60,24,'B1',22)+''.join(rect(14,50+i*20,(90,76,84,60)[i],7,STEEL) for i in range(4)))+notes(250,90,7,8,150,110)
def shopshelf(x,y,w,rows=4,seed=5,h=62):return shelf(x,y,w,rows,seed,h,(CHALK,STEEL,MOSS,COPPER,'#d7cbb0',BRICK,GOLD),True,'#8a8f8c',False)
def village(y=360):return sky(sun=(770,90,34),y=y)+hill(y+10,90,'#a3ab7d',3)+hill(y+30,46,'#8f9a6c',5)+rect(0,y+40,900,600,'#8f9a6c')
def townhouses(y=330,x=-10,seed=2):return houses(x,y,((130,170),(110,210),(150,150),(120,200),(140,170),(110,220),(150,160)),(SAND,STEEL,'#b98c66',GREY,'#a9a28e'),seed)
def park(y=330,sun=(780,86,36)):return sky(sun=sun,y=y)+hill(y+8,44,'#a3ab7d',2)+tree(90,y+30,1.25)+tree(640,y+16,1.0)+tree(820,y+34,1.2)+rect(0,y+20,900,600,'#8f9a6c')+grass(y+40,k=70)

# ---- Describe the picture
def s_pharmacy():
    o=wall('#c9c1ae','#8f8674',470,'tiles')+shelf(440,40,430,4,5,62,(CHALK,STEEL,MOSS,COPPER,'#d7cbb0',BRICK),True)
    o+=rect(66,46,198,128,'#15181a',6,.15)+rect(62,42,198,128,MOSS,6)+path('M70 50 h182 v112 h-182Z',stroke=CHALK,w=2)+rect(143,62,36,88,CHALK)+rect(117,88,88,36,CHALK)+plant(338,480,1.0)
    o+=who('sara',660,430,1.22,skin='b',hair=('bun','black'),top=CHALK,kind='coat',L=(520,302),R=(748,386),d=-.75,mood='talk',li=lambda x,y,s:rect(x-52,y-26,64,46,CHALK,2)+rect(x-52,y-26,64,13,BRICK,2)+rect(x-44,y-4,34,5,STEEL)+rect(x-44,y+6,22,4,STEEL),extra='badge earring')
    o+=rect(390,384,510,20,DARKWOOD)+rect(390,384,510,4,lite(DARKWOOD,.25))+rect(410,404,490,196,WOOD)+rect(440,430,190,150,mix(WOOD,.14),3)+rect(660,430,210,150,mix(WOOD,.14),3)+path('M448 438 h174 v134 h-174Z M668 438 h194 v134 h-194Z',stroke=mix(WOOD,.35),w=2)
    o+=till(820,386,.86)+bottle(470,384,.5,'#8a5a30')+bottle(492,384,.5,TEAL)+rect(560,366,30,18,CHALK)+rect(566,358,24,8,BRICK)+rect(700,374,60,10,CHALK)
    return o+who('mia',215,478,1.32,skin='a',top=COPPER,kind='jacket',legs=NAVY,L=(172,214),R=(312,474),d=.7,mood='ill',tilt=-5,hr='fist',ri=inh(bag,2,2,.8,BRICK),extra='')
def s_sick():
    o=wall('#9fb0b2','#8d7a63',500)+window(90,70,190,190,'#c6d3d2',tree(140,262,.8),GOLD)+shelf(650,60,200,2,7,58)+car(745,126,.27,BRICK)+frame(345,84,104,80,0)+poster(494,74,74,94,'#c7ccb4',oval(37,46,24,None,GOLD)+oval(29,42,3)+oval(45,42,3)+path('M27 54 q10 8 20 0',stroke=INK,w=3))
    o+=rug(470,566,230,26,TEAL)+bed(585,526,530,NAVY,1)
    o+=who('olga',560,424,1.16,hair=('tail','brown'),L=(480,400),R=(742,322),d=.85,tilt=9,lean=22,arms='l',sit='',top=MOSS,kind='sweater')
    o+=head(748,368,1.0,'a',('short','brown'),-.3,'ill',76)+path('M718 362 q-14 16 -34 22',stroke=SKIN['a'],w=20)
    o+=path('M322 464 L322 396 Q420 356 540 380 Q640 370 700 396 L716 464Z',NAVY)+''.join(path(f'M{a} {b} q30 18 20 {c}',stroke=mix(NAVY,.3),w=2.4) for a,b,c in((372,386,60),(452,378,70),(560,384,64),(630,386,60)))+path('M700 396 L716 464 L676 464 L664 384Z',STEEL)+''.join(oval(a,b,4,None,lite(NAVY,.4)) for a in range(340,660,44) for b in(410+a%3*8,440))
    k,_=joint((612,276),(752,336),81,77,None);m=mix(MOSS,.3)
    o+=line(m,28,(620,284),k,(738,330),cap='butt')+line(MOSS,24,(612,276),k,(738,330),cap='butt')+oval(612,276,12,None,MOSS)+oval(*k,12,None,MOSS)+line(lite(MOSS,.12),26,part(k,(738,330),.86),(738,330),cap='butt')+hand(k,(738,330),1.0,SKIN['a'],'r')
    o+=rect(116,404,130,12,DARKWOOD,2)+rect(128,416,10,112,DARKWOOD)+rect(224,416,10,112,DARKWOOD)+rect(128,470,106,8,DARKWOOD)+mug(160,404,1.1)+bottle(212,404,.56,'#8a5a30')+books(182,470,.7,k=2)
    return o+at(440,584,1.1,oval(0,0,34,20,'#a67c5a')+oval(0,-28,20,18,'#a67c5a')+oval(-16,-42,7,None,'#a67c5a')+oval(16,-42,7,None,'#a67c5a')+oval(0,-22,9,7,lite('#a67c5a',.4))+oval(-7,-32,2.2)+oval(7,-32,2.2)+oval(0,-25,3,2.2)+oval(0,2,18,12,lite('#a67c5a',.3)))+car(560,582,.34,MOSS)+beachball(300,566,20)
def s_road():
    o=sky()+townhouses(300)+street(300,(346,490))+''.join(poly(CHALK,(420+i*56,348),(452+i*56,348),(440+i*66,486),(400+i*66,486)) for i in range(6))+car(190,462,1.12,COPPER)
    o+=light3(852,552,400)+tree(60,336,.7)+tree(330,336,.62)+streetlamp(30,590,250)+signpost(480,342,'Schule',NAVY,96,84)
    return o+rect(664,318,62,86,BRICK,14)+who('tim',690,452,1.0,top=NAVY,kind='jacket',short=False,pattern='',legs=SLATE,d=-.9,mood='calm',lf=(672,574),rf=(706,578),more='straps')+birds((420,60),(450,74),(700,50))
def s_atm():
    o=sky(clouds=((640,70,.8),))+houses(430,360,((120,190),(100,240),(130,170),(140,220)),(SAND,'#b98c66',STEEL,GREY))+street(360,(420,492),mark=False)+car(760,478,.8,STEEL,True)+tree(560,392,.8)
    o+=rect(0,0,390,560,'#8a8577')+''.join(rect(0,y,390,3,mix('#8a8577',.2)) for y in range(70,560,70))+''.join(rect((70 if i%2 else 130)+a*140,y,3,70,mix('#8a8577',.2)) for i,y in enumerate(range(0,560,70)) for a in range(3) if (70 if i%2 else 130)+a*140<390)+rect(384,0,6,560,mix('#8a8577',.4))+rect(0,552,390,10,mix('#8a8577',.35))
    o+=rect(44,104,282,412,mix(NAVY,.45),8)+rect(50,110,270,400,NAVY,6)+rect(50,110,270,62,mix(NAVY,.4),6)+word(185,152,'Geldautomat',33)+rect(82,196,206,120,INK,6)+rect(92,206,186,100,STEEL)+rect(108,222,96,12,CHALK)+rect(108,246,140,8,CHALK,0,.7)+rect(108,264,120,8,CHALK,0,.7)+poly('#fff',(100,306),(150,206),(176,206),(126,306),o=.14)
    o+=rect(82,336,120,86,GREY,4)+''.join(rect(92+c*36,344+r*19,28,13,CHALK,2) for r in range(4) for c in range(3))+rect(222,344,66,14,INK,2)+rect(232,350,40,3,MOSS)+rect(222,378,66,20,INK,2)+rect(232,386,46,26,'#a9b48e')+rect(236,390,38,14,mix('#a9b48e',.15))+rect(70,440,230,50,mix(NAVY,.2),4)+card(110,465,.9,BRICK)+card(160,465,.9,GOLD)
    f=lambda a,v,c:at(505,372,1.05,euro(0,-2,1,v,c),a)
    return o+who('anna',500,470,1.34,hair=('bob','red'),top=BRICK,kind='jacket',legs=INK,L=(470,362),R=(536,362),d=-.35,tilt=-3,hl='fist',hr='fist',held=f(-60,'20','#7f9bb0')+f(-86,'50','#c48b4a')+f(-114,'10','#b5695a'),more='scarf',trim=SAND)
def s_family():
    o=kitchen(NAVY,200)
    o+=rect(566,190,150,8,DARKWOOD)+''.join(bottle(590+i*24,190,.4,c) for i,c in enumerate(('#8a5a30',MOSS,BRICK)))+mug(680,190,.7,GOLD,False)+''.join(line(GREY,4,(330+i*26,214),(330+i*26,262))+oval(330+i*26,270,(9,7,10)[i],13,(GREY,DARKWOOD,GREY)[i]) for i in range(3))+rect(312,208,90,6,INK,3)
    o+=who('emre',205,440,1.22,L=(150,362),R=(292,350),d=.3,mood='smile',hr='fist',more='apron',trim=SAND)
    o+=who('olga',480,440,1.18,hair=('tail','brown'),top=BRICK,kind='tee',short=False,L=(446,392),R=(540,384),d=.3,mood='smile',hr='fist',more='apron',trim=CHALK)
    o+=who('leo',735,452,1.02,top=COPPER,L=(690,330),R=(782,392),d=-.5,mood='laugh',hl='fist',held=''.join(line('#dcb25c',3,(690+a*.3,344),(690+a,232)) for a in(-26,-19,-12,-5,2,9,16,23)))
    o+=counter(412,NAVY,stove=190)+pot(134,408,.95)+pan(286,408,.95)+line(WOOD,6,(292,352),(276,396))
    o+=rect(410,396,160,11,WOOD,3)+''.join(round_('#b5402f',x,388,13) for x in(426,452,560))+oval(496,393,15,7,'#b5402f')+oval(496,392,10,4,'#d9826d')+poly('#dfe6e4',(536,370),(502,394),(500,388),(530,364))+plate(640,402,1,salad())+glass(830,406,1,'#c9d3c6')+bread(870,406,.6)
    return o
def s_office_party():
    o=office()+window(60,60,230,190,view=houses(60,250,((80,90),(70,120),(80,70)),(SAND,GREY,STEEL)))+shelf(660,60,200,2,11,66)+rect(384,70,190,110,CHALK,3)+path('M376 62 h206 v126 h-206Z',stroke=GREY,w=6)+line(COPPER,5,(400,160),(440,130),(480,142),(556,90))+garland(300,30,660,30,9)+balloon(610,130,GOLD,1)+balloon(636,100,BRICK,1)
    o+=who('sara',120,440,1.1,skin='b',hair=('long','black'),top=MOSS,L=(104,320),R=(138,316),d=.6,mood='laugh',extra='')
    o+=who('jan',770,440,1.14,top=STEEL,pattern='',L=(752,316),R=(788,320),d=-.6,mood='laugh')
    o+=who('anna',560,450,1.12,hair=('bob','blond'),top=BRICK,kind='dress',pattern='dots',L=(534,312),R=(588,312),d=-.6,mood='laugh')
    o+=who('max',330,450,1.18,top=NAVY,kind='shirt',legs=INK,L=(302,388),R=(428,388),d=.6,mood='laugh')
    o+=cake(368,388,1,5)+hand((250,380),(306,390),1.1,SKIN['a'],'l')+hand((470,380),(428,390),1.1,SKIN['a'],'r')
    return o+rect(0,500,900,18,WOOD)+rect(0,500,900,4,lite(WOOD,.25))+rect(0,518,900,82,DARKWOOD)+''.join(rect(a,530,170,62,mix(DARKWOOD,.12),3) for a in(30,240,470,690))+monitor(226,502,1,True)+keyboard(120,516,1.1)+gift(520,502,.8,MOSS,CHALK)+paper(700,504,1)+paper(730,506,1,8)+mug(620,502,1,COPPER)+plant(850,502,.55)+plate(420,506,.8)
def s_market():
    o=sky(sun=(60,80,30),clouds=((330,60,.8),))+houses(0,330,((140,190),(120,230),(150,180),(130,220),(140,190),(120,230),(120,180)),('#b98c66',SAND,GREY,STEEL,'#a9a28e'))+rect(0,330,900,270,'#a49d8e')+''.join(path(f'M{x} {y} q10 -5 20 0',stroke=mix('#a49d8e',.16),w=2) for y in range(346,600,16) for x in range((y//16%2)*13-10,900,27))
    o+=rect(380,90,12,420,DARKWOOD)+rect(872,90,12,420,DARKWOOD)+who('hans',300,300,.44,d=.5,shadow=False)+who('lena',350,304,.42,d=-.5,shadow=False)
    o+=who('emre',650,420,1.2,hair=('beard','grey'),top=CHALK,L=(560,362),R=(748,352),d=-.7,mood='talk',more='apron',trim=MOSS)
    o+=''.join(poly(BRICK if i%2 else CHALK,(360+i*54,56),(414+i*54,56),(414+i*54,126),(360+i*54,126))+oval(387+i*54,126,27,15,BRICK if i%2 else CHALK)+rect(360+i*54,56,3,72,'#15181a',0,.1) for i in range(10))+rect(352,46,560,14,DARKWOOD)+rect(352,46,560,4,lite(DARKWOOD,.25))+poster(700,150,86,50,CHALK,word(43,22,'Frisch',18,MOSS)+word(43,42,'1,99 €',18,BRICK))
    o+=poly(WOOD,(400,410),(872,410),(900,470),(372,470))+rect(372,470,528,130,DARKWOOD)+rect(372,470,528,8,mix(DARKWOOD,.3))+''.join(rect(x,478,2,122,mix(DARKWOOD,.3)) for x in range(420,900,48))
    o+=poly(mix(WOOD,.35),(414,404),(556,404),(552,458),(398,458))+''.join(round_('#b5402f',420+i*24+(r%2)*10,408+r*17,14) for r in range(3) for i in range(5))
    o+=poly(mix(WOOD,.35),(570,404),(712,404),(716,458),(566,458))+at(644,454,1.32,carrots(7),0)
    o+=poly(mix(WOOD,.35),(726,404),(858,404),(876,458),(730,458))+''.join(pepper(748+i*30+(r*8),416+r*22,('#c9a23c','#b5402f',MOSS)[(i+r)%3]) for r in range(2) for i in range(4))+''.join(rect(x,452,44,24,CHALK,2)+word(x+22,470,t,15,INK) for x,t in((452,'2,49'),(620,'1,20'),(780,'0,99')))
    return o+who('anna',200,478,1.32,top=NAVY,kind='jacket',L=(110,470),R=(330,372),d=.75,mood='smile',hl='fist',li=lambda x,y,s:path(f'M{x-16} {y+4} q-14 -34 -4 -56 M{x} {y+4} q2 -40 12 -54',stroke=MOSS,w=9)+bag(x,y+4,1.1),more='scarf',trim=GOLD)+crate(420,592,1,tomatoes(3))+basket(860,596,.8,''.join(round_('#8a9a4c',-24+i*16,-6,10) for i in range(4)))
def s_doctor():
    o=wall('#b4c0bd','#8f8674',480,'tiles')+rect(74,65,150,190,'#15181a',0,.15)+rect(70,60,150,190,CHALK)+word(145,112,'E',50,INK)+word(145,152,'F P',32,INK)+word(145,186,'T O Z',24,INK)+word(145,214,'L P E D',17,INK)+word(145,236,'F E L O P',12,INK)+window(620,56,220,180,view=tree(690,240,.75),curtain=TEAL)+rect(330,70,110,150,STEEL,4)+rect(374,92,22,106,CHALK)+rect(332+22,134,66,22,CHALK)
    o+=shelf(470,80,100,2,9,52,(CHALK,STEEL,MOSS,BRICK),True)+chair(240,412,1.12)+who('ben',245,404,1.12,top=COPPER,L=(192,216),R=(306,218),d=.7,mood='ill',sit='right',lean=10,tilt=8,rb=None)
    o+=rect(640,250,130,170,DARKWOOD,14)+who('zoe',700,452,1.16,skin='c',hair=('bun','black'),top=CHALK,kind='coat',L=(612,398),R=(764,400),d=-.75,mood='talk',extra='glasses badge',sit='',hl='fist',over=path('M672 284 Q664 342 690 358 Q716 352 716 284',stroke=INK,w=5)+oval(690,364,9,None,GREY))
    o+=desk(705,600,410,190)+paper(620,410,1)+line(NAVY,5,(606,392),(622,408))+monitor(840,410,1.0,True)+mug(760,410,.8,TEAL,False)+plant(548,410,.42)+books(730,412,.55,k=2)
    return o
def s_playground():
    o=park(300)+path('M0 480 Q300 430 900 470 V600 H0Z','#c6b591')+path('M0 486 Q300 436 900 476',stroke=mix('#c6b591',.16),w=3)+fence(0,344,900,40,mix(WOOD,.1))+birds((330,90),(360,76),(560,110))
    o+=rect(150,214,14,250,DARKWOOD)+rect(216,214,14,250,DARKWOOD)+''.join(rect(150,y,80,9,WOOD) for y in(270,310,350,390,430))+rect(140,206,112,14,BRICK)+rect(140,150,8,60,BRICK)+rect(140,150,100,8,BRICK)+rect(180,158,6,50,BRICK)+rect(216,158,6,50,BRICK)+path('M236 210 C300 250 320 430 400 446',stroke=mix(STEEL,.3),w=34,cap='butt')+path('M236 206 C300 246 320 424 400 440',stroke=STEEL,w=26,cap='butt')+path('M240 200 C306 240 326 416 400 432',stroke=lite(STEEL,.4),w=3)
    o+=line(DARKWOOD,9,(560,440),(590,230))+line(DARKWOOD,9,(620,440),(590,230))+line(DARKWOOD,9,(590,232),(720,232))+line(DARKWOOD,9,(720,232),(700,440))+line(DARKWOOD,9,(720,232),(750,440))+line(GREY,2.4,(640,234),(640,372))+line(GREY,2.4,(676,234),(676,372))+rect(634,372,48,7,BRICK,2)
    o+=who('tim',400,464,.86,d=.8,mood='laugh',L=(330,330),R=(470,340),lf=(376,570),rf=(424,556))+who('nina',590,470,.84,skin='c',hair=('tail','black'),d=-.8,mood='laugh',L=(520,350),R=(656,360),lf=(572,566),rf=(612,574))+ball(496,318,24)
    return o+bench(800,580,.98)+who('mia',790,470,1.0,skin='a',top=MOSS,kind='jacket',legs=NAVY,L=(748,470),R=(826,466),d=-.8,mood='smile',sit='front')+at(872,586,.6,backpack(0,0,1,BRICK))+sand(80,580,.7)
def s_restaurant():
    o=wall('#7d5a48','#5e4a3b',500)+panels(330,170,mix('#7d5a48',.2))+shelf(60,60,200,2,9,70,(MOSS,'#4d5a3c',BRICK,SAND),False)+window(620,60,210,170,'#3f5160',houses(620,230,((70,80),(70,110),(70,70)),(SLATE,INK,SLATE)),BRICK)+frame(320,90,70,60,1)
    o+=who('ben',450,430,1.18,skin='b',hair=('short','black'),top=CHALK,kind='shirt',L=(424,322),R=(486,316),d=-.2,mood='smile',tilt=-3,hr='fist',more='apron',trim=INK,held=rect(420,292,58,46,INK,3)+rect(425,297,48,36,CHALK)+''.join(line(STEEL,2,(430,304+i*8),(462-i*6,304+i*8)) for i in range(4)))+line(COPPER,5,(486,300),(464,322))
    o+=chair(150,448,1.15)+who('lena',170,446,1.14,top=MOSS,kind='dress',pattern='',L=(236,400),R=(286,398),d=.85,mood='laugh',sit='right',extra='necklace earring')
    o+=chair(750,448,1.15,right=False)+who('jan',728,446,1.16,hair=('beard','black'),top=STEEL,kind='shirt',pattern='',L=(612,398),R=(690,402),d=-.85,mood='laugh',sit='left')
    o+=path('M236 404 H664 L684 520 Q450 548 216 520Z',CHALK)+path('M236 404 H664 L668 424 H232Z',lite(CHALK,.4))+''.join(path(f'M{a} 424 q-4 50 {b} 104',stroke=mix(CHALK,.13),w=2.4) for a,b in((270,-14),(350,-6),(450,0),(550,6),(630,14)))+plate(352,410,1.12,pasta())+wine(278,414,1.1)+wine(622,414,1.1)+plate(560,412,.95,salad())+rect(470,378,16,34,CHALK)+path('M478 352 q9 14 0 24 q-9 -10 0 -24Z','#e8a53f')+oval(478,366,26,None,'#ffe9b0',.22)+vase(430,410,.6)+bread(310,424,.4)
    return o+pendant(450,102,COPPER,1)
def s_busstop():
    o=sky()+houses(-20,330,((140,200),(120,240),(150,180),(130,230),(150,190),(120,240),(150,190)),(STEEL,SAND,'#b98c66',GREY,'#a9a28e'))+street(330,(340,466))+bus(272,446,1.05)+tree(640,350,.6)
    o+=rect(786,130,12,440,GREY)+oval(792,572,20,6,INK)+oval(792,112,48,None,MOSS)+oval(792,112,40,None,GOLD)+oval(792,112,34,None,'#e6c06a')+word(792,132,'H',56,MOSS)+rect(752,186,80,100,CHALK,3)+rect(752,186,80,20,MOSS,3)+''.join(rect(760,y,(52,60,44,58,50)[i],5,STEEL) for i,y in enumerate(range(216,276,12)))
    o+=who('zoe',700,420,.98,hair=('curly','black'),top=BRICK,kind='jacket',legs=INK,L=(664,428),R=(740,424),d=-.8,hr='fist',ri=inh(bag,0,2,.72,SAND),more='scarf',trim=GOLD)
    o+=who('hans',380,420,1.0,L=(346,428),R=(414,424),d=-.8,mood='calm')
    return o+who('ben',548,424,1.08,skin='b',top=NAVY,kind='suit',L=(556,322),R=(612,436),d=-.5,mood='ill',tilt=-5,hr='fist',ri=lambda x,y,s:rect(x-31,y+8,62,46,DARKWOOD,4)+path(f'M{x-14} {y+9} v-9 h28 v9',stroke=DARKWOOD,w=6)+rect(x-31,y+24,62,3,mix(DARKWOOD,.4))+rect(x-5,y+20,10,9,GOLD,2))+f'<g transform="rotate(8 541 326)">{rect(534,314,13,22,INK)}{oval(541,325,9,None,CHALK)}{ring(541,325,9,2,GOLD)}</g>'+line(INK,2,(541,325),(541,319))+line(INK,2,(541,325),(545,327))
def s_meeting():
    o=office()+screenw(60,50,390,250,''.join(rect(96,90+i*43,330,1.5,GREY,0,.6) for i in range(4))+line(GREY,4,(100,90),(100,262),(414,262))+''.join(rect(120+i*50,262-h,32,h,c)+rect(120+i*50,262-h,5,h,lite(c,.3)) for i,(h,c) in enumerate(((50,STEEL),(82,STEEL),(70,STEEL),(118,COPPER),(150,COPPER))))+line(BRICK,6,(130,196),(184,160),(238,174),(292,126),(350,92))+''.join(oval(a,b,6,None,BRICK) for a,b in((130,196),(184,160),(238,174),(292,126),(350,92)))+word(110,80,'Plan 2027',22,NAVY,'start'))
    o+=window(690,60,150,170,view=houses(680,230,((60,90),(60,120),(60,70)),(SAND,GREY,STEEL)))+plant(620,486,1.2)+clock(590,96,28)
    o+=who('ute',520,430,1.18,top=BRICK,L=(338,214),R=(562,400),d=-.3,mood='talk',hl='point',legs=INK)
    o+=who('jan',150,498,1.05,top=STEEL,pattern='',L=(96,498),R=(196,500),d=.8,mood='smile',sit='')
    o+=who('olga',330,500,1.02,L=(284,504),R=(372,504),d=.8,sit='')
    o+=who('emre',752,502,1.1,hair=('beard','brown'),top=NAVY,L=(690,506),R=(790,508),d=-.8,extra='glasses',tilt=-5,sit='',hl='fist')
    o+=poly(WOOD,(24,500),(876,500),(900,540),(0,540))+rect(24,500,852,3,lite(WOOD,.3))+rect(0,538,900,62,DARKWOOD)+rect(0,538,900,5,mix(DARKWOOD,.35))
    o+=poly('#15181a',(646,510),(748,510),(756,536),(636,536),o=.15)+poly(CHALK,(640,506),(742,506),(750,532),(630,532))+''.join(line(STEEL,3,(652,512+i*7),(700+i*6,512+i*7)) for i in range(3))+line(INK,5,(688,482),(702,518))+hand((730,470),(700,500),1.05,SKIN['b'],'l','fist')
    for a,b,c in(((60,470),(98,504),'c'),((230,470),(192,508),'c'),((250,470),(290,510),'a'),((410,470),(368,510),'a'),((830,470),(794,510),'b')):o+=hand(a,b,1,SKIN[c],'l')
    return o+mug(230,520,.9,COPPER)+tablet(496,516,.9)+glass(580,526,.9,'#c9d3c6')+paper(420,532,.9,-6)
def s_lesson():
    o=class_()+path('M300 262 v-60 M300 206 q-44 -10 -26 -50 q20 -40 52 0 q22 40 -26 50 M350 262 h60 v-44 h-60Z M344 218 l36 -30 l36 30',stroke=CHALK,w=4)+window(690,60,150,170,view=tree(740,234,.7))+clock(590,110,28)
    o+=who('hans',440,440,1.18,hair=('short','grey'),top=NAVY,L=(334,226),R=(508,414),d=.75,mood='smile',extra='glasses')
    o+=who('nina',650,470,1.0,L=(588,262),R=(688,458),d=-.85,mood='laugh')
    o+=who('ali',822,474,1.02,L=(762,262),R=(860,460),d=-.85,mood='smile')
    return o+rect(556,462,344,18,'#a07a56',2)+rect(556,462,344,4,lite('#a07a56',.3),2)+rect(570,480,14,120,INK)+rect(730,480,14,120,INK)+rect(886,480,14,120,INK)+book(652,466,1)+book(818,466,1,NAVY)+books(736,464,.62,(STEEL,COPPER),2)+pens(884,464,.7)+backpack(600,598,.8,BRICK)
def s_cleaning():
    o=wall('#b7b9ab','#a07a56',450)+window(80,50,240,230,view=tree(130,282,.9)+tree(270,282,.7))+frame(490,74,130,86,0)+floorlamp(800,446,SAND,250)
    o+=sofa(590,440,290,NAVY,1)+who('olga',190,424,1.1,hair=('tail','black'),kind='tee',top=MOSS,legs=SLATE,short=True,L=(118,398),R=(262,168),d=.5,mood='smile',hl='fist',li=lambda x,y,s:rect(x-28,y+20,56,58,STEEL,3)+rect(x-28,y+20,56,8,lite(STEEL,.3))+path(f'M{x-28} {y+22} q28 -44 56 0',stroke=INK,w=4),ri=lambda x,y,s:poly(GOLD,(x-24,y-24),(x+20,y-28),(x+24,y+14),(x-18,y+20))+path(f'M{x-14} {y-16} l24 26 M{x+2} {y-20} l14 18',stroke=mix(GOLD,.2),w=2))
    o+=who('emre',470,424,1.14,hair=('beard','brown'),kind='tee',top=STEEL,legs=INK,short=True,L=(428,352),R=(502,420),d=.6,lean=8,hl='fist',hr='fist',held='')
    o+=line(mix(GREY,.2),10,(420,336),(620,548))+line(lite(GREY,.3),3,(418,336),(616,546))+hand((400,380),(426,350),1.15,SKIN['b'],'l','fist')+hand((530,400),(506,424),1.15,SKIN['b'],'r','fist')+poly(INK,(590,540),(660,540),(676,560),(586,560))+rect(590,540,70,5,SLATE)+path('M420 336 C330 330 300 480 372 536',stroke=INK,w=8)+oval(378,580,70,8,'#15181a',.2)+rect(326,526,104,48,BRICK,18)+rect(340,532,50,10,lite(BRICK,.3),5)+oval(350,574,14,None,INK)+oval(408,574,14,None,INK)+oval(350,574,5,None,GREY)+oval(408,574,5,None,GREY)
    o+=who('leo',770,508,.86,hair=('curly','blond'),top=COPPER,kind='tee',short=True,legs=NAVY,L=(706,496),R=(812,490),d=-.7,mood='smile',sit='kneel')
    return o+poly(WOOD,(800,508),(892,508),(884,584),(808,584))+rect(796,502,100,12,DARKWOOD,3)+ball(850,494,18)+rect(818,480,18,18,GOLD,2)+rect(864,484,18,18,TEAL,2)+car(690,536,.3,MOSS)+rect(690,566,22,22,BRICK,3)+rect(716,570,18,18,GOLD,3)
# ---- Topics for the talk
def bubbles(*p):return ''.join(speech(x,y,w,h,c,l,word(x,y-h/2+7,t,20,INK if c in(CHALK,GOLD,SAND) else CHALK)) for x,y,w,h,c,l,t in p)
def s_lernen():
    o=wall('#c4b49a','#8d7a63',470)+window(60,70,170,180,view=houses(60,250,((80,90),(110,130)),(SAND,STEEL)),curtain=TEAL)+shelf(620,60,220,3,5,56)+notes(320,80,3,12,220,130)
    for x,y,t,c in((350,60,'der',NAVY),(420,56,'die',BRICK),(490,60,'das',MOSS)):o+=poster(x,y,54,34,c,word(27,24,t,20),(x%7)-3)
    o+=who('anna',440,450,1.25,L=(360,440),R=(530,420),d=-.25,mood='smile',sit='',hr='fist',more='phones',ri=lambda x,y,s:line(GOLD,5,(x-2,y+8),(x-8,y-22)))
    o+=desk(450,600,760,150)+book(420,452,1.35,BRICK)+laptop(640,452,1.15,o=word(0,-40,'Deutsch B1',15,NAVY)+rect(-30,-34,60,5,COPPER)+rect(-30,-25,44,5,STEEL))+mug(240,452,1.2,GOLD)+books(150,452,.95)+pens(770,452,.9)+plant(810,452,.55)+paper(540,452,1,6)+phone(300,438,.9,t=70)
    return o
def s_shopping():
    o=wall('#aebbb8','#a07a56',460)+window(70,60,180,170,'#3f5160',houses(60,230,((80,80),(120,120)),(SLATE,INK)),GOLD)+frame(560,70,100,74,1)+frame(690,84,70,86,3)+floorlamp(840,476,SAND,270)+rug(440,560,330,30)
    o+=sofa(450,480,330,NAVY,1.12,(GOLD,BRICK))+who('mia',440,420,1.1,L=(410,410),R=(560,330),d=.35,mood='smile',sit='front',ri=lambda x,y,s:card(x,y-4,1.0,BRICK,-12),hr='fist')+laptop(420,440,1.05,True)
    o+=box(140,560,1.2,t='Paket')+box(150,484,.8,90,56)+box(760,580,1.25,96,70,open_=True)+at(760,506,1,path('M-22 0 L-16 -44 Q0 -56 16 -44 L22 0Z',TEAL)+path('M-10 -46 Q0 -36 10 -46',stroke=mix(TEAL,.4),w=2))
    return o+bubbles((640,300,150,52,CHALK,True,'Bestellt!'))+cat(265,560,.95)
def s_car():
    o=sky(sun=(100,80,30))+townhouses(320)+street(320,(336,470))+at(0,0,1,path('M0 250 H900',stroke=SLATE,w=2))+rect(0,440,900,4,GREY)+rect(0,426,900,3,GREY)
    o+=bus(560,444,1.18,BRICK,'4  Zentrum',True)+tree(700,346,.8)+tree(860,346,.95)+streetlamp(610,340,150)
    return o+cyclist('kofi',300,590,1.32,c=GOLD,bag_=True)+cyclist('lena',690,584,1.28,c=TEAL,top=ROSE,pattern='')+birds((420,60),(452,78))
def home_desk(who_='olaf',**k):
    return wall('#c4b49a','#a07a56',470)+window(50,70,150,170,view=tree(110,240,.8),curtain=BRICK)+shelf(270,80,150,2,8,54)+who(who_,215,452,1.15,L=(160,452),R=(262,452),d=.4,mood='smile',sit='',**k)+desk(220,600,390,146)+laptop(286,456,1.1)+mug(110,456,1.1,GOLD)+cat(370,456,.66,left=True)+plant(60,456,.4)
def s_office():
    b=office()+at(450,0,1,window(200,70,190,170,view=houses(190,240,((70,120),(80,160),(70,100)),(STEEL,SAND,GREY)))+clock(130,110,28))+who('ute',650,430,1.05,L=(620,300),R=(700,320),d=.5,mood='talk',legs=INK,ri=inh(mug,0,16,1,COPPER,False),hr='fist')+who('jan',800,450,1.05,top=CHALK,pattern='',L=(750,452),R=(846,452),d=-.7,mood='laugh',sit='')+desk(720,600,520,146,'#8a8f8c')+monitor(830,456,1.1,True)+keyboard(740,462,.9)+paper(620,456,1)+books(560,456,.6)
    return split(home_desk(),b)
def s_sports():
    o=park(300)+path('M0 600 Q260 470 560 470 T900 420 V470 Q700 520 520 600Z','#c6b591')+tree(300,330,.8)+birds((420,80),(455,100))
    for i,(k,x) in enumerate((('lena',590),('emre',690),('sara',790))):o+=mat(x,548,110,(TEAL,PLUM,NAVY)[i])+who(k,x,392,.78,l=(-30,-215),r=(30,-215),top=(ROSE,TEAL,GOLD)[i],kind='tee',short=True,pattern='',mood='smile',legs=INK,shoes=CHALK)
    return o+who('olaf',250,392,1.02,kind='tee',top=BRICK,pattern='',short=True,legs=INK,sit='run',l=(-70,-60),r=(76,-92),hl='fist',hr='fist',d=.8,mood='smile',lean=14,shoes=CHALK,more='phones')+bench(120,470,.7)
def s_kids():
    o=wall('#b9bdb0','#a07a56',460)+window(620,60,190,180,view=tree(700,246,.9),curtain=GOLD)+frame(120,80,120,86)+shelf(330,80,200,2,12,56)+rug(420,562,340,30,TEAL)
    o+=who('olga',760,384,1.06,L=(712,384),R=(800,330),d=-.7,mood='sad',hl='fist')+sofa(360,484,350,MOSS,1.1,(COPPER,SAND))
    o+=who('tim',290,436,.84,sit='front',l=(-14,-66),r=(26,-66),mood='calm',tilt=6,d=.1,hl='fist',hr='fist',held=phone(292,372,1,t=0))+who('nina',430,436,.84,sit='front',l=(-24,-66),r=(16,-66),mood='laugh',d=-.2,hl='fist',hr='fist',held=phone(428,372,1))
    return o+at(150,560,1,ball(0,-24,24))+books(560,570,.8)+at(620,560,1,'')
def farm(x=0,y=380):return at(x,0,1,rect(60,y-130,190,130,BRICK)+''.join(rect(60,y-130+i*16,190,1.6,mix(BRICK,.2)) for i in range(8))+poly(mix(BRICK,.5),(46,y-126),(90,y-196),(220,y-196),(264,y-126))+rect(120,y-80,70,80,CHALK)+path(f'M120 {y-80} h70 v80 h-70Z M120 {y-80} l70 80 M190 {y-80} l-70 80',stroke=BRICK,w=5)+rect(140,y-168,30,28,mix(BRICK,.7)))
def s_living():
    a=sky(clouds=((120,80,.8),))+houses(-10,350,((90,250),(100,300),(90,220),(110,280),(100,240)),(STEEL,SAND,GREY,'#b98c66','#a9a28e'))+street(350,(366,480))+car(300,462,.95,NAVY)+bus(130,460,.8)+who('kofi',360,452,.72,sit='walk',d=.8,l=(-50,-30),r=(56,-40))+light3(60,580,260,2)+who('ute',230,480,.72,d=.6,sit='walk',legs=INK,hr='fist',ri=inh(bag,0,2,.6))
    b=village()+farm(420,390)+tree(850,400,1.0)+fence(460,470,440,40)+at(0,0,1,'')+dog(560,560,.72)+who('opa',700,408,.88,l=(-60,-40),r=(66,-56),d=-.6,mood='smile',more='hat',hl='fist',li=inh(wateringcan,-8,40,.8))+flowers_(540,3,20)+birds((620,70),(650,86))
    return split(a,b)
def door_(x,y,w=130,h=300,c=BRICK,open_=None):return rect(x-10,y-h-10,w+20,h+10,CHALK)+rect(x,y-h,w,h,c if not open_ else open_)+(path(f'M{x+14} {y-h+16} h{w-28} v{h*.36} h{-w+28}Z M{x+14} {y-h*.5} h{w-28} v{h*.42} h{-w+28}Z',stroke=mix(c,.3),w=3)+oval(x+w-16,y-h*.45,5,None,GOLD) if not open_ else '')
def s_food():
    a=at(-60,0,1,kitchen(TEAL,230))+who('lena',250,440,1.15,L=(196,372),R=(322,356),d=.4,mood='smile',more='apron',trim=GOLD,hr='fist')+at(-60,0,1,counter(412,TEAL,stove=230,x=0,w=560))+pan(140,408,1)+rect(270,398,120,10,WOOD,3)+round_(RED,300,388,12)+pepper(336,378,MOSS)+dish(400,406,.8,CHALK)
    b=wall('#c7b7a8','#8d7a63',500)+door_(470,500,190,390,open_='#3f5160')+at(470,0,1,clipped(rect(0,110,190,390,'#000'),houses(0,440,((90,190),(110,240)),(SLATE,INK))+rect(0,440,190,60,'#3a4042')))+who('max',600,420,1.04,more='cap',R=(700,360),L=(560,372),d=.6,mood='smile',held=at(646,372,1,poly('#b58d63',(-62,4),(62,4),(62,-10),(-62,-10))+poly('#c9a47a',(-62,-10),(62,-10),(52,-26),(-52,-26))+word(0,2,'Pizza',13,BRICK)))+who('mia',820,440,1.06,L=(716,384),d=-.7,mood='laugh',R=(850,380))+frame(740,90,90,70,3)
    return split(a,b)
def s_reisen():
    o=wall('#b4c0bd','#9aa09c',470,'tiles')+rect(0,60,900,290,'#a9c0c7')+clipped(rect(0,60,900,290,'#000'),sky(sun=(780,110,28),clouds=((170,120,.9),(620,170,.7)),y=300)+rect(0,300,900,60,'#8a9088')+rect(0,322,900,6,CHALK)+plane(520,250,1.15,BRICK,-3))+''.join(rect(x,54,10,300,CHALK) for x in(0,220,440,660,890))+rect(0,48,900,14,CHALK)+rect(0,346,900,16,CHALK)
    o+=rect(30,0,250,54,INK,4)+word(155,24,'Gate B 12',20,GOLD)+word(155,45,'Lissabon  10:25',18,CHALK)
    o+=who('ben',340,400,1.02,kind='tee',top=TEAL,short=True,d=.7,mood='smile',L=(290,400),R=(420,330),hr='point',hl='fist')+suitcase(262,590,1.15,BRICK)+who('lena',520,408,1.0,d=-.5,mood='laugh',kind='dress',top=GOLD,pattern='dots',more='hat',R=(570,408),hr='fist',l=(-30,-90),li=inh(mapw,-6,-4,.62))+suitcase(604,590,1.0,NAVY)
    return o+who('tim',750,450,.8,d=-.6,mood='laugh',l=(-60,-150),r=(40,-40),more='straps')+rect(820,440,80,14,SLATE)+rect(830,454,8,130,SLATE)+plant(860,440,.5)
def s_animals():
    o=wall('#c7b7a8','#a07a56',460)+window(80,60,180,180,view=tree(160,246,.9),curtain=MOSS)+frame(340,80,90,70,2)+shelf(620,70,210,2,14,54)+sofa(620,484,300,TEAL,1.1,(GOLD,ROSE))+rug(380,560,330,34)
    o+=who('eva',330,470,.9,sit='kneel',d=.6,mood='laugh',L=(290,440),R=(430,430))+dog(500,560,1.18,left=True)+cat(690,410,.8)
    return o+who('emre',190,390,1.02,d=.7,mood='smile',R=(250,350),l=(-44,-10),hr='fist')+at(120,560,1,oval(0,0,34,8,BRICK)+oval(0,-4,28,5,'#6e3b2a'))+at(820,560,1,oval(0,0,60,12,mix(SAND,.2))+oval(0,-6,50,9,SAND))
def s_roots():
    o=wall('#c4b49a','#8d7a63',460)+frame(90,70,90,70,2)+frame(210,60,70,90,2,GOLD)+frame(310,80,110,80,2)+frame(480,64,80,100,2)+frame(600,84,100,74,0)+floorlamp(810,470,ROSE,270)+rug(450,566,340,30,PLUM)
    o+=sofa(450,488,380,'#7a5a41',1.14,(MOSS,GOLD))+who('oma',370,430,1.05,sit='front',L=(360,392),R=(446,398),d=.5,mood='smile')+who('nina',520,436,.86,sit='front',L=(470,400),R=(560,402),d=-.6,mood='laugh')
    o+=at(440,420,1.2,poly('#5b3420',(-74,8),(0,14),(74,8),(68,-22),(0,-14),(-68,-22))+poly('#e9dfc8',(-68,4),(-2,9),(-2,-12),(-63,-19))+poly('#e9dfc8',(68,4),(2,9),(2,-12),(63,-19))+''.join(at(a,b,.36,rect(-24,-34,48,36,CHALK)+rect(-20,-30,40,28,'#b8a888')+oval(-6,-18,6,None,SKIN['a'])+oval(8,-16,5,None,SKIN['a'])+path('M-16 -2 q10 -18 20 0Z M0 -2 q8 -14 16 0Z',NAVY)) for a,b in((-46,0),(-20,2),(22,2),(48,-1))))
    return o+table(150,560,190,120)+vase(120,440,.9)+mug(190,440,1,GOLD)
def s_papers():
    o=wall('#b7a98c','#6f5f4c',470)+shelf(40,40,270,6,21,52,('#8a6a48',BRICK,'#6d5a44',MOSS,NAVY,SAND),False,DARKWOOD)+shelf(610,40,260,6,33,52,('#8a6a48',BRICK,'#6d5a44',PLUM,NAVY,SAND),False,DARKWOOD)
    q=lambda x,y,c='a',h=NAVY:rect(x-24,y-28,48,56,CHALK)+rect(x-20,y-24,40,42,'#b8a888')+oval(x,y-9,8,9,SKIN[c])+path(f'M{x-15} {y+18} q15 -28 30 0Z',h)+path(f'M{x-8} {y-12} q8 -12 16 0Z',INK)
    o+=poster(340,40,240,220,'#d9cba8',at(-340,-40,1,path('M460 120 V150 M400 150 H520 M400 150 V170 M520 150 V170 M400 226 V236 M520 226 V236',stroke=INK,w=3))+at(-340,-40,1,q(430,92)+q(490,92,'a',BRICK)+q(400,198,'b',MOSS)+q(460,198,'a',SLATE)+q(520,198,'a',PLUM)))
    o+=who('opa',450,460,1.18,L=(392,446),R=(522,430),d=-.2,sit='',hr='fist',top=MOSS,ri=lambda x,y,s:line(INK,6,(x,y),(x+16,y-20))+oval(x+28,y-36,22,None,'#dfe8e4',.7)+ring(x+28,y-36,22,5,INK))
    o+=desk(450,600,700,146,DARKWOOD)+paper(360,456,1.3,-6,'#e0d2ae')+paper(440,460,1.3,5,'#e6dab9')+box(200,456,.9,100,60,'#8a6a48',t='1948')+tablelamp(720,456,MOSS,1.2)+books(610,456,.8,(BRICK,'#6d5a44',NAVY),3)
    return o+at(280,446,1,rect(-20,-26,40,30,CHALK)+rect(-16,-22,32,22,'#a89878'))
def s_settle():
    o=sky(sun=(820,80,30))+hill(340,40,'#a3ab7d')+rect(0,340,900,260,'#8f9a6c')+at(300,0,1,rect(60,150,330,200,'#d6c8a6')+poly(mix(BRICK,.25),(36,156),(140,60),(310,60),(414,156))+''.join(line(mix(BRICK,.4),2,(60+i*4,150-i*16),(390-i*5,150-i*16)) for i in range(6))+rect(290,70,24,44,mix(BRICK,.45))+window(90,196,80,80,curtain=None)+window(290,196,70,80)+rect(200,222,64,128,TEAL,3)+rect(208,232,48,50,'#a9c0c7')+oval(254,300,4,None,GOLD)+rect(190,350,84,10,GREY)+at(232,206,1,rect(-14,-8,28,16,CHALK,2)+word(0,6,'7',14,INK)))
    o+=path('M500 360 L560 360 L640 600 H400Z','#c6b591')+tree(850,370,1.1)+bush(420,372,.8,MOSS,RED)+at(170,540,1,rect(-160,-200,210,170,CHALK,4)+rect(-160,-120,210,14,BRICK)+word(-55,-140,'Umzug',30,NAVY)+path('M50 -160 H100 L136 -104 V-30 H50Z',BRICK)+path('M64 -148 H96 L122 -104 H64Z','#a9c0c7')+rect(-164,-34,304,12,INK)+oval(-100,-18,26,None,INK)+oval(-100,-18,12,None,GREY)+oval(88,-18,26,None,INK)+oval(88,-18,12,None,GREY))
    o+=who('emre',480,412,.92,d=.4,mood='smile',L=(440,340),R=(524,340),held=box(482,352,.95),hl='fist',hr='fist')+who('sara',640,414,.9,d=-.6,mood='laugh',R=(690,330),L=(600,400),hr='fist',ri=inh(key,8,-4,1))+who('ali',560,472,.74,d=.3,mood='laugh',l=(-60,-150),r=(60,-150))
    return o+box(740,584,1.1,t='Küche')+box(820,590,1.0,80,56)+plant(690,590,.6)
def s_kita():
    o=wall('#c9c6a6','#a98a5c',460)+window(60,60,200,170,view=tree(150,236,.85),curtain=GOLD)+''.join(poster(310+i*88,60+(i%2)*10,74,58,CHALK,o_,(-3,2,4,-2)[i]) for i,o_ in enumerate((oval(37,28,16,None,GOLD)+''.join(line(GOLD,3,(37+20*cos(a),28+20*sin(a)),(37+27*cos(a),28+27*sin(a))) for a in(0,.8,1.6,2.4,3.1,3.9,4.7,5.5)),poly(BRICK,(14,30),(37,10),(60,30))+rect(20,30,34,22,SAND),path('M10 48 Q37 0 64 48',stroke=BRICK,w=5)+path('M18 48 Q37 14 56 48',stroke=GOLD,w=5)+path('M26 48 Q37 26 48 48',stroke=TEAL,w=5),oval(37,24,13,None,MOSS)+rect(34,34,6,18,WOOD))))
    o+=rect(690,150,180,14,WOOD)+''.join(oval(715+i*42,172,5,None,GOLD)+at(715+i*42,250,.8,backpack(0,0,1,c)) for i,c in enumerate((BRICK,TEAL,GOLD,PLUM)))+shelf(310,170,300,1,3,60,box=True,colors=(RED,GOLD,TEAL,MOSS))
    o+=rug(450,560,420,36,TEAL)+who('lena',200,420,1.0,top=GOLD,pattern='',kind='hoodie',d=.7,mood='laugh',L=(170,420),R=(290,360))+who('mila',410,498,.8,sit='lotus',mood='laugh',L=(380,486),R=(470,470),d=.4)+who('tim',620,498,.8,sit='lotus',mood='smile',L=(560,460),R=(660,480),d=-.5)
    o+=at(520,540,1,''.join(rect(a,b,34,30,c,2)+rect(a,b,34,5,lite(c,.3))+word(a+17,b+24,t,18) for a,b,c,t in((-52,-30,RED,'A'),(-16,-30,TEAL,'B'),(20,-30,GOLD,'C'),(-34,-60,MOSS,'1'),(2,-60,NAVY,'2')))+poly(BRICK,(-34,-60),(-17,-84),(0,-60)))
    return o+who('nina',780,440,.84,d=-.6,mood='smile',L=(750,360),R=(820,440),hl='fist',li=inh(balloon,4,-90,.9,60) if 0 else None)+car(300,580,.36,BRICK)
def dinner_table(y=440,w=620,x=450):return table(x,y+150,w,150,WOOD,None)
def s_dinner():
    o=wall('#b9a68a','#7d624a',460)+window(70,60,170,170,'#3f5160',houses(60,230,((80,80),(110,120)),(SLATE,INK)),BRICK)+frame(620,70,90,70,0)+shelf(740,80,130,2,6,56)+pendant(450,90,TEAL,1.1)
    o+=who('emre',250,440,1.08,L=(206,430),R=(330,410),d=.5,mood='smile',sit='')+who('nina',400,456,.94,L=(362,430),R=(440,424),d=.2,mood='laugh',sit='')+who('leo',540,456,.94,L=(500,424),R=(580,430),d=-.3,mood='laugh',sit='')+who('olga',680,440,1.06,L=(610,404),R=(724,430),d=-.5,mood='talk',sit='')
    return o+table(460,600,700,160,WOOD,'#d9cdb2')+pot(460,446,.6)+''.join(plate(x,452,.82,q) for x,q in((230,pasta()),(370,pasta()),(560,salad()),(690,pasta())))+glass(290,446,.8)+glass(620,446,.8)+bread(760,448,.6)+dish(170,450,.6,CHALK,salad())
def nosmoke(x,y,r=34):return oval(x,y,r,None,CHALK)+rect(x-r*.6,y-4,r*.9,9,SAND)+rect(x+r*.3,y-4,r*.24,9,COPPER)+path(f'M{x+r*.5} {y-8} q-6 -8 2 -14',stroke=GREY,w=3)+ring(x,y,r,7,RED)+line(RED,7,(x-r*.68,y-r*.68),(x+r*.68,y+r*.68),cap='butt')
def smoke_(x,y):return path(f'M{x} {y} q-14 -16 0 -30 q14 -16 0 -32 q-10 -12 2 -24',stroke=CHALK,w=5,o=.6)+path(f'M{x+10} {y-6} q12 -14 2 -28 q-8 -14 4 -28',stroke=CHALK,w=4,o=.4)
def cig(x,y,s,k=1):return line(CHALK,4.5,(x,y),(x+16*k,y-3))+line(COPPER,4.5,(x+16*k,y-3),(x+20*k,y-4))+smoke_(x+20*k,y-10)
def s_smoke():
    o=sky('#8fa3ac',clouds=())+rect(0,60,900,420,'#a3694e')+''.join(rect((x+(20 if i%2 else 0)),60+i*22,44,2,mix('#a3694e',.2)) for i in range(19) for x in range(0,900,46))+''.join(rect(0,60+i*22,900,1.6,mix('#a3694e',.2)) for i in range(19))+rect(0,70,900,54,INK)+word(300,108,'Restaurant Linde',34,GOLD)
    o+=rect(50,160,440,250,'#e9c98a')+clipped(rect(50,160,440,250,'#000'),rect(50,160,440,250,'#d6b57c')+pendant(170,210,BRICK,.8)+pendant(370,210,BRICK,.8)+who('sara',150,400,.8,d=.7,mood='laugh',sit='')+who('ben',300,400,.8,d=-.6,mood='smile',sit='')+who('zoe',430,404,.8,d=-.5,sit='',mood='smile')+rect(50,392,440,30,CHALK)+wine(190,396,.9)+wine(260,396,.9)+plate(225,398,.7,pasta())+plate(390,398,.7,steak()))+path('M50 160 h440 v250 h-440Z M270 160 v250',stroke=DARKWOOD,w=9)
    o+=door_(560,480,130,310,DARKWOOD)+rect(576,190,98,130,'#e0bd80')+nosmoke(625,250,34)+rect(0,480,900,120,'#a49d8e')+''.join(rect(0,y,900,2,mix('#a49d8e',.16)) for y in(510,548))
    return o+who('hans',790,400,1.04,more='scarf',trim=BRICK,L=(736,316),R=(836,404),d=-.5,hl='fist',li=lambda x,y,s:cig(x-2,y-4,s,-1),mood='calm')+plant(520,500,.9)+at(700,560,1,rect(-14,-60,28,60,SLATE,3)+oval(0,-60,16,5,GREY))
def s_veggie():
    o=kitchen(MOSS,None)+window(330,190,150,120,view=tree(400,312,.6))+rect(560,220,260,10,DARKWOOD)+''.join(plant(590+i*66,220,.36,c) for i,c in enumerate((BRICK,CHALK,TEAL,COPPER)))
    o+=who('zoe',430,450,1.26,L=(370,384),R=(520,392),d=.2,mood='laugh',more='apron',trim=CHALK,hl='fist',hr='fist')
    o+=counter(412,MOSS)+rect(350,396,190,12,WOOD,3)+''.join(oval(380+i*22,392,9,4,'#cf7a2c') for i in range(3))+line('#dfe6e4',9,(526,386),(470,398))+crate(190,408,1.25,tomatoes(4))+at(690,410,1.1,crate(0,0,1.05,carrots(6)))+dish(280,408,.9,CHALK,salad())+pepper(590,392,GOLD)+pepper(620,392,RED)
    return o+at(815,410,1,path('M-34 0 Q-44 -46 0 -50 Q44 -46 34 0Z',lite(MOSS,.2))+path('M-24 -6 Q-10 -40 0 -46 M24 -6 Q10 -40 0 -46 M0 -4 V-46',stroke=mix(MOSS,.25),w=2.6)+path('M-34 -14 q8 -12 16 -4 M34 -14 q-8 -12 -16 -4',stroke=lite(MOSS,.4),w=3))+bottle(860,408,.7,GOLD)+at(120,408,1,'')
def s_mama():
    o=wall('#c9c1ae','#a07a56',460)+window(640,60,190,170,view=tree(720,236,.85),curtain=ROSE)+frame(100,70,90,74,2)+frame(220,84,64,80,3)+shelf(340,80,200,2,16,54)
    o+=chair(300,440,1.1)+who('max',300,430,1.1,top=STEEL,sit='right',L=(380,404),R=(420,396),d=.6,mood='laugh',more='phones')+table(500,570,300,140)+plate(420,432,1,steak())+glass(480,430,.9)+phone(540,420,1,t=80)
    o+=who('oma',710,392,1.06,L=(650,340),R=(780,340),d=-.6,mood='smile',top=TEAL,more='apron',trim=ROSE,hl='fist',hr='fist',held=at(714,372,1.1,rect(-62,-40,124,46,'#c9a47a',5)+''.join(rect(-56+i*16,-34,6,34,mix('#c9a47a',.25)) for i in range(8))+path('M-60 -40 Q-40 -66 -14 -46 Q10 -70 34 -46 Q52 -60 60 -40Z',CHALK)+path('M-20 -44 q10 -16 28 -4 v8 h-28Z',NAVY)+path('M26 -44 q12 -12 22 0 v6 h-22Z',BRICK)))
    return o+at(110,560,1,path('M-40 0 q-6 -22 24 -20 l20 6 q10 4 6 14Z',CHALK)+path('M10 4 q-6 -22 24 -20 l20 6 q10 4 6 14Z',lite(GREY,.3)))+at(190,574,1,path('M-26 0 l-8 -20 l24 -8 l26 8 l8 20Z',NAVY))
def s_nap():
    o=office('#b4bcb4')+window(80,60,210,180,view=houses(70,240,((80,120),(90,160),(80,100)),(STEEL,SAND,GREY)))+clock(400,100,34)+shelf(620,70,230,3,18,54)
    o+=who('jan',330,470,1.2,top=CHALK,pattern='',sit='',arms='')+desk(400,600,680,146)
    o+=path('M236 452 Q250 402 330 404 Q420 402 446 452Z',CHALK)+path('M250 446 Q300 420 340 436',stroke=mix(CHALK,.3),w=2)
    o=office('#b4bcb4')+window(80,60,210,180,view=houses(70,240,((80,120),(90,160),(80,100)),(STEEL,SAND,GREY)))+clock(400,100,34)+shelf(620,70,230,3,18,54)
    t='#dfe5df';o+=path('M210 470 Q214 372 300 352 Q392 350 420 470Z',t)+path('M232 440 q20 -50 50 -64 M390 440 q-6 -40 -30 -66',stroke=mix(t,.3),w=2.4)
    o+=desk(420,600,700,140)+line(mix(t,.3),34,(250,430),(330,452),(420,446))+line(t,30,(250,430),(330,452),(420,446))+hand((400,448),(424,446),1.1,SKIN['c'],'r')+head(360,414,1.25,'c',('short','black'),.3,'sleep',62)+line(mix(t,.3),30,(430,440),(360,458),(286,456))+line(t,26,(430,440),(360,458),(286,456))+hand((310,456),(284,456),1.1,SKIN['c'],'l')
    o+=monitor(560,460,1.1)+mug(180,462,1.1,BRICK,False)+paper(500,466,1.1)+keyboard(640,466,1)+books(710,460,.7)+word(440,340,'z',30,INK)+word(470,306,'z',40,INK)+word(510,264,'Z',54,INK)
    return o+who('ute',810,410,1.06,top=PLUM,L=(784,262),R=(850,410),d=-.6,mood='smile',legs=INK,hl='point')
def s_chores():
    o=kitchen(STEEL,None)+window(300,186,180,130,view=tree(380,320,.65),curtain=None)
    o+=who('ben',390,446,1.16,L=(340,396),R=(448,392),d=-.2,mood='smile',more='apron',trim=GOLD,kind='tee',top=NAVY,short=True)+who('lena',560,446,1.12,L=(510,360),R=(590,352),d=-.5,mood='laugh',held=at(546,350,1,oval(0,0,34,None,CHALK)+ring(0,0,24,2,mix(CHALK,.16))),ri=lambda x,y,s:path(f'M{x-20} {y-10} q20 -14 36 4 l4 40 q-18 8 -34 0Z',BRICK)+line(CHALK,2,(x-14,y+18),(x+14,y+18)))
    o+=counter(412,STEEL)+rect(300,404,190,12,GREY,3)+path('M400 404 V350 q0 -20 22 -20 q18 0 18 18',stroke=GREY,w=8)+''.join(oval(a,b,r,None,'#f2f4f0',.85) for a,b,r in((330,400,12),(350,394,14),(372,400,11),(460,400,10),(314,404,8)))+''.join(plate(660,408-i*6,.8) for i in range(5))+glass(730,406,.8,'#dfe6e4')+glass(756,406,.8,'#dfe6e4')
    o+=rect(40,424,170,176,CHALK,4)+rect(40,424,170,30,mix(CHALK,.1),4)+oval(70,439,7,None,INK)+rect(110,433,80,12,STEEL,3)+oval(125,526,56,None,GREY)+oval(125,526,46,None,'#5a7480')+path('M86 540 q30 -26 78 4 q-20 24 -44 22 q-24 0 -34 -26Z',BRICK)+path('M96 520 q30 -16 60 4',stroke=CHALK,w=8)
    return o+at(820,410,1.05,rect(-56,-40,112,44,'#c9a47a',5)+path('M-52 -40 Q-30 -66 -6 -44 Q20 -68 50 -40Z',ROSE)+path('M-10 -44 q14 -16 34 0Z',CHALK))
def s_infonet():
    o=wall('#aebbb8','#7f8a86',470,'carpet')+shelf(60,60,220,3,31,54)+window(660,60,170,170,view=houses(650,230,((80,90),(110,130)),(SAND,STEEL)))
    o+=who('sara',420,450,1.2,L=(372,300),R=(480,446),d=.4,mood='calm',sit='',tilt=-5,hl='point')+desk(450,600,740,146)+monitor(610,456,1.45,o=rect(-50,-86,100,14,BRICK)+word(0,-75,'Sensation!!!',12)+rect(-50,-68,46,36,GOLD)+word(-27,-42,'?',30,INK)+''.join(rect(2,-68+i*9,w,4,STEEL) for i,w in enumerate((46,38,46,30))))+keyboard(480,464,1.1)
    o+=at(240,456,1.3,poly('#e9e2cf',(-60,0),(52,0),(58,-46),(-52,-46))+word(0,-32,'Zeitung',14,INK)+''.join(rect(-46,-26+i*6,w,2.6,STEEL) for i,w in enumerate((40,36,42)))+rect(6,-26,40,18,SAND))+mug(800,456,1.1,TEAL)
    return o+at(440,190,1,word(-40,0,'?',70,BRICK)+word(20,-30,'!',54,MOSS)+word(70,10,'?',44,NAVY))
def s_fastfood():
    o=wall('#c79a6b','#6b5648',490,'tiles')+panels(350,140,BRICK)+screenw(60,60,330,140,rect(0,0,0,0,INK)+rect(60,60,330,140,INK)+burger(120,170,1.3)+fries(210,172,1.1)+cup(280,172,1.0)+word(340,110,'4,99',24,GOLD)+word(340,150,'Menü 1',16))+pendant(520,110,GOLD,1)+pendant(760,110,GOLD,1)+frame(590,150,120,90,1)
    o+=rect(230,300,90,200,mix(BRICK,.25),12)+who('paul',270,440,1.15,L=(330,330),R=(360,340),d=.5,mood='laugh',sit='',held='')+burger(352,342,1.05)+hand((300,360),(332,330),1.1,SKIN['a'],'l')+hand((400,380),(374,336),1.0,SKIN['a'],'r')
    o+=rect(650,300,90,200,mix(BRICK,.25),12)+who('mila',690,456,.98,L=(620,410),R=(740,444),d=-.5,mood='laugh',sit='')+table(480,600,620,146,'#b9a58a')
    return o+at(420,456,1.5,poly(BRICK,(-60,2),(60,2),(52,-12),(-52,-12))+poly(lite(BRICK,.2),(-54,0),(54,0),(48,-9),(-48,-9))+fries(-26,-4,.85)+cup(24,-4,.75))+at(620,456,1.3,poly(TEAL,(-56,2),(56,2),(48,-12),(-48,-12))+burger(-18,-4,.7)+cup(26,-4,.7,TEAL))+at(250,456,1,pizza(0,0,.9))
def s_dream():
    o=sky(sun=(110,90,34),clouds=((330,110,1),(520,60,.7)))+mountains(430,280)+hill(440,30,'#7d8a68',4)+pine(80,480,.8)+pine(150,500,1)+pine(230,486,.7)+birds((300,170),(330,160),(260,190))
    o+=path('M560 0 L530 90 L575 170 L520 260 L560 350 L505 440 L540 600 H900 V0Z','#8a7f70')+path('M640 0 L610 110 L660 210 L600 300 L640 420 L590 600 H900 V0Z',mix('#8a7f70',.14))+path('M760 0 L720 160 L780 280 L720 430 L750 600 H900 V0Z',mix('#8a7f70',.26))+''.join(path(d,stroke=mix('#8a7f70',.4),w=2.4) for d in('M575 170 L640 190','M520 260 L600 280 L660 260','M560 350 L620 340','M505 440 L590 450 L650 430','M700 100 l40 30 l30 -10','M660 500 l60 -16'))
    o+=line(GOLD,4,(600,0),(560,120),(500,250),(470,330))
    o+=who('kofi',450,370,1.12,kind='tee',top=BRICK,short=True,legs=SLATE,d=.8,mood='calm',L=(500,150),R=(552,212),lf=(520,450),rf=(500,560),lb=-1,rb=-1,hl='fist',hr='fist',more='helmet straps',trim=GOLD,shoes=GOLD,shadow=False,lean=18)
    return o+at(462,372,1,''.join(rect(-8+i*12,0,7,16,(GREY,GOLD,GREY)[i],3) for i in range(3)))+oval(552,208,9,5,CHALK,.6)
def s_feste():
    o=wall('#b48f74','#7d624a',470)+garland(40,40,460,40,9)+garland(440,40,860,40,9)+window(70,90,150,160,'#33495c',''.join(oval(a,b,2,None,'#f6e3ac') for a,b in((90,120),(130,150),(180,110),(200,180)))+path('M190 130 a16 16 0 1 0 12 24 a13 13 0 0 1 -12 -24Z','#f6e3ac'),BRICK)+balloon(700,130,GOLD)+balloon(740,110,BRICK)+balloon(775,140,TEAL)
    for k,x,l,r,d in(('hans',150,(110,440),(222,300),.7),('sara',300,(262,300),(344,440),.3),('max',460,(424,440),(500,286),.1),('zoe',610,(560,296),(650,440),-.3),('ute',760,(700,306),(800,440),-.6)):
        a=dict(li=inh(wine,0,26,1.05),hl='fist') if l[1]<400 else dict(ri=inh(wine,0,26,1.05),hr='fist')
        o+=who(k,x,450,1.08,L=l,R=r,d=d,mood='laugh',sit='',**a)
    return o+table(450,600,860,146,WOOD,CHALK)+cake(450,456,.9,6)+plate(210,458,.9,salad())+plate(660,458,.9,steak())+bottle(320,456,.95,'#4d5a3c')+fruit(780,456,.9)+rect(570,420,12,34,CHALK)+path('M576 396 q8 12 0 20 q-8 -8 0 -20Z','#e8a53f')+oval(576,408,20,None,'#ffe9b0',.3)+bread(110,456,.7)
def s_studium():
    a=wall('#c3c2b3','#8d7a63',480)+shelf(20,50,210,4,41,56)+window(280,70,120,170,view=tree(340,250,.8))+who('mia',220,430,1.12,more='grad',top=INK,kind='coat',L=(170,424),R=(300,330),d=.5,mood='laugh',hr='fist',ri=lambda x,y,s:at(x,y,s,rect(-28,-9,56,18,CHALK,8)+oval(-26,0,5,9,mix(CHALK,.2))+rect(-5,-9,10,18,BRICK),-24))+books(360,590,1.3)+backpack(90,590,1)
    b=wall('#9aa7a5','#6f6a5e',480,'tiles')+rect(610,60,250,210,GREY,4)+rect(622,72,226,186,'#5d6669',3)+''.join(rect(640+i*52,96,34,50,CHALK,2)+rect(650+i*52,112,14,22,INK,2) for i in range(4))+path('M650 160 q20 50 60 40 t70 40 M700 160 q-10 40 60 50 M760 160 v90',stroke=BRICK,w=4)+path('M680 160 q10 60 100 60',stroke=GOLD,w=4)
    b+=who('emre',650,430,1.12,more='helmet',top=GOLD,kind='jacket',legs=NAVY,d=.6,mood='smile',L=(600,420),R=(744,250),hr='fist',ri=lambda x,y,s:line(BRICK,9,(x-14,y+16),(x,y))+line(GREY,5,(x,y),(x+12,y-16)))+at(810,590,1.2,rect(-50,-46,100,46,BRICK,4)+rect(-50,-46,100,10,mix(BRICK,.25),4)+path('M-16 -46 v-12 h32 v12',stroke=INK,w=6)+rect(-8,-34,16,10,GOLD,2))
    return split(a,b)
def s_pcschool():
    o=wall('#b9bdb0','#8d7a63',480)+screenw(300,50,300,170,rect(300,50,300,170,'#dfe6e0')+word(450,100,'www.schule.de',26,NAVY)+rect(330,120,100,80,COPPER)+''.join(rect(450,122+i*18,w,8,STEEL) for i,w in enumerate((120,96,120,80))))+window(60,70,160,160,view=tree(140,240,.8))+poster(680,60,130,170,'#dfe0cf',word(65,30,'A B C',22,BRICK)+word(65,64,'D E F',22,NAVY)+word(65,98,'G H I',22,MOSS)+word(65,132,'J K L',22,COPPER))
    o+=who('ben',800,400,1.02,L=(710,330),R=(836,400),d=-.7,mood='smile',top=MOSS,hl='point')
    for i,(k,x) in enumerate((('tim',170),('eva',400),('ali',630))):o+=who(k,x,480,.98,L=(x-36,470),R=(x+36,470),d=(.2,-.1,.3)[i],mood=('smile','laugh','smile')[i],sit='')
    o+=rect(40,470,740,18,'#a07a56',3)+rect(40,470,740,4,lite('#a07a56',.3),2)+''.join(rect(x,488,14,112,INK) for x in(60,290,520,752))
    return o+''.join(laptop(x,480,1.05,True) for x in(170,400,630))+''.join(book(x,478,.6,c) for x,c in((282,BRICK),(514,NAVY)))+backpack(230,596,.75,GOLD)+backpack(470,596,.75,TEAL)
def world(x,y,w,h):
    c='#8f9a6c';return rect(x-8,y-8,w+16,h+16,DARKWOOD)+rect(x,y,w,h,'#9fbcc4')+at(x,y,1,f'<g transform="scale({w/360:.3f} {h/190:.3f})">'+path('M22 40 Q40 16 86 26 Q112 34 96 54 Q80 62 78 84 Q66 86 58 72 Q34 70 22 40Z M84 96 Q112 94 114 116 Q106 150 92 170 Q84 140 78 118Z M158 34 Q178 16 202 30 Q198 52 182 58 Q164 62 158 50Z M160 74 Q190 60 216 80 Q222 104 204 126 Q196 150 184 150 Q176 118 164 104Z M206 30 Q250 10 318 26 Q346 40 326 62 Q300 66 294 88 Q276 104 262 80 Q236 80 222 62 Q206 56 206 30Z M286 122 Q316 108 334 130 Q328 150 300 146Z',c,mix(c,.25),2)+'</g>')
def s_fremd():
    o=wall('#c4b49a','#8d7a63',480)+world(240,50,420,200)+''.join(oval(a,b,5,None,BRICK) for a,b in((456,112),(300,120),(560,110),(604,190)))+shelf(720,70,140,3,17,54)+plant(80,500,1)
    o+=who('li',200,410,1.05,d=.6,mood='laugh',R=(270,320),l=(-44,-10))+who('sara',400,410,1.05,d=.2,mood='talk',L=(350,330),R=(456,330))+who('kofi',600,410,1.05,d=-.4,mood='laugh',L=(540,330),r=(46,-8))+who('amina',790,410,1.03,d=-.7,mood='smile',L=(740,346),R=(816,346),held=book(778,352,.8,TEAL))
    return o+bubbles((150,130,120,50,CHALK,False,'Hallo!'),(392,60+110,130,46,GOLD,False,'Bonjour!'),(640,170,110,46,BRICK,True,'Ciao!'),(826,156+20,110,46,TEAL,True,'Hello!'))
def cloth(x,y,k,c):return at(x,y,1,path('M-3 -10 q-1 -8 5 -8 q6 1 2 6 l-4 4 L-24 4 M0 -8 L24 4',stroke=GREY,w=3)+(path('M-24 4 L-8 0 Q0 8 8 0 L24 4 L34 26 L22 32 L20 74 H-20 L-22 32 L-34 26Z',c)+line(mix(c,.3),1.6,(-20,68),(20,68))+path('M-14 30 v38 M8 34 v30',stroke=mix(c,.2),w=1.6) if k=='t' else path('M-16 2 L-7 0 Q0 8 7 0 L16 2 L12 34 L32 96 H-32 L-12 34Z',c)+path('M-6 40 L-14 92 M6 40 L14 92',stroke=mix(c,.25),w=2)))
def s_clothes():
    o=wall('#c9b6a4','#a07a56',470)+window(50,70,130,160,view=tree(110,236,.8),curtain=TEAL)+rect(300,40,420,430,'#8a6a4a',4)+rect(312,52,396,406,mix('#8a6a4a',.5))+rect(312,80,396,8,GREY)+''.join(cloth(350+i*54,96,'td'[i%2],c) for i,c in enumerate((BRICK,TEAL,GOLD,ROSE,NAVY,MOSS,CHALK)))+rect(312,330,396,10,'#8a6a4a')+''.join(rect(326+i*64,340+44,52,68,(STEEL,SAND,ROSE,MOSS,GOLD,NAVY)[i],4)+rect(326+i*64,340+66,52,3,'#15181a',0,.25) for i in range(6))
    o+=who('eva',400,440,.96,d=.4,mood='laugh',L=(340,330),R=(470,330),hl='fist',hr='fist',li=lambda x,y,s:cloth(x,y+10,'d',ROSE),ri=lambda x,y,s:cloth(x,y+10,'t',GOLD))
    o+=who('olga',640,404,1.05,d=-.7,mood='calm',L=(586,340),R=(690,250),top=PLUM,hl='open')+rug(480,574,280,20,NAVY)
    return o+at(180,560,1,path('M-50 0 q-4 -26 26 -22 q30 -14 44 4 q34 0 26 18Z',BRICK)+path('M-20 -14 q20 -16 44 0',stroke=GOLD,w=8))+bubbles((800,170,110,60,CHALK,True,'Hmm …'))
def s_coed():
    o=class_(('5 + 7 = 12','8 · 6 = 48','a² + b² = c²'),460,60)+window(620,60,180,170,view=tree(710,240,.9))
    o+=who('ute',170,400,1.02,top=TEAL,kind='shirt',legs=INK,d=.7,mood='talk',R=(250,250),l=(-44,-8),hr='point')
    for k,x,d,m,l,r in(('leo',400,.2,'smile',(362,470),(440,470)),('nina',540,-.2,'laugh',(500,470),(560,300)),('mila',690,.1,'smile',(650,470),(730,470)),('ali',830,-.3,'laugh',(790,470),(870,470))):o+=who(k,x,480,1.0,L=l,R=r,d=d,mood=m,sit='')
    return o+rect(330,470,570,18,'#a07a56',3)+rect(330,470,570,4,lite('#a07a56',.3))+''.join(rect(x,488,14,112,INK) for x in(350,612,880))+''.join(book(x,478,.8,c) for x,c in((400,BRICK),(536,NAVY),(690,MOSS),(830,GOLD)))+pens(612,476,.7)+backpack(450,596,.8,BRICK)+backpack(740,596,.8,TEAL)
def s_music():
    o=wall('#b7a18c','#7d624a',480)+window(60,60,150,180,view=tree(130,246,.9),curtain=PLUM)+frame(290,70,80,100,1)+poster(410,60,110,130,CHALK,''.join(line(INK,1.4,(12,30+i*8),(98,30+i*8)) for i in range(5))+note(34,50,.6)+note(60,58,.6)+note(84,44,.6))
    o+=piano(690,500,1.35)+who('hans',620,452,1.05,hair=('side','grey'),top=NAVY,kind='sweater',sit='right',L=(672,378),R=(720,382),d=.8,mood='smile')+rect(560,456,120,16,INK,5)+rect(572,470,10,70,INK)+rect(658,470,10,70,INK)
    o+=chair(290,470,1.0)+who('nina',300,460,.98,sit='right',d=-.3,mood='smile',arms='')+at(350,430,.86,guitar(0,0,1,0),68)+line(mix(COPPER,.3),19,(262,372),(284,430))+line(COPPER,16,(262,372),(284,430))+line(SKIN['a'],13,(284,430),(326,424))+hand((284,430),(324,424),.85,SKIN['a'],'l')+line(COPPER,16,(334,372),(376,392))+line(SKIN['a'],13,(376,392),(410,380))+hand((376,392),(408,382),.85,SKIN['a'],'r','fist')
    return o+at(150,592,1,line(INK,5,(-30,0),(0,-80))+line(INK,5,(30,0),(0,-80))+line(INK,5,(0,-60),(0,-150))+poly(INK,(-40,-150),(40,-150),(34,-206),(-34,-206))+poly(CHALK,(-34,-154),(-2,-154),(-2,-200),(-29,-200))+poly(CHALK,(34,-154),(2,-154),(2,-200),(29,-200)))+note(470,250,1.1,BRICK)+note(520,290,.9,NAVY)+note(430,310,.8,MOSS)
def heart(x,y,s=1,c=RED):return at(x,y,s,path('M0 14 C-30 -8 -18 -26 0 -12 C18 -26 30 -8 0 14Z',c)+path('M-12 -9 q2 -5 7 -4',stroke=lite(c,.6),w=2.4))
def s_dating():
    o=cafe('#8a6655')+window(60,60,220,200,'#3f5160',houses(40,260,((90,110),(80,150),(110,100)),(SLATE,INK,SLATE)),BRICK)+shelf(620,60,220,2,9,60,(MOSS,CHALK,BRICK,SAND),True)+pendant(450,120,GOLD,1.05)
    o+=chair(200,450,1.12)+who('kofi',212,444,1.12,sit='right',L=(296,390),R=(330,404),d=.8,mood='laugh',top=STEEL,kind='shirt',legs=INK)+chair(700,450,1.12,right=False)+who('anna',688,444,1.1,sit='left',L=(574,404),R=(612,386),d=-.8,mood='smile',kind='dress',top=BRICK,pattern='dots',hr='fist',ri=lambda x,y,s:'')
    o+=table(450,586,300,166,DARKWOOD,None,False)+rect(440,436,20,140,INK)+oval(450,582,70,10,INK)+mug(390,420,1,CHALK)+mug(520,420,1,CHALK)+vase(450,420,.8)+phone(350,414,.95,rect(-9.6,-20,19.2,38,CHALK,2)+heart(0,-2,.5),84)+phone(560,414,.95,rect(-9.6,-20,19.2,38,CHALK,2)+heart(0,-2,.5),96)
    return o+heart(430,250,1.2)+heart(470,215,.8,ROSE)+heart(485,260,.5)
def s_tv():
    o=wall('#a9b5a0','#a07a56',460)+window(60,60,160,170,view=tree(140,236,.85),curtain=COPPER)+shelf(270,70,160,2,23,54)+frame(470,84,80,66,0)
    o+=rect(600,392,280,70,DARKWOOD,4)+rect(610,402,126,50,mix(DARKWOOD,.15),3)+rect(744,402,126,50,mix(DARKWOOD,.15),3)+tv(740,372,250,150,rect(0,0,250,150,'#a9c0c7')+rect(0,100,250,50,MOSS)+oval(200,34,18,None,GOLD)+at(100,130,.8,cat(0,0,1.0))+at(170,132,.62,dog(0,0,1,BRICK,True)))+plant(570,464,.8)
    o+=rug(420,560,300,34,NAVY)+poly('#cfe0e2',(615,372),(865,372),(700,600),(260,600),o=.12)
    o+=who('tim',300,504,.92,sit='lotus',d=.8,mood='wow',L=(270,480),R=(340,470))+who('mila',440,510,.9,sit='lotus',d=.8,mood='smile',L=(400,476),R=(480,476),held=dish(440,470,.8,GOLD,''.join(oval(-18+i*7,-6-(i%2)*6,6,None,'#f3e6c0') for i in range(6))))
    return o+who('ben',130,392,1.03,d=.7,mood='calm',R=(196,300),L=(90,380),hr='open',top=BRICK,kind='sweater')+ball(200,560,24)
def s_cash():
    o=wall('#b9bdb6','#8f8674',480,'tiles')+shopshelf(40,50,330,4,5)+shopshelf(530,50,340,4,27)+rect(395,60,110,46,NAVY,4)+word(450,92,'Kasse 2',24)
    o+=who('sara',620,420,1.12,top=TEAL,kind='polo',L=(530,360),R=(690,380),d=-.6,mood='smile',more='badge')
    o+=who('hans',150,420,1.12,d=.7,L=(110,420),R=(262,372),mood='calm',hr='fist',ri=lambda x,y,s:euro(x+14,y+10,.8,'20','#7f9bb0',-8)+euro(x+16,y+4,.8,'10','#b5695a',10))+who('mia',330,430,1.12,d=.6,L=(290,430),R=(440,360),mood='smile',hr='fist',top=GOLD,kind='jacket',ri=lambda x,y,s:card(x+16,y-4,1.1,BRICK,-14))
    o+=rect(400,410,500,20,SLATE)+rect(400,410,500,4,lite(SLATE,.3))+rect(414,430,486,170,STEEL)+rect(414,430,486,8,mix(STEEL,.35))+rect(440,460,200,110,mix(STEEL,.1),4)+rect(660,460,220,110,mix(STEEL,.1),4)
    return o+terminal(486,410,1.15)+till(800,412,1.1)+paperbag(570,412,.86)+round_(RED,650,402,9)+bottle(680,410,.55,MOSS)+at(230,590,1,basket(0,0,1.0,bread(-10,6,.6)+bottle(22,8,.5)))
def s_used():
    o=wall('#b89f86','#7d624a',470)+rect(270,40,330,56,INK,6)+word(435,78,'Second Hand',34,GOLD)+shelf(640,70,220,3,37,60,(BRICK,CHALK,TEAL,GOLD,SAND),True)+frame(60,70,80,64,1)+frame(60,170,80,60,0)
    o+=line(GREY,7,(190,180),(190,560))+line(GREY,7,(480,180),(480,560))+line(GREY,7,(180,180),(490,180))+line(GREY,6,(160,566),(220,566))+line(GREY,6,(450,566),(510,566))+''.join(cloth(226+i*44,196,'ttdtdt'[i],c) for i,c in enumerate((NAVY,GOLD,BRICK,MOSS,PLUM,STEEL)))
    o+=who('lena',400,430,1.1,d=.3,mood='laugh',L=(356,320),R=(452,320),hl='fist',hr='fist',top=CHALK,pattern='stripes',trim=NAVY,held=at(404,262,1.25,cloth(0,0,'t',TEAL)+rect(20,30,24,16,CHALK,2)+word(32,42,'5 €',12,BRICK)))
    o+=table(720,566,290,130,WOOD)+tablelamp(620,436,GOLD,1)+books(700,436,.9)+at(790,436,1,rect(-34,-50,68,50,SLATE,6)+rect(-28,-44,40,32,'#9fb5b0',4)+oval(24,-34,4,None,GOLD)+oval(24,-20,4,None,GOLD)+path('M-10 -50 L-24 -74 M0 -50 L16 -76',stroke=GREY,w=3))+guitar(860,580,.8,8)
    return o+box(110,590,1.1,t='1 €',open_=True)+at(110,520,1,ball(-14,-4,16)+rect(6,-24,26,20,BRICK,3))+chair(560,500,.8,DARKWOOD)
def s_social():
    o=cafe('#6f7f7c')+window(330,50,240,190,view=houses(320,240,((90,110),(80,150),(100,120)),(SAND,STEEL,'#b98c66')))+frame(90,90,100,74,1)+shelf(660,70,190,2,9,56)
    P=lambda x,y:phone(x,y,1.05)
    for k,x,d,m in(('max',160,.5,'smile'),('mia',350,.1,'calm'),('kofi',550,-.1,'laugh'),('anna',740,-.5,'smile')):o+=who(k,x,450,1.1,L=(x-10,366),R=(x+26,368),d=d,mood=m,sit='',tilt=5 if d>0 else -5,hl='fist',hr='fist',held=P(x+8,352))
    o+=table(450,600,840,146,DARKWOOD)+mug(250,456,1,CHALK)+mug(450,456,1,BRICK)+mug(650,456,1,TEAL)+plate(850,458,.8,croissant(0,-2,.9))
    lk=lambda x,y,c,t:speech(x,y,76,40,c,True,heart(x-16,y-19,.7,CHALK)+word(x+16,y-13,t,18))
    return o+lk(240,170,BRICK,'12')+lk(440,110+20,NAVY,'99')+lk(640,170,MOSS,'7')+lk(830,210,PLUM,'31')
def s_plastic():
    o=sky()+townhouses(300)+rect(0,300,900,300,'#a49d8e')+''.join(rect(0,y,900,2,mix('#a49d8e',.16)) for y in range(320,600,34))+tree(60,350,1)+tree(850,346,.9)
    o+=''.join(recycle(x,520,1.65,c,t) for x,c,t in((490,GOLD,'Plastik'),(620,NAVY,'Papier'),(750,MOSS,'Glas')))
    o+=who('zoe',280,400,1.08,d=.6,mood='smile',L=(226,404),R=(420,330),hl='fist',hr='fist',li=lambda x,y,s:path(f'M{x-18} {y+8} Q{x} {y-34} {x+18} {y+8}',stroke=SAND,w=5)+at(x,y+6,1,path('M-34 0 H34 L38 76 H-38Z',SAND)+path('M-14 40 l14 -20 l14 20 M-18 48 h36',stroke=MOSS,w=5)+line('#c99a5c',12,(14,0),(24,-30))+path('M-20 4 q-8 -30 4 -40 q10 14 2 40Z',MOSS)),ri=lambda x,y,s:at(x+4,y+10,.9,bottle(0,24,.8,'#8fb0b0'),24))
    return o+who('leo',120,470,.88,d=.8,mood='smile',R=(176,420),hr='fist',ri=lambda x,y,s:at(x,y-4,.8,rect(-20,-26,40,52,CHALK)+line(STEEL,2,(-12,-14),(12,-14))))+at(420,560,1,path('M-14 0 l4 -30 h16 l4 30Z','#8fb0b0',o=.9))
def s_bus():
    o=sky(sun=(820,70,26))+townhouses(320,seed=5)+street(320,(336,500))+bus(640,474,1.45,TEAL,'0 €  Linie 3')
    o+=who('oma',720,410,.96,d=-.7,mood='smile',L=(660,360),R=(752,410),hr='fist',ri=inh(bag,0,2,.7,PLUM))+who('tim',800,476,.78,d=-.6,mood='laugh',l=(-60,-140))+who('jan',190,424,1.0,d=.7,mood='laugh',R=(262,320),L=(150,420),more='straps',hr='open')+streetlamp(60,590,240)
    return o+at(860,590,1,rect(-4,-250,8,250,GREY)+oval(0,-262,30,None,MOSS)+oval(0,-262,24,None,GOLD)+word(0,-250,'H',34,MOSS))
def s_abroad():
    o=sky(sun=(760,90,34),clouds=((160,80,1),(480,70,.8)),y=360)+at(0,360,1,rect(70,-250,56,250,'#a9a28e')+poly(mix(BRICK,.3),(64,-250),(98,-320),(132,-250))+oval(98,-210,18,None,CHALK)+line(INK,3,(98,-210),(98,-222))+line(INK,3,(98,-210),(106,-206))+''.join(rect(140+i*56,-h,50,h,c) for i,(h,c) in enumerate(((120,STEEL),(160,SAND),(110,'#b98c66'),(180,GREY),(130,STEEL))))+''.join(rect(148+i*56+a*20,-h+14+b*26,12,16,mix(c,.45)) for i,(h,c) in enumerate(((120,STEEL),(160,SAND),(110,'#b98c66'),(180,GREY),(130,STEEL))) for a in range(2) for b in range(int((h-20)/26))))
    o+=path('M560 360 L600 120 Q612 80 624 120 L664 360 M576 264 H648 M588 196 H636',stroke=SLATE,w=8)+path('M584 264 L640 360 M640 264 L584 360 M594 196 L640 264 M630 196 L584 264',stroke=SLATE,w=3)+sea(360,90)+rect(0,440,900,160,'#b5ad9c')+rect(0,430,900,14,CHALK)+''.join(rect(x,380,8,56,CHALK) for x in range(10,900,60))+rect(0,376,900,9,CHALK)+''.join(rect(0,y,900,2,mix('#b5ad9c',.16)) for y in(480,520,562))
    o+=who('mia',330,396,1.06,d=.4,mood='smile',kind='jacket',top=GOLD,L=(290,330),R=(376,330),hl='fist',hr='fist',held=mapw(334,322,.9),more='straps',trim=BRICK)+suitcase(210,590,1.2,TEAL)
    return o+signpost(690,590,['Berlin','Wien','Astana'],NAVY,250,120)+at(820,440,1,'')+birds((420,120),(450,110),(380,140))
def s_wg():
    o=kitchen(TEAL,None)+fridge(760,470,1.35)+notes(420,196,9,8,150,100)+poster(300,196,90,100,CHALK,word(45,20,'Putzplan',14,BRICK)+''.join(rect(10,30+i*16,70,1.6,STEEL) for i in range(4))+''.join(rect(34+i*22,30,1.6,64,STEEL) for i in range(2))+path('M40 42 l4 5 l8 -10 M62 58 l4 5 l8 -10',stroke=MOSS,w=3))
    o+=who('paul',170,440,1.12,d=.6,mood='laugh',L=(120,430),R=(246,392),hr='fist')+who('sara',350,440,1.1,d=.2,mood='smile',L=(310,392),R=(410,330),hr='fist',ri=inh(mug,0,18,1.1,GOLD))+who('li',530,440,1.12,d=-.5,mood='laugh',L=(480,392),R=(580,392),more='apron',trim=BRICK,hl='fist')
    return o+counter(412,TEAL,x=0,w=670)+pan(270,408,.9)+rect(440,398,120,10,WOOD,3)+round_(RED,470,388,11)+line('#dfe6e4',8,(520,384),(486,396))+pasta_pack(90,408)+bottle(130,408,.8)+plate(610,404,.8,pasta())+at(820,590,1.0,backpack(0,0,1,GOLD))
def pasta_pack(x,y):return at(x,y,1,rect(-16,-70,32,70,GOLD,3)+rect(-16,-52,32,22,CHALK)+word(0,-37,'Nudeln',9,INK))
def s_volunteer():
    o=wall('#aebbb8','#8f8674',470,'tiles')+rect(250,36,400,62,CHALK,4)+word(450,78,'Essen für alle',36,BRICK)+window(60,70,130,150,view=tree(130,226,.7))+shelf(700,60,170,3,5,60,(CHALK,STEEL,MOSS,COPPER,BRICK,GOLD),True)
    o+=who('olga',520,420,1.1,d=-.6,mood='laugh',L=(430,372),R=(580,392),more='apron',trim=BRICK,hl='fist',li=lambda x,y,s:paperbag(x-6,y+34,.72))+who('kofi',720,420,1.1,d=-.4,mood='smile',L=(676,376),R=(770,376),more='apron',trim=BRICK,hl='fist',hr='fist',held=box(722,404,.86))
    o+=who('opa',230,416,1.05,d=.7,mood='smile',R=(330,340),L=(196,420),top=SLATE,kind='jacket')+who('mila',110,480,.86,d=.7,mood='smile',l=(-30,-20),r=(50,-90))
    return o+rect(370,410,530,20,WOOD)+rect(370,410,530,4,lite(WOOD,.3))+rect(384,430,516,170,mix(WOOD,.2))+rect(384,430,516,6,'#15181a',0,.25)+pot(860,410,.8)+crate(560,412,.8,tomatoes(4))+bread(640,410,.6)+at(640,540,1,heart(0,0,2.2,BRICK))
def s_ebooks():
    a=wall('#b9a68a','#7d624a',470)+shelf(30,50,220,5,51,56)+floorlamp(400,500,GOLD,290)+armchair(250,540,BRICK,1.5)+who('hans',250,424,1.12,sit='front',L=(212,382),R=(292,382),d=.1,mood='smile',top=NAVY,kind='sweater',held=book(252,384,1.15,MOSS),tilt=4)+table(90,570,110,110)+mug(90,456,1,CHALK)
    b=wall('#9fb0b2','#5f6f74',500,'carpet')+rect(470,50,430,240,GREY,10)+clipped(rect(486,64,400,212,'#000',10),sky()+hill(240,40,'#a3ab7d')+rect(480,240,420,60,'#8f9a6c')+tree(560,256,.6)+tree(790,262,.8))+rect(560,310,220,250,TEAL,18)+rect(580,330,180,120,lite(TEAL,.12),14)+rect(610,296,120,50,CHALK,10)+who('zoe',670,450,1.12,sit='front',L=(640,392),R=(706,392),d=0,mood='smile',held=tablet(672,378,1.15),hl='fist',hr='fist')+suitcase(850,590,1)
    return split(a,b)
def s_sidejob():
    o=sky(sun=(90,80,28))+houses(-10,350,((180,200),(190,170),(170,220),(190,180),(180,210)),(SAND,'#b98c66',STEEL,'#a9a28e',GREY),7)+rect(0,350,900,250,'#a49d8e')+rect(0,350,900,8,'#d5cfc0')+''.join(rect(0,y,900,2,mix('#a49d8e',.16)) for y in range(390,600,36))+fence(0,372,300,50)+fence(620,372,280,50)
    o+=at(690,390,1,rect(-5,-70,10,70,GREY)+rect(-26,-110,52,40,NAVY,6)+rect(-18,-100,36,5,INK)+rect(-14,-108,30,12,CHALK))
    o+=bike(330,588,1.35,NAVY,False,True)+who('leo',470,440,1.02,d=.6,mood='smile',top=BRICK,kind='jacket',more='cap',R=(600,336),L=(400,410),hl='fist',hr='fist',ri=lambda x,y,s:at(x+10,y,1,rect(-30,-9,60,18,CHALK,8)+oval(28,0,5,9,mix(CHALK,.2))+rect(-16,-9,3,18,STEEL)),kid=False,k=.92,slim=.9)
    return o+at(256,420,1,path('M-40 0 H40 V56 H-40Z',GOLD)+path('M-30 0 v-16 h12 v16 M-10 0 v-22 h12 v22 M10 0 v-18 h12 v18',CHALK,mix(CHALK,.3),1.5)+word(0,36,'Zeitung',17,INK))+dog(800,560,.9,left=True)+bush(850,400,.9,MOSS,GOLD)
def s_online():
    a=wall('#c4b49a','#a07a56',470)+window(40,70,140,160,view=tree(100,236,.8),curtain=TEAL)+frame(260,80,90,70,3)+who('anna',200,455,1.15,L=(146,452),R=(246,450),d=.5,mood='smile',sit='',more='phones')+desk(220,600,420,146)+laptop(310,456,1.5,o=''.join(rect(-41+i%2*42,-65+i//2*26,40,24,c)+oval(-21+i%2*42,-53+i//2*26,6,7,SKIN[q])+path(f'M{-33+i%2*42} {-42+i//2*26} q12 -12 24 0Z',t) for i,(c,q,t) in enumerate((('#b7c9cb','a',BRICK),('#d9d2c1','d',GOLD),('#c9b6a4','b',NAVY),('#aebbb8','a',MOSS)))))+mug(90,456,1.1,BRICK)
    b=wall('#c9c1ae','#8d7a63',480)+board(510,60,330,170,word(550,116,'Kapitel 7',32,CHALK,'start')+word(550,166,'weil … Verb',28,GOLD,'start'))+who('hans',560,410,1.02,hair=('short','grey'),d=.6,mood='talk',R=(640,250),L=(520,410),hr='point')+''.join(who(k,x,490,1.0,L=(x-34,474),R=(x+34,474),sit='',d=-.4,mood=m) for k,x,m in(('kofi',700,'smile'),('amina',830,'laugh')))+rect(640,476,260,16,'#a07a56')+rect(656,492,12,108,INK)+rect(760,492,12,108,INK)+book(700,482,.8)+book(830,482,.8,NAVY)
    return split(a,b)
def s_open24():
    o=rect(0,0,900,600,'#26323f')+''.join(oval(a,b,1.8,None,'#f6e3ac') for a,b in((60,40),(150,90),(240,30),(420,20),(520,60),(660,24),(780,70),(860,30),(340,70)))+path('M800 60 a26 26 0 1 0 20 40 a21 21 0 0 1 -20 -40Z','#f6e3ac')
    o+=rect(80,110,740,380,'#6f7f7c')+rect(80,110,740,60,BRICK)+word(330,154,'Supermarkt',42)+oval(720,140,52,None,GOLD)+word(720,152,'24 h',34,INK)+rect(110,190,470,280,'#f0dca6')+clipped(rect(110,190,470,280,'#000'),shopshelf(130,210,200,3,5)+shopshelf(370,210,200,3,17)+who('zoe',350,410,.86,d=-.5,sit='',top=TEAL,kind='polo',mood='smile',L=(300,390),R=(400,390))+rect(260,392,200,80,STEEL)+till(420,394,.7))+path('M110 190 h470 v280 h-470Z M345 190 v280',stroke=INK,w=8)+rect(610,200,170,290,'#f6e6bb')+path('M610 200 h170 v290 h-170Z M695 200 v290',stroke=INK,w=7)
    o+=rect(0,490,900,110,'#3d4448')+poly('#f6e3ac',(110,490),(780,490),(860,600),(30,600),o=.16)+streetlamp(860,560,300)
    return o+who('jan',640,404,1.0,d=.6,mood='smile',kind='jacket',pattern='',top=NAVY,sit='walk',L=(590,410),R=(704,340),hl='fist',li=lambda x,y,s:paperbag(x-4,y+70,.8))+car(200,570,.95,STEEL)+cat(480,560,.6,SLATE)
# ---- About yourself, planning
def s_about():
    o=exam_room()+who('ute',180,450,1.15,L=(130,450),R=(232,450),d=.6,mood='smile',sit='',hr='fist',ri=lambda x,y,s:line(NAVY,5,(x+4,y+6),(x-8,y-20)))+who('hans',340,456,1.1,L=(296,452),R=(390,452),d=.5,mood='calm',sit='',top=STEEL,kind='shirt')
    o+=who('ben',690,440,1.2,L=(660,306),R=(760,452),d=-.7,mood='talk',top=TEAL,sit='')+desk(270,600,480,144)+desk(700,600,300,144,WOOD,False)
    o+=paper(236,462,1.1)+paper(420,462,1,6)+glass(110,456,.9,'#c9d3c6')+at(700,456,1,poly(CHALK,(-46,0),(46,0),(40,-30),(-40,-30))+word(0,-9,'Name',18,NAVY))+glass(800,456,.9,'#c9d3c6')
    return o+speech(545,210,170,60,CHALK,False,word(545,188,'Ich heiße …',22,INK))
def s_about2():
    o=wall('#d2c39f','#a07a56',460)+window(70,60,180,170,'#e9c79a',oval(160,220,40,None,'#e8a53f')+houses(60,236,((70,50),(80,70),(70,46)),(STEEL,SAND,GREY)),TEAL)+clock(400,110,46)+at(400,110,1,oval(0,0,44,None,CHALK)+''.join(line(INK,2,(cos(a*pi/6)*36,sin(a*pi/6)*36),(cos(a*pi/6)*41,sin(a*pi/6)*41)) for a in range(12))+line(INK,5,(0,0),(-13,22))+line(INK,3,(0,0),(0,-34))+oval(0,0,4,None,BRICK))+calendar(560,150,1.1)+shelf(660,60,190,2,8,54)
    o+=who('ben',430,440,1.16,L=(386,436),R=(490,330),d=.3,mood='smile',sit='',hr='fist',ri=inh(mug,0,18,1.15,BRICK),extra='')+table(450,590,640,140,WOOD)+plate(380,452,1,eggs())+roll(270,450,.9)+roll(300,452,.9)+dish(620,450,.8,GOLD,'')+fruit(690,450,.8)+phone(540,440,1,t=80)
    return o+at(200,590,1,rect(-46,-60,92,58,DARKWOOD,6)+path('M-18 -60 v-14 h36 v14',stroke=DARKWOOD,w=7)+rect(-46,-38,92,4,mix(DARKWOOD,.4))+rect(-7,-44,14,12,GOLD,2))+at(800,470,1,rect(-6,-190,12,190,DARKWOOD)+line(DARKWOOD,8,(-40,-170),(40,-170))+cloth(-26,-160,'t',NAVY)+oval(0,0,34,7,DARKWOOD)+path('M20 -170 q10 40 16 70',stroke=BRICK,w=12))
def corridor(c='#c9c1ae'):return wall(c,'#8f8674',470,'tiles')+notes(330,90,5,12,240,130)+door_(60,470,130,300,TEAL)+poster(92,212,66,30,CHALK,word(33,21,'Raum 4',15,INK))+door_(720,470,130,300,TEAL)+poster(752,212,66,30,CHALK,word(33,21,'Raum 5',15,INK))
def s_meet():
    o=corridor()+who('kofi',330,392,1.08,d=.7,mood='laugh',L=(284,390),R=(420,240),more='straps',trim=GOLD)+who('mia',560,392,1.06,d=-.7,mood='laugh',L=(478,250),R=(600,346),top=GOLD,kind='hoodie',legs=NAVY,hr='fist',ri=lambda x,y,s:at(x,y,s,rect(-24,-30,42,54,BRICK,3)+rect(-18,-22,28,8,CHALK)))
    return o+bubbles((250,170,130,54,CHALK,False,'Hi!'),(650,160,150,54,GOLD,True,'Und du?'))+plant(220,480,.8)+at(840,590,1,'')
def s_meet2():
    o=wall('#b9bdb6','#8f9a9a',480,'tiles')+rect(40,50,480,300,'#a9c0c7')+clipped(rect(40,50,480,300,'#000'),sky(y=300,sun=(120,110,24))+houses(40,360,((90,200),(100,250),(90,180),(110,230),(110,200)),(STEEL,SAND,GREY,'#b98c66',STEEL)))+path('M40 50 h480 v300 h-480Z M200 50 v300 M360 50 v300',stroke=CHALK,w=10)+rect(600,150,280,40,NAVY,4)+word(740,178,'Empfang',26)+rect(600,360,300,130,DARKWOOD)+rect(590,350,310,16,lite(WOOD,.2))+monitor(800,350,.9,True)
    o+=who('emre',300,396,1.1,kind='suit',top=NAVY,d=.8,mood='smile',L=(250,400),R=(404,372),hr='open')+who('ute',530,396,1.06,d=-.8,mood='smile',L=(410,374),R=(574,398),top=BRICK,hr='fist',ri=lambda x,y,s:rect(x-30,y+6,60,42,INK,4)+path(f'M{x-12} {y+6} v-8 h24 v8',stroke=INK,w=5)+rect(x-5,y+18,10,8,GOLD,2))
    return o+plant(120,560,1.4,CHALK)+bubbles((200,150,150,52,CHALK,False,'Guten Tag!'),(640,130,170,52,CHALK,True,'Freut mich!'))
def platform(sign='Bamberg',c=BRICK):
    return sky(clouds=((300,60,.8),(620,90,.7)),y=300)+hill(320,30,'#a3ab7d')+rect(0,60,900,26,SLATE)+rect(0,86,900,6,mix(SLATE,.4))+''.join(rect(x,86,14,404,SLATE)+path(f'M{x-50} 90 Q{x+7} 96 {x+7} 150 Q{x+7} 96 {x+64} 90',stroke=SLATE,w=7) for x in(140,760))+train(720,440,1.3,c)+rect(0,440,900,30,'#3d4448')+rect(0,464,900,136,'#b5ad9c')+rect(0,470,900,10,CHALK)+rect(0,464,900,6,mix('#b5ad9c',.4))+''.join(line(mix('#b5ad9c',.16),2,(x,480),(x-20,600)) for x in range(30,960,90))+rect(0,532,900,2,mix('#b5ad9c',.16))+rect(320,104,260,56,NAVY,3)+word(450,142,sign,34)+line(GREY,4,(350,86),(350,104))+line(GREY,4,(550,86),(550,104))
def s_trip():
    o=platform('nach Bamberg')+clock(700,132,26)
    return o+who('ben',300,396,1.04,d=.6,mood='laugh',more='straps',trim=GOLD,top=TEAL,kind='tee',short=True,L=(256,390),R=(370,330),hr='fist',ri=lambda x,y,s:at(x+10,y-4,1,rect(-28,-14,56,28,CHALK,2)+rect(-24,-10,26,5,BRICK)+line(STEEL,2,(-24,1),(16,1))+line(STEEL,2,(-24,7),(6,7)),-10))+who('lena',500,398,1.0,d=-.5,mood='smile',more='straps',trim=MOSS,L=(450,330),R=(540,392),pattern='',top=ROSE,kind='shirt')+who('jan',800,396,1.02,d=-.7,mood='calm',L=(764,336),R=(836,336),hl='fist',hr='fist',held=phone(800,322,1.05))+suitcase(120,588,1,MOSS)
def blanket(x,y,w,c=BRICK):return poly(c,(x-w/2,y),(x+w/2,y),(x+w/2-50,y-70),(x-w/2+50,y-70))+''.join(line(CHALK,5,(x-w/2+a,y),(x-w/2+50+a*(w-100)/w,y-70),cap='butt',o=.75) for a in range(30,int(w),46))+''.join(line(CHALK,5,(x-w/2+b*.72,y-b),(x+w/2-b*.72,y-b),cap='butt',o=.55) for b in(14,34,54))
def s_picnic():
    o=park(290)+birds((300,80),(330,96))+blanket(450,560,640)+who('amina',200,486,.98,sit='lotus',d=.6,mood='smile',L=(160,470),R=(270,450),legs=PLUM)+who('kofi',690,480,1.0,sit='lotus',d=-.6,mood='laugh',L=(610,440),R=(740,470),hl='fist',li=inh(cup,0,18,.8))+who('olga',360,452,.96,sit='lotus',d=.3,mood='laugh',L=(320,440),R=(410,420))+who('li',540,452,.98,sit='lotus',d=-.2,mood='smile',L=(496,430),R=(590,430),kind='tee',top=GOLD,short=True)
    return o+basket(130,590,1.2,bread(-6,4,.8)+bottle(24,8,.6))+plate(420,532,1,salad())+bread(530,530,.8)+bottle(330,536,.8,MOSS)+fruit(620,540,.8)+plate(250,548,.9,croissant(0,-2,.8)+croissant(-6,-8,.8))+beachball(820,560,26)
def van(x,y,s=1,c=CHALK,t='Transport'):return at(x,y,s,oval(-60,4,170,9,'#15181a',.2)+rect(-240,-200,220,172,c,6)+rect(-240,-120,220,12,BRICK)+word(-130,-140,t,28,NAVY)+rect(-232,-192,6,160,mix(c,.2))+path('M-20 -170 H40 Q50 -170 56 -160 L82 -104 Q100 -100 100 -84 V-28 H-20Z',c)+path('M-6 -156 H34 L62 -104 H-6Z','#a9c0c7')+path('M2 -108 L22 -152 h8 L12 -108Z','#fff',o=.3)+rect(-244,-32,348,14,INK,4)+rect(94,-76,8,16,'#f6e3ac',2)+''.join(oval(a,-18,28,None,INK)+oval(a,-18,15,None,GREY)+oval(a,-18,5,None,INK) for a in(-170,48)))
def s_move():
    o=sky()+houses(-10,360,((190,220),(180,260),(200,210),(180,250),(180,220)),(SAND,'#b98c66',STEEL,GREY,'#a9a28e'),11)+rect(0,360,900,240,'#a49d8e')+''.join(rect(0,y,900,2,mix('#a49d8e',.16)) for y in range(394,600,34))
    o+=van(780,520,1.35,CHALK,'Umzug')+rect(456,316,8,170,INK)
    o+=who('max',150,400,1.04,d=.7,mood='smile',L=(140,420),R=(214,424),hl='fist',hr='fist')+at(270,470,1,rect(-104,-86,210,70,TEAL,12)+rect(-96,-78,92,40,lite(TEAL,.12),8)+rect(6,-78,92,40,lite(TEAL,.12),8)+rect(-120,-58,30,56,mix(TEAL,.15),10)+rect(92,-58,30,56,mix(TEAL,.15),10)+rect(-100,-30,204,28,mix(TEAL,.2),6))+hand((130,400),(158,440),1,SKIN['a'],'l','fist')+who('kofi',410,400,1.04,d=-.7,mood='laugh',L=(376,430),R=(446,404),hl='fist')
    return o+who('lena',580,412,1.0,d=.5,mood='smile',L=(546,360),R=(622,360),held=box(584,374,1,t='Bücher'),hl='fist',hr='fist')+box(80,590,1.1,t='Küche')+box(840,590,1.05,open_=True)+plant(840,524,.5)+tablelamp(700,590,GOLD,.9)
def s_gift():
    o=office('#b4bcb4')+window(60,60,190,170,view=houses(50,230,((80,110),(90,150),(60,90)),(STEEL,SAND,GREY)))+calendar(330,170,1.25,BRICK,(1,3))+shelf(640,60,220,3,19,54)+poster(440,60,120,110,GOLD,word(60,46,'Emre',28,INK)+word(60,82,'40!',34,BRICK),-3)
    o+=who('anna',200,450,1.12,d=.6,mood='laugh',L=(156,450),R=(326,388),sit='',hr='fist',ri=lambda x,y,s:euro(x+20,y+12,.8,'10','#b5695a',-12))+who('li',690,450,1.12,d=-.6,mood='smile',L=(566,390),R=(740,450),sit='',hl='fist',li=lambda x,y,s:euro(x-20,y+12,.8,'20','#7f9bb0',10))+who('zoe',446,440,1.12,d=.1,mood='laugh',L=(400,392),R=(490,392),sit='',hl='fist',hr='fist',held=at(446,396,1.2,poly('#e6dab9',(-40,0),(40,0),(40,-44),(-40,-44))+path('M-40 -44 L0 -18 L40 -44',stroke=mix(SAND,.3),w=2.4)))
    return o+desk(450,600,820,146)+gift(300,456,1.15,TEAL,GOLD)+gift(610,456,.9)+paper(760,460,1.1)+coins(520,452,.9)+mug(120,456,1,BRICK)
def s_study():
    o=wall('#b7a98c','#7d624a',470)+shelf(30,30,250,6,61,52)+shelf(620,30,250,6,77,52)+window(340,50,220,200,view=tree(400,250,.9)+tree(520,254,.7))
    o+=who('amina',290,450,1.14,d=.6,mood='smile',L=(242,450),R=(350,446),sit='')+who('kofi',610,450,1.14,d=-.6,mood='talk',L=(520,430),R=(660,450),sit='',hl='point')
    return o+table(450,600,760,146,DARKWOOD)+tablelamp(450,456,MOSS,1.3)+book(330,460,1.25,BRICK)+book(560,460,1.25,NAVY)+books(180,456,1)+paper(455,470,1)+mug(730,456,1.1,GOLD)+pens(690,456,.9)
def s_visit():
    o=wall('#a9b5a0','#a07a56',460)+window(620,60,180,170,view=tree(710,240,.85),curtain=GOLD)+frame(120,80,100,76,0)+shelf(290,80,210,2,15,54)+rug(440,570,330,28,BRICK)
    o+=sofa(290,484,350,NAVY,1.12,(COPPER,SAND))
    b=who('max',220,430,1.06,d=.7,mood='laugh',L=(180,430),R=(300,360),top=GOLD,kind='tee',short=True,legs=NAVY,lf=(330,566),rf=(370,500),lb=-1,rb=-1)
    o+=rect(330,498,110,70,MOSS,12)+rect(330,498,110,14,lite(MOSS,.15),8)+b+line(mix(CHALK,.15),40,(296,470),(372,498))+line(CHALK,36,(296,470),(372,498))+''.join(line(mix(CHALK,.14),2,(304+i*13,454+i*5),(298+i*13,486+i*5)) for i in range(6))+oval(392,500,13,16,SKIN['a'])
    o+=line(GREY,6,(120,300),(80,560))+line(GREY,6,(136,304),(96,562))+line(BRICK,9,(114,300),(144,304))
    return o+who('olga',650,398,1.08,d=-.7,mood='laugh',L=(560,336),R=(690,390),hr='fist',li=inh(bouquet,0,18,1.05),ri=lambda x,y,s:paperbag(x+6,y+72,.9))
def s_hike():
    o=sky(sun=(780,80,34),clouds=((160,90,1),(430,60,.7)),y=380)+mountains(390,290)+hill(410,60,'#8c9870',2)+hill(460,40,'#7d8a5e',6)+pine(60,450,.9)+pine(120,470,1.1)+pine(820,460,1.2)+pine(880,480,1)+at(560,410,1,rect(-34,-40,68,40,WOOD)+poly(DARKWOOD,(-44,-38),(0,-74),(44,-38))+rect(-8,-26,16,26,DARKWOOD)+rect(14,-30,12,12,'#e8c57a'))
    o+=path('M0 600 Q200 520 420 520 T900 470 V600Z','#b5a27c')+grass(470,'#7d8a5e',4,50)+flowers_(480,9,14)
    P=lambda x,y,s:line(GREY,5,(x-2,y-14),(x+14,y+130))
    return o+who('ben',300,382,1.02,d=.7,mood='smile',sit='walk',more='straps hat',trim=BRICK,kind='tee',top=TEAL,short=True,L=(256,350),R=(372,350),hr='fist',ri=P,shoes='#6e4a30')+who('anna',500,366,.96,d=.6,mood='laugh',sit='walk',more='straps',trim=GOLD,kind='jacket',L=(460,340),R=(570,336),hr='fist',ri=P,shoes='#6e4a30')+signpost(730,540,['Hütte 2 h','Gipfel 4 h'],WOOD,190,130)+birds((640,140),(664,156))+dog(150,560,.8)
def s_reunion():
    o=cafe('#7f6a5a')+garland(200,40,700,40,11)+rect(280,70,340,60,CHALK,3)+word(450,112,'Klasse 2016',36,BRICK)+frame(90,90,120,90,2)+shelf(690,80,170,2,9,60,(MOSS,BRICK,CHALK),True)
    for k,x,l,r,d,m in(('jan',130,(90,440),(190,346),.6,'laugh'),('mia',290,(250,440),(340,436),.4,'laugh'),('paul',450,(410,436),(490,436),.1,'laugh'),('zoe',610,(560,346),(650,440),-.4,'laugh'),('emre',770,(722,440),(812,440),-.6,'smile')):
        a=dict(hr='fist',ri=inh(glass,0,22,1.05)) if r[1]<400 else dict(hl='fist',li=inh(glass,0,22,1.05)) if l[1]<400 else {}
        o+=who(k,x,450,1.08,L=l,R=r,d=d,mood=m,sit='',**a)
    return o+table(450,600,860,146,DARKWOOD)+at(370,456,1.3,rect(-40,-52,80,52,CHALK)+rect(-35,-47,70,42,'#b8a888')+''.join(oval(-24+i*12,-30+(i%2)*4,5,None,SKIN['abcab'[i]])+path(f'M{-31+i*12} {-8} q7 -20 14 0Z',(NAVY,BRICK,MOSS,GOLD,PLUM)[i]) for i in range(5)))+pizza(560,462,1)+plate(230,460,.9,salad())+glass(680,456,.9)+fries(460,456,.9)
def s_party():
    o=office('#c4b7a0')+garland(30,40,450,40,9)+garland(450,40,870,40,9)+window(360,70,180,160,view=houses(350,230,((70,90),(80,120),(70,80)),(STEEL,SAND,GREY)))
    o+=who('kofi',160,330,.98,d=.5,mood='smile',L=(120,340),R=(236,96),hr='fist')+at(160,600,1,line(GREY,8,(-50,0),(-26,-88))+line(GREY,8,(50,0),(26,-88))+rect(-36,-94,72,12,GREY,3)+rect(-42,-48,84,9,GREY,3))
    o+=''.join(balloon(x,y,c,1.15) for x,y,c in((620,120,BRICK),(664,96,GOLD),(706,126,TEAL)))+who('lena',500,400,1.04,d=-.2,mood='laugh',L=(450,360),R=(554,360),hl='fist',hr='fist',held=cake(500,374,.78,4))+who('li',770,400,1.06,d=-.6,mood='smile',L=(690,330),R=(810,396),hl='fist',li=lambda x,y,s:path(f'M{x} {y} Q{x-30} {y-90} {x-60} {y-170}',stroke=INK,w=1.6))
    return o+table(640,600,330,120,WOOD)+gift(560,480,1,MOSS,CHALK)+bottle(620,480,.9,GOLD)+''.join(glass(660+i*28,480,.8) for i in range(3))+plate(760,484,.9,croissant(0,-2,.8))
def crib(x,y,s=1):return at(x,y,s,oval(0,1,100,8,'#15181a',.2)+rect(-92,-70,184,22,CHALK)+''.join(rect(-88+i*20,-112,7,96,WOOD) for i in range(9))+rect(-98,-120,196,11,lite(WOOD,.15),4)+rect(-98,-22,196,11,WOOD,4)+rect(-100,-132,12,132,WOOD,4)+rect(88,-132,12,132,WOOD,4))
def s_baby():
    o=wall('#b9c4c0','#a98a5c',460)+window(660,60,170,170,view=tree(740,240,.8),curtain=ROSE)+frame(90,80,80,80,3)+at(340,60,1,line(INK,2,(0,0),(0,40))+line(WOOD,6,(-60,40),(60,40))+''.join(line(INK,1.6,(a,40),(a,b))+(oval(a,b+10,12,None,c) if i%2 else poly(c,(a,b-2),(a+12,b+20),(a-12,b+20))) for i,(a,b,c) in enumerate(((-54,80,GOLD),(-18,96,BRICK),(18,78,TEAL),(54,94,MOSS)))))
    o+=baby(340,450,1.3,TEAL)+crib(340,520,1.15)+who('sara',150,398,1.06,d=.6,mood='smile',L=(116,400),R=(236,356),tilt=5)
    return o+who('anna',560,400,1.05,d=-.6,mood='laugh',L=(500,340),R=(600,396),hl='open')+who('ben',760,398,1.08,d=-.6,mood='smile',L=(714,356),R=(806,356),hl='fist',hr='fist',held=gift(760,376,1.1,GOLD,BRICK))+rug(440,576,340,20,ROSE)+at(850,590,1,'')
def s_museum():
    o=wall('#5d4a50','#7d624a',470)+panels(400,70,'#4d3d43')+rect(40,40,180,30,INK,3)+word(130,62,'Lange Nacht',20,GOLD)
    for x,w,h,k in((70,170,130,0),(300,130,170,1),(500,190,130,3)):o+=frame(x,110,w,h,k,GOLD)+poly('#ffeebb',(x+w/2-14,56),(x+w/2+14,56),(x+w+30,130+h),(x-30,130+h),o=.12)+rect(x+w/2-16,46,32,12,INK,3)
    o+=at(790,480,1,rect(-46,-110,92,110,CHALK)+rect(-54,-118,108,14,lite(CHALK,.4))+rect(-54,-10,108,12,mix(CHALK,.15))+path('M-24 -118 Q-30 -170 -18 -190 L18 -190 Q30 -170 24 -118Z','#d8d2c2')+oval(0,-214,20,26,'#d8d2c2')+path('M-20 -222 Q-20 -246 0 -244 Q22 -244 20 -220 Q8 -232 -20 -222Z',mix('#d8d2c2',.14))+path('M-6 -212 h2 M6 -212 h2 M0 -212 l2 8 M-4 -200 h8',stroke=mix('#d8d2c2',.4),w=1.8))
    o+=''.join(oval(x,520,10,3,INK)+rect(x-3,440,6,80,GOLD)+oval(x,436,7,None,GOLD) for x in(60,280,500,700))+''.join(path(f'M{a} 446 Q{(a+b)/2} 490 {b} 446',stroke=BRICK,w=7) for a,b in((60,280),(280,500),(500,700)))
    return o+who('olaf',200,420,1.05,d=-.2,mood='smile',L=(150,330),R=(240,416),hl='fist',li=lambda x,y,s:at(x-4,y-4,1,rect(-18,-24,36,48,CHALK)+rect(-13,-18,26,16,BRICK)))+who('sara',360,420,1.02,d=.1,mood='wow',L=(320,420),R=(420,300),hr='point')+who('mila',560,484,.84,d=.7,mood='laugh',R=(640,400),hr='point')
def s_flea():
    o=sky(sun=(100,70,26))+townhouses(290,seed=9)+rect(0,290,900,310,'#a49d8e')+''.join(path(f'M{x} {y} q10 -5 20 0',stroke=mix('#a49d8e',.16),w=2) for y in range(306,600,16) for x in range((y//16%2)*13-10,900,27))
    for x,c in((60,TEAL),(480,BRICK)):o+=poly(c,(x,150),(x+180,90),(x+360,150))+''.join(poly(c if i%2 else CHALK,(x+i*45,150),(x+45+i*45,150),(x+45+i*45,176),(x+22+i*45,188),(x+i*45,176)) for i in range(8))+rect(x+6,176,7,320,GREY)+rect(x+346,176,7,320,GREY)
    o+=who('lena',240,400,1.04,d=.5,mood='laugh',L=(200,400),R=(330,330),hr='open')+who('max',660,400,1.06,d=-.5,mood='smile',L=(600,350),R=(700,400),top=NAVY)
    o+=table(240,560,350,130,WOOD,GOLD)+table(660,560,350,130,WOOD,STEEL)+tablelamp(120,428,BRICK,.95)+books(200,428,.9)+vase(270,428,.9,TEAL)+at(350,428,1,rect(-34,-50,68,50,'#7a5a41',6)+rect(-26,-42,34,32,SAND,3)+oval(20,-34,6,None,GOLD)+oval(20,-16,6,None,GOLD)+line(GREY,3,(-20,-50),(-30,-80)))+guitar(560,430,.62,-6)+teddy(630,430,.7)+at(710,430,1,rect(-26,-56,52,56,CHALK)+rect(-20,-50,40,44,GOLD)+oval(0,-28,14,None,BRICK))+trophy(780,430,.8)
    return o+who('hans',450,420,1.0,d=-.6,mood='calm',L=(384,370),R=(490,410),hr='fist',ri=inh(bag,0,2,.7,MOSS))+box(840,592,1,t='je 2 €',open_=True)
def teddy(x,y,s=1,c='#a67c5a'):return at(x,y,s,oval(0,-18,22,20,c)+oval(0,-46,18,17,c)+oval(-15,-60,7,None,c)+oval(15,-60,7,None,c)+oval(-20,-22,8,12,mix(c,.1))+oval(20,-22,8,12,mix(c,.1))+oval(-12,-4,10,8,mix(c,.1))+oval(12,-4,10,8,mix(c,.1))+oval(0,-42,8,6,lite(c,.4))+oval(-6,-50,2)+oval(6,-50,2)+oval(0,-45,3,2.2))
def s_cat():
    o=wall('#c4b49a','#a07a56',460)+window(60,60,240,200,view=tree(140,266,.9)+houses(200,266,((90,100),),(STEEL,)),curtain=None)+plant(110,282,.52)+plant(180,282,.5,BRICK)+plant(250,282,.52,TEAL)+shelf(620,70,220,2,29,54)+frame(430,80,100,80,3)
    o+=who('mia',330,400,1.06,d=-.7,mood='smile',L=(270,300),R=(376,396),hl='fist',li=inh(wateringcan,-10,34,.9),hr='fist',ri=inh(key,6,6,1.1))
    o+=who('ben',610,452,1.04,d=.7,mood='smile',sit='kneel',L=(580,440),R=(700,506),hr='fist',ri=lambda x,y,s:at(x+10,y+4,1,rect(-14,-20,28,26,GOLD,3)+word(0,-3,'Miau',9,INK)))
    return o+cat(800,570,1.25,left=True)+at(720,576,1,oval(0,0,34,8,TEAL)+oval(0,-4,28,5,'#6e3b2a'))+table(100,580,170,120)+''.join(at(60+i*30,460,1,rect(-24,-30,48,30,CHALK)+path('M-24 -30 L0 -12 L24 -30',stroke=GREY,w=2)+rect(10,-26,9,9,BRICK),-6+i*7) for i in range(3))
def s_flood():
    o=wall('#a9b1a8','#7d6a55',440)+window(90,60,160,160,'#7f959c',''.join(line('#c9d6d8',2,(a,b),(a-8,b+18)) for a in range(100,260,22) for b in range(66,220,34)))+frame(330,80,100,74,0)+path('M0 440 Q100 380 220 420 T480 400 T720 424 T900 392 V440Z','#8a9790',o=.7)+at(600,0,1,path('M0 0 V120 M0 120 q-6 14 0 22 q6 -8 0 -22Z',stroke=STEEL,w=3)+oval(0,6,60,14,'#8a9790',.8))
    o+=fade(0,0,0,1,(0,'#7fa3ad',.75),(1,'#4f7580',.85),box=(0,470,900,130))+''.join(path(f'M{x} {y} q20 -6 40 0 q20 6 40 0',stroke=lite('#7fa3ad',.5),w=2.4) for x,y in((60,500),(300,520),(560,496),(720,540),(160,560),(470,572)))
    o+=at(690,470,1,sofa(0,0,240,BRICK,.95)+''.join(rect(a,-4,34,24,CHALK) for a in(-110,80)))+at(690,360,1,'')+rect(300,470,0,0,INK)
    o+=who('emre',250,390,1.06,d=.5,mood='calm',L=(214,330),R=(300,380),hl='fist',hr='fist',shoes=GOLD,held=line(WOOD,9,(196,270),(330,520))+poly(CHALK,(300,512),(366,504),(380,540),(296,546))+''.join(line(mix(CHALK,.2),2,(310+i*13,516),(306+i*15,542)) for i in range(5)))+who('anna',470,394,1.02,d=-.5,mood='sad',L=(424,390),R=(514,394),hl='fist',hr='fist',shoes=TEAL,top=NAVY,li=lambda x,y,s:at(x,y+4,1,path('M-26 6 Q0 -40 26 6',stroke=INK,w=3)+path('M-28 6 H28 L22 62 H-22Z',BRICK)+oval(0,7,27,6,'#7fa3ad')))
    return o+at(600,560,1,path('M-30 -46 H30 L24 0 H-24Z',STEEL)+oval(0,-46,30,7,'#7fa3ad'))+at(110,540,1,box(0,0,1,96,60,mix('#b58d63',.25)))+books(830,520,.9)
def s_movie():
    o=rect(0,0,900,600,'#4a4452')+wall('#5a5262','#4a3a32',460)+window(60,60,160,160,'#22303d',''.join(oval(a,b,2,None,'#f6e3ac') for a,b in((90,90),(140,120),(190,80),(110,180))),BRICK)+frame(310,80,90,70,1)+garland(420,40,860,60,10)+shelf(640,110,200,2,9,54)+oval(450,560,460,60,'#8fb0c0',.12)
    o+=sofa(430,490,520,'#6d5a72',1.15,(GOLD,TEAL))+who('kofi',240,434,1.06,sit='front',d=.3,mood='laugh',L=(206,380),R=(300,400),hl='fist')+who('mia',390,434,1.04,sit='front',d=.1,mood='wow',L=(350,390),R=(430,390),held=dish(390,392,1.1,BRICK,''.join(oval(-24+i*8,-6-(i%3)*6,8,None,'#f3e6c0') for i in range(7))))+who('paul',540,434,1.06,sit='front',d=-.1,mood='laugh',L=(500,400),R=(586,360),hr='fist',ri=inh(cup,0,24,.9))+who('sara',690,434,1.04,sit='front',d=-.3,mood='smile',L=(650,400),R=(730,400),held='')
    o+=table(460,606,360,70,DARKWOOD)+pizza(400,542,1.1,True)+bottle(520,540,.8,GOLD)+glass(570,540,.8)
    return o+fade(0,1,0,0,(0,'#8fc4d8',.28),(.7,'#8fc4d8',0))
def s_fit():
    o=wall('#a9b1ac','#6f6a5e',480)+rect(40,60,360,220,STEEL,4)+rect(50,70,340,200,'#c3d0cf')+poly('#fff',(80,270),(180,70),(230,70),(130,270),o=.3)+rect(520,120,330,14,DARKWOOD)+rect(520,220,330,14,DARKWOOD)+''.join(weights(565+i*80,102,.9)+weights(565+i*80,202,1.05) for i in range(4))+rect(512,60,10,420,INK)+rect(848,60,10,420,INK)
    o+=mat(300,560,300,TEAL)+who('zoe',280,390,1.06,d=.4,mood='smile',kind='tee',top=BRICK,short=True,legs=INK,L=(216,250),R=(350,250),hl='fist',hr='fist',li=lambda x,y,s:weights(x,y-2,.7),ri=lambda x,y,s:weights(x,y-2,.7),shoes=CHALK,pattern='')
    o+=at(620,580,1.1,rect(-120,-26,240,26,INK,8)+rect(-110,-32,220,9,SLATE,4)+line(GREY,9,(96,-30),(120,-190))+rect(92,-214,50,34,INK,5)+rect(98,-208,38,18,'#9fd0b0')+line(GREY,8,(114,-150),(50,-146)))+who('jan',610,362,1.0,d=.7,mood='laugh',kind='tee',pattern='',top=GOLD,short=True,legs=NAVY,sit='run',L=(548,310),R=(676,300),hl='fist',hr='fist',lean=12,shoes=BRICK,shadow=False)
    return o+bottle(440,590,.7,TEAL)+at(140,590,1,path('M-40 0 V-40 Q0 -54 40 -40 V0Z',NAVY)+path('M-22 -46 Q0 -78 22 -46',stroke=INK,w=5)+rect(-14,-30,28,14,CHALK,2))
def s_advice():
    o=office('#c4b7a0')+''.join(poster(60+i*140,56,120,150,c,q+word(60,138,t,17,CHALK if c!=GOLD else INK),(-2,1,-1)[i]) for i,(c,t,q) in enumerate(((TEAL,'Koch',at(60,104,1.1,pot(0,0,.75,GREY,False))),(BRICK,'Elektriker',at(60,60,1.6,path('M4 -26 L-14 6 H0 L-6 30 L16 -6 H2Z',GOLD))),(GOLD,'Pflege',at(60,64,1,rect(-10,-34,20,68,CHALK)+rect(-34,-10,68,20,CHALK))))))+window(680,60,150,170,view=houses(670,230,((70,90),(90,130)),(STEEL,SAND)))+shelf(500,70,130,2,9,54)
    o+=who('sara',270,450,1.14,d=.6,mood='talk',L=(226,450),R=(420,390),sit='',hr='open',more='glasses')+who('leo',640,450,1.12,d=-.6,mood='calm',L=(600,450),R=(620,330),sit='',kid=False,k=1,slim=.92,top=GOLD,hr='fist',le=None)
    return o+desk(450,600,800,146)+at(450,456,1,''.join(poly(c,(a-26,0),(a+22,0),(a+28,-32),(a-20,-32))+line(lite(c,.5),3,(a-12,-22),(a+14,-22)) for a,c in((-70,TEAL),(-14,BRICK),(44,GOLD))))+laptop(150,456,1.05,True)+mug(760,456,1,MOSS)+paper(540,470,.9)+plant(810,456,.55)
def s_dnet():
    a=wall('#b9bdb0','#a07a56',460)+window(40,60,140,150,'#3f5160',houses(30,210,((70,80),(90,110)),(SLATE,INK)),GOLD)+frame(300,80,90,70,1)+sofa(230,488,330,ROSE,1.1,(TEAL,GOLD))+who('lena',230,430,1.1,sit='front',d=.1,mood='smile',L=(196,420),R=(268,420))+laptop(232,446,1.1,True)+box(70,580,1,t='Paket')+box(80,516,.75)+cat(400,560,.8,left=True)
    b=wall('#c9b6a4','#8d7a63',480)+shelf(520,60,360,3,3,64,(BRICK,CHALK,NAVY,GOLD),True)+''.join(at(545+i*56,112+j*76,.62,path('M-34 6 q-4 -26 24 -26 l24 10 q22 4 20 16Z',(BRICK,NAVY,MOSS,GOLD,TEAL,CHALK)[(i+j*2)%6])+rect(-36,4,72,6,INK,2)) for i in range(6) for j in range(0))+rect(560,500,140,60,MOSS,12)
    b+=who('ben',630,450,1.08,sit='front',d=.5,mood='smile',L=(600,440),R=(690,470),kind='sweater',top=NAVY)+who('olga',800,410,1.05,d=-.6,mood='laugh',L=(720,400),R=(836,404),li=lambda x,y,s:at(x-8,y+6,1,path('M-34 6 q-4 -26 24 -26 l24 10 q22 4 20 16Z',BRICK)+rect(-36,4,72,6,CHALK,2)+line(CHALK,2,(-4,-14),(6,-8))),more='badge')+box(860,590,.8,90,46,CHALK)+box(860,552,.8,90,46,SAND)
    return split(a,b)
def s_doffice():
    a=wall('#c4b49a','#a07a56',470)+window(40,70,140,160,view=tree(100,236,.8),curtain=GOLD)+frame(250,80,100,74,2)+who('ben',200,452,1.14,top=TEAL,kind='hoodie',L=(146,452),R=(248,452),d=.4,mood='smile',sit='')+desk(220,600,420,146)+laptop(300,456,1.1)+mug(90,456,1,GOLD)+who('mila',390,500,.8,d=-.7,mood='laugh',l=(-40,-120),r=(30,-20))
    b=office()+window(640,60,200,170,view=houses(630,230,((70,130),(80,170),(70,110)),(STEEL,SAND,GREY)))+clock(560,110,28)+who('emre',560,440,1.05,d=.6,mood='talk',L=(520,440),R=(640,370))+who('ute',710,440,1.05,d=-.4,mood='laugh',L=(670,390),R=(752,440),hl='fist',li=inh(mug,0,18,1,CHALK))+who('jan',840,440,1.05,d=-.6,mood='smile',L=(790,440),R=(880,440),pattern='',top=CHALK)+table(690,600,440,130,'#8a8f8c')+laptop(600,470,.95,True)+paper(700,474,1)+paper(790,474,1,8)
    return split(a,b)
def s_dsports():
    a=park(300)+path('M0 600 Q220 480 480 500 V560 Q300 540 190 600Z','#c6b591')+who('olga',150,396,.96,sit='run',d=.8,mood='laugh',top=TEAL,kind='tee',short=True,legs=INK,l=(-70,-60),r=(70,-90),hl='fist',hr='fist',lean=12,shoes=CHALK)+who('hans',310,390,.94,sit='run',d=.6,mood='smile',top=GOLD,kind='tee',short=True,legs=NAVY,l=(-66,-60),r=(70,-90),hl='fist',hr='fist',lean=12,shoes=CHALK)
    b=wall('#8f9a98','#5d5a52',480)+rect(520,60,340,200,STEEL,4)+rect(530,70,320,180,'#b4c3c4')+poly('#fff',(560,250),(660,70),(700,70),(600,250),o=.25)+weights(560,300,1)+rect(500,310,380,12,DARKWOOD)+weights(660,300,1.1)+weights(780,300,1.2)+at(690,585,1,rect(-120,-70,240,22,BRICK,8)+rect(-110,-48,14,48,INK)+rect(96,-48,14,48,INK))+who('max',690,500,1.05,sit='front',d=-.1,mood='calm',kind='tee',top=INK,short=True,legs=SLATE,L=(610,400),R=(770,400),hl='fist',hr='fist',li=lambda x,y,s:weights(x,y,.85),ri=lambda x,y,s:weights(x,y,.85),shoes=CHALK,more='phones')
    return split(a,b)
def s_dtraffic():
    a=sky()+townhouses(310)+street(310,(330,470))+bus(400,450,1.05,BRICK,'Tram 4',True)+cyclist('kofi',230,590,1.28,c=GOLD,bag_=True)+streetlamp(60,592,240)
    b=village(350)+farm(610,380)+path('M434 600 Q600 480 900 470 V560 Q720 560 620 600Z','#8a8577')+car(640,556,1.15,NAVY)+tree(500,400,.9)+who('sara',830,400,.92,d=-.7,mood='smile',L=(780,390),R=(866,350),hr='fist',ri=inh(key,8,-4,1),hl='open')+at(560,300,1,'')
    return split(a,b)
def s_pkita():
    a=wall('#c9c6a6','#a98a5c',460)+window(40,60,150,160,view=tree(110,226,.75),curtain=GOLD)+poster(240,60,80,62,CHALK,oval(40,30,16,None,GOLD)+''.join(line(GOLD,3,(40+20*cos(z),30+20*sin(z)),(40+27*cos(z),30+27*sin(z))) for z in(0,.8,1.6,2.4,3.1,3.9,4.7,5.5)),-3)+poster(340,70,80,62,CHALK,poly(BRICK,(14,32),(40,10),(66,32))+rect(20,32,40,22,SAND),3)+rug(230,566,210,28,TEAL)+who('lena',90,420,1.0,d=.7,mood='laugh',top=TEAL,kind='hoodie',pattern='',L=(60,416),R=(180,360))+who('tim',230,500,.82,sit='lotus',mood='laugh',L=(200,480),R=(290,470),d=.4)+who('mila',380,500,.82,sit='lotus',mood='smile',L=(320,470),R=(410,480),d=-.4)+at(305,560,1,''.join(rect(x,y,28,26,c,2)+word(x+14,y+20,t,16) for x,y,c,t in((-44,-26,RED,'A'),(-14,-26,GOLD,'B'),(16,-26,TEAL,'C'),(-28,-52,MOSS,'D'),(2,-52,NAVY,'E'))))
    b=wall('#c7b7a8','#8d7a63',460)+shelf(700,60,160,2,15,54)+frame(520,80,100,76,2)+sofa(690,488,320,MOSS,1.1,(ROSE,GOLD))+who('olga',640,430,1.06,sit='front',d=.4,mood='smile',L=(620,392),R=(716,392),top=PLUM)+who('eva',760,438,.84,sit='front',d=-.5,mood='laugh',L=(716,400),R=(796,410))+book(690,410,1.1,BRICK)+teddy(850,590,1)
    return split(a,b)
def s_pdinner():
    a=wall('#b9a68a','#7d624a',460)+pendant(230,110,GOLD,1)+who('emre',90,446,1.02,d=.6,mood='laugh',L=(56,440),R=(140,430),sit='')+who('nina',220,462,.9,d=.1,mood='laugh',L=(186,440),R=(256,440),sit='')+who('sara',355,446,1.0,d=-.5,mood='smile',L=(310,430),R=(396,440),sit='')+table(220,600,440,146,WOOD,CHALK)+pot(220,460,.6)+plate(100,466,.75,pasta())+plate(330,466,.75,pasta())+glass(150,460,.75)+glass(285,460,.75)
    b=wall('#6b6a74','#4f4640',460)+window(500,60,130,150,'#22303d',''.join(oval(x,y,2,None,'#f6e3ac') for x,y in((520,90),(560,130),(600,80))))+rect(700,60,180,8,DARKWOOD)+''.join(bottle(720+i*30,60,.01) for i in range(0))+sofa(610,488,250,SLATE,1.05,(BRICK,))+who('paul',620,432,1.06,sit='front',d=.6,mood='calm',L=(580,396),R=(664,396),hl='fist',held=plate(622,398,.9,pizza(0,8,.62)))+tv(820,360,150,96,rect(0,0,150,96,'#8fb0c0')+rect(0,60,150,36,MOSS)+ball(60,60,8)+oval(110,24,12,None,GOLD))+rect(740,384,160,70,DARKWOOD,3)+poly('#cfe0e2',(745,360),(895,360),(800,600),(540,600),o=.1)
    return split(a,b)
def s_psmoke():
    a=cafe('#8a7a5c')+pendant(230,130,TEAL,1)+nosmoke(90,170,44)+frame(300,90,90,70,3)+who('olga',130,446,1.06,d=.6,mood='smile',L=(96,440),R=(190,430),sit='')+who('tim',330,462,.92,d=-.5,mood='laugh',L=(280,436),R=(364,440),sit='')+table(230,600,440,146,WOOD,CHALK)+plate(180,462,.85,salad())+plate(310,462,.85,pasta())+glass(240,460,.8,'#d08a35')
    b=sky('#6f7f88',clouds=((720,80,.8),))+rect(430,60,470,430,'#7b5243')+''.join(rect(430,60+i*22,470,1.6,mix('#7b5243',.2)) for i in range(20))+rect(500,150,160,170,'#e3bf7d')+path('M500 150 h160 v170 h-160Z M580 150 v170',stroke=DARKWOOD,w=8)+rect(0,490,900,110,'#8a8577')+who('hans',740,410,1.08,d=-.6,mood='calm',L=(690,326),R=(790,410),hl='fist',top=SLATE,more='scarf',trim=BRICK,li=lambda x,y,s:cig(x-2,y-4,s,-1))+table(560,590,150,110,DARKWOOD)+mug(540,480,1,CHALK)+oval(590,482,16,5,GREY)+line(CHALK,4,(588,480),(602,474))
    return split(a,b)
def s_pveggie():
    a=at(-40,0,1,tiles(0,160,540,320,'#d3cbb8')+cupboards(0,150,MOSS,None))+who('kofi',210,446,1.14,d=.2,mood='laugh',L=(160,392),R=(270,392),kind='tee',short=True,top=GOLD,more='apron',trim=CHALK,hr='fist',hl='fist')+at(0,0,1,counter(412,MOSS,x=0,w=470))+plate(200,410,1.2,salad())+at(350,410,1,crate(0,0,.95,carrots(6)))+at(70,410,1,crate(0,0,.85,tomatoes(4)))
    b=park(300,None)+at(610,560,1,oval(0,2,60,7,'#15181a',.2)+line(INK,7,(-30,-90),(-46,0))+line(INK,7,(30,-90),(46,0))+path('M-64 -130 H64 Q56 -80 0 -80 Q-56 -80 -64 -130Z',INK)+oval(0,-130,64,12,SLATE)+''.join(at(q,-132,.55,steak()) for q in(-34,0,34))+path('M-20 -150 q-12 -18 2 -34 M14 -150 q-12 -18 2 -34',stroke=CHALK,w=5,o=.6))+who('max',760,400,1.08,d=-.6,mood='laugh',top=BRICK,L=(690,370),R=(806,390),more='apron cap',trim=INK,hl='fist',li=lambda x,y,s:line(GREY,5,(x,y),(x-40,y+34))+line(GREY,5,(x+6,y+6),(x-30,y+44)))+table(520,592,120,96,WOOD)+bottle(500,494,.7,'#8a5a30')+bread(540,494,.6)
    return split(a,b)
def s_pmama():
    a=wall('#c9c1ae','#a07a56',460)+window(40,60,140,150,view=tree(100,216,.75),curtain=ROSE)+frame(260,80,90,74,2)+who('oma',330,404,1.02,d=-.7,mood='smile',top=TEAL,more='apron',trim=ROSE,L=(262,372),R=(370,400),hl='fist',li=lambda x,y,s:plate(x-16,y+6,.85,pasta()))+chair(110,452,1.05)+who('paul',118,446,1.06,sit='right',d=.7,mood='laugh',L=(170,410),R=(206,414))+table(260,586,190,130)+glass(300,456,.8)
    b=wall('#b4c0bd','#8d7a63',480)+window(660,60,190,170,view=houses(650,230,((70,110),(90,150),(60,90)),(STEEL,SAND,GREY)))+box(520,590,1.1,t='Küche')+box(520,520,.85,open_=True)+who('mia',660,408,1.06,d=.3,mood='laugh',L=(620,410),R=(740,300),hr='fist',ri=inh(key,8,-4,1.5),top=GOLD,kind='hoodie')+plant(830,586,1.1)
    return split(a,b)
def s_pchores():
    a=at(0,0,1,tiles(0,150,480,320,'#d3cbb8')+cupboards(0,140,TEAL,None))+poster(60,170,120,140,CHALK,word(60,24,'Plan',20,BRICK)+''.join(rect(12,36+i*24,96,1.6,STEEL) for i in range(4))+rect(58,36,1.6,84,STEEL)+''.join(path(f'M{34+(i%2)*46} {48+i*24} l5 6 l10 -12',stroke=MOSS,w=3.4) for i in range(3)))+who('ben',230,446,1.1,d=.5,mood='laugh',L=(190,396),R=(286,390),kind='tee',short=True,top=NAVY,more='apron',trim=GOLD)+who('anna',380,446,1.08,d=-.5,mood='smile',L=(330,370),R=(420,372),held=oval(366,362,30,None,CHALK)+ring(366,362,21,2,mix(CHALK,.18)),top=ROSE)+counter(412,TEAL,x=0,w=480)+rect(180,404,130,12,GREY,3)+''.join(oval(q,398,11,None,'#f2f4f0',.85) for q in(200,222,250,276))
    b=wall('#a9a59a','#8d7a63',470)+window(700,60,140,150,view=tree(770,220,.7))+who('olga',640,404,1.06,d=.4,mood='sad',L=(590,340),R=(700,340),hl='fist',hr='fist',held=line(WOOD,9,(572,276),(704,540))+poly(GOLD,(674,528),(732,520),(748,566),(678,572)),top=MOSS)+at(810,590,1,rect(-52,-60,104,60,'#c9a47a',5)+path('M-48 -60 Q-26 -92 0 -64 Q24 -92 48 -60Z',BRICK)+path('M-10 -62 q14 -18 40 0Z',CHALK))+''.join(plate(520,590-i*8,.9) for i in range(6))+mug(560,592,.9,BRICK,False)+at(740,590,.9,path('M-20 0 l4 -28 h16 l4 28Z',CHALK))
    return split(a,b)
def s_pphone():
    a=sky(sun=(90,80,28))+townhouses(300,seed=4)+rect(0,300,900,300,'#a49d8e')+''.join(rect(0,y,900,2,mix('#a49d8e',.16)) for y in range(330,600,34))+signpost(380,470,'Schule',NAVY,170,110)+who('nina',210,440,1.06,sit='walk',d=.5,mood='smile',L=(160,440),R=(262,330),hr='fist',ri=lambda x,y,s:phone(x,y-12,1.05),more='straps',trim=TEAL)+tree(40,360,.9)
    b=park(300,None)+who('tim',620,440,.98,sit='run',d=.6,mood='laugh',l=(-70,-90),r=(66,-100),lean=6)+ball(740,560,26)+who('ali',820,450,.92,d=-.7,mood='laugh',l=(-60,-130),r=(56,-130))+at(500,420,1,'')
    return split(a,b)
def s_pstudium():
    a=wall('#9aa7a5','#6f6a5e',480,'tiles')+rect(40,60,200,200,GREY,4)+rect(52,72,176,176,'#5d6669',3)+''.join(rect(66+i*52,92,34,50,CHALK,2)+rect(76+i*52,108,14,22,INK,2) for i in range(3))+path('M80 150 q20 50 60 40 t50 30 M130 150 q-10 40 60 50',stroke=BRICK,w=4)+path('M100 150 q10 60 90 60',stroke=GOLD,w=4)+who('emre',250,410,1.1,more='helmet',top=GOLD,kind='jacket',legs=NAVY,d=-.4,mood='laugh',L=(180,240),R=(300,410),hl='fist',li=lambda x,y,s:line(BRICK,9,(x+10,y+14),(x,y))+line(GREY,5,(x,y),(x-8,y-16)),hr='fist',ri=lambda x,y,s:at(x,y+44,.8,rect(-50,-46,100,46,BRICK,4)+path('M-16 -46 v-12 h32 v12',stroke=INK,w=6)+rect(-50,-46,100,10,mix(BRICK,.25),4)))
    b=wall('#b7a98c','#7d624a',480)+board(490,50,380,150,word(530,110,'Universität',34,CHALK,'start')+word(530,160,'E = m · c²',30,GOLD,'start'))+''.join(who(k,x,360,.72,d=.1,sit='',mood='calm',L=(x-26,354),R=(x+26,354)) for k,x in(('li',540),('amina',650),('kofi',760),('anna',860)))+rect(430,346,470,16,WOOD)+rect(430,362,470,50,DARKWOOD)+who('mia',680,480,1.1,d=-.2,mood='smile',sit='',L=(630,474),R=(740,470),hr='fist',more='glasses')+rect(430,474,470,18,WOOD)+rect(430,492,470,108,DARKWOOD)+book(660,482,1.1)+laptop(810,480,.95,True)+mug(550,480,.9,TEAL)
    return split(a,b)
def s_pholiday():
    a=village(340)+path('M0 600 Q200 470 480 470 V540 Q300 540 200 600Z','#c6b591')+tree(60,390,.9)+cyclist('sara',170,560,1.12,c=TEAL,bag_=True,top=GOLD,kind='tee',short=True)+cyclist('tim',340,556,.86,c=BRICK)+flowers_(560,8,14)
    b=sky(sun=(780,100,36),clouds=((600,60,.7),),y=330)+sea(300,130)+rect(0,430,900,170,'#d9c79c')+''.join(oval(434+(i*97)%460,446+(i*53)%150,2,1.4,mix('#d9c79c',.2)) for i in range(50))+path('M434 432 q60 12 120 0 t120 0 t120 0 t120 0',stroke=CHALK,w=6)+parasol(640,560,1.35)+at(700,560,1,poly(TEAL,(-120,0),(60,0),(90,-30),(-90,-30))+''.join(line(CHALK,4,(-90+i*30,0),(-60+i*30,-30),cap='butt') for i in range(6)))+who('jan',760,500,.96,sit='lotus',d=-.4,mood='bliss',kind='tee',pattern='stripes',trim=CHALK,short=True,L=(720,490),R=(826,450),hr='fist',ri=inh(glass,0,22,1,'#d08a35'),more='sun')+sand(520,570,.9)+beachball(860,570,22)+birds((560,130),(590,146))
    return split(a,b)
def s_pcity():
    a=village(350)+farm(-20,390)+fence(180,450,300,44)+who('hans',300,420,1.0,d=.4,mood='laugh',more='hat',L=(250,410),R=(360,390),hr='fist',ri=inh(wateringcan,14,36,.8),top=MOSS,kind='sweater')+''.join(at(60+i*50,560,1,path('M0 0 Q-20 -24 0 -34 Q20 -24 0 0Z',MOSS)+path('M-14 0 q14 -12 28 0Z','#6b4e38')) for i in range(4))+tree(430,410,.8)
    b=sky()+houses(420,350,((100,250),(120,300),(110,220),(130,280),(110,240)),(STEEL,SAND,GREY,'#b98c66','#a9a28e'),9)+street(350,(370,480))+bus(900,466,.95,TEAL)+car(560,476,.8,BRICK)+who('mia',620,420,1.0,sit='walk',d=.5,mood='smile',L=(580,420),R=(676,340),hr='fist',ri=inh(cup,0,20,.8),top=GOLD,kind='jacket')+who('li',800,424,.98,sit='walkl',d=-.6,mood='calm',L=(756,350),R=(842,420),hl='fist',li=lambda x,y,s:phone(x,y-12,1))
    return split(a,b)
# ---- Secrets of the exam
def s_help():
    o=exam_room()+who('ute',170,456,1.14,L=(126,452),R=(222,452),d=.6,mood='smile',sit='')+who('hans',330,460,1.1,L=(286,454),R=(380,454),d=.5,mood='smile',sit='',top=STEEL,kind='shirt')+who('emre',680,440,1.2,L=(610,452),R=(730,236),d=-.4,mood='ill',top=TEAL,sit='',tilt=6)
    return o+desk(250,600,470,144)+desk(700,600,300,144,WOOD,False)+paper(200,464,1)+paper(370,464,1,6)+paper(680,462,1.1)+glass(800,456,.9,'#c9d3c6')+word(560,190,'?',80,BRICK)+word(620,130,'?',50,NAVY)+speech(470,250,190,66,CHALK,False,word(470,214,'Einen Moment …',22,INK))
def s_first():
    o=wall('#b9bdb0','#8d7a63',480)+screenw(330,46,470,270,''.join(oval(380,92+i*46,16,None,c)+word(380,99+i*46,str(i+1),20)+word(412,100+i*46,t,25,INK,'start') for i,(t,c) in enumerate((('Thema',NAVY),('Meine Erfahrung',BRICK),('Mein Heimatland',MOSS),('Vor- und Nachteile',COPPER),('Schluss und Dank',PLUM)))))+who('mia',200,404,1.12,d=.6,mood='talk',L=(150,404),R=(318,230),hr='point')
    o+=at(200,600,1,'')+''.join(who(k,x,520,.9,L=(x-30,520),R=(x+30,520),d=-.4,mood='smile',sit='') for k,x in(('kofi',480),('anna',640),('li',800)))
    return o+rect(400,512,500,14,WOOD)+rect(400,526,500,74,DARKWOOD)+paper(560,518,.8)+mug(720,516,.8,TEAL)+plant(60,520,1)
def s_unknown():
    o=exam_room()+who('sara',420,446,1.24,L=(350,330),R=(520,452),d=.2,mood='wow',sit='',hl='fist',li=lambda x,y,s:at(x-6,y-40,1,rect(-44,-58,88,104,CHALK,4)+path('M-38 -52 h76 v92 h-76Z',stroke=BRICK,w=3)+word(0,18,'?',74,BRICK)))
    return o+desk(450,600,700,146)+paper(560,462,1.2,6)+paper(620,466,1.2,-4)+pens(730,456,1)+glass(190,456,1,'#c9d3c6')+at(660,220,1,'')+''.join(speech(x,y,w,42,c,True,word(x,y-14,t,19,INK if c in(GOLD,CHALK) else CHALK)) for x,y,w,c,t in((600,230,86,GOLD,'Wer?'),(730,300,86,TEAL,'Wo?'),(600,330,100,CHALK,'Wann?'),(820,390,116,BRICK,'Warum?')))
def s_points():
    o=exam_room()+at(300,50,1,rect(-8,-8,316,236,DARKWOOD)+rect(0,0,300,220,CHALK)+''.join(rect(20,24+i*48,w*2.6,28,c,2)+rect(20,24+i*48,w*2.6,7,lite(c,.25),2)+word(28,45+i*48,str(w),20,CHALK,'start') for i,(w,c) in enumerate(((28,NAVY),(40,BRICK),(16,MOSS),(16,COPPER)))))
    o+=who('ute',190,456,1.16,L=(140,452),R=(270,444),d=.4,mood='calm',sit='',hr='fist',ri=lambda x,y,s:line(NAVY,5,(x+2,y+10),(x-8,y-20)))+who('hans',710,456,1.14,L=(630,444),R=(760,452),d=-.4,mood='smile',sit='',top=STEEL,kind='shirt',hl='fist',li=lambda x,y,s:line(BRICK,5,(x-2,y+10),(x+8,y-20)))
    f=lambda x,t:at(x,462,1.5,poly('#15181a',(-28,3),(30,3),(36,-37),(-22,-37),o=.14)+poly(CHALK,(-30,0),(28,0),(34,-40),(-24,-40))+''.join(rect(-20-i*.8,-34+i*9,6,6,'none')+path(f'M{-20-i*.8} {-31+i*9} l3 3 l5 -6',stroke=MOSS,w=2)+line(STEEL,2,(-8-i*.8,-31+i*9),(22-i*.8-i%2*8,-31+i*9)) for i in range(4)),t)
    return o+desk(450,600,800,146)+f(350,0)+f(550,0)+glass(130,456,.9,'#c9d3c6')+mug(760,456,1,TEAL)
def s_together():
    o=exam_room()+who('kofi',250,446,1.14,d=.7,mood='laugh',L=(210,450),R=(330,390),sit='')+who('mia',650,446,1.12,d=-.7,mood='smile',L=(560,396),R=(690,450),sit='')
    return o+at(450,250,1,rect(-14,-150,0,0,INK))+table(450,600,680,146,WOOD)+at(450,460,1.2,poly('#15181a',(-46,4),(52,4),(58,-44),(-40,-44),o=.14)+poly(CHALK,(-48,0),(48,0),(54,-46),(-42,-46))+rect(-34,-38,60,7,BRICK)+''.join(line(STEEL,2.4,(-36-i,-24+i*8),(34-i*5,-24+i*8)) for i in range(3)))+glass(190,456,.9,'#c9d3c6')+glass(720,456,.9,'#c9d3c6')+speech(330,190,130,56,NAVY,False,word(330,170,'Wann?',24))+speech(560,220,170,56,GOLD,True,word(560,200,'Am Samstag?',24,INK))
def s_prep():
    o=exam_room(False)+clock(450,150,74)+path('M450 150 L450 88 A62 62 0 0 1 512 150Z',BRICK,o=.55)+word(450,262,'15 min',34,INK)
    o+=who('li',300,456,1.16,L=(250,452),R=(360,440),d=.1,mood='calm',sit='',hr='fist',ri=lambda x,y,s:line(BRICK,6,(x+2,y+12),(x-8,y-22)),tilt=4)+who('anna',640,456,1.14,L=(586,446),R=(690,452),d=-.1,mood='calm',sit='',hl='fist',li=lambda x,y,s:line(NAVY,6,(x-2,y+12),(x+8,y-22)))
    return o+desk(300,600,330,146,WOOD,False)+desk(640,600,330,146,WOOD,False)+paper(340,464,1.4,-4)+paper(250,466,1.1,6,GOLD)+paper(600,464,1.4,4)+paper(700,466,1.1,-4,GOLD)+glass(180,456,.8,'#c9d3c6')+glass(770,456,.8,'#c9d3c6')+backpack(480,592,.9,TEAL)
def s_stories():
    o=rect(0,0,900,600,'#2f3d48')+fade(0,0,0,1,(0,'#1d2630',.8),(1,'#7a5c4a',.5))+''.join(oval((i*137)%900,(i*61)%240,1.8,None,'#f6e3ac') for i in range(44))+path('M760 60 a34 34 0 1 0 26 52 a28 28 0 0 1 -26 -52Z','#f6e3ac')+hill(420,70,'#3a4a44',2)+''.join(pine(x,y,s,'#33453f') for x,y,s in((60,440,1.3),(130,430,1),(790,430,1.1),(860,444,1.4),(720,424,.8)))+rect(0,450,900,150,'#46523f')+oval(450,540,360,70,'#f0a43c',.13)
    o+=who('kofi',190,480,1.0,sit='lotus',d=.6,mood='laugh',L=(150,470),R=(270,440))+who('anna',340,452,.96,sit='lotus',d=.3,mood='wow',L=(300,440),R=(380,440))+who('hans',560,452,.98,sit='lotus',d=-.3,mood='talk',L=(520,380),R=(610,380))+who('mia',710,480,.98,sit='lotus',d=-.6,mood='laugh',L=(640,440),R=(750,470))+fire(450,570,1.35)
    b=lambda x,y,q:oval(x,y,44,None,CHALK)+oval(x+18,y+52,7,None,CHALK)+q
    return o+b(180,150,at(180,186,1,suitcase(0,0,.56)))+b(360,110,phone(360,112,1.25))+b(540,120,pizza(540,132,.7))+b(720,160,at(720,166,.9,path('M-34 6 q-4 -26 24 -26 l24 10 q22 4 20 16Z',BRICK)+rect(-36,4,72,6,INK,2)))
def s_react():
    o=wall('#b9bdb0','#8d7a63',480)+screenw(420,50,360,200,word(600,120,'Meine Reise',36,NAVY)+plane(600,190,.42,BRICK))+who('sara',620,400,1.08,d=-.5,mood='smile',L=(570,390),R=(670,392),top=TEAL)
    o+=who('ben',250,440,1.2,d=.7,mood='laugh',L=(262,362),R=(292,358),sit='',top=GOLD,kind='hoodie')+''.join(line(BRICK,5,(a,b),(c,d)) for a,b,c,d in((322,330,338,314),(334,356,354,352),(300,318,304,298)))+desk(230,600,420,146,WOOD,False)+paper(150,460,1.1)
    return o+speech(230,180,240,62,CHALK,False,word(230,157,'Das war interessant!',23,INK))+plant(840,520,1.1)+backpack(480,592,.8,BRICK)
def s_sounds():
    o=wall('#a9b5a0','#7d624a',480)+shelf(60,60,200,2,7,54)+who('zoe',420,440,1.4,d=.5,mood='talk',L=(360,440),R=(510,300),sit='',hr='open')+desk(450,600,800,130)
    o+=at(640,472,1.35,oval(0,0,34,6,INK)+rect(-4,-70,8,70,GREY)+rect(-20,-136,40,70,SLATE,20)+''.join(line(GREY,2.4,(-16,-126+i*11),(16,-126+i*11)) for i in range(5))+path('M-28 -110 V-96 Q-28 -66 0 -66 Q28 -66 28 -96 V-110',stroke=INK,w=5))
    return o+''.join(word(x,y,t,z,c) for x,y,t,z,c in((620,130,'ü',84,BRICK),(720,180,'ö',70,NAVY),(800,110,'ä',64,MOSS),(790,250,'ch',56,PLUM)))+''.join(path(f'M{530+i*18} {250-i*6} q{12+i*4} {26+i*6} 0 {52+i*12}',stroke=GOLD,w=5) for i in range(3))+book(230,480,1.2)+glass(760,470,1,'#c9d3c6')
def s_day():
    o=corridor()+rect(330,90,240,130,'#15181a',0,0)+poster(340,60,220,120,CHALK,rect(0,0,220,40,BRICK)+word(110,28,'Prüfung B1',25)+word(110,76,'Bitte Ruhe!',25,INK)+word(110,104,'10:00  Raum 4',19,SLATE))+clock(640,120,36)
    o+=''.join(rect(x-46,470,92,12,NAVY,4)+rect(x-46,380,92,60,NAVY,8)+line(GREY,7,(x-36,482),(x-40,578))+line(GREY,7,(x+36,482),(x+40,578))+line(GREY,7,(x-34,440),(x-34,472))+line(GREY,7,(x+34,440),(x+34,472)) for x in(330,450,570))
    return o+who('kofi',330,460,1.06,sit='front',d=.6,mood='smile',L=(296,452),R=(388,400),hr='open')+who('olga',560,460,1.04,sit='front',d=-.6,mood='smile',L=(516,420),R=(600,420),held=book(560,424,.9,BRICK),hl='fist',hr='fist')+backpack(450,470,.8,GOLD)+bubbles((240,200,110,50,CHALK,False,'Hallo!'))+plant(690,570,.7)
def s_boost():
    o=sky(sun=(800,80,32),clouds=((200,80,1),(520,60,.7)),y=420)+hill(470,60,'#a3ab7d',2)+rect(0,500,900,100,'#8f9a6c')+grass(510,k=40)
    for i,(t,c) in enumerate((('gut',STEEL),('praktisch',TEAL),('…, weil',GOLD),('zum Beispiel',BRICK))):h=60+i*56;o+=rect(210+i*160,560-h,160,h,c)+rect(210+i*160,560-h,160,8,lite(c,.3))+rect(362+i*160,560-h,8,h,'#15181a',0,.15)+word(290+i*160,560-h+42,t,25,INK if c==GOLD else CHALK)
    o+=line(GREY,6,(840,332),(840,180))+poly(BRICK,(840,180),(770,202),(840,224))+word(814,210,'B1',20)
    return o+who('ben',620,248,.72,d=.7,mood='laugh',sit='walk',L=(580,222),R=(690,160),hr='open',top=NAVY,shadow=False)+who('anna',290,322,.88,d=.7,mood='smile',L=(250,316),R=(370,260),shadow=False)+tree(90,520,1.1)+flowers_(560,5,12)
def s_schoolsport():
    o=wall('#d3c39c','#b9854c',440,'none')+rect(0,440,900,160,'#b9854c')+''.join(rect(0,y,900,2,mix('#b9854c',.16)) for y in(466,500,546))+path('M0 520 H900 M450 440 V600',stroke=CHALK,w=6)+path('M330 520 a120 40 0 0 0 240 0',stroke=CHALK,w=6)
    o+=''.join(rect(40+i*92,70,8,350,WOOD)+rect(112+i*92,70,8,350,WOOD)+''.join(rect(44+i*92,86+j*28,72,7,lite(WOOD,.25),3) for j in range(12)) for i in range(2))+window(300,50,300,90,view='')+rect(720,60,130,90,CHALK,3)+path('M720 60 h130 v90 h-130Z M760 96 h50 v40 h-50Z',stroke=BRICK,w=5)+path('M752 140 h64',stroke=COPPER,w=7)+path('M756 144 l10 46 h38 l10 -46 M772 144 l6 46 M790 144 l-4 46 M760 160 h50 M764 176 h42',stroke=CHALK,w=2.4)
    o+=who('ali',560,400,.92,sit='run',d=.8,mood='laugh',L=(510,370),R=(640,270),hr='open')+ball(664,236,22,COPPER)+who('nina',330,420,.9,sit='walk',d=.8,mood='laugh',l=(-60,-130),r=(66,-150))+who('tim',760,424,.88,d=-.7,mood='wow',l=(-56,-150),r=(50,-150))
    return o+who('max',150,400,1.04,d=.6,mood='talk',L=(108,400),R=(196,262),hr='fist',top=NAVY,ri=lambda x,y,s:oval(x-2,y-10,9,8,GOLD)+rect(x-14,y-14,14,7,GOLD))+mat(430,590,190,NAVY)
def s_uniform():
    o=sky(sun=(100,80,28))+rect(120,110,660,280,'#b98c66')+rect(120,96,660,18,mix('#b98c66',.3))+poly(mix(BRICK,.25),(330,110),(450,40),(570,110))+oval(450,86,18,None,CHALK)+line(INK,3,(450,86),(450,74))+line(INK,3,(450,86),(458,90))+rect(330,120,240,40,INK,4)+word(450,149,'Schule',30)+''.join(window(150+i*92,190,56,70) for i in(0,1))+''.join(window(610+i*88,190,56,70) for i in(0,1))+path('M390 390 V230 q60 -50 120 0 V390Z',DARKWOOD,CHALK,6)+line(CHALK,4,(450,206),(450,390))
    o+=rect(0,390,900,210,'#a49d8e')+poly('#c6b591',(390,390),(510,390),(700,600),(200,600))+bush(70,400,.9,MOSS,GOLD)+bush(840,400,.9,MOSS,GOLD)
    v=dict(top=NAVY,kind='sweater',pattern='',short=False,trim=BRICK)
    return o+who('leo',180,440,.98,d=.4,mood='smile',legs=SLATE,l=(-40,-10),r=(46,-20),more='straps',**v)+who('mila',330,440,.98,d=.4,mood='laugh',legs='skirt:'+SLATE,l=(-40,-10),r=(44,-10),**v)+who('ali',480,440,.98,d=.2,mood='smile',legs=SLATE,l=(-40,-10),r=(44,-10),**v)+who('eva',700,440,1.0,d=-.6,mood='laugh',top=GOLD,kind='dress',pattern='dots',l=(-60,-120),r=(44,-50))+at(700,590,1,'')
def s_zoo():
    o=park(300,(100,80,30))+at(560,430,1.15,elephant(0,0,1))+at(800,440,1.1,giraffe(0,0,1))+oval(400,430,90,14,'#7fa3ad')+''.join(rect(x,430,9,90,WOOD) for x in range(10,900,70))+rect(0,446,900,9,lite(WOOD,.15))+rect(0,488,900,9,WOOD)+rect(560,470,110,46,CHALK,3)+word(615,500,'Elefant',22,INK)
    o+=who('emre',160,400,1.06,d=.7,mood='smile',L=(116,396),R=(250,310),hr='point')+who('mila',300,460,.86,d=.7,mood='wow',l=(-40,-140),r=(60,-120))+who('sara',420,404,1.02,d=.5,mood='laugh',L=(376,340),R=(460,340),hl='fist',hr='fist',held=at(418,326,1,rect(-24,-18,48,32,INK,5)+oval(0,-2,12,None,SLATE)+oval(0,-2,7,None,STEEL)+rect(8,-24,12,7,INK)))
    return o+birds((330,70),(356,84))
def s_breakfast():
    o=kitchen(GOLD,None).replace(GOLD,'#c49a4a')+window(340,184,200,130,'#e9d7a8',oval(440,300,50,None,'#ecc266')+hill(300,20,'#a3ab7d')) 
    o+=who('mia',210,446,1.14,d=.6,mood='smile',L=(160,440),R=(280,330),sit='',hr='fist',ri=inh(mug,0,18,1.15,TEAL))+who('kofi',680,446,1.14,d=-.6,mood='laugh',L=(600,400),R=(730,440),sit='',hl='fist',top=NAVY)+who('nina',450,466,.96,d=.1,mood='laugh',L=(410,440),R=(500,400),sit='')
    return o+table(450,600,820,146,WOOD,CHALK)+plate(270,460,1,eggs())+plate(610,460,1,croissant(0,-2,1))+dish(450,460,.95,TEAL,''.join(oval(-22+i*9,-6-(i%2)*4,6,None,c) for i,c in enumerate((GOLD,RED,'#f3e6c0',GOLD,RED,'#f3e6c0'))))+glass(360,460,.95,'#d08a35')+glass(540,460,.95,'#d08a35')+roll(140,460,1)+roll(120,470,1)+at(780,460,1,rect(-24,-34,48,34,'#8d3b35',5)+rect(-26,-42,52,10,CHALK,3)+word(0,-12,'Honig',12,CHALK))+vase(720,460,.01,TEAL)
def s_generations():
    o=sky(sun=(820,80,30))+hill(350,40,'#a3ab7d')+rect(0,350,900,250,'#8f9a6c')+at(240,0,1,rect(20,130,460,240,'#d6c8a6')+poly(mix(BRICK,.25),(-10,136),(110,36),(390,36),(510,136))+''.join(line(mix(BRICK,.4),2,(20+i*4,132-i*16),(480-i*5,132-i*16)) for i in range(6))+window(60,180,90,90,curtain=None)+window(350,180,90,90)+window(200,60,90,56,cross=True)+rect(212,220,76,150,TEAL,3)+rect(222,232,56,56,'#a9c0c7')+oval(276,306,4,None,GOLD))+tree(70,390,1.2)+bush(330,376,.8,MOSS,RED)+bush(690,376,.8,MOSS,GOLD)+grass(420,k=40)
    o+=who('opa',150,410,1.0,d=.4,mood='smile',L=(100,410),R=(200,404),hl='fist',li=lambda x,y,s:path(f'M{x-6} {y-6} q-10 -14 6 -14 M{x} {y-8} V{y+178}',stroke=DARKWOOD,w=7))+who('oma',290,416,.98,d=.3,mood='laugh',l=(-40,-10),r=(46,-30))+who('sara',560,404,1.02,d=-.2,mood='smile',l=(-46,-30),r=(44,-8))+who('ben',700,400,1.04,d=-.4,mood='laugh',l=(-46,-10),r=(46,-10))
    return o+who('tim',420,470,.84,d=.1,mood='laugh',l=(-66,-150),r=(66,-150))+who('mila',810,474,.82,d=-.6,mood='smile',l=(-46,-100),r=(36,-10))+dog(60,580,.8)
def s_bikework():
    o=sky()+houses(-10,340,((130,250),(120,290),(150,230),(130,300),(140,240),(120,280),(150,250)),(STEEL,SAND,GREY,'#b98c66','#a9a28e'),13)+street(340,(400,500))+car(170,484,.95,GREY)+car(760,484,.95,NAVY,True)+rect(0,508,900,60,mix(BRICK,.1),0,.55)+at(700,552,1.1,ring(-10,-10,12,3,CHALK)+ring(20,-10,12,3,CHALK)+path('M-10 -10 L0 -26 H14 L20 -10 M0 -26 L6 -10 H-10 M14 -26 l-2 -6',stroke=CHALK,w=3))+light3(870,392,230,2)+tree(60,392,.8)
    return o+cyclist('emre',430,588,1.62,c=TEAL,bag_=True,kind='suit',top=NAVY,legs=INK,mood='smile')
def s_cookclass():
    o=kitchen(BRICK,700)+board(300,186,220,140,word(330,226,'Suppe',26,CHALK,'start')+word(330,260,'3 Karotten',20,CHALK,'start')+word(330,290,'1 Zwiebel',20,CHALK,'start'))
    o+=who('hans',150,440,1.12,d=.6,mood='talk',L=(104,436),R=(256,330),top=CHALK,kind='coat',extra='old glasses cook',hr='point')+who('ali',400,456,1.02,d=.1,mood='smile',L=(360,394),R=(446,392),more='apron cook',trim=GOLD,hr='fist',hl='fist')+who('nina',580,456,1.02,d=.2,mood='laugh',L=(530,392),R=(640,372),more='apron cook',trim=TEAL,hr='fist')
    return o+counter(412,BRICK,stove=700)+rect(330,398,150,11,WOOD,3)+''.join(oval(350+i*18,394,8,4,'#cf7a2c') for i in range(5))+line('#dfe6e4',8,(448,388),(420,400))+pot(700,408,.95)+line(WOOD,6,(642,372),(690,330))+at(560,410,1,crate(0,0,.7,carrots(6)))+dish(270,408,.8,CHALK,salad())+round_('#d9b06a',500,398,12)
def s_homework():
    o=wall('#8f9aa4','#6f5f4c',460)+window(60,60,190,180,'#2b3a48',''.join(oval(a,b,2,None,'#f6e3ac') for a,b in((90,90),(150,120),(220,80),(120,200)))+path('M200 100 a20 20 0 1 0 16 30 a16 16 0 0 1 -16 -30Z','#f6e3ac'),TEAL)+shelf(620,70,210,3,41,54)+frame(330,80,110,80,0)+calendar(520,160,1)
    o+=who('nina',360,456,1.12,d=.1,mood='calm',L=(310,452),R=(420,440),sit='',tilt=5,hr='fist',ri=lambda x,y,s:line(BRICK,6,(x+2,y+12),(x-8,y-20)))+who('ben',560,404,1.14,d=-.6,mood='smile',L=(480,420),R=(606,400),hl='point',lean=-12)
    return o+desk(430,600,740,146)+book(290,462,1.2,NAVY)+paper(400,466,1.4,-4)+tablelamp(170,456,GOLD,1.35)+oval(230,400,190,120,'#ffeebb',.12)+books(680,456,1)+pens(600,456,.9)+mug(750,456,1,BRICK)+rect(520,452,56,10,CHALK)
def s_camping():
    a=sky(sun=(100,90,30),y=350)+hill(350,60,'#7d8a68',2)+''.join(pine(x,y,s) for x,y,s in((30,390,1.1),(100,380,.9),(420,390,1.1),(360,378,.8)))+rect(0,380,900,220,'#8f9a6c')+grass(400,k=30)+tent(230,470,1.35)+fire(120,570,1.05)+who('olaf',330,480,.96,sit='lotus',d=-.6,mood='smile',L=(270,440),R=(370,470),hl='fist',li=inh(mug,0,18,.9,TEAL))
    b=wall('#b9a68a','#7d4a42',470,'carpet')+window(700,60,150,170,'#3f5160',houses(690,230,((80,100),(90,140)),(SLATE,INK)),PLUM)+frame(540,90,100,70,1)+at(690,540,1,rect(-190,-210,30,212,DARKWOOD,5)+rect(-170,-62,380,44,WOOD)+rect(-168,-96,376,38,CHALK,8)+path('M-160 -92 q-6 -46 50 -48 q56 0 52 48Z','#e6dfcf')+path('M-60 -100 H212 V-40 H-60Z',PLUM)+path('M-60 -100 h40 v60 h-40Z',lite(PLUM,.25)))+tablelamp(480,470,GOLD,.9)
    b+=who('lena',800,404,1.04,d=-.6,mood='laugh',L=(740,340),R=(846,404),hl='fist',li=inh(key,-30,0,1.2),hr='fist',top=TEAL,pattern='')+suitcase(880,592,1.05,BRICK)
    return split(a,b)
def s_siblings():
    o=wall('#b9c4c0','#a07a56',460)+window(60,60,170,170,view=tree(140,236,.85),curtain=GOLD)+shelf(560,70,280,2,19,56)+frame(330,80,110,80,2)+floorlamp(850,470,TEAL,250)+rug(440,560,380,38,BRICK)
    o+=who('leo',250,490,.98,sit='lotus',d=.6,mood='laugh',L=(210,480),R=(350,440))+who('eva',470,490,.96,sit='kneel',d=-.5,mood='smile',L=(410,430),R=(520,470))+who('ali',720,486,.98,sit='lotus',d=-.3,mood='smile',L=(690,440),R=(756,440),held=book(722,452,1,MOSS),hl='fist',hr='fist')
    return o+at(385,560,1.1,''.join(rect(a,b,32,30,c,2)+rect(a,b,32,5,lite(c,.3)) for a,b,c in((-52,-30,RED),(-18,-30,TEAL),(16,-30,GOLD),(-36,-60,MOSS),(-2,-60,NAVY),(-20,-90,GOLD)))+poly(BRICK,(-24,-90),(-4,-116),(16,-90)))+car(560,580,.4,NAVY)+cat(130,560,.9)+ball(620,560,18)
def s_fathers():
    o=wall('#c9c1ae','#a98a5c',460)+window(70,60,180,170,view=tree(150,236,.85),curtain=TEAL)+at(480,60,1,line(INK,2,(0,0),(0,40))+line(WOOD,6,(-60,40),(60,40))+''.join(line(INK,1.6,(a,40),(a,b))+oval(a,b+10,12,None,c) for a,b,c in((-54,80,GOLD),(-18,96,BRICK),(18,78,TEAL),(54,94,MOSS))))+shelf(650,70,190,2,13,54)
    o+=rug(430,570,330,30,TEAL)+crib(690,500,1.05)+teddy(690,430,.7)+armchair(360,540,NAVY,1.7)+who('jan',360,410,1.16,sit='front',d=-.2,mood='smile',tilt=-5,L=(300,352),R=(396,356),pattern='',top=GOLD,kind='sweater',hr='fist',held=at(356,372,1.35,baby(0,0,1,TEAL)),ri=lambda x,y,s:at(x+2,y-4,1.05,rect(-9,-34,18,34,CHALK,5)+rect(-9,-20,18,20,'#f7f3e8',4)+rect(-8,-42,16,9,GOLD,2)+oval(0,-46,5,7,'#c9925c')+line(GREY,1.6,(-9,-14),(-3,-14))+line(GREY,1.6,(-9,-22),(-3,-22)),-72))
    return o+at(80,580,1,box(0,0,1,96,58,GOLD,t='Windeln'))+at(170,590,1,car(0,0,.3,BRICK))
def s_phoneschool():
    o=class_(('Handy aus!','Mathe, S. 42'),420,60)+window(600,60,170,170,view=tree(680,240,.85))
    o+=who('ute',190,400,1.08,d=.7,mood='calm',L=(210,352),R=(330,352),top=PLUM,legs=INK,hl='fist',hr='fist')+at(270,392,1.15,at(0,-54,1,phone(-26,-2,.8,t=-10)+phone(0,-6,.8,t=4)+phone(26,-2,.8,t=12))+rect(-52,-58,104,58,'#b58d63',3)+rect(-52,-58,104,8,mix('#b58d63',.2))+at(0,-26,1,rect(-10,-18,20,32,INK,3)+line(RED,5,(-20,14),(20,-18))+ring(0,-2,22,4,RED)))
    o+=who('leo',470,456,1.0,d=-.7,mood='sad',L=(400,360),R=(510,462),hl='fist',li=lambda x,y,s:phone(x-2,y-8,.95))+who('nina',640,476,1.0,d=-.5,mood='calm',L=(604,468),R=(676,468),sit='')+who('ali',810,476,1.0,d=-.5,mood='smile',L=(774,468),R=(846,468),sit='')
    return o+rect(570,470,330,18,'#a07a56',3)+rect(586,488,14,112,INK)+rect(730,488,14,112,INK)+rect(886,488,14,112,INK)+book(640,478,.8,BRICK)+book(810,478,.8,NAVY)+backpack(700,596,.75,GOLD)
def s_moneygift():
    o=wall('#c7b7a8','#7d624a',470)+garland(120,40,780,40,12)+frame(90,110,90,70,2)+shelf(690,100,160,2,9,54)
    o+=who('hans',220,410,1.08,d=.7,mood='laugh',top=NAVY,kind='suit',extra='old glasses',R=(352,340),L=(176,410),hr='fist',ri=lambda x,y,s:at(x+22,y-2,1,euro(8,-14,.7,'50','#c48b4a',-6)+poly(CHALK,(-32,14),(34,14),(34,-24),(-32,-24))+path('M-32 -24 L1 0 L34 -24',stroke=mix(CHALK,.3),w=2)+heart(1,2,.5)))+who('lena',500,404,1.06,d=-.6,mood='laugh',L=(420,340),R=(540,360),kind='dress',top=CHALK,pattern='',more='crown')+who('ben',650,400,1.08,d=-.5,mood='smile',kind='suit',top=SLATE,L=(610,400),R=(700,396))
    return o+table(450,600,480,90,WOOD,CHALK)+gift(320,512,1,BRICK)+gift(400,512,.8,TEAL,CHALK)+gift(560,512,1.05,MOSS)+bouquet(480,514,1)+coins(640,508,.01)
def s_sweets():
    o=wall('#d9c1b0','#8d7a63',480,'tiles')+rect(330,36,240,54,BRICK,8)+word(450,74,'Süßes',34)
    jar=lambda x,y,c:at(x,y,1,rect(-24,-60,48,60,'#eaf0ee',8,.55)+''.join(oval(-14+(i%3)*14,-8-(i//3)*13,7,None,c[i%len(c)]) for i in range(11))+rect(-20,-70,40,12,BRICK,3)+path('M-17 -52 V-12',stroke='#fff',w=3,o=.6))
    o+=''.join(rect(40,y,820,10,DARKWOOD)+''.join(jar(80+i*74,y,c) for i,c in enumerate(((RED,CHALK),(GOLD,COPPER),(MOSS,CHALK),(ROSE,RED),(NAVY,STEEL),(GOLD,RED),(CHALK,PLUM),(MOSS,GOLD),(RED,GOLD),(COPPER,CHALK),(ROSE,CHALK)))) for y in(180,276))
    o+=who('olga',650,410,1.06,d=-.6,mood='calm',L=(560,350),R=(694,406),hl='open')+who('leo',470,470,.92,d=-.6,mood='laugh',L=(390,390),R=(512,466),hl='point')
    return o+rect(0,400,330,200,DARKWOOD)+rect(0,390,340,16,lite(WOOD,.2))+rect(14,420,300,160,'#eaf0ee',4,.25)+at(80,390,1,cake(0,0,.7,0,ROSE))+plate(180,388,.8,croissant(0,-2,.9))+at(280,390,1,oval(0,-60,26,None,RED)+path('M0 -60 q14 -12 16 6 q-4 22 -26 14 q-18 -20 4 -34 q26 -6 34 18',stroke=CHALK,w=4)+line(CHALK,5,(0,-34),(0,0)))+plate(80,540,1,''.join(oval(-24+i*12,-6,7,None,(RED,GOLD,MOSS)[i%3]) for i in range(5)))+plate(230,540,1,croissant(0,-2,1))
def s_stress():
    o=office('#a9a59a')+window(70,60,170,170,'#7f959c',''.join(line('#c9d6d8',2,(a,b),(a-8,b+18)) for a in range(80,250,24) for b in range(66,226,36)))+clock(330,120,44)+shelf(650,60,200,3,23,54)
    o+=who('emre',430,450,1.22,d=0,mood='ill',L=(392,204),R=(468,204),sit='',top=CHALK,kind='shirt')+desk(450,600,800,146)
    st=lambda x,k:''.join(rect(x-44+(i*7)%9,452-i*11,84,10,(CHALK,PALE,'#e0d2ae')[i%3])+rect(x-44+(i*7)%9,460-i*11,84,2,'#15181a',0,.15) for i in range(k))
    return o+st(170,14)+st(270,8)+st(690,12)+laptop(560,456,1.15,True)+phone(360,448,1,t=78)+''.join(path(f'M{344+a} 420 q-6 -8 0 -16',stroke=BRICK,w=4) for a in(-8,8,24))+mug(780,456,1,BRICK)+mug(816,460,.9,TEAL)+''.join(speech(x,y,w,40,c,l,word(x,y-13,t,18,INK if c in(GOLD,CHALK) else CHALK)) for x,y,w,c,l,t in((590,170,130,BRICK,True,'Dringend!'),(560,250,110,GOLD,True,'Sofort!'),(270,220,120,CHALK,False,'Termin?')))
def s_wedding():
    o=sky(sun=(120,90,30))+hill(330,40,'#a3ab7d')+rect(0,340,900,260,'#8f9a6c')+tree(60,380,1.2)+tree(850,380,1.2)+grass(400,k=40)+path('M300 560 V240 Q450 60 600 240 V560',stroke=CHALK,w=14)+''.join(oval(450+165*cos(a),240+118*sin(a),13,None,(ROSE,CHALK,BRICK,GOLD)[i%4])+oval(450+150*cos(a+.1),246+104*sin(a+.1),9,None,MOSS) for i,a in enumerate([pi+k*pi/12 for k in range(13)]))
    o+=who('sara',400,404,1.08,d=.5,mood='laugh',kind='dress',top='#f3efe6',trim=ROSE,extra='veil necklace',L=(350,372),R=(450,400),hl='fist',li=inh(bouquet,0,18,1),shoes=CHALK)+who('ben',520,400,1.1,d=-.5,mood='laugh',kind='suit',top=INK,trim=GOLD,L=(460,402),R=(570,396))
    o+=who('oma',180,420,.96,d=.6,mood='laugh',L=(152,330),R=(210,330),top=TEAL)+who('kofi',760,410,1.0,d=-.6,mood='laugh',kind='suit',top=NAVY,L=(710,320),R=(800,404),hl='open')
    r=rnd(3);return o+''.join(oval(r(300,620),r(120,500),4,3,(ROSE,GOLD,CHALK)[i%3]) for i in range(34))+tiercake(660,590,.9)+rect(590,590,140,10,CHALK)
def s_ki():
    o=wall('#a9b5b8','#5f6f74',470,'carpet')+screenw(330,50,250,150,''.join(oval(380+a*50,85+b*40,6,None,c) for a,b,c in((0,0,NAVY),(0,1,NAVY),(0,2,NAVY),(1.5,.5,BRICK),(1.5,1.5,BRICK),(3,1,MOSS)))+''.join(line(STEEL,2,(380+a*50,85+b*40),(380+c*50,85+d*40)) for a,b in((0,0),(0,1),(0,2)) for c,d in((1.5,.5),(1.5,1.5)))+''.join(line(STEEL,2,(455,85+b*40),(530,125)) for b in(.5,1.5)))+shelf(640,60,210,2,33,54)
    o+=robot(640,500,1.35)+who('li',290,450,1.16,d=.7,mood='laugh',L=(240,450),R=(390,370),sit='')+desk(280,600,500,146)+laptop(180,456,1.1)+mug(440,456,1,BRICK)
    return o+speech(420,270,170,50,CHALK,False,word(420,252,'Was heißt das?',20,INK))+speech(790,230,150,50,TEAL,True,word(790,212,'Gern! Das …',20))
def s_fly():
    a=sky('#a9c0c7',sun=(90,90,30),clouds=((330,90,.9),(120,330,1.1),(360,400,1.2),(200,500,1)),y=600)+plane(230,230,1.0,BRICK,-10)+path('M20 250 Q60 246 100 240',stroke=CHALK,w=6,o=.7)
    b=village(330)+tree(860,400,1.0)+rect(0,470,900,12,'#6b655a')+''.join(rect(x,480,12,14,DARKWOOD) for x in range(430,900,34))+train(860,474,1.05,TEAL)+rect(0,494,900,106,'#8f9a6c')+flowers_(520,6,20)+birds((600,130),(630,146))
    return split(a,b)
def s_garden():
    o=village(320)+at(720,0,1,rect(0,240,130,150,'#8a6a4a')+''.join(rect(i*22,240,2,150,mix('#8a6a4a',.25)) for i in range(6))+poly(mix(BRICK,.3),(-14,244),(65,190),(144,244))+rect(44,300,42,90,DARKWOOD))+fence(0,400,720,48)
    o+=''.join(path(f'M0 {y} Q450 {y-10} 900 {y} V{y+30} Q450 {y+18} 0 {y+30}Z','#6b4e38') for y in(440,500,560))+''.join(at(30+i*76,452+j*60,1,(line(MOSS,4,(0,0),(0,-56))+line(WOOD,3,(6,0),(6,-70))+path('M0 -20 q-20 -4 -18 -20 q16 0 18 20Z M0 -34 q20 -4 18 -20 q-16 0 -18 20Z',MOSS)+oval(-9,-16,7,None,RED)+oval(10,-30,7,None,RED)+oval(-6,-44,6,None,'#d08a35')) if j==0 else (path('M0 0 Q-24 -20 -4 -34 Q20 -30 0 0Z',lite(MOSS,.15))+path('M0 0 Q-20 -28 6 -36 Q26 -20 0 0Z',MOSS))) for j in(0,2) for i in range(12) if not(j==0 and i in(3,4,5,8,9)))
    o+=who('anna',320,396,1.04,d=-.5,mood='smile',L=(250,390),R=(364,392),hl='fist',li=inh(wateringcan,-10,34,1.05),more='hat',legs=NAVY)+who('hans',650,440,1.04,d=-.5,mood='laugh',sit='kneel',L=(580,430),R=(696,440),hl='fist',li=lambda x,y,s:at(x-6,y+30,.9,path('M-6 -2 l12 0 l-4 30 q-2 4 -4 0Z','#cf7a2c')+path('M0 -2 q-8 -14 -10 -22 M0 -2 v-26 M0 -2 q8 -14 10 -22',stroke=MOSS,w=3)),top=NAVY,kind='sweater')
    return o+crate(500,590,1.15,tomatoes(4))+crate(800,592,1,carrots(6))+birds((330,80),(360,96))
def s_farewell():
    o=class_(('Danke, Frau Weber!','Viel Glück!'),400,250).replace('#c9c1ae','#c4b7a0')+garland(20,30,880,30,14)+window(60,70,130,160,view=tree(130,236,.8))+frame(730,90,110,80,2)
    o+=who('ute',600,404,1.08,d=-.6,mood='laugh',L=(520,350),R=(644,330),top=TEAL,kind='shirt',legs=INK)+who('amina',420,408,1.04,d=.6,mood='laugh',L=(380,350),R=(480,346),hl='fist',hr='fist',ri=inh(bouquet,6,20,1.2))+who('kofi',250,404,1.06,d=.6,mood='laugh',L=(214,320),R=(244,316))+who('li',110,404,1.04,d=.6,mood='smile',L=(66,400),R=(150,370),hr='fist',ri=lambda x,y,s:gift(x+8,y+16,.8,BRICK))
    return o+table(780,600,220,130,WOOD,CHALK)+cake(780,470,.8,3)+bottle(870,470,.7,GOLD)+at(700,600,1,'')
def s_street():
    o=sky(sun=(820,70,28))+townhouses(300,seed=15)+rect(0,300,900,300,'#a49d8e')+''.join(path(f'M{x} {y} q10 -5 20 0',stroke=mix('#a49d8e',.16),w=2) for y in range(316,600,16) for x in range((y//16%2)*13-10,900,27))+garland(-10,130,450,120,11)+garland(450,120,910,130,11)
    for k,x,l,r,d,m in(('hans',290,(250,440),(340,430),.4,'laugh'),('zoe',430,(390,430),(486,360),.2,'laugh'),('emre',570,(530,436),(612,436),-.2,'smile'),('mia',710,(670,430),(752,436),-.4,'laugh')):o+=who(k,x,446,1.0,L=l,R=r,d=d,mood=m,sit='',**(dict(hr='fist',ri=inh(glass,0,22,1,'#d08a35')) if k=='zoe' else {}))
    o+=table(500,580,540,130,WOOD,CHALK)+plate(320,456,.85,salad())+bread(420,456,.7)+plate(540,456,.85,steak())+bottle(610,456,.8,MOSS)+cake(690,456,.55,0)
    return o+at(110,560,1,oval(0,2,60,7,'#15181a',.2)+line(INK,7,(-30,-90),(-46,0))+line(INK,7,(30,-90),(46,0))+path('M-64 -130 H64 Q56 -80 0 -80 Q-56 -80 -64 -130Z',INK)+oval(0,-130,64,12,SLATE)+''.join(at(q,-132,.55,steak()) for q in(-34,0,34))+path('M-14 -150 q-12 -18 2 -34 M18 -150 q-12 -18 2 -34',stroke=CHALK,w=5,o=.6))+who('tim',830,470,.82,d=-.7,mood='laugh',l=(-60,-150),r=(50,-120))+balloon(790,250,BRICK,1.1,110)+ball(250,580,18)
def s_bikes():
    o=sky(sun=(120,90,32),clouds=((420,80,1),(700,60,.7)),y=330)+mountains(330,150,'#8fa0a2')+hill(340,50,'#8c9870',3)+rect(0,350,900,250,'#8f9a6c')+path('M0 400 Q240 372 460 400 T900 392 V440 Q700 452 460 440 T0 446Z','#7fa3ad')+''.join(path(f'M{x} {y} q12 -5 24 0 q12 5 24 0',stroke=lite('#7fa3ad',.5),w=2) for x,y in((90,416),(300,410),(520,424),(740,412)))+tree(820,400,.9)+pine(60,392,.8)+pine(690,390,.7)+path('M0 600 V560 Q450 500 900 560 V600Z','#c6b591')
    return o+cyclist('lena',180,570,1.24,c=TEAL,bag_=True)+cyclist('kofi',450,562,1.28,c=BRICK,bag_=True)+cyclist('olaf',720,570,1.26,c=GOLD,bag_=True,pattern='')+birds((560,120),(590,136))
def s_laptop():
    o=wall('#b4bcb8','#7f8a86',480,'tiles')+rect(300,36,300,50,NAVY,6)+word(450,71,'Technik-Markt',30)+rect(40,120,820,12,GREY)+rect(40,240,820,12,GREY)+''.join(laptop(100+i*120,120,.9) if i%2 else monitor(100+i*120,120,.7) for i in range(0)) 
    o+=''.join(at(110+i*170,240,.95,laptop(0,0,1,o=rect(-43,-67,86,54,c)+oval(0,-40,12,None,lite(c,.4))))+rect(80+i*170,254,60,26,CHALK,2)+word(110+i*170,273,t,17,BRICK) for i,(c,t) in enumerate(((TEAL,'499 €'),(BRICK,'699 €'),(NAVY,'899 €'),(MOSS,'549 €'),(PLUM,'999 €'))))
    o+=who('mia',200,410,1.1,d=.6,mood='calm',L=(160,410),R=(250,300),hr='fist',top=GOLD,kind='jacket')+who('anna',350,406,1.08,d=.4,mood='smile',L=(306,400),R=(430,380),hr='point')+who('li',680,410,1.12,d=-.6,mood='talk',L=(590,372),R=(726,406),top=NAVY,kind='polo',more='badge')
    return o+rect(400,430,500,170,mix(CHALK,.08))+rect(390,418,510,16,CHALK)+rect(420,456,220,120,mix(CHALK,.16),4)+rect(660,456,220,120,mix(CHALK,.16),4)+laptop(500,420,1.3)+terminal(780,420,1)+at(850,420,1,rect(-24,-44,48,44,CHALK)+word(0,-16,'%',26,BRICK))
def s_kidsday():
    o=wall('#d3c3ae','#a07a56',470)+garland(20,40,460,40,8)+garland(460,40,880,40,8)+rect(40,110,250,250,'#a9c0c7')+clipped(rect(40,110,250,250,'#000'),sky(y=300)+rect(0,300,400,80,'#8f9a6c')+who('sara',130,310,.62,d=.5,mood='laugh',kind='dress',top='#f3efe6',extra='veil',l=(-20,-40),r=(40,-30))+who('ben',200,306,.64,d=-.5,mood='laugh',kind='suit',top=INK))+path('M40 110 h250 v250 h-250Z M165 110 v250',stroke=CHALK,w=10)+''.join(balloon(x,y,c,1.1) for x,y,c in((800,130,BRICK),(840,100,GOLD),(760,104,TEAL)))
    o+=who('kofi',640,420,1.04,d=-.6,mood='laugh',L=(560,350),R=(690,330),top=BRICK,more='cap',hl='fist',li=lambda x,y,s:at(x-6,y-6,1,path('M-26 -40 Q-40 -70 -10 -70 Q6 -90 24 -66 Q44 -56 26 -36 Q10 0 -4 8 Q-14 -20 -26 -40Z',ROSE)+oval(-6,-52,3)+oval(12,-50,3)+path('M-6 -40 q8 8 18 1',stroke=INK,w=2.4)))
    for k,x,d,m in(('nina',150,.6,'laugh'),('ali',300,.5,'smile'),('eva',440,.5,'laugh')):o+=who(k,x,490,.92,L=(x-36,484),R=(x+40,480),d=d,mood=m,sit='')
    return o+table(300,600,480,114,GOLD,None)+paper(160,492,1.2,-4)+paper(320,494,1.2,4)+paper(440,492,1.1,-3)+''.join(line(c,5,(x,496),(x+20,488)) for x,c in((220,BRICK),(240,NAVY),(380,MOSS),(500,TEAL)))+pens(250,490,.8)+teddy(740,590,1.1)+ball(840,570,22)
def s_grandma():
    o=platform('Ostsee  9:40',TEAL)+line(GREY,6,(52,300),(52,562))+line(GREY,6,(118,300),(118,562))+poster(40,190,90,120,'#9fbcc4',oval(66,26,12,None,GOLD)+path('M0 70 q22 -10 45 0 t45 0 V120 H0Z','#6f97a0')+path('M0 96 H90 V120 H0Z','#d9c79c')+word(45,60,'Meer',18,NAVY))
    return o+who('oma',360,410,1.02,d=.5,mood='laugh',more='hat',L=(316,410),R=(420,330),hl='fist',li=inh(bag,0,2,.7,BRICK),hr='open')+who('ben',560,400,1.06,d=-.6,mood='smile',L=(500,404),R=(606,398),hl='fist',top=GOLD,kind='jacket')+suitcase(484,590,1.35,PLUM)+who('eva',800,470,.84,d=-.7,mood='laugh',l=(-60,-150),r=(46,-20))
def s_vienna():
    o=sky(sun=(110,90,30),clouds=((520,60,.8),),y=340)+at(690,230,1,ring(0,0,150,7,BRICK)+ring(0,0,132,3,BRICK)+''.join(line(SLATE,2.4,(0,0),(150*cos(a*pi/8),150*sin(a*pi/8)))+rect(150*cos(a*pi/8)-14,150*sin(a*pi/8)-8,28,20,mix(BRICK,.1),3)+rect(150*cos(a*pi/8)-9,150*sin(a*pi/8)-4,18,8,'#e8d9b0') for a in range(16))+oval(0,0,12,None,INK)+line(SLATE,10,(0,0),(-70,190))+line(SLATE,10,(0,0),(70,190)))
    o+=at(330,360,1,rect(-90,-130,180,130,'#a9a28e')+poly('#8d5a44',(-104,-128),(0,-200),(104,-128))+''.join(poly('#c9a24a' if (i+j)%2 else '#5f7a5c',(-80+i*20+j*8,-140-j*12),(-70+i*20+j*8,-150-j*12),(-60+i*20+j*8,-140-j*12),(-70+i*20+j*8,-130-j*12)) for j in range(4) for i in range(8-j) if abs(-70+i*20+j*8)<96-j*18)+rect(-122,-230,44,230,'#9a937f')+poly('#6d7a72',(-126,-230),(-100,-330),(-74,-230))+''.join(path(f'M{x} -20 v-50 q12 -18 24 0 v50Z','#5a5f5c') for x in(-60,-12,36))+''.join(path(f'M-108 {y} v-28 q8 -10 16 0 v28Z','#5a5f5c') for y in(-60,-120,-180)))+houses(-10,360,((120,130),(100,160)),(SAND,'#b98c66'),3)+houses(440,360,((110,100),(110,120),(120,90),(130,110)),(STEEL,SAND,GREY,'#b98c66'),6)+rect(0,360,900,240,'#a49d8e')+''.join(path(f'M{x} {y} q10 -5 20 0',stroke=mix('#a49d8e',.16),w=2) for y in range(376,600,16) for x in range((y//16%2)*13-10,900,27))
    return o+who('ben',240,412,1.0,d=.6,mood='laugh',L=(200,408),R=(330,320),more='straps',trim=TEAL,hr='open')+who('mia',430,412,.98,d=-.2,mood='smile',L=(390,346),R=(470,346),hl='fist',hr='fist',held=mapw(430,336,.9))+who('olaf',640,410,1.02,d=-.6,mood='laugh',L=(560,310),R=(684,406),hl='open')+table(800,590,150,120,DARKWOOD)+mug(770,470,1,CHALK)+plate(830,472,.8,at(0,2,1,path('M-26 0 L20 0 L20 -26 L-26 -20Z','#5b3420')+path('M-26 -20 L20 -26 V-22 L-26 -16Z','#7a4a30')))
def s_classroom():
    o=wall('#c9c1ae','#8d7a63',480)+path('M420 0 H900 V466 H480 Q460 300 420 260 Q470 140 420 0Z','#7f9a8c')+window(70,70,150,160,view=tree(140,236,.8))+''.join(poster(x,y,76,56,CHALK,q,t) for x,y,t,q in((560,70,-3,oval(38,26,14,None,GOLD)),(660,64,2,poly(BRICK,(12,32),(38,8),(64,32))+rect(18,32,40,18,SAND)),(760,76,-2,rect(10,14,56,8,NAVY)+rect(10,28,40,6,STEEL)+rect(10,40,48,6,STEEL))))
    o+=who('kofi',420,404,1.08,d=.6,mood='smile',L=(376,400),R=(500,230),hr='fist',ri=lambda x,y,s:line(GREY,5,(x-4,y+14),(x+6,y-20))+line(GREY,4,(x+6,y-20),(x+34,y-24))+rect(x-24,y-48,64,24,lite('#7f9a8c',.45),9)+rect(x-24,y-32,64,8,mix('#7f9a8c',.2),4),kind='tee',top=GOLD,short=True)+who('amina',740,404,1.04,d=-.4,mood='laugh',L=(700,300),R=(790,240),hr='open',hl='open')+who('paul',210,452,1.06,d=.6,mood='laugh',sit='kneel',L=(170,440),R=(290,470))
    return o+leafy(330,590,1)+at(560,590,1,path('M-30 -46 H30 L24 0 H-24Z',GREY)+oval(0,-46,30,8,'#7f9a8c')+path('M-30 -46 Q0 -90 30 -46',stroke=INK,w=3)+path('M10 -44 q6 20 2 34',stroke='#7f9a8c',w=8))+box(860,590,1,open_=True)+at(640,596,1,poly(PALE,(-40,0),(50,0),(36,-14),(-28,-14)))
def s_phomework():
    a=wall('#c4b49a','#8d7a63',460)+window(40,60,140,150,view=tree(100,216,.75),curtain=GOLD)+shelf(230,70,170,2,9,54)+who('nina',180,456,1.06,d=.3,mood='calm',L=(130,452),R=(240,440),sit='',hr='fist',tilt=4,ri=lambda x,y,s:line(BRICK,6,(x+2,y+12),(x-8,y-20)))+who('olga',350,410,1.08,d=-.6,mood='smile',L=(280,420),R=(396,404),lean=-10,hl='point')+desk(220,600,420,146)+book(140,462,1,NAVY)+paper(240,466,1.3,-4)+tablelamp(60,456,TEAL,1)
    b=park(300,None)+who('tim',600,446,.98,sit='run',d=.7,mood='laugh',l=(-70,-80),r=(66,-100),lean=8)+who('mila',800,452,.92,d=-.6,mood='laugh',l=(-60,-150),r=(56,-150))+line(GREY,2,(840,310),(880,120))+poly(BRICK,(880,60),(850,110),(880,150),(910,110))+ball(700,566,24)+flowers_(540,7,16)
    return split(a,b)
def s_pcamping():
    a=sky(sun=(100,80,28),y=350)+mountains(360,190)+rect(0,360,900,240,'#8f9a6c')+pine(30,400,1)+pine(420,404,1.1)+grass(410,k=30)+tent(260,480,1.2,TEAL)+who('ben',130,410,1.02,d=.6,mood='laugh',top=BRICK,kind='sweater',L=(90,404),R=(196,330),hr='fist',ri=inh(mug,0,18,1.05,GOLD))+fire(310,576,.95)+birds((200,80),(230,96))
    b=sky('#c9b6a4',sun=(780,150,30),clouds=(),y=330)+sea(310,100)+rect(430,0,470,40,CHALK)+rect(860,0,40,600,CHALK)+rect(0,470,900,130,'#c9c1ae')+''.join(rect(x,360,7,112,CHALK) for x in range(440,870,30))+rect(430,350,440,12,CHALK)+who('ute',640,424,1.04,d=.3,mood='bliss',L=(600,420),R=(690,340),top=CHALK,kind='dress',legs='bare',hr='fist',ri=inh(wine,0,24,1),shoes=ROSE)+table(790,580,140,110,WOOD,CHALK)+croissant(770,470,.9)+mug(820,470,.9,TEAL)+at(560,560,1,'')
    return split(a,b)
def s_pki():
    a=wall('#5f6f7c','#4a4038',460)+window(40,60,130,150,'#22303d',''.join(oval(x,y,2,None,'#f6e3ac') for x,y in((60,90),(110,130),(140,80))))+floorlamp(400,480,GOLD,280)+sofa(210,488,340,TEAL,1.05,(GOLD,BRICK))+who('mia',210,430,1.08,sit='front',d=.2,mood='smile',L=(180,372),R=(254,366),hl='fist',hr='fist',more='phones',held=phone(222,352,1.35,rect(-9.6,-20,19.2,38,CHALK,2)+rect(-7,-16,11,8,TEAL,2)+rect(-4,-4,11,8,GOLD,2)+rect(-7,8,9,6,TEAL,2)))+speech(330,190,150,48,TEAL,False,word(330,173,'Sehr gut!',22))+cat(80,560,.9,INK)
    b=wall('#c9c1ae','#8d7a63',480)+board(510,54,330,170,word(545,108,'ich lerne',30,CHALK,'start')+word(545,156,'du lernst',30,GOLD,'start'))+who('hans',560,410,1.02,hair=('short','grey'),d=.6,mood='laugh',R=(640,300),L=(520,410),hr='open')+''.join(who(k,x,490,1.0,L=(x-34,474),R=r,sit='',d=-.4,mood=m) for k,x,m,r in(('paul',710,'laugh',(746,474)),('zoe',830,'smile',(850,300))))+rect(640,476,260,16,'#a07a56')+rect(656,492,12,108,INK)+rect(770,492,12,108,INK)+book(700,482,.8)+book(820,482,.8,NAVY)
    return split(a,b)
def s_pstress():
    a=park(300,(90,80,30))+line('#5b4534',16,(60,560),(80,250))+line('#5b4534',16,(420,560),(400,250))+tree(60,340,.01)+path('M84 330 Q240 520 400 330 Q240 470 84 330Z',BRICK)+path('M84 330 Q240 500 400 330',stroke=mix(BRICK,.3),w=4)+at(236,414,1,line(NAVY,30,(20,8),(96,-10))+line(GOLD,44,(-46,-10),(14,8))+line(INK,14,(96,-14),(116,-30)))+head(150,384,1.05,'a',('short','brown'),.3,'bliss',-64)+line(GOLD,20,(180,396),(230,404))+hand((180,396),(232,404),1,SKIN['a'],'r')+book(262,392,.9,TEAL)+mug(330,560,1,TEAL)+flowers_(560,4,10)
    b=office('#a9a59a')+clock(560,110,36)+window(680,60,160,150,'#7f959c',houses(670,210,((80,90),(90,130)),(SLATE,STEEL)))+who('emre',650,450,1.14,d=.3,mood='ill',L=(604,450),R=(690,300),sit='',top=CHALK,kind='shirt',hr='fist',ri=lambda x,y,s:phone(x+2,y-10,1,t=10))+desk(700,600,520,146)+laptop(560,456,1.05,True)+''.join(rect(740+(i*7)%9,452-i*11,84,10,(CHALK,PALE,'#e0d2ae')[i%3])+rect(740+(i*7)%9,460-i*11,84,2,'#15181a',0,.15) for i in range(12))+mug(860,456,1,BRICK)
    return split(a,b)
# ---- Experience of those who took the exam
def cert(x,y,s=1,t=0):return at(x,y,s,rect(-30,-40,60,80,CHALK,2)+path('M-25 -35 h50 v70 h-50Z',stroke=GOLD,w=2)+word(0,-14,'B1',18,NAVY)+line(STEEL,2,(-16,-4),(16,-4))+line(STEEL,2,(-16,4),(12,4))+oval(10,22,8,None,BRICK)+poly(BRICK,(5,26),(9,38),(12,27)),t)
def s_xmain():
    o=sky(sun=(110,80,30))+rect(200,90,520,300,'#a9b1ac')+rect(200,78,520,16,mix('#a9b1ac',.3))+rect(300,104,320,44,NAVY,4)+word(460,135,'Prüfungszentrum',28)+''.join(window(x,180,80,90,view=houses(x-10,270,((50,40),(60,60)),(STEEL,SAND))) for x in(230,610))+rect(380,180,160,210,'#5a7480')+path('M380 180 h160 v210 h-160Z M460 180 v210',stroke=CHALK,w=8)+rect(360,384,200,12,GREY)+rect(340,396,240,14,mix(GREY,.15))+rect(0,408,900,192,'#a49d8e')+''.join(rect(0,y,900,2,mix('#a49d8e',.16)) for y in range(440,600,34))+tree(90,420,1.2)+tree(830,420,1.15)+bush(260,412,.7,MOSS,GOLD)+bush(660,412,.7,MOSS,GOLD)
    return o+who('emre',340,396,1.06,d=.4,mood='laugh',L=(290,398),R=(410,220),hr='fist',ri=lambda x,y,s:cert(x+4,y-30,.9,8))+who('sara',540,398,1.04,d=-.4,mood='laugh',L=(476,224),R=(584,396),hl='fist',li=lambda x,y,s:cert(x-4,y-30,.9,-8))+who('li',730,404,1.02,d=-.6,mood='smile',L=(700,310),R=(730,308))+birds((300,50),(326,62))
def s_xstories():
    o=cafe('#7f6a5a')+window(60,60,180,190,view=houses(50,250,((90,120),(110,150)),(STEEL,SAND)),curtain=BRICK)+shelf(660,70,190,2,9,60,(MOSS,BRICK,CHALK,GOLD),True)+pendant(450,96,GOLD,1)
    o+=who('kofi',180,450,1.14,d=.6,mood='talk',L=(136,446),R=(280,370),sit='')+who('mia',400,450,1.1,d=-.3,mood='laugh',L=(356,440),R=(446,440),sit='')+who('hans',590,450,1.12,d=-.3,mood='smile',L=(546,440),R=(640,440),sit='')+who('zoe',770,450,1.1,d=-.6,mood='wow',L=(716,440),R=(810,330),sit='')
    o+=table(460,600,860,146,WOOD)+mug(110,456,1,CHALK)+mug(470,456,1,TEAL)+mug(670,456,1,BRICK)+plate(330,460,.8,croissant(0,-2,.9))+cert(560,440,.9,80)
    b=lambda x,y,c,t,l=True:speech(x,y,104,52,c,l,word(x,y-18,t,26,INK if c in(GOLD,CHALK) else CHALK))
    return o+b(300,180,BRICK,'51')+b(420,150,MOSS,'81')+b(560,190,MOSS,'100')+b(660,300,GOLD,'?',False)
def s_xscores():
    o=wall('#c3c2b3','#8d7a63',480)
    for i,(t,c,p,m,l) in enumerate((('Goethe',NAVY,60,100,(28,40,16,16)),('telc',BRICK,45,75,(15,30,30)),('DTZ',MOSS,75,100,(10,20,20,50)))):
        x=60+i*270;o+=rect(x+5,56,240,270,'#15181a',4,.15)+rect(x,50,240,270,CHALK,4)+rect(x,50,240,48,c,4)+word(x+120,84,t,30)+word(x+120,160,f'{p}',58,c)+word(x+120,190,f'von {m}',20,SLATE);u=x+20
        for j,v in enumerate(l):w=200*v/m;o+=rect(u,214,w-4,36,mix(c,.12*j),2)+word(u+w/2-2,239,str(v),18);u+=w
        o+=rect(x+20,270,200,14,PALE,3)+rect(x+20,270,200*p/m,14,c,3)+rect(x+20+200*p/m-2,262,4,30,INK)
    o+=who('ute',200,470,1.06,d=.4,mood='smile',L=(160,470),R=(276,400),sit='',hr='open')+who('ben',470,480,1.06,d=0,mood='wow',L=(430,476),R=(510,476),sit='')+who('amina',730,474,1.04,d=-.4,mood='smile',L=(690,470),R=(770,470),sit='')
    return o+rect(0,486,900,18,WOOD)+rect(0,486,900,4,lite(WOOD,.25))+rect(0,504,900,96,DARKWOOD)+paper(400,494,1.1)+paper(560,494,1.1,5)+mug(300,490,.9,TEAL)+glass(640,490,.9,'#c9d3c6')
def s_xphrases():
    o=exam_room()+who('olaf',250,446,1.18,d=.6,mood='talk',L=(204,450),R=(300,232),sit='',hr='open')+who('sara',660,446,1.16,d=-.6,mood='talk',L=(570,360),R=(706,450),sit='')
    return o+table(450,600,740,146,WOOD)+paper(450,462,1.2)+glass(170,456,.9,'#c9d3c6')+glass(760,456,.9,'#c9d3c6')+speech(410,160,290,64,CHALK,False,word(410,137,'Bitte langsamer!',28,INK))+speech(540,250,160,50,GOLD,True,''.join(path(f'M{478+i*34} 224 q8 -12 16 0 q8 12 16 0',stroke=INK,w=4) for i in range(4)))
def s_xlevel():
    o=wall('#b4c0bd','#8d7a63',480)+plant(820,520,1.2)+shelf(620,60,220,2,15,54)
    o+=who('anna',240,440,1.2,d=.6,mood='smile',L=(196,450),R=(360,360),sit='')+desk(240,600,440,146,WOOD,False)+book(180,460,1.1,TEAL)+mug(390,456,1,BRICK)
    st=lambda i,t,c:rect(480,520-i*70,250+i*0,60,c,4)+rect(480,520-i*70,250,12,lite(c,.25),4)+word(605,560-i*70,t,26,INK if c==GOLD else CHALK)
    return o+st(0,'Antwort',NAVY)+st(1,'weil …',BRICK)+st(2,'zum Beispiel …',TEAL)+st(3,'Und du?',GOLD)+line(INK,5,(770,570),(770,290))+path('M756 306 L770 284 L784 306',stroke=INK,w=5)+speech(420,170,240,60,CHALK,False,''.join(line(STEEL,5,(320,128+i*16),(320+(190,150)[i],128+i*16)) for i in range(2)))
def s_xdont():
    o=exam_room(False)+who('ute',160,456,1.12,L=(116,452),R=(212,452),d=.6,mood='calm',sit='')+who('max',640,440,1.24,d=.6,mood='calm',L=(690,370),R=(590,372),top=SLATE,sit='',hl='fist',hr='fist')
    o+=desk(190,600,360,144,WOOD,False)+desk(660,600,420,144,WOOD,False)+paper(200,462,1.1)+paper(560,464,1.1,4)
    o+=ring(455,300,0.1,.1,RED)+at(790,440,1.3,phone(0,-2,1,t=84))+ring(790,434,40,8,RED)+line(RED,8,(762,462),(818,406),cap='butt')
    return o+speech(400,170,200,60,CHALK,True,word(400,148,'Was meinen Sie?',24,INK))+speech(790,190,100,54,CHALK,False,word(790,171,'…',40,INK))+clock(560,110,34)
def s_xtopics():
    o=wall('#c9c1ae','#8d7a63',480)+rect(240,36,600,330,GREY,6)+rect(250,46,580,310,'#f4efe3')+oval(540,200,74,44,BRICK)+word(540,210,'Thema',30)
    n_=((360,110,NAVY,at(0,14,.55,poly(CHALK,(-34,-20),(0,-50),(34,-20))+rect(-24,-20,48,30,CHALK))),(360,290,MOSS,heart(0,2,1.1,CHALK)),(720,110,TEAL,at(0,16,.5,rect(-40,-50,80,46,CHALK,8)+rect(-32,-42,28,18,TEAL)+rect(4,-42,28,18,TEAL)+oval(-22,-4,8,None,CHALK)+oval(22,-4,8,None,CHALK))),(720,290,GOLD,word(0,14,'€',42,INK)),(540,90,PLUM,at(0,14,.6,path('M-30 -8 V-34 Q0 -48 0 -34 Q0 -48 30 -34 V-8 Q0 -20 0 -6 Q0 -20 -30 -8Z',CHALK))),(540,312,COPPER,at(0,0,.55,path('M-34 14 q-4 -26 24 -26 l24 10 q22 4 20 16Z',CHALK))))
    o+=''.join(line(SLATE,4,(540,200),(x,y)) for x,y,c,q in n_)+oval(540,200,74,44,BRICK)+word(540,210,'Thema',30)+''.join(oval(x,y,36,None,c)+at(x,y,1,q) for x,y,c,q in n_)
    return o+who('zoe',180,400,1.1,d=.7,mood='laugh',L=(136,400),R=(316,250),hr='point')+who('ben',760,470,1.02,d=-.6,mood='smile',L=(716,470),R=(806,470),sit='')+rect(600,480,300,16,WOOD)+rect(616,496,14,104,INK)+book(730,486,1)+books(850,480,.7)+at(460,560,1,'')
def s_xplan():
    o=wall('#d2c39f','#8d7a63',480)+rect(305,45,460,350,'#15181a',6,.15)+rect(300,40,460,350,CHALK,6)+rect(300,40,460,60,BRICK,6)+rect(300,80,460,20,BRICK)+word(530,84,'14 Tage bis B1',34)+''.join(rect(x,26,10,34,INK,4) for x in(370,680))
    for i in range(14):
        x,y=320+i%7*61,116+i//7*132;o+=rect(x,y,54,120,(PALE,GOLD)[i==13],3)+word(x+27,y+32,str(i+1),24,INK)+(path(f'M{x+12} {y+76} l12 14 l20 -30',stroke=MOSS,w=7) if i<9 else '')
    o+=who('kofi',210,410,1.1,d=.7,mood='smile',L=(166,410),R=(420,318),hr='fist',ri=lambda x,y,s:line(MOSS,9,(x-4,y+8),(x+10,y-14)))
    return o+table(800,600,190,120,WOOD)+books(790,480,.9)+mug(860,480,1,TEAL)+at(560,590,1,backpack(0,0,1,BRICK))
# ---- Topics of version 6.4
def s_fourday():
    o=wall('#b9c0b4','#a07a56',470)+window(70,60,180,180,view=tree(160,246,.95),curtain=GOLD)+rect(345,44,330,220,'#15181a',6,.14)+rect(340,40,330,220,CHALK,6)+rect(340,40,330,46,BRICK,6)+rect(340,70,330,16,BRICK)
    for i,t in enumerate(('Mo','Di','Mi','Do','Fr')):
        x=354+i*62;o+=rect(x,98,54,148,GOLD if i==4 else PALE,4)+word(x+27,130,t,26,INK)+(at(x+27,204,.8,rect(-20,-22,40,26,DARKWOOD,4)+path('M-9 -22 v-8 h18 v8',stroke=DARKWOOD,w=5)+rect(-20,-12,40,3,mix(DARKWOOD,.4))) if i<4 else oval(x+27,196,15,None,BRICK)+''.join(line(BRICK,4,(x+27+22*cos(a*pi/4),196+22*sin(a*pi/4)),(x+27+27*cos(a*pi/4),196+27*sin(a*pi/4))) for a in range(8)))
    o+=rug(300,560,300,28,TEAL)+sofa(290,484,330,NAVY,1.1,(COPPER,SAND))+who('ben',250,434,1.08,sit='front',d=.5,mood='smile',L=(206,420),R=(300,424),kind='tee',top=GOLD,short=True)+who('tim',380,470,.86,sit='front',d=-.5,mood='laugh',L=(340,440),R=(430,440),held=book(384,452,.95,BRICK))
    return o+table(300,606,300,62,DARKWOOD)+mug(210,544,1,BRICK)+croissant(330,542,.8)+floorlamp(560,560)+plant(80,540,1.1)+table(730,600,210,96,WOOD)+at(740,500,1,laptop(0,0,1.1,o=rect(-43,-67,86,54,INK)))+alarm(660,504,1)+ball(500,566,20)
def alarm(x,y,s=1,c=BRICK):return at(x,y,s,line(INK,6,(-16,-6),(-22,2))+line(INK,6,(16,-6),(22,2))+oval(-17,-54,11,8,c)+oval(17,-54,11,8,c)+oval(0,-28,28,None,c)+oval(0,-28,21,None,CHALK)+line(INK,3.4,(0,-28),(0,-42))+line(INK,3.4,(0,-28),(10,-24)))
def s_carfree():
    o=sky(sun=(800,70,28))+townhouses(310,seed=21)+shop(40,310,190,150,NAVY,'Bäckerei',(GOLD,CHALK))+shop(640,310,200,150,BRICK,'Bücher',(TEAL,CHALK))+rect(0,310,900,290,'#b3aa99')+''.join(path(f'M{x} {y} h26',stroke=mix('#b3aa99',.16),w=2) for y in range(326,600,18) for x in range((y//18%2)*20-10,900,40))
    o+=at(560,470,1,rect(-5,-210,10,210,GREY)+oval(0,-236,44,None,CHALK)+ring(0,-236,38,11,RED)+at(0,-226,.24,car(0,0,1,INK)))+tree(300,370,.9)+bench(410,452,.95)+flowers_(560,7,10)
    o+=who('mia',150,420,1.04,d=.6,mood='laugh',sit='walk',kind='jacket',top=GOLD,L=(110,420),R=(210,416),hl='fist',li=inh(paperbag,-2,66,.75))+who('nina',256,480,.84,d=-.3,mood='laugh',sit='walk',L=(214,420),R=(300,470))+who('opa',420,408,.96,sit='front',d=.3,mood='smile',L=(384,398),R=(462,398))
    return o+cyclist('kofi',710,566,1.12,left=True,c=TEAL)+who('leo',560,520,.8,d=.5,mood='laugh',sit='walk',l=(-40,-60),r=(46,-70))+ball(620,580,18)
def s_bio():
    o=sky(sun=(110,70,28),y=300)+hill(310,60,'#a3ab7d',3)+tree(820,330,1.0)+tree(60,336,.9)+rect(0,310,900,290,'#a49d8e')+rect(196,60,10,360,GREY)+rect(700,60,10,360,GREY)+''.join(poly(MOSS if i%2 else CHALK,(180+i*55,60),(235+i*55,60),(235+i*55,112),(207+i*55,128),(180+i*55,112)) for i in range(10))+rect(540,146,152,96,CHALK,4)+word(616,228,'Bio-Hof',34,MOSS)+at(616,172,.9,path('M-18 14 Q-22 -20 18 -20 Q22 14 -18 14Z',MOSS)+line(CHALK,3,(-14,12),(10,-12)))
    o+=who('olga',470,390,1.12,d=-.4,mood='laugh',L=(380,372),R=(570,350),more='apron',trim=GOLD,hr='fist',ri=lambda x,y,s:at(x,y+6,1,carrots(5)))+who('amina',160,410,1.1,d=.7,mood='smile',L=(110,420),R=(250,370),hl='fist',li=inh(basket,-6,52,.9,at(0,-8,.7,fruit(0,0,1))),hr='open')
    o+=rect(290,420,520,18,WOOD)+rect(290,438,520,140,mix(WOOD,.2))+crate(360,420,1,tomatoes(5),110)+crate(480,420,1,carrots(7),110)+crate(600,420,1,''.join(round_(c,-36+i*18,-14,11) for i,c in enumerate((RED,MOSS,RED,GOLD,MOSS))),110)+at(720,420,1,''.join(oval(-34+i*17,-8-(j*13),8,10,(CHALK,'#d9b48c')[(i+j)%2]) for j in range(2) for i in range(5-j))+rect(-46,-6,92,8,'#b9a37e',3))+bottle(780,420,.85,CHALK,MOSS)
    return o+''.join(rect(x,456,70,34,CHALK,3)+word(x+35,482,t,24,BRICK) for x,t in((330,'2,90'),(450,'1,80'),(570,'3,40'),(690,'0,45')))
def s_solotrip():
    o=wall('#93a3a0','#6b5e50',500)+rect(30,50,560,300,'#5d6c70',18)+clipped(rect(44,64,532,272,'#000',10),sky(sun=(130,120,26),clouds=((330,110,.8),),y=300)+mountains(300,150,'#8a9b9d')+hill(300,40,'#8c9870',2)+hill(330,30,'#7d8a5e',5)+at(420,300,.9,rect(-20,-60,40,60,CHALK)+poly(BRICK,(-24,-58),(0,-108),(24,-58))+rect(24,-34,60,34,SAND)+poly(BRICK,(20,-34),(88,-34),(78,-56),(30,-56))))+rect(44,196,532,8,'#5d6c70')
    o+=rect(620,20,250,54,NAVY,4)+word(745,57,'Prag  14:05',30,GOLD)+rect(620,214,250,14,GREY)+at(690,214,1,backpack(0,0,.9,BRICK))+suitcase(800,214,.75,PLUM)
    o+=rect(150,250,150,260,TEAL,24)+rect(160,262,130,120,lite(TEAL,.1),18)+rect(140,470,180,46,mix(TEAL,.2),10)+who('mia',230,460,1.16,sit='right',d=.75,mood='smile',L=(330,410),R=(380,404),hl='fist',hr='fist',held='')
    return o+at(360,402,1,book(0,0,1.1,GOLD))+rect(330,430,190,14,WOOD,4)+rect(416,444,14,90,GREY)+mug(470,430,.95,BRICK)+rect(640,250,150,260,TEAL,24)+rect(650,262,130,120,lite(TEAL,.1),18)+rect(630,470,170,46,mix(TEAL,.2),10)+at(716,470,1,mapw(0,-24,.8,-8))
def s_cinema():
    a=rect(0,0,450,600,'#3a3340')+rect(40,40,370,200,CHALK)+clipped(rect(48,48,354,184,'#000'),sky('#d99a5c',sun=(130,130,26),clouds=(),y=200)+rect(0,186,450,60,'#8a5a3c')+who('emre',260,226,.62,d=-.5,mood='smile',top=BRICK,extra='hat',l=(-46,-20),r=(40,-10)))+poly('#ffe9b0',(48,232),(402,232),(450,420),(0,420),o=.1)
    a+=''.join(rect(x,330,96,120,BRICK,16)+rect(x+6,336,84,20,lite(BRICK,.12),10) for x in(-10,96,202,308,414))
    for k,x,m in(('kofi',60,'laugh'),('nina',150,'wow'),('ben',250,'laugh'),('zoe',352,'smile')):a+=who(k,x,470,.98 if k!='nina' else .86,sit='',d=.2,mood=m,L=(x-34,450),R=(x+34,450))
    a+=''.join(rect(x,470,106,140,mix(BRICK,.25),16) for x in(-46,64,174,284,394))+at(116,468,1,rect(-20,-46,40,48,CHALK,3)+''.join(rect(-16+i*12,-46,6,48,RED) for i in range(3))+''.join(oval(-14+i*7,-50-(i%2)*6,7,None,'#f3e6c0') for i in range(5)))
    b=wall('#b4a893','#a07a56',470)+window(500,60,130,150,'#33495c',''.join(oval(a_,b_,2,None,'#f6e3ac') for a_,b_ in((530,90),(570,130),(600,84))),curtain=TEAL)+frame(680,70,80,66,0)+floorlamp(850,540)+sofa(660,490,330,MOSS,1.1,(COPPER,GOLD))
    b+=who('olaf',620,440,1.06,sit='front',d=-.2,mood='smile',L=(570,400),R=(690,392),hr='fist',ri=lambda x,y,s:rect(x-7,y-28,14,40,INK,4)+oval(x,y-20,3,None,RED))+cat(760,488,.8)+blanket_(700,470)
    return split(a,b+table(660,606,260,60,DARKWOOD)+dish(620,546,1,CHALK,''.join(oval(-22+i*8,-6-(i%2)*5,6,None,'#d9a24c') for i in range(6)))+mug(720,546,1,BRICK))
def blanket_(x,y):return path(f'M{x-40} {y+4} q40 -18 84 0 l8 34 q-50 10 -98 0Z',TEAL)+path(f'M{x-34} {y+18} q38 -12 78 0',stroke=lite(TEAL,.25),w=3)
def s_allday():
    o=class_(('8 – 12  Lernen','12 – 13  Essen','13 – 16  Spielen'),430,40)+clock(560,110,36)+window(690,60,150,170,view=tree(770,236,.8))
    o+=who('hans',470,440,1.1,hair=('short','grey'),d=.5,mood='smile',L=(330,250),R=(520,430),hl='point',extra='glasses')
    o+=table(200,600,330,128,WOOD)+who('ali',110,482,.92,sit='',d=.6,mood='smile',L=(80,470),R=(168,466))+who('nina',250,482,.92,sit='',d=-.3,mood='calm',L=(212,470),R=(300,466),hr='fist')+book(200,474,.9,NAVY)+paper(290,476,.8)+pens(110,474,.8)
    o+=table(690,600,330,128,WOOD)+who('mila',610,482,.92,sit='',d=.4,mood='laugh',L=(574,470),R=(660,456),hr='fist')+who('leo',770,482,.92,sit='',d=-.5,mood='laugh',L=(720,456),R=(806,470))
    return o+plate(660,476,.85,pasta())+plate(750,476,.85,fries(0,-2,.55))+glass(820,474,.8,'#d08a35')+ball(470,580,20)+backpack(420,596,.8,BRICK)
def s_latelearn():
    o=wall('#b9b39c','#8d7a63',480)+board(300,56,310,170,word(334,106,'Kurs: Computer',30,CHALK,'start')+word(334,150,'1. Foto machen',25,GOLD,'start')+word(334,190,'2. Foto schicken',25,GOLD,'start'))+shelf(660,60,190,3,19,56)+window(60,60,170,170,view=tree(150,236,.9))
    o+=who('oma',220,450,1.16,d=.6,mood='wow',L=(176,420),R=(300,420),sit='')+who('lena',440,450,1.0,d=-.5,mood='smile',L=(366,384),R=(490,440),hl='point')+who('opa',660,450,1.14,d=-.5,mood='laugh',L=(590,430),R=(710,430),sit='')
    return o+table(450,600,820,146,WOOD)+laptop(310,456,1.5,o=rect(-43,-67,86,54,'#a9c0c7')+oval(0,-46,10,None,GOLD)+rect(-43,-30,86,17,MOSS))+tablet(590,452,1.1)+mug(130,456,1,TEAL)+book(760,460,1.1,BRICK)+oval(470,466,16,9,INK)
def s_oldage():
    o=sky(sun=(810,70,28),y=340)+hill(352,40,'#a3ab7d')+rect(0,350,900,250,'#8f9a6c')
    o+=rect(120,110,500,260,'#d6c8a6')+rect(108,96,524,20,mix(BRICK,.2))+''.join(window(150+i*118,140,76,74,view='') for i in range(4))+rect(330,246,90,124,'#5a7480')+path('M330 246 h90 v124 h-90Z M375 246 v124',stroke=CHALK,w=5)+window(150,250,110,74)+window(490,250,110,74)+rect(300,368,150,12,GREY)+poly(GREY,(450,380),(450,368),(560,380))+line(GREY,5,(450,346),(560,360))+rect(292,222,166,22,NAVY,3)+word(375,239,'Aufzug',16)
    o+=tree(60,390,1.1)+tree(700,372,1.0)+bush(660,390,.7,MOSS,RED)+path('M330 380 Q300 470 150 600 H520 Q440 470 440 380Z','#c6b99c')+grass(420,k=46)+flowers_(430,5,14)
    o+=bench(700,520,1.35)+who('oma',650,470,1.05,sit='front',d=.4,mood='laugh',L=(612,456),R=(700,440))+who('opa',760,470,1.05,sit='front',d=-.5,mood='smile',L=(724,440),R=(806,452),hr='fist',ri=lambda x,y,s:path(f'M{x+6} {y-6} q10 -14 -6 -14 M{x} {y-8} V{y+110}',stroke=DARKWOOD,w=7))
    return o+who('sara',270,450,1.06,d=.6,mood='smile',sit='walk',L=(230,450),R=(336,430),hr='fist',ri=inh(paperbag,4,64,.75))+who('tim',410,500,.84,d=.7,mood='laugh',sit='walk',l=(-46,-60),r=(56,-90),hr='fist',ri=inh(bouquet,0,14,.8))
def s_extreme():
    o=sky(sun=(120,80,34),clouds=((330,110,1.1),(700,330,.9),(90,360,.8)),y=600)+rect(0,430,900,170,'#8c9870')+mountains(470,230,'#8a9b9d')+hill(480,50,'#8c9870',2)+''.join(rect(x,500+y,90,44,c,2,.75) for x,y,c in((40,0,'#a7a866'),(150,20,'#7d8a5e'),(300,0,'#b59d5e'),(520,20,'#7d8a5e'),(640,0,'#a7a866')))+path('M0 590 Q300 540 520 566 T900 540',stroke='#7fa3ad',w=16)
    o+=path('M270 170 Q300 20 480 20 Q660 20 690 170 Q640 140 600 170 Q560 138 520 168 Q480 138 440 168 Q400 138 360 170 Q320 140 270 170Z',BRICK)+path('M360 170 Q380 40 480 20 Q400 60 440 168 Q400 138 360 170Z',GOLD)+path('M600 170 Q580 40 480 20 Q560 60 520 168 Q560 138 600 170Z',GOLD)+''.join(line(INK,2,(x,166),(470 if x<480 else 492,300)) for x in(272,360,440,520,600,688))
    o+=who('kofi',480,400,1.16,d=.2,mood='wow',L=(420,280),R=(544,280),hl='fist',hr='fist',more='helmet straps',trim=GOLD,top=TEAL,lf=(440,560),rf=(530,550),lb=-1,rb=1,shadow=False)
    return o+birds((760,200),(790,186),(740,230))+at(130,470,.5,tree(0,0,1))+at(800,520,1,rect(-30,-26,60,26,CHALK)+poly(BRICK,(-36,-26),(0,-52),(36,-26)))
def s_cleanup():
    o=park()+bench(600,470,1.1)+streetlamp(500,470,250)+path('M0 520 Q300 470 900 540 V600 H0Z','#c6b99c')
    sack=lambda x,y,s,c=NAVY:at(x,y,s,path('M-34 0 Q-46 -50 -14 -70 L-18 -86 Q0 -78 18 -86 L14 -70 Q46 -50 34 0 Q0 8 -34 0Z',c)+path('M-14 -70 Q0 -62 14 -70',stroke=GOLD,w=5)+path('M-16 -50 Q-24 -30 -20 -10',stroke=lite(c,.2),w=3))
    o+=who('emre',180,420,1.1,d=.6,mood='smile',L=(140,430),R=(290,470),hr='fist',ri=lambda x,y,s:line(GREY,5,(x-6,y-30),(x+34,y+84))+line(GREY,4,(x+34,y+84),(x+28,y+98))+line(GREY,4,(x+34,y+84),(x+44,y+96)))+who('lena',430,420,1.08,d=-.5,mood='laugh',L=(376,440),R=(470,430),top=GOLD,kind='jacket',hl='fist',li=lambda x,y,s:sack(x-14,y+84,.95))+who('mila',620,476,.86,d=-.5,mood='laugh',L=(560,510),R=(660,480),hl='fist',li=lambda x,y,s:bottle(x-2,y+24,.62,TEAL,CHALK))
    return o+sack(780,560,1.2,MOSS)+sack(850,580,1.05)+recycle(700,560,.9,TEAL)+bottle(320,590,.55,MOSS)+at(520,584,.5,cup(0,0,1,CHALK))
def s_guest():
    o=wall('#b7c0bd','#9aa09c',470,'tiles')+rect(0,60,900,220,'#a9c0c7')+clipped(rect(0,60,900,220,'#000'),sky(clouds=((160,120,.9),(700,150,.8)),y=280)+plane(560,220,.95,NAVY,-6))+''.join(rect(x,54,10,232,CHALK) for x in(0,220,440,660,890))+rect(0,280,900,14,CHALK)+rect(320,0,260,60,INK,4)+word(450,40,'Ankunft',36,GOLD)
    o+=who('kofi',160,410,1.12,d=.7,mood='laugh',L=(76,372),R=(252,372),hl='fist',hr='fist',held=at(164,330,1,rect(-98,-44,196,84,CHALK,3)+word(0,7,'Hallo Aigul!',28,BRICK)))+who('anna',330,414,1.08,d=.7,mood='laugh',L=(312,410),R=(440,300),hr='open')
    o+=who('mia',640,410,1.12,d=-.7,mood='laugh',sit='walk',kind='jacket',top=GOLD,more='straps',trim=BRICK,L=(560,300),R=(716,430),hr='fist')+suitcase(740,590,1.25,PLUM)
    return o+plant(850,470,.9)
def s_newcol():
    o=office('#bcc2b8')+window(60,60,200,190,view=houses(50,250,((80,120),(70,160),(80,100)),(SAND,GREY,STEEL)))+shelf(690,60,170,2,23,60)+rect(330,60,300,56,NAVY,4)+word(480,100,'Willkommen, Ayla!',32)
    o+=who('jan',180,430,1.12,d=.6,mood='laugh',L=(136,430),R=(290,390),pattern='')+who('sara',390,430,1.1,d=-.6,mood='smile',L=(312,392),R=(440,430),kind='shirt',top=TEAL,extra='necklace')+hand((250,400),(302,392),1.05,SKIN['c'],'r')
    o+=who('olga',560,430,1.08,d=-.5,mood='laugh',L=(500,376),R=(610,380),hl='fist',hr='fist',held=plant(556,376,.62,COPPER))
    return o+desk(740,600,280,136)+monitor(720,466,1.1,o=rect(-42,-66,84,50,'#a9c0c7'))+keyboard(720,480,1)+mug(820,470,1,BRICK)+chair(860,590,.9,NAVY,False)
def s_flat():
    o=sky(sun=(100,70,26))+townhouses(330,seed=31)+rect(520,60,300,300,'#c6b591')+rect(508,48,324,18,mix(BRICK,.2))+''.join(window(546+i*92,90,62,70,curtain=(GOLD if i==1 else None)) for i in range(3))+window(546,200,62,70)+window(730,200,62,70)+rect(632,206,76,154,TEAL,3)+rect(642,216,56,60,'#a9c0c7')+oval(698,292,4,None,GOLD)+rect(562,166,234,30,CHALK,2)+word(679,190,'Zu vermieten',26,BRICK)+street(360,(470,560))
    o+=who('emre',170,410,1.1,d=.6,mood='smile',L=(116,360),R=(226,360),hl='fist',hr='fist',held=newspaper_(172,360))+who('ben',330,412,1.08,d=.5,mood='talk',L=(290,412),R=(410,310),hr='point',top=GOLD,kind='jacket')+who('ute',516,406,1.06,d=-.6,mood='smile',L=(446,350),R=(562,410),hl='fist',li=lambda x,y,s:key(x-6,y+20,1.0,-20))
    return o+suitcase(640,590,.9,TEAL)
def newspaper_(x,y):return at(x,y,1,poly(CHALK,(-58,-38),(0,-30),(58,-38),(58,34),(0,42),(-58,34))+line(mix(CHALK,.25),2,(0,-30),(0,42))+''.join(line(STEEL,2.2,(-50,-22+i*10),(-8,-17+i*10)) for i in range(5))+rect(12,-20,38,24,STEEL)+''.join(line(STEEL,2.2,(10,14+i*8),(50,10+i*8)) for i in range(2)))
def s_gamenight():
    o=wall('#7f6a5a','#5e4a3b',480)+window(70,60,150,160,'#33495c',''.join(oval(a,b,2,None,'#f6e3ac') for a,b in((100,100),(150,130),(190,90))),BRICK)+shelf(660,60,190,3,29,54,(BRICK,GOLD,TEAL,NAVY),True)+pendant(450,120,GOLD,1.2)+poly('#ffe9b0',(400,130),(500,130),(720,460),(180,460),o=.1)
    cards=lambda x,y,s=1:at(x,y,s,''.join(at(i*10-10,abs(i-1)*3,1,rect(-12,-34,24,34,CHALK,3)+rect(-9,-31,18,28,(BRICK,NAVY,MOSS)[i],2),-14+i*14) for i in range(3)))
    o+=who('paul',150,450,1.1,d=.6,mood='laugh',sit='',L=(110,446),R=(220,380),hr='fist',ri=lambda x,y,s:cards(x,y-4))+who('zoe',340,446,1.08,d=.2,mood='wow',sit='',top=TEAL,L=(290,380),R=(390,440),hl='fist',li=lambda x,y,s:cards(x,y-4))+who('li',560,446,1.08,d=-.2,mood='smile',sit='',L=(520,440),R=(612,380),hr='fist',ri=lambda x,y,s:cards(x,y-4))+who('anna',750,450,1.1,d=-.6,mood='laugh',sit='',L=(676,390),R=(800,446),hl='open')
    die=lambda x,y,t=0:at(x,y,1,rect(-14,-28,28,28,CHALK,5)+''.join(oval(a,b,3,None,INK) for a,b in((-7,-21),(7,-7),(0,-14))),t)
    return o+table(450,600,860,146,WOOD)+at(450,470,1.1,poly(TEAL,(-110,0),(110,0),(84,-34),(-84,-34))+''.join(poly((GOLD,CHALK,BRICK)[i%3],(-92+i*26,-4),(-70+i*26,-4),(-66+i*22,-14),(-86+i*22,-14)) for i in range(7))+oval(-40,-26,6,9,RED)+oval(20,-26,6,9,GOLD))+die(600,470,10)+die(640,480,-14)+pizza(270,470,.95)+glass(100,460,.9)+glass(810,460,.9,'#d08a35')+dish(720,476,.8,CHALK,''.join(oval(-20+i*8,-6-(i%2)*5,6,None,'#d9a24c') for i in range(6)))
def s_concert():
    o=rect(0,0,900,600,'#33424f')+''.join(oval(a,b,1.8,None,'#f6e3ac') for a,b in((60,40),(120,90),(260,30),(660,50),(800,30),(860,100),(740,90)))+tree(60,400,1.3,'#4d5f4a')+tree(850,400,1.3,'#4d5f4a')+rect(160,90,580,14,INK)+rect(160,90,14,300,INK)+rect(726,90,14,300,INK)+''.join(rect(220+i*110,104,30,22,INK,3)+poly((GOLD,'#c9778a','#8fc4d8',GOLD,'#c9778a')[i],(222+i*110,126),(248+i*110,126),(300+i*110,390),(170+i*110,390),o=.22) for i in range(5))+rect(140,386,620,60,'#54453c')+rect(140,386,620,10,lite('#54453c',.2))
    o+=who('sara',450,300,.9,d=.1,mood='talk',L=(410,250),R=(470,236),kind='dress',top=BRICK,hr='fist',ri=lambda x,y,s:line(INK,6,(x+2,y+8),(x-6,y-12))+oval(x-8,y-16,8,None,GREY))+who('max',280,310,.88,d=.4,mood='smile',top=GOLD)+at(284,330,.7,guitar(0,0,1),64)+at(640,386,1,rect(-60,-20,24,20,BRICK)+oval(0,-34,34,None,CHALK)+ring(0,-34,34,7,BRICK)+oval(-46,-52,24,8,GOLD)+oval(46,-58,24,8,GOLD)+line(GREY,4,(46,-58),(52,0))+line(GREY,4,(-46,-52),(-50,0)))+who('kofi',640,330,.84,d=-.2,mood='laugh',l=(-40,-30),r=(44,-34),shadow=False)
    o+=rect(0,446,900,154,'#4d5f4a')
    for k,x,y,l,r in(('emre',120,540,(-60,-150),(50,-40)),('mia',250,556,(-50,-140),(56,-150)),('ben',620,556,(-46,-40),(60,-160)),('zoe',770,540,(-60,-150),(56,-150))):o+=who(k,x,y,1.06,d=.0,mood='laugh',l=l,r=r,shadow=False)
    return o+who('anna',400,580,1.12,d=.3,mood='laugh',L=(350,440),R=(470,430),shadow=False)+note(560,180,1,GOLD)+note(360,170,.8,CHALK)+note(530,230,.7,'#c9778a')
def s_xmasparty():
    o=wall('#8f5a4c','#5e4a3b',480)+window(70,70,160,180,'#33495c',houses(50,250,((80,70),(80,100)),(SLATE,INK))+''.join(oval(a,b,3,None,CHALK) for a,b in((90,100),(130,140),(170,96),(200,160),(110,190),(180,210))),MOSS)+garland(260,50,640,50,11,(GOLD,CHALK,MOSS))
    o+=at(760,560,1,rect(-14,-40,28,44,DARKWOOD)+''.join(poly(mix('#4f6b4a',.06*i),(-120+i*24,-40-i*78),(120-i*24,-40-i*78),(0,-190-i*78)) for i in range(4))+''.join(oval(a,b,8,None,(BRICK,GOLD,CHALK)[i%3]) for i,(a,b) in enumerate(((-80,-60),(-20,-80),(50,-60),(-50,-130),(20,-140),(60,-150),(-30,-210),(24,-220),(0,-280))))+poly(GOLD,(0,-470),(9,-448),(32,-446),(14,-432),(20,-410),(0,-422),(-20,-410),(-14,-432),(-32,-446),(-9,-448)))
    o+=who('jan',170,440,1.1,d=.6,mood='laugh',L=(126,330),R=(230,420),hl='fist',li=inh(wine,0,26,1.05),more='')+who('ute',330,440,1.08,d=.4,mood='laugh',L=(290,440),R=(420,372),top=TEAL,kind='dress',legs=INK,hr='open')+who('kofi',530,440,1.1,d=-.6,mood='laugh',L=(440,382),R=(580,440),hl='fist',held=gift(450,392,.85,GOLD,BRICK),top=MOSS,kind='sweater',pattern='knit')
    return o+table(270,600,420,120,WOOD,CHALK)+cake(200,480,.7,0)+plate(320,484,.85,''.join(oval(-18+i*9,-6-(i%2)*6,7,None,'#c98a4a') for i in range(5)))+''.join(glass(400+i*26,480,.8,'#7d2f35') for i in range(2))+rect(120,452,10,28,CHALK)+path('M125 432 q7 10 0 18 q-7 -8 0 -18Z','#e8a53f')+gift(640,588,1.05,TEAL,CHALK)+gift(700,596,.8,BRICK,GOLD)
def s_cookeve():
    o=wall('#c9b795','#8d7a63',480)+rect(200,40,500,60,CHALK,4)+word(450,82,'Essen aus aller Welt',38,BRICK)+garland(20,120,880,120,16)+window(60,150,130,150,view=tree(130,306,.7))
    o+=who('amina',160,430,1.08,d=.5,mood='smile',L=(110,380),R=(214,380),hl='fist',hr='fist',held=dish(162,380,1.3,NAVY,''.join(oval(-24+i*9,-6-(i%2)*7,8,None,'#e3cfa0') for i in range(6))))+who('li',340,430,1.08,d=.3,mood='laugh',L=(296,376),R=(390,376),more='apron',trim=TEAL,hl='fist',hr='fist',held=at(342,378,1,pot(0,0,.85)))+who('mia',560,430,1.06,d=-.3,mood='laugh',L=(510,380),R=(606,380),hl='fist',hr='fist',held=pizza(558,376,.95))+who('emre',740,430,1.08,d=-.6,mood='smile',L=(680,430),R=(790,340),hr='fist',ri=lambda x,y,s:line(WOOD,6,(x,y+16),(x+2,y-34))+oval(x+2,y-42,10,14,WOOD))
    fl=lambda x,c:at(x,468,1,line(DARKWOOD,3,(0,0),(0,-46))+''.join(rect(1,-46+i*7,30,7,k) for i,k in enumerate(c)))
    return o+table(450,600,860,140,WOOD,CHALK)+plate(120,476,.95,salad())+fl(190,('#5f9fb0','#5f9fb0',GOLD))+bread(270,476,.8)+plate(400,478,.95,pasta())+fl(470,(MOSS,CHALK,BRICK))+croissant(540,474,.8)+dish(640,476,1,CHALK,''.join(round_(c,-20+i*20,-10,10) for i,c in enumerate((RED,GOLD,RED))))+fl(710,(INK,BRICK,GOLD))+cake(790,474,.6,0)
# ---- Guides and exercises of version 6.4
def s_alive():
    o=cafe('#6f7d78')+window(60,60,230,190,view=houses(50,250,((80,110),(90,140),(90,100)),(SAND,BRICK,STEEL)),curtain=GOLD)+pendant(560,110,COPPER,1.1)+shelf(690,60,170,2,37,60,(MOSS,CHALK,BRICK,GOLD),True)
    o+=chair(230,460,1.12)+who('zoe',246,450,1.16,sit='right',d=.8,mood='laugh',L=(330,396),R=(370,300),hr='open')+chair(690,460,1.12,right=False)+who('jan',676,450,1.16,sit='left',d=-.8,mood='laugh',L=(560,380),R=(610,404),pattern='',top=NAVY)
    o+=table(460,590,290,160,DARKWOOD,None,False)+rect(450,440,20,150,INK)+oval(460,590,70,10,INK)+mug(410,428,1,CHALK)+mug(530,428,1,CHALK)
    return o+speech(390,190,150,62,GOLD,False,word(390,168,'Ach so!',32,INK))+speech(560,250,120,58,CHALK,True,word(560,230,'Genau!',28,INK))+speech(480,110,100,50,BRICK,False,word(480,92,'Doch!',26))
def s_goethe():
    o=wall('#c3c2b3','#8d7a63',480)+window(60,60,150,190,view=tree(140,256,.9))+poster(380,44,150,120,CHALK,rect(0,0,150,40,NAVY)+word(75,29,'Sprechen',26)+word(75,86,'B1',44,BRICK)+rect(25,100,100,5,STEEL))+clock(620,100,34)+plant(850,540,1.1)
    o+=who('ute',160,440,1.1,d=.6,mood='smile',L=(116,440),R=(216,436),sit='')+who('li',330,440,1.1,d=.5,mood='talk',L=(286,440),R=(400,370),sit='',hr='open')
    o+=who('emre',590,446,1.14,d=-.5,mood='smile',L=(546,446),R=(636,446),sit='')+who('anna',760,446,1.12,d=-.6,mood='laugh',L=(690,380),R=(806,446),sit='',hl='open')
    return o+desk(240,600,440,150,WOOD,False)+table(680,600,380,146,WOOD)+paper(190,456,1.1)+paper(320,456,1,6)+paper(600,462,1.1)+paper(740,462,1.1,-5)+glass(100,450,.9,'#c9d3c6')+glass(840,456,.9,'#c9d3c6')+pens(400,452,.8)
def s_asked():
    o=exam_room(False)+who('hans',210,452,1.18,d=.7,mood='talk',L=(164,452),R=(310,400),sit='',top=STEEL,kind='shirt',hr='open')+who('ute',90,470,1.05,d=.7,mood='smile',L=(56,470),R=(136,466),sit='')+who('mia',670,444,1.2,d=-.7,mood='smile',L=(590,396),R=(724,452),sit='')
    o+=desk(230,600,450,144)+desk(710,600,300,144,WOOD,False)+paper(250,464,1.1)+paper(400,464,.9,6)+glass(790,456,.9,'#c9d3c6')
    q=lambda x,y,t,c,w=130,l=False:speech(x,y,w,54,c,l,word(x,y-19,t,27,INK if c in(GOLD,CHALK) else CHALK))
    return o+q(330,240,'Warum?',GOLD)+q(470,150,'Wie oft?',CHALK)+q(470,290,'Und bei Ihnen?',NAVY,226)
def s_xme():
    o=wall('#a9b5b2','#8d7a63',480)
    for i,(c,q) in enumerate(((TEAL,poly(CHALK,(-34,-6),(0,-36),(34,-6))+rect(-24,-6,48,32,CHALK)+rect(-7,6,14,20,TEAL)),(BRICK,oval(-14,-16,10,None,CHALK)+oval(16,-14,9,None,CHALK)+path('M-30 24 q16 -40 32 0Z M4 24 q12 -34 26 0Z',CHALK)),(NAVY,rect(-30,-12,60,38,CHALK,4)+path('M-12 -12 v-10 h24 v10',stroke=CHALK,w=6)+rect(-30,4,60,4,NAVY)),(MOSS,at(4,52,.44,guitar(0,-40,1,24))),(GOLD,oval(0,0,26,None,INK)+path('M-26 0 h52 M0 -26 q-18 26 0 52 q18 -26 0 -52',stroke=CHALK,w=3)),(PLUM,path('M-26 4 l16 18 l34 -44',stroke=CHALK,w=9)))):
        x,y=80+i%3*150,60+i//3*150;o+=rect(x+5,y+5,130,130,'#15181a',6,.15)+rect(x,y,130,130,c,6)+at(x+65,y+68,1.25,q)
    o+=who('ben',690,420,1.28,d=-.6,mood='talk',L=(556,320),R=(740,330),top=GOLD,kind='shirt',hl='open',hr='open')
    return o+speech(640,120,230,66,CHALK,True,word(640,93,'Ich heiße …',34,INK))+plant(850,560,1)+table(280,600,420,110,WOOD)+paper(230,496,1.2)+pens(400,490,1)+mug(120,490,1,BRICK)
def s_xblitz():
    o=wall('#c9b795','#8d7a63',480)+oval(450,190,150,None,mix('#c9b795',.12))+oval(450,186,140,None,CHALK)+ring(450,186,140,16,INK)+''.join(line(INK,7 if i%3==0 else 4,(450+118*sin(i*pi/6),186-118*cos(i*pi/6)),(450+104*sin(i*pi/6),186-104*cos(i*pi/6))) for i in range(12))+path('M450 186 V76 A110 110 0 0 1 554.6 220Z',BRICK,o=.85)+line(INK,9,(450,186),(554,220))+oval(450,186,12,None,INK)+rect(434,14,32,34,INK,5)
    o+=who('sara',180,440,1.2,d=.7,mood='talk',L=(120,330),R=(270,350),hl='open',hr='open')+who('hans',720,452,1.16,d=-.7,mood='smile',L=(620,380),R=(770,452),sit='',hl='point')
    q=lambda x,y,s,c:at(x,y,s,rect(-34,-62,68,62,c,6)+word(0,-15,'?',50,INK if c==GOLD else CHALK))
    return o+table(720,600,320,146,WOOD)+paper(800,464,1)+''.join(q(*a) for a in((640,190,.8,GOLD),(706,120,.7,TEAL),(780,180,.9,BRICK),(846,110,.7,NAVY)))
def s_xhard():
    o=exam_room(False)+who('ben',190,446,1.18,d=.6,mood='smile',L=(144,450),R=(300,372),sit='',hr='open',top=TEAL)+who('max',690,440,1.26,d=-.3,mood='ill',sit='',L=(740,392),R=(646,394),top=SLATE,hl='fist',hr='fist')
    o+=table(450,600,780,146,WOOD)+paper(330,464,1.1)+glass(120,456,.9,'#c9d3c6')+glass(800,456,.9,'#c9d3c6')
    return o+speech(350,210,220,60,GOLD,False,word(350,187,'Was meinst du?',28,INK))+speech(560,150,96,56,CHALK,True,word(560,130,'…',40,INK))+speech(600,250,110,54,BRICK,True,word(600,232,'Nein.',28))+clock(470,90,30)
def s_xears():
    o=wall('#a9b5b2','#8d7a63',480)+shelf(40,60,170,2,41,58)+frame(700,70,120,90,2)
    o+=who('zoe',450,440,1.34,d=.1,mood='smile',L=(404,206),R=(500,206),more='phones',top=GOLD,hl='fist',hr='fist')
    wave=lambda x,m,c:''.join(path(f'M{x+m*i*26} {250-18-i*12} Q{x+m*(i*26+22+i*4)} 250 {x+m*i*26} {250+18+i*12}',stroke=c,w=7) for i in range(3))
    o+=wave(300,-1,BRICK)+wave(600,1,TEAL)+rect(60,270,190,84,BRICK,8)+word(155,328,'schon',46)+rect(650,270,190,84,TEAL,8)+word(745,328,'schön',46)
    return o+table(450,600,760,130,WOOD)+book(300,484,1.1,NAVY)+phone(600,474,1.2,rect(-9.6,-20,19.2,38,GOLD,2)+note(0,6,.4),84)+mug(160,480,1,COPPER)+plant(820,474,.7)
def s_xwhich():
    o=sky(sun=(110,80,30),clouds=((300,70,1),(660,90,.8)),y=360)+hill(372,60,'#a3ab7d',3)+rect(0,370,900,230,'#8f9a6c')+tree(70,400,1.0)+tree(840,396,1.0)
    o+=path('M400 600 Q430 500 180 390 L240 384 Q440 450 470 520 Q470 450 440 380 L500 380 Q500 450 510 520 Q560 450 700 384 L770 392 Q560 490 580 600Z','#c6b99c')
    for x,y,c,t in((210,390,NAVY,'Goethe'),(470,384,BRICK,'telc'),(736,392,TEAL,'DTZ')):o+=rect(x-52,y-170,8,170,GREY)+rect(x+44,y-170,8,170,GREY)+rect(x-74,y-206,148,62,c,5)+word(x,y-164,t,36)+(rect(x-56,y-130,112,8,CHALK,3))
    return o+who('ben',330,460,1.12,d=.6,mood='calm',L=(290,460),R=(370,330),hr='fist',more='straps',trim=GOLD,top=GOLD,kind='jacket')+who('amina',610,466,1.08,d=-.6,mood='smile',L=(540,350),R=(650,460),hl='point')+birds((560,60),(586,48))
def s_xland():
    o=sky(sun=(760,90,34),clouds=((200,80,1),(520,60,.7)),y=360)+mountains(370,200,'#8fa0a2')+hill(380,40,'#b59d5e',2)+hill(420,40,'#a7a866',6)+rect(0,420,900,180,'#a7a866')+grass(440,'#a7a866',5,60)
    o+=at(200,470,1.15,path('M-110 0 V-66 Q-110 -84 -70 -104 Q-20 -128 0 -130 Q20 -128 70 -104 Q110 -84 110 -66 V0Z',CHALK)+path('M-110 -66 Q0 -84 110 -66',stroke=BRICK,w=9)+path('M-110 -50 Q0 -66 110 -50',stroke=GOLD,w=4)+rect(-24,-60,48,62,BRICK,4)+rect(-17,-52,34,52,mix(BRICK,.2),3)+oval(0,-130,20,7,DARKWOOD))
    o+=at(640,440,1,rect(-150,-120,90,120,'#d6c8a6')+rect(-56,-170,80,170,'#c3b28c')+rect(28,-110,90,110,'#b98c66')+''.join(rect(x,y,16,20,'#7f98a3') for x in(-138,-108,-44,-14,42,74) for y in(-100,-66)))
    o+=who('oma',330,430,1.02,d=.4,mood='laugh',L=(290,400),R=(390,396),hl='fist',hr='fist',held=at(340,398,1,plate(0,0,.9,bread(0,-2,.6))))+who('emre',480,420,1.12,d=-.3,mood='laugh',L=(430,380),R=(560,360),hr='open')+who('nina',590,480,.86,d=-.4,mood='laugh',l=(-44,-110),r=(40,-20))
    return o+at(790,540,1.1,horse_())+birds((420,120),(450,106))
def horse_():return oval(0,2,64,7,'#15181a',.18)+''.join(line(mix('#7a5236',.12 if i%2 else 0),11,(x,-50),(x+(-3 if i%2 else 3),0)) for i,x in enumerate((-38,-26,26,38)))+oval(0,-66,54,27,'#7a5236')+path('M36 -76 Q58 -112 62 -136 L84 -128 Q78 -96 54 -58Z','#7a5236')+oval(82,-128,24,12,'#7a5236')+path('M60 -138 l4 -16 l10 14Z','#7a5236')+path('M58 -138 Q40 -120 36 -88',stroke=INK,w=8)+path('M-52 -72 Q-76 -60 -68 -24',stroke=INK,w=8)+oval(86,-132,2.4,None,INK)
def s_xscale():
    o=wall('#b7a98c','#8d7a63',480)+rect(438,140,24,330,INK)+rect(360,456,180,24,INK,6)+line(INK,14,(200,196),(700,146))+oval(450,170,18,None,GOLD)
    pan_=lambda x,y,c,t,q:line(GREY,4,(x,y),(x-84,y+130))+line(GREY,4,(x,y),(x+84,y+130))+path(f'M{x-104} {y+130} H{x+104} Q{x+70} {y+178} {x} {y+178} Q{x-70} {y+178} {x-104} {y+130}Z',c)+q+word(x,y+164,t,34)
    o+=pan_(200,196,MOSS,'+',at(160,326,1,rect(-30,-46,60,46,GOLD,5)+word(0,-12,'€',36,INK))+at(226,326,1,heart(0,-22,1.5,BRICK)))+pan_(700,146,BRICK,'–',at(700,276,1,alarm(0,0,1.05,NAVY)))
    return o+who('anna',362,452,1.0,d=-.6,mood='smile',L=(306,340),R=(396,452),hl='point')+who('kofi',540,452,1.0,d=.6,mood='calm',L=(506,452),R=(602,330),hr='open')+plant(850,560,1)+at(60,590,1,books(20,0,1.1))
def s_xthanks():
    o=wall('#a9977b','#7d624a',480)+screenw(300,40,300,190,word(450,120,'Vielen Dank!',44,INK)+rect(340,150,220,8,BRICK))+plant(80,500,1.2)+plant(830,500,1.2)
    o+=who('ben',450,400,1.14,d=0,mood='laugh',L=(396,390),R=(520,330),hr='open',top=NAVY,kind='suit')+rect(0,470,900,130,'#4a3f38')
    clap=lambda x,y,sk:hand((x-34,y+36),(x-6,y),1.15,SKIN[sk],'l')+hand((x+34,y+36),(x+6,y),1.15,SKIN[sk],'r')+''.join(line(GOLD,4,(x+dx,y-24),(x+dx*1.6,y-38)) for dx in(-18,0,18))
    for k,x,sk in(('sara',130,'c'),('li',300,'e'),('zoe',610,'d'),('hans',780,'a')):o+=who(k,x,600,1.12,d=.1 if x<450 else -.1,mood='laugh',L=(x-10,470),R=(x+10,470),shadow=False)+clap(x,468,sk)
    return o
# Topics of version 6.6
def s_shops():
    o=sky(sun=(70,60,28),clouds=((250,70,.7),(520,54,.6)))+rect(0,400,900,200,'#a49d8e')+''.join(rect(0,y,900,2,mix('#a49d8e',.16)) for y in range(432,600,34))
    o+=shop(24,400,330,290,'#b98c66','Bäckerei',(BRICK,CHALK),bread(60,-30,1.1)+roll(130,-30,1.1)+croissant(170,-30,1.1)+bread(100,-90,1)+roll(160,-90,1.1))
    o+=rect(440,96,460,304,'#c3c7c0')+rect(440,96,460,58,MOSS)+word(670,136,'SUPERMARKT',40)+rect(470,190,250,210,'#a9c0c7')+path('M470 190 h250 v210 h-250Z M595 190 v210',stroke=CHALK,w=8)+rect(748,190,130,130,CHALK)+word(813,228,'Angebot',26,BRICK)+word(813,282,'0,99 €',36,INK)
    o+=who('hans',300,406,.98,d=.6,mood='laugh',L=(262,400),R=(376,372),top=CHALK,kind='shirt',more='apron',trim=BRICK,hr='fist',ri=lambda x,y,s:paperbag(x+8,y+62,.95))
    o+=who('mia',480,424,1.02,d=-.6,mood='laugh',L=(432,330),R=(520,420),hl='open',hr='fist',ri=inh(bag,0,2,.72,NAVY))
    cart=line(GREY,5,(0,0),(18,0),(34,62),(104,62))+path('M20 10 H118 L104 52 H32Z',CHALK,GREY,4)+''.join(line(GREY,2,(34+i*16,12),(40+i*13,50)) for i in range(5))+line(GREY,2,(24,30),(112,30))+oval(44,76,8,None,INK)+oval(96,76,8,None,INK)
    return o+at(660,476,1.25,at(38,12,1,box(0,2,.5)+bottle(26,2,.5)+box(50,2,.42,60,50,GOLD))+cart)+who('jan',616,430,1.0,d=.6,mood='smile',L=(640,452),R=(676,472),hl='fist',hr='fist')
def s_grades():
    o=class_(('1  sehr gut','2  gut','3  befriedigend','4  ausreichend'),430,60,480)+window(620,60,190,190,view=tree(720,250,.85))
    test=lambda x,y,t,c,turn=0:at(x,y,1,rect(-34,-46,68,92,CHALK,2)+''.join(line(STEEL,2.2,(-24,-30+i*11),(20-i%2*12,-30+i*11)) for i in range(4))+word(4,34,t,40,c),turn)
    o+=who('olga',610,420,1.12,d=-.6,mood='smile',L=(520,372),R=(660,420),kind='shirt',top=TEAL,hl='fist')
    o+=who('nina',420,468,1.0,d=.6,mood='laugh',L=(380,350),R=(480,376),hr='fist')+test(500,366,'1',MOSS,-6)
    return o+who('leo',200,474,1.0,d=.3,mood='sad',L=(160,440),R=(250,430),hr='fist')+test(266,428,'4',BRICK,8)+desk(780,600,220,120)+books(740,480,.9)+pens(830,480,.9)
def s_games():
    o=wall('#7f8f93','#a07a56',470)+window(60,60,180,170,'#3f5160',houses(60,230,((80,80),(120,120)),(SLATE,INK)),GOLD)+frame(300,80,90,70,1)+rug(430,560,360,34,MOSS)
    game=rect(0,0,230,140,'#8fb0b5')+rect(0,104,230,36,MOSS)+''.join(rect(a,b,34,12,COPPER) for a,b in((40,74),(74,74),(150,52)))+robot(100,104,.36,BRICK)+''.join(oval(a,b,6,None,GOLD) for a,b in((56,58),(90,58),(166,36)))+word(196,22,'120',18,CHALK)
    o+=rect(590,330,290,150,DARKWOOD)+rect(600,342,130,126,mix(DARKWOOD,.3))+rect(740,342,130,126,mix(DARKWOOD,.3))+tv(735,326,230,140,game)
    pad=lambda x,y,s:at(x+16,y-4,1,rect(-26,-12,52,22,INK,10)+oval(-14,-2,4,None,CHALK)+oval(14,-4,3,None,RED)+oval(20,2,3,None,GOLD))
    o+=sofa(250,490,360,NAVY,1.1,(COPPER,SAND))+who('ali',330,440,1.02,d=.8,mood='laugh',L=(330,398),R=(362,398),sit='right',ri=lambda x,y,s:pad(x-32,y-4,1.25))+who('max',180,436,1.04,d=.7,mood='wow',L=(190,396),R=(222,396),sit='right',ri=lambda x,y,s:pad(x-32,y-4,1.25))
    return o+at(560,588,1.05,oval(0,1,26,4,'#15181a',.2)+line(INK,6,(-16,-6),(-22,2))+line(INK,6,(16,-6),(22,2))+oval(-17,-54,11,8,BRICK)+oval(17,-54,11,8,BRICK)+clock(0,-28,24))+at(700,592,1,books(0,0,1.1))+cup(770,592,.9)
def s_seaside():
    left=sky(sun=(110,80,34),clouds=((300,90,.8),))+sea(280,130)+rect(0,404,900,200,'#dcc79a')+parasol(120,520,1.35)+at(140,560,1,poly(TEAL,(-90,0),(110,0),(80,-34),(-70,-34)))+who('paul',300,430,1.02,d=-.3,mood='laugh',L=(240,300),R=(350,420),top=GOLD,short=True,legs=NAVY)+sand(210,590,1.1)+beachball(390,560,24)
    right=sky(sun=None,clouds=((620,70,.9),(800,120,.7)))+mountains(360,270)+rect(0,356,900,250,'#8f9a6c')+pine(530,410,1.1)+pine(860,420,1.3)+path('M640 360 L700 360 L780 600 H560Z','#c6b591')+who('lena',690,420,1.02,d=-.4,mood='smile',L=(640,420),R=(760,392),more='straps',top=BRICK,kind='jacket',pattern='',hr='fist',ri=lambda x,y,s:line(WOOD,7,(x,y-26),(x+10,y+180)))+signpost(830,590,('Hütte','Gipfel'),NAVY,170,110)
    return split(left,right)
def s_rent():
    o=sky(sun=(560,60,26),clouds=((640,120,.7),(820,70,.8)))+townhouses(400,seed=3)+rect(0,400,900,200,'#a49d8e')+''.join(rect(0,y,900,2,mix('#a49d8e',.16)) for y in range(432,600,34))
    o+=rect(80,60,420,350,'#c9b48c')+rect(66,48,448,18,mix('#c9b48c',.35))+''.join(window(x,y,74,84,curtain=c) for x,y,c in((112,92,BRICK),(252,92,None),(392,92,TEAL),(112,232,None),(392,232,GOLD)))+rect(238,256,104,154,DARKWOOD)+rect(248,268,84,142,TEAL)+rect(262,284,56,50,'#a9c0c7',2)+oval(320,346,5,None,GOLD)
    o+=at(560,250,1,line(DARKWOOD,8,(-60,0),(-60,330))+line(DARKWOOD,8,(60,0),(60,330))+rect(-90,-90,180,62,NAVY,4)+word(0,-48,'Zu vermieten',25)+rect(-90,-16,180,62,BRICK,4)+word(0,26,'Zu verkaufen',25))
    o+=who('emre',740,414,1.06,d=-.6,mood='smile',L=(690,350),R=(780,410),top=INK,kind='suit',hl='fist',li=inh(key,-24,0,1.3))
    return o+who('sara',300,424,1.02,d=.6,mood='laugh',L=(262,420),R=(352,330),hr='point')+who('jan',180,424,1.04,d=.6,mood='calm',L=(140,420),R=(220,420))
def s_neighbors():
    o=wall('#c9c1ae','#8f8674',470,'tiles')+door_(90,470,150,320,TEAL)+rect(104,166,122,300,'#d6c8a6')+rect(104,166,122,300,'#e8d9b0',0,.5)+door_(640,470,150,320,BRICK)+rect(360,120,170,130,CHALK,3)+word(445,150,'Hausordnung',22,NAVY)+''.join(line(STEEL,3,(378,170+i*16),(510-i%3*24,170+i*16)) for i in range(5))+pendant(445,70,GOLD,.8)
    o+=rect(600,300,16,22,GOLD,4)+oval(608,311,4,None,INK)+rect(272,300,16,22,GOLD,4)+oval(280,311,4,None,INK)+rect(116,476,120,18,MOSS,4)+rect(652,476,130,18,NAVY,4)
    o+=who('oma',170,430,1.02,d=.7,mood='laugh',L=(130,430),R=(230,300),hr='open')
    o+=who('kofi',420,424,1.08,d=-.7,mood='laugh',L=(364,368),R=(476,368),hl='fist',hr='fist',held=cake(420,376,.8,3))
    return o+who('nina',560,470,.9,d=-.7,mood='smile',L=(540,396),R=(600,440),hl='fist',li=lambda x,y,s:bouquet(x-6,y+14,.72))+plant(850,500,1)
def s_news():
    o=wall('#9fb0b2','#7f8a86',500,'carpet')+rect(40,60,820,230,'#a9c0c7')+clipped(rect(40,60,820,230,'#000'),sky(sun=(120,100,24),clouds=((620,100,.7),))+houses(40,290,((120,120),(150,170),(110,140),(170,190),(130,130),(150,160)),(SAND,STEEL,'#b98c66',GREY,SAND,STEEL)))+''.join(rect(x,56,12,240,CHALK) for x in(40,310,580,850))+rect(34,50,832,12,CHALK)+rect(34,290,832,14,CHALK)+rect(0,20,900,12,GOLD)
    seat=lambda x:rect(x-90,330,180,150,NAVY,16)+rect(x-90,330,180,16,lite(NAVY,.18),8)+rect(x-96,460,192,44,mix(NAVY,.2),8)+line(GREY,8,(x-60,504),(x-60,566))+line(GREY,8,(x+60,504),(x+60,566))
    o+=seat(220)+seat(660)+who('hans',220,440,1.08,d=.2,mood='calm',L=(170,372),R=(276,372),sit='front',hl='fist',hr='fist',held=at(222,352,1.5,newspaper_(0,0)))+who('mia',660,440,1.08,d=-.2,mood='smile',tilt=6,L=(620,440),R=(676,376),sit='front',hr='fist',ri=lambda x,y,s:phone(x,y-20,1.35))
    return o+line(DARKWOOD,5,(498,26),(498,118))+ring(498,130,13,5,DARKWOOD)+who('kofi',450,410,1.0,d=.5,mood='smile',L=(420,410),R=(500,34),hr='fist')+bag(780,520,.9)
def s_brands():
    o=wall('#d1c6b2','#8d7a63',480)+rect(50,60,360,10,GREY)+rect(490,60,370,10,GREY)
    hang=lambda x,c,k:at(x,84,1,path('M0 -14 q8 -10 0 -14',stroke=GREY,w=3)+line(GREY,4,(-30,8),(0,-10),(30,8))+path('M-34 6 L-14 -4 Q0 8 14 -4 L34 6 L52 40 L36 50 L32 128 H-32 L-36 50 L-52 40Z',c)+k)
    o+=hang(110,NAVY,word(0,70,'STAR',24))+hang(230,BRICK,word(0,70,'N1',34,CHALK))+hang(350,MOSS,'')+hang(550,STEEL,word(0,72,'STAR',24,NAVY))+hang(670,GOLD,'')+hang(790,PLUM,word(0,70,'N1',34))
    shoe=lambda x,y,c:at(x,y,1.2,path('M-34 0 V-26 Q-20 -30 -10 -22 Q8 -8 30 -10 Q38 -6 36 0Z',c)+rect(-36,-1,74,8,CHALK,4)+line(CHALK,3,(-8,-20),(-2,-26))+line(CHALK,3,(0,-15),(6,-21)))
    o+=rect(560,330,300,14,WOOD)+rect(560,430,300,14,WOOD)+rect(560,250,10,230,WOOD)+rect(850,250,10,230,WOOD)+shoe(620,322,BRICK)+shoe(720,322,NAVY)+shoe(810,322,MOSS)+shoe(640,422,GOLD)+shoe(780,422,STEEL)+rect(650,350,64,30,CHALK,3)+word(682,372,'189 €',20,BRICK)
    o+=who('eva',420,448,1.04,kind='hoodie',pattern='',top=TEAL,legs=NAVY,d=.6,mood='laugh',L=(370,440),R=(492,364),hr='open')+at(520,362,1.1,shoe(0,0,RED))
    return o+who('anna',240,424,1.08,d=.6,mood='wow',L=(200,410),R=(300,340),hr='fist',ri=lambda x,y,s:at(x+22,y+6,1,rect(-22,-6,48,58,CHALK,2)+word(2,34,'%',32,BRICK)))
def s_hospital():
    o=wall('#b9c7c4','#a8b0aa',470,'tiles')+window(60,60,190,180,view=tree(160,250,.9),curtain=CHALK)+rect(330,70,420,12,GREY)+rect(420,82,60,70,CHALK,2)+word(450,112,'Zimmer',15,NAVY)+word(450,138,'12',24,NAVY)+clock(660,140,30)
    o+=rect(300,430,470,60,CHALK,8)+rect(300,488,470,18,GREY,4)+line(GREY,9,(318,340),(318,570))+line(GREY,9,(756,300),(756,570))+rect(306,336,24,100,GREY,6)+rect(744,290,24,150,GREY,6)+oval(320,574,12,None,INK)+oval(754,574,12,None,INK)
    o+=poly(CHALK,(640,430),(746,430),(752,330),(700,326))+who('ben',668,430,1.0,d=-.6,mood='smile',top='#b4c6c9',kind='tee',short=True,L=(610,420),R=(700,424),sit='')
    o+=path('M318 432 Q330 398 420 402 Q560 392 640 408 L646 470 H318Z',NAVY)+line(GREY,5,(400,82),(400,330))+line(mix(CHALK,.15),46,(520,410),(400,350))+line(CHALK,42,(520,410),(400,350))+''.join(line(mix(CHALK,.16),2.4,(412+i*18,338+i*9),(404+i*18,374+i*9)) for i in range(6))+oval(384,342,13,17,SKIN['a'])+path('M376 330 L400 300 L426 356',stroke=GREY,w=5)
    o+=who('paul',150,420,1.06,d=.7,mood='laugh',L=(110,420),R=(220,350),hr='fist',ri=lambda x,y,s:at(x+10,y-2,1,rect(-24,-34,56,44,BRICK,3)+rect(-24,-34,8,44,mix(BRICK,.3))+rect(-8,-24,30,8,CHALK)))+who('zoe',836,420,1.0,d=-.7,mood='smile',L=(792,398),R=(866,420),hl='fist',li=inh(basket,0,34,.66,round_('#b5402f',-18,-8,13)+round_('#d08a35',4,-12,13)+round_('#8a9a4c',22,-8,12)))
    return o+line(GREY,7,(270,330),(236,580))+line(GREY,7,(286,332),(256,582))+line(BRICK,9,(260,328),(296,334))
def s_dinnerout():
    o=wall('#7d5a48','#5e4a3b',500)+panels(330,170,mix('#7d5a48',.2))+window(60,60,180,170,'#3f5160',houses(60,230,((80,90),(110,120)),(SLATE,INK)),BRICK)+shelf(660,60,190,2,9,66,(MOSS,'#4d5a3c',BRICK,SAND),False)+garland(270,40,640,40,9)+rect(360,90,180,70,CHALK,3)+word(450,120,'Deutschkurs',26,NAVY)+word(450,148,'B1 geschafft!',22,BRICK)
    o+=who('amina',130,440,1.0,d=.5,mood='laugh',L=(110,416),R=(180,400),sit='')+who('li',290,436,1.0,d=.3,mood='laugh',L=(262,410),R=(320,410),sit='')+who('ute',450,434,1.02,d=0,mood='smile',L=(420,410),R=(480,410),sit='',top=PLUM,kind='sweater')+who('kofi',610,436,1.02,d=-.3,mood='laugh',L=(576,410),R=(646,410),sit='')+who('lena',770,440,1.0,d=-.5,mood='laugh',L=(738,416),R=(806,416),sit='')
    o+=path('M50 420 H850 L872 540 Q450 568 28 540Z',CHALK)+path('M50 420 H850 L854 440 H46Z',lite(CHALK,.4))+''.join(path(f'M{a} 440 q-4 50 {b} 104',stroke=mix(CHALK,.13),w=2.4) for a,b in((120,-14),(260,-6),(450,0),(640,6),(780,14)))
    return o+plate(150,428,1,salad())+plate(300,428,1.05,pasta())+pizza(450,432,1)+plate(610,428,1.05,steak())+plate(760,428,1,pasta())+glass(224,426,.9)+glass(380,428,.9,BRICK)+glass(530,428,.9)+glass(690,428,.9,BRICK)+bread(850,424,.4)
def s_xmodel():
    o=exam_room()
    o+=who('ute',330,440,1.0,d=.5,mood='smile',L=(300,430),R=(370,430),sit='',extra='glasses')+who('hans',470,440,1.0,d=-.1,mood='smile',L=(440,430),R=(505,430),sit='',top=STEEL,kind='shirt')
    o+=desk(400,560,330,130)+paper(330,434,1.1,-4)+paper(470,434,1.1,3)+pens(400,434,.8)
    o+=who('emre',120,450,1.12,d=.7,mood='talk',L=(90,440),R=(196,350),hr='open')+who('anna',720,450,1.12,d=-.7,mood='laugh',L=(660,380),R=(760,446),hl='open')
    return o+speech(236,196,224,60,BRICK,True,word(236,175,'Wie wäre es mit …?',22))+speech(610,200,130,56,TEAL,False,word(610,180,'Gute Idee!',22))
if __name__=='__main__':
    out=Path('study/scenes');out.mkdir(exist_ok=True)
    ids=[l.split('|')[0].strip() for l in Path('study/covers.txt').read_text().splitlines() if l.strip()]
    ids+=['x'+k for k in 'main stories scores phrases level dont topics plan me blitz hard ears which land scale thanks model'.split()]
    photos='shop boxes home rail cycle out course fruit'.split();have=[k for k in ids if 's_'+k in globals()]
    todo=sys.argv[1:] or have
    for k in todo:count[0]=0;(out/(k+'.svg')).write_text(picture(globals()['s_'+k]()))
    f=list(out.glob('*.svg'));print(len(todo),'drawn,',len(f),'pictures',sum(x.stat().st_size for x in f)//1024,'KB; missing:',*[k for k in ids if k not in have and k not in photos])
