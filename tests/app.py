"""Every screen of every topic in a phone-sized browser, the voice bridge and the finished APK."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json,re,subprocess,zipfile
speech=json.loads(Path('build/speech.json').read_text())
page_file=Path('final/B1-Themen.html')
apk=Path('final/B1-Themen.apk')
if apk.exists():
    with zipfile.ZipFile(apk) as z:
        assert z.testzip() is None and z.read('assets/reader.html')==page_file.read_bytes()
        clips={i.filename[13:-4]:i for i in z.infolist() if i.filename.startswith('assets/voice/')}
        assert set(clips)==set(speech) and all(i.compress_type==0 and i.file_size>1000 for i in clips.values())
    info=subprocess.run(['local/android-15/aapt2','dump','badging',str(apk)],capture_output=True,text=True,check=True).stdout
    assert 'uses-permission' not in info
    print('APK',apk.stat().st_size,'recordings',len(clips),'no permissions',flush=True)
else:print('No APK, checking the page only')
local=Path('local/headless')
# Stands in for the Android side: remembers what was asked and answers like MediaPlayer
bridge="""window.calls=[];window.box=%s;window.Reader={read:()=>window.box,persist:s=>{window.box=s},theme(){},hush(){calls.push('hush')},say(c,slow,t){calls.push([c,slow,t])}}"""
check="""()=>{const h=document.querySelector('#root').textContent,bad=[];
 if(/undefined|NaN|\\[object/.test(h+document.querySelector('#bottom').textContent))bad.push('text');
 if(document.documentElement.scrollWidth>innerWidth+1)bad.push('wide');
 for(const b of document.querySelectorAll('button')){const r=b.getBoundingClientRect();if(r.width&&(r.height<44||r.right>innerWidth+1))bad.push('button '+b.textContent.slice(0,20)+' '+r.height)}
 for(const d of document.querySelectorAll('.de')){const n=d.nextElementSibling,r=n&&(n.matches('.ru')?n:n.matches('details')&&n.querySelector('.ru'));if(!r||r.textContent.trim().length<3)bad.push('no translation: '+d.textContent.slice(0,40))}
 for(const s of document.querySelectorAll('.s'))seen.add(clip(s.textContent)+'|'+voiced(s.textContent));
 return bad}"""
with sync_playwright() as pw:
    b=pw.chromium.launch(executable_path=str(local) if local.exists() else None,args=['--no-sandbox'])
    def start(state={},w=393):
        p=b.new_page(viewport={'width':w,'height':800},is_mobile=True,has_touch=True)
        p.on('pageerror',lambda e:errors.append(str(e)));p.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
        p.add_init_script(bridge%json.dumps(json.dumps(state)));p.goto(page_file.absolute().as_uri());p.evaluate('window.seen=new Set()');return p
    errors=[]
    # 1. All screens
    views=0
    for w,size in ((320,20),(360,17),(412,17)):
        p=start({'scale':size},w)
        shots=["home()","open_('themes')","open_('pairStart')","open_('phrases')","open_('mistakes')","open_('reports')","open_('settings')","open_('about')","startExam()"]
        shots+=["open_('group',{g:'%s'})"%g for g in p.evaluate('groups.map(g=>g[0])')]
        shots+=["open_('phraseList',{g:%s})"%json.dumps(g,ensure_ascii=False) for g in p.evaluate('[...new Set(phrases.map(p=>p[0]))]')]
        shots+=["open_('guide',{k:'%s'})"%k for k in p.evaluate("themes.filter(t=>t.type==='guide').map(t=>t.id)")]
        for js in shots:
            p.evaluate(js);bad=p.evaluate(check);assert not bad,(w,js,bad);views+=1
        n=p.evaluate("()=>{const check=%s,bad=[];let n=0;const see=k=>{n++;const x=check();if(x.length)bad.push([k,view.page,view.i,x])};"%check+"""
          for(const t of ranked){home();openTheme(t.id);see(t.id);
           for(const [s] of steps(t)){home();openTheme(t.id);openStep(s);
            if(s==='speech')see(t.id);
            else if(s==='pair')for(let i=0;i<=10;i++){swap({i});see(t.id)}
            else for(let i=0;i<lines(t).length;i++){swap({i,show:s==='try'});see(t.id);if(s==='try'){swap({show:false});see(t.id)}}}}
          for(const f of ['goethe','telc','dtz'])for(let j=0;j<12;j++){home();startExam();drawTicket(f);while(ex.i<ex.steps.length){see(f);examNext()}see(f)}
          return [n,bad]}""")
        assert not n[1],(w,n[1][:5]);views+=n[0]
        said=dict(x.split('|',1) for x in p.evaluate('[...seen]'))
        missing=[v for k,v in said.items() if v and speech.get(k)!=v]
        assert not missing,missing[:10]
        print(w,size,'screens',n[0]+len(shots),'different sentences on screen',len(said),flush=True)
        p.close()
    # 2. A learner's way through one topic, touching only the big buttons
    p=start();big='#bottom .main'
    p.click('.hero .main');assert p.inner_text('h1')=='Детский сад или дом'
    p.click(big);n=p.evaluate("lines(by.kita).length")
    for i in range(n):assert f'{i+1} из {n}' in p.inner_text('.count');p.click(big)
    assert p.locator('.row.ok').count()==1 and 'Ответь сам' in p.inner_text(big);p.click(big)
    for i in range(n):
        if p.locator('.wait').count():assert not p.locator('.answer').count();p.click(big)
        assert p.locator('.answer').count()==1;p.click(big)
    p.click(big);assert p.inner_text('h1')=='Доклад';p.click(big)
    assert 'Следующая тема' in p.inner_text(big) and p.evaluate("JSON.parse(box).done.kita===1")
    p.click(big);assert p.inner_text('h1')!='Детский сад или дом'
    assert p.evaluate("back()&&view.page==='home'") and p.evaluate('back()')==False
    # 3. Voice: a tap plays one sentence, a button plays the block, a second tap stops it
    p.evaluate("home();openTheme('kita');openStep('speech')");p.evaluate('calls.length=0')
    assert p.locator('.hint').count()==1
    s=p.locator('.s').nth(1);text=s.inner_text();s.click();c=p.evaluate('calls.at(-1)')
    assert speech[c[0]]==text and c[1] is False and p.locator('.s.on').count()==1 and p.locator('.hint').count()==0
    p.evaluate('spoken(calls.at(-1)[2],true)');assert p.locator('.s.on').count()==0
    p.locator('.listen').first.click();total=p.locator('.s').count();heard=[]
    while p.locator('.s.on').count():
        assert 'Стоп' in p.locator('.listen').first.inner_text()
        c=p.evaluate('calls.at(-1)');heard.append(speech[c[0]]);assert p.locator('.s.on').inner_text()==heard[-1]
        p.evaluate('spoken(calls.at(-1)[2],true)')
    assert len(heard)==total>10 and 'Слушать весь доклад' in p.locator('.listen').first.inner_text()
    p.locator('.listen').nth(1).click();assert p.evaluate('calls.at(-1)[1]') is True
    p.locator('.listen').nth(1).click();assert p.evaluate("calls.at(-1)==='hush'") and not p.locator('.s.on').count()
    p.locator('.ear').first.click();old=p.evaluate('calls.at(-1)[2]');p.evaluate('back()')
    assert p.evaluate("calls.at(-1)==='hush'");k=p.evaluate('calls.length');p.evaluate(f'spoken({old},true)');assert p.evaluate('calls.length')==k
    p.locator('.ear').first.click();p.evaluate('spoken(calls.at(-1)[2],false)');assert 'Звук не включился' in p.inner_text('#toast')
    # The translation of a task is the task itself in Russian, not a hint (reported by the user on the birthday task)
    p.evaluate("home();startExam();drawTicket('goethe');ex.plan='party';render()");p.locator('.card.plain summary').click()
    assert p.inner_text('.card.plain .ru')=='Коллега отмечает день рождения, и вы организуете небольшой праздник. Обсудите место, время, еду и подарок.'
    pairs=p.evaluate("themes.filter(t=>t.type!=='guide'&&t.type!=='life').flatMap(t=>{const x=twoTexts(t);return (x?[x.title,x.text]:[t.de]).map(d=>[d,translations[d]])})")
    for d,r in pairs:
        assert r and (len(d)<45 or .6<len(r)/len(d)<1.5) and abs(p.evaluate('t=>sentences(t).length',d)-len(re.findall(r'[.?!](?= |$)',r) or [1]))==0,(d,r)
    # 4. Exam clock and draw
    p.evaluate("home();startExam();drawTicket('goethe')");p.click('#tick');p.wait_for_timeout(1300);assert 890<p.evaluate('ex.left')<900
    p.click('#tick');v=p.evaluate('ex.left');p.wait_for_timeout(700);assert p.evaluate('ex.left')==v
    p.locator('.pick').nth(1).click();assert p.evaluate('ex.pick===ex.pair[1]&&ex.pair[0]!==ex.pair[1]')
    p.click('#tick');p.evaluate('back()');assert p.evaluate('clock===null')
    drawn=p.evaluate("()=>{const c={};for(let i=0;i<20000;i++){const k=draw('talk');c[k]=(c[k]||0)+1}return [Object.keys(c).length,c.kita/c.cash]}")
    assert drawn[0]==40 and 5.3<drawn[1]<9,drawn
    # 5. Data of version 3.2 stays, own text is saved, settings work
    p=start({'done':{'lernen':1},'draft':{'kita':'Mein <b>Text</b>'},'scale':16,'stars':{'kita.c.0':1},'last':'lernen'})
    assert p.evaluate("isDone(by.lernen)&&st.scale===17") and 'Следующая тема' in p.inner_text('.hero')
    p.evaluate("openTheme('kita')");assert p.input_value('textarea')=='Mein <b>Text</b>'
    p.fill('textarea','Neu');assert p.evaluate("JSON.parse(box).draft.kita==='Neu'&&JSON.parse(box).stars['kita.c.0']===1")
    p.evaluate("home();open_('settings')")
    for x in ('Показывать перевод','Говорить медленнее','Тёмная тема'):p.get_by_text(x,exact=True).click()
    assert p.evaluate("!st.ru&&st.slow&&document.documentElement.classList.contains('night')")
    p.evaluate("home();openTheme('kita');openStep('learn')");assert not p.locator('.answer .ru').is_visible()
    p.locator('.answer summary').click();assert p.locator('.answer .ru').is_visible()
    assert not errors,errors
    print('Screens',views,'way through a topic, voice, exam, saved data: passed')
