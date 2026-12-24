from pathlib import Path
import base64,hashlib,json,runpy,re
d=runpy.run_path("src/lessons.py")
def uri(path,typ):
    return "data:"+typ+";base64,"+base64.b64encode(Path(path).read_bytes()).decode()
all_topics=[]
slides={}
for ln in Path("study/speeches.txt").read_text().strip().splitlines():
    k,*fields=ln.split('|');assert len(fields)==7;slides[k]=fields
m=['Скажи главное','Объясни почему','Приведи пример','Покажи другую сторону','Верни вопрос']
p=['Начало и план','Мой опыт','Как у нас в стране','Плюсы, минусы и мнение','Вывод и благодарность']
tips=['Объяви тему и подскажи слушателям, в каком порядке пойдёт рассказ. Слова zuerst, dann и zum Schluss помогают держать план.',
'Приведи случай из жизни. Если опыта нет, скажи Das habe ich selbst noch nicht erlebt и расскажи о знакомом примере.',
'Можно ограничиться своим городом, семьёй или кругом знакомых. Приведи один наблюдаемый пример.',
'Назови плюс и сложность, затем скажи, что важнее для тебя. Связки aber, allerdings и deshalb показывают ход мысли.',
'Закончить можно одним выводом и благодарностью. Новые аргументы здесь не нужны.']
translations=dict(l.split('|') for l in Path('study/translations.txt').read_text().strip().splitlines())
def firsttext(de):
    ru=translations[de].rstrip('?')
    return ('Guten Tag. Heute spreche ich über das Thema „'+de+'“. Zuerst erzähle ich von meinen Erfahrungen. Dann beschreibe ich die Situation in meinem Heimatland. Danach nenne ich einige Vor- und Nachteile und sage, was ich selbst darüber denke.',
        'Добрый день. Сегодня я расскажу на тему «'+ru+'». Сначала я поделюсь своим опытом. Затем опишу ситуацию в моей стране. После этого назову несколько плюсов и минусов и скажу, что сам об этом думаю.')
for section in Path('study/topics.txt').read_text().strip().split('@')[1:]:
    rows=[l.split('|') for l in section.strip().splitlines() if l.strip()]
    k,t,de,q,r,art=rows[0]; main=k in slides
    assert len(rows)==11 and all(len(l)==3 for l in rows[1:8]) and all(len(l)==5 for l in rows[8:]),(k,len(rows),list(map(len,rows)))
    a=dict(id=k,t=t,de=de,art=art,type='talk' if main else 'life',q=q,r=r,c=[],a=[],slides=[])
    for i,(g,u,h) in enumerate(rows[1:6]):
        title=m[i]
        if k in ('settle','papers','roots'):
            title={'roots':['Ответь прямо','Добавь воспоминание','Приведи пример','Перейди к настоящему','Спроси собеседника'],
            'papers':['Назови источник','Объясни интерес','Скажи, что сделал','Уточни, в чём не уверен','Переспроси при необходимости'],
            'settle':['Назови причину','Объясни её','Приведи пример','Расскажи о подготовке','Уточни при необходимости']}[k][i]
        a['c'].append([title,g,u,h])
    a['alt']=['Другой вариант']+rows[6]
    for n,(question,ru,eg,translation,why) in enumerate(rows[8:]):a['a'].append(['Продолжение '+str(n+1),eg,translation,why,question,ru])
    if main:
        rt,pros,pror,finish,finishr,fb,fbr=slides[k]
        first,firstr=firsttext(de)
        exp=[1,2,3]
        content=[(first,firstr),(' '.join(rows[j][0] for j in exp),' '.join(rows[j][1] for j in exp)),rows[7][:2],(pros,pror),(finish+' Damit bin ich am Ende meiner Präsentation. Vielen Dank fürs Zuhören!',finishr+' На этом моя презентация окончена. Большое спасибо за внимание!')]
        a['slides']=[[p[i],g,u,tips[i]] for i,(g,u) in enumerate(content)]
        a['fb']=['Отзыв и вопрос партнёру',fb,fbr,'Вспомни одну конкретную деталь из чужого выступления. Скажи, что тебя заинтересовало, и спроси о том, чего ещё не услышал.']
    else:
        a['extra']=['Ещё одна деталь']+rows[7]
    all_topics.append(a)
by_id={a['id']:a for a in all_topics}
lesson_titles={'about':'Как представиться','about2':'Распорядок дня','meet':'Знакомство на «ты»','meet2':'Знакомство на «вы»','first':'План презентации','help':'Если растерялся'}
klabels={'plan':['Предложение','Уточнение','Поиск решения','Договорённость'],'guide':p,'photo':['Что видно на фото','Переход к своему опыту'],'discuss':['Перескажи мысль','Дай своё мнение'],'self':['Коротко о себе','Добавь деталь','Расскажи о случае'],'meet':['Представься','Поддержи тему','Спроси в ответ']}
titles={'help':['Не расслышал время','Забыл слово','Партнёр против','Партнёр не решает'],'trip':['Перенеси встречу','Сравни транспорт','Уточни время и место','Подведи итог'],'picnic':['Предложи место','Раздели задачи','Если будет дождь','Как всех предупредить'],'move':['Согласуй время','Подумай о транспорте','Предложи помощь','Подведи итог'],'gift':['Предложи подарок','Если слишком дорого','Распредели задачи','Выбери момент'],'study':['Назови дни','Подбери место','Объясни цель','Договорись о подготовке'],'visit':['Узнай удобное время','Предложи покупки','Раздели помощь','Помоги на неделе']}
for s in d['scenes']:
    k=s['kind'];key=s['id']
    if k in ('talk','feedback'):continue
    if k=='life':
        to=by_id[{'family':'roots','archive':'papers','moveDE':'settle'}[key]]
        for x in s['cards']:
            if not any(x['q']==c[4] for c in to['a']):to['a'].append(['Ещё один вопрос',x['ex'],x['tr'],x['why'],x['q'],x['ru']])
        continue
    type={'self':'self','meet':'self','guide':'guide','rescue':'guide','discuss':'discuss'}.get(k,k)
    label=lesson_titles.get(key,s['title'])
    a=dict(id=key,t=label,de=s['de'],art={'plan':'train','self':'person','guide':'book','photo':'photo','discuss':'chat'}[type],type=type,goal=s['goal'].replace(' Открой фото касанием.',''),c=[],a=[],slides=[])
    if 'pic' in s:a['pic']=uri('src/www/photos/'+str(s['pic'])+'.jpg','image/jpeg')
    for i,x in enumerate(s['cards']):
        title=titles.get(key,klabels.get(k,[]))
        label=title[i] if i<len(title) else "Ситуация "+str(i+1)
        a['c'].append([label,x['ex'],x['tr'],x.get('why') or x['idea'],x['q'],x['ru']]+x.get('simple',[]))
    all_topics.append(a)
def sections(name):
    for part in Path('study/'+name+'.txt').read_text().strip().split('@')[1:]:
        yield [l.split('|') for l in part.strip().splitlines()]
def six(row):
    title,q,qr,g,u,why=row
    return [title,g,u,why,q,qr]
for rows in sections('short'):
    (k,t,de,q,r,art),exp,home_country,view,finish,*asked=rows
    assert len(asked)==3 and len(finish)==2,k
    first=firsttext(de)
    c=[[title]+row for title,row in zip(('Расскажи о себе','Как у нас в стране','Плюс, минус и мнение'),(exp,home_country,view))]
    end=(finish[0]+' Damit bin ich am Ende meiner Präsentation. Vielen Dank fürs Zuhören!',finish[1]+' На этом моя презентация окончена. Большое спасибо за внимание!')
    all_topics.append(dict(id=k,t=t,de=de,art=art,type='talk',q=q,r=r,short=1,c=c,
        a=[['Продолжение '+str(n+1),g,u,why,question,ru] for n,(question,ru,g,u,why) in enumerate(asked)],
        slides=[[p[i],g,u,tips[i]] for i,(g,u) in enumerate([first,exp[:2],home_country[:2],view[:2],end])],
        path=[['c.0',q,r],['a.0'],['a.1'],['a.2']]))
for rows in sections('plans'):
    (k,t,de),*body=rows
    assert len(body)==7,k
    all_topics.append(dict(id=k,t=t,de=de,art='train',type='plan',c=[six(x) for x in body[:4]],a=[six(x) for x in body[4:]],slides=[]))
for rows in sections('scenes'):
    (k,t,scene,goal),look,own,*asked=rows
    assert len(asked)==3,k
    c=[[title,g,u,why,q,ru] for title,(g,u,why),(q,ru) in zip(klabels['photo'],(look,own),(('Was sehen Sie auf dem Bild?','Что вы видите на картинке?'),('Welche Erfahrungen haben Sie damit?','Какой у вас опыт в этой теме?')))]
    all_topics.append(dict(id=k,t=t,de='Beschreiben Sie das Bild. Berichten Sie anschließend von Ihren Erfahrungen.',goal=goal,scene=scene,art='photo',type='photo',c=c,a=[['Продолжение '+str(n+1),g,u,why,q,ru] for n,(q,ru,g,u,why) in enumerate(asked)],slides=[]))
for rows in sections('pairs'):
    (k,t,de,name,card),*turns=rows
    assert len(turns)==5 and all(len(x)==5 for x in turns),k
    turns=[[title,g,u,why,q,ru] for title,(q,ru,g,u,why) in zip(('Перескажи свой текст','Скажи своё мнение','Ответь на возражение','Расскажи о себе и спроси','Придите к общему выводу'),turns)]
    all_topics.append(dict(id=k,t=t,de=de+' · '+name+' — «'+card+'»',goal='У каждого свой текст на одну тему. Перескажи его, выслушай партнёра, потом обсудите тему и придите к выводу.',art='chat',type='discuss',c=turns[:2],a=turns[2:],slides=[],path=[['c.0'],['c.1'],['a.0'],['a.1'],['a.2']]))
for rows in sections('guides'):
    (k,t,goal),*body=rows
    all_topics.append(dict(id=k,t=t,de=t,goal=goal,art=dict(unknown='bulb',together='chat').get(k,'stat'),type='guide',c=body,a=[],slides=[]))
by_id={a['id']:a for a in all_topics}
# Exam reports. One report counts once per topic, whatever number of people it retells.
reports=[l.split('|') for l in Path('study/reports.txt').read_text().strip().splitlines()]
sources={k:[t,u] for k,t,u in (l.split('|') for l in Path('study/sources.txt').read_text().strip().splitlines())}
for x in reports:
    assert len(x)==8 and x[6] in sources,x
    x[4:6]=[[k for k in v.split(',') if k] for v in x[4:6]]
    for k in set(x[4]+x[5]):by_id[k]['n']=by_id[k].get('n',0)+1
better=[]
for k,*row in (l.split('|') for l in Path('study/better.txt').read_text().strip().splitlines()):
    assert len(row)==4,row
    if k=='*':better.append(row)
    else:by_id[k]['better']=row
for section in Path('study/continue.txt').read_text().strip().split('@')[1:]:
    key,*rows=section.strip().splitlines()
    a=by_id[key]
    assert len(rows)==3 and not a['a'],key
    for row in rows:
        title,de,ru,eg,translation,why=row.split('|')
        a['a'].append([title,eg,translation,why,de,ru])
for a in all_topics:
    assert a['type']=='guide' or len(a['a'])>=3
    for x in a['c']+a['a']+a['slides']:
        for j,s in enumerate(x):
            x[j]=re.sub(r'\bAlex\b','Alexander',re.sub(r'\bАлекс\b','Александр',s)).replace('В прошлые выходные я ездил с друзьями','В прошлые выходные я ездила с друзьями').replace('in Riga geboren','in Kasachstan geboren').replace('Родился в Риге','Родился в Казахстане')
# Dialogue turns point to the lesson cards, so translations and explanations stay in sync.
for ln in Path("study/bridges.txt").read_text().strip().splitlines():
    key,q1,r1,q2,r2,q3,r3,choice=ln.split('|')
    a=by_id[key]
    a['path']=[['c.0',a['q'],a['r']],['c.1',q1,r1],['c.2',q2,r2]]
    if q3:a['path'].append(['c.3',q3,r3])
    a['path'].append(['a.'+choice])
for a in all_topics:
    if 'path' in a or not a['a']:continue
    a['path']=[['c.'+str(i)] for i in range(len(a['c']))]
    k=a['id']
    if a['type']=='photo':
        a['path'].insert(1,['a.0'])
        a['path'].append(['a.1'])
    elif a['type']=='plan':
        a['path'].append(['a.'+dict(trip='1',study='1').get(k,'2' if k in ('picnic','move','gift','visit') else '0')])
    elif a['type']=='discuss':
        a['path'].append(['a.0'])
    elif k=='about':a['path'].append(['a.2'])
    elif k=='about2':a['path'].append(['a.2'])
    elif k=='meet':
        a['path'].append(['a.0','Ich mache am Wochenende auch gern Fotos. Was fotografierst du am liebsten?','Мне по выходным тоже нравится фотографировать. Что ты больше всего любишь снимать?'])
    elif k=='meet2':
        a['path'].append(['a.0','Ich suche oft das Gespräch mit Kollegen. Seit wann lernen Sie Deutsch?','Я часто стараюсь поговорить с коллегами. С каких пор вы учите немецкий?'])
for a in all_topics:
    for card in a.get("path",[]):
        k,n=card[0].split('.')
        x=a[k][int(n)]
        assert len(card)==3 or len(x)>=6
assert len(all_topics)==len(set(a['id'] for a in all_topics))
phrases=[]
for l in Path('study/phrases.txt').read_text().splitlines():
    if not l.strip():continue
    if l.startswith('@'):g=l[1:];continue
    f=l.split('|');assert len(f)==5
    phrases.append([g]+f)
puzzles=[l.split('|') for l in Path('study/order.txt').read_text().strip().splitlines()]
assert len(puzzles)==len(phrases)
for row,parts in zip(phrases,puzzles):
    assert ' '.join(parts)==row[5].split('~')[0],row
    row.append(parts)
for a,b,c in d['sos']:phrases.append(['Если растерялся',b,a,c,'Используй, когда нужно выиграть время или уточнить смысл.',''])
def slug(n):return n.lower().replace(' ','-')
def rows(name):return [l.split('|') for l in Path('study/'+name+'.txt').read_text().strip().splitlines()]
rules=[[slug(k),'|'.join(words),int(p)] for k,*words,p in rows('pictures')]
covers={k:[slug(x) for x in v] for k,*v in rows('covers')}
# Points of a planning card, as on the real exam sheet
for k,*items in rows('points'):by_id[k]['notes']=[x.rsplit(':',1) for x in items]
assert all(len(a.get('notes',[]))==4 for a in all_topics if a['type']=='plan')
# Simple question and answer to every question of a topic, in the order of lines() in talk.js
for k,*body in ((p[0][0],*p[1:]) for p in sections('simple')):
    assert all(len(x)==4 for x in body),k
    by_id[k]['easy']=body
assert all('easy' in a for a in all_topics if a['type']!='guide')
bank=[[*p[0],p[1:]] for p in sections('bank')]
# Dictionary: [German with article and second form, Russian, pattern of its forms]
words=[]
for part in re.split(r'^@\w+\n',Path('study/words.txt').read_text(),flags=re.M)[1:]:
    for l in part.strip().splitlines():
        f=l.split('|')
        if len(f)==4 and f[1] in ('der','die','das'):
            w,g,many,ru=f
            forms=[re.escape(w)+'(?:e?s|e?n)?']+([re.escape(many)+'n?'] if many else [])
            words.append([g+' '+w+(', die '+many if many else ''),ru,'|'.join(forms)])
        elif len(f)>=4:words.append([f[0]+', '+f[1],f[2],'|'.join(f[3:])])
        else:
            assert len(f)==2,f
            words.append([f[0],f[1],f[0]+'(?:e[nrsm]?)?'])
assert len(words)==len({w[0] for w in words})
# All other words of the levels A1-B1 by theme: [title, picture, [[German, Russian, example, Russian]]]
vocab=[[*p[0],p[1:]] for p in sections('vocabulary')]
assert all(len(w)==4 for p in vocab for w in p[2])
deck=[w[0] for w in words]+[w[0] for p in vocab for w in p[2]]
assert len(deck)==len(set(deck)),[w for w in deck if deck.count(w)>1]
signs={f.stem for f in Path('study/signs').glob('*.svg')}
assert not [x for x in re.findall(r"[\w-]+(?=[ '])",re.search(r'guidePics=\{(.*?)\};',Path('study/app.js').read_text(),re.S)[1]) if x not in signs]
assert not [x for x in [r[0] for r in rules]+sum(covers.values(),[])+[slug(x[0]) for x in rows('ui')] if x not in signs]
assert set(covers)==set(by_id),set(covers)^set(by_id)
for a in all_topics:a.pop('scene',None)
# Experience of those who took the exam
xp={'exams':{}}
for part in Path('study/experience.txt').read_text().strip().split('@')[1:]:
    top,*body=part.strip().split('\n');top=top.split('|');body=[l.split('|') for l in body]
    if len(top)>1:
        e=xp['exams'][top[0]]={'title':top[1]}
        for k,*v in body:e.setdefault(k,[]).append(v)
        assert sum(int(p[1]) for p in e['part'])==int(top[2].split()[-1]),top
    else:xp[top[0]]=body
xp['sources']=dict(xp['sources'])
assert all(len(x)==8 and x[1] in xp['exams'] and x[3] in('ok','no','wait') and x[6] in xp['sources'] for x in xp['stories'])
assert not [k for x in [*(s[7] for s in xp['stories']),*(t[2] for t in xp['topics']),*(t[1] for t in xp['ideas'])] for k in x.split() if k not in by_id]
# Exercises: about yourself, sounds, a difficult partner
training=dict(me=[],follow=[],sound=[],hard=[])
for part in Path('study/training.txt').read_text().strip().split('@')[1:]:
    (kind,*top),*body=[l.split('|') for l in part.strip().split('\n')]
    if kind=='follow':training[kind]=body
    else:training[kind].append(top+[body])
    n=dict(me=2,follow=4,sound=4,hard=6)[kind]
    # A last column k or d marks what fits only before or after moving to Germany
    assert len(top)==dict(me=3,follow=0,sound=4,hard=5)[kind] and all(len(x)==n or len(x)==n+1 and x[n] in ('k','d') for x in body),part[:200]
assert not [x for x in [m[2] for m in training['me']]+[h[3] for h in training['hard']] if x not in signs]
# A whole exam to listen to: [title, about, sign, topic to practise, [[who, German, Russian] or ['+', why it is good]]]
model=[]
for part in Path('study/model.txt').read_text().strip().split('@')[1:]:
    top,*body=[l.split('|') for l in part.strip().split('\n')]
    assert len(top)==4 and top[2] in signs and (not top[3] or top[3] in by_id) and all(len(x)==(2 if x[0]=='+' else 3) and x[0] in 'eat+' for x in body),part[:200]
    model.append(top+[body])
# The drawing of every topic as a ready picture
pics={f.stem:base64.b64encode(f.read_bytes()).decode() for f in sorted(Path('study/shots').glob('*.webp'))}
drawings=''.join(f'{f.stem} {hashlib.sha1(f.read_bytes()).hexdigest()[:12]}\n' for f in sorted(Path('study/scenes').glob('*.svg')))
assert Path('study/shots/list.txt').read_text()==drawings and drawings.count('\n')==len(pics),'A drawing changed: run python3 tools/shots.py'
assert not [a['id'] for a in all_topics if 'pic' not in a and a['id'] not in pics]
def build():
    css=Path('study/style.css').read_text().replace('HEAD_DATA',uri('src/www/head.woff','font/woff')).replace('TEXT_DATA',uri('src/www/text.woff','font/woff'))
    html=Path('study/page.html').read_text().replace('/*STYLES*/',css+''.join('.a-'+k+'{--i:url('+uri('study/signs/'+k+'.svg','image/svg+xml')+')}\n' for k in sorted(signs)))
    for name,obj in [('THEMES',all_topics),('PHRASES',phrases),('REPORTS',reports),('SOURCES',sources),('BETTER',better),('TRANSLATIONS',translations),('RULES',rules),('COVERS',covers),('WORDS',words),('BANK',bank),('VOCAB',vocab),('XP',xp),('TRAINING',training),('MODEL',model),('PICS',pics)]:
        html=html.replace('/*'+name+'*/',json.dumps(obj,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
    html=html.replace("</body>",'<template id="licences">'+Path("src/www/OFL.txt").read_text().replace("&","&amp;").replace("<","&lt;")+'\n'+Path('src/notices/Info.txt').read_text().split('Sofia Sans')[-1]+'</template></body>')
    html=html.replace('/*TEXT*/',Path('study/text.js').read_text()).replace('/*TALK*/',Path('study/talk.js').read_text()).replace('/*GRAMMAR*/',Path('study/grammar.js').read_text())
    html=html.replace('/*CODE*/',Path('study/app.js').read_text())
    assert 'виктор' not in html.lower()
    Path('final').mkdir(exist_ok=True)
    Path('final/B1-Themen.html').write_text(html)
    print('Topics',len(all_topics),'blocks',sum(len(t['c']) for t in all_topics),'questions',sum(len(t['a']) for t in all_topics),'phrases',len(phrases),'slides',len(slides))
    print('DE example word counts:',[sum(len(c[1].split()) for c in t['slides']) for t in all_topics if t['slides']])
if __name__=='__main__':build()

