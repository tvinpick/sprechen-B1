from pathlib import Path
from playwright.sync_api import sync_playwright
import tempfile,zipfile,sys,json,subprocess,re
root=Path('final')
page=root/'B1-Themen.html'
s=page.read_bytes()
assert 'виктор' not in s.decode().lower()
if (root/'B1-Themen.apk').exists() and (root/'B1-Themen-Plus.apk').exists():
    signatures=[]
    for plus in (False,True):
        apk=root/('B1-Themen'+('-Plus' if plus else '')+'.apk')
        with zipfile.ZipFile(apk) as z:
            assert not z.testzip()
            assert z.read("assets/reader.html")==s
            assert ('assets/model.zip' in z.namelist())==plus
            assert any(n.startswith('lib/') or n.endswith('.mp3') for n in z.namelist())==plus
            assert b'de/sprechzeit/b1/praxis/BookActivity' in z.read('classes.dex')
        badging=subprocess.check_output(['local/android-15/aapt','dump','badging',str(apk)],text=True)
        assert 'android.permission.INTERNET' not in badging
        assert 'de.sprechzeit.b1.praxis.BookActivity' in badging
        assert ('android.permission.RECORD_AUDIO' in badging)==plus
        assert plus or 'uses-permission:' not in badging
        sig=subprocess.check_output(['local/android-15/apksigner','verify','--print-certs',str(apk)],text=True)
        signatures.append(sig.split('SHA-256 digest: ')[1].splitlines()[0])
        print(apk,apk.stat().st_size, 'valid signature, embedded text identical. Permissions:',re.findall('uses-permission:.+',badging))
    assert signatures[0]==signatures[1]
else:
    print('No APK files in final, checking the HTML edition only')
with sync_playwright() as pw:
    path=Path('local/headless')
    b=pw.chromium.launch(executable_path=str(path.absolute()) if path.exists() else None,args=['--no-sandbox','--disable-gpu'])
    p=b.new_page(viewport={'width':393,'height':852},has_touch=True,is_mobile=True)
    p.context.set_offline(True)
    p.set_default_timeout(2600)
    errors=[]
    p.on("pageerror",lambda e: errors.append(str(e)))
    p.on("request",lambda r: errors.append('network access: '+r.url) if r.url.startswith("http") else None)
    p.on("console",lambda m: errors.append(m.text[:180]) if m.type=="error" else None)
    ev=p.evaluate
    def clk(s): p.get_by_text(s,exact=True).first.click()
    def snap(s):
        p.wait_for_timeout(185)
        p.screenshot(path='build/'+s+'.png')
    p.goto(page.absolute().as_uri())
    ev('document.fonts.ready')
    print(ev('[themes.length, themes.reduce((s,t)=>s+t.c.length,0), themes.reduce((s,t)=>s+t.a.length,0), phrases.length]'))
    assert ev('themes.length==97&&phrases.length===43&&themes.filter(t=>t.slides.length===5).length===40&&reports.length===28')
    assert 'Детский сад' in p.locator('.hero h1').inner_text()
    ev("st.last='lernen';render()")
    assert ev('!plusEdition() && !document.body.innerText.includes("Ещё тренировки")')
    clk('Диалог по ролям'); assert p.locator('.pair').count()==5
    snap('conversation')
    clk('Скрыть ответы');clk('Открыть ответ');assert ev("document.querySelector('.repl details').open")
    clk('Другие вопросы');assert ev("id==='lernen' && tab==='a'");assert ev("readerBack()")
    clk('+ Причина')
    assert "weil" in p.locator('#mini .chunk').inner_text()
    clk('+ Пример')
    assert 'Gestern' in p.locator('#mini .chunk').inner_text()
    clk('Почему так?');p.locator('role=dialog').wait_for()
    clk('На повтор');assert ev('due().length')==1
    clk('Продолжить разбор');p.get_by_label('Сохранить тему').click()
    assert ev("st.fav.lernen")
    clk('Вопросы');clk('Как ответить');clk('Подбери ответ по смыслу')
    ev("pick(order[qpos])")
    assert ev('picked!==null')
    clk('Следующий вопрос')
    ev("pick(order[qpos])");clk('Следующий вопрос');ev("pick(order[qpos])");clk('К результату')
    clk('Вернуться к теме');clk('Доклад');clk('Весь текст')
    assert p.locator('#pres .de').count()==5
    clk('По памяти');assert p.locator('#pres details').count()==5
    clk('Мой текст');clk('2. Мой опыт');clk('Вставить в конец')
    assert 'Abend' in p.locator('#draft').input_value()
    s='Mein Beispiel <div> Straße „ü“\n\n</textarea> & 2 < 3'
    p.locator('#draft').fill(s)
    clk('Прочитать мой текст');assert p.locator('.sample').inner_text()==s
    assert ev('readerBack()')
    p.reload();clk('Продолжить разбор');assert p.locator('#draft').input_value()==s
    clk('Отметить тему разобранной');clk('Сегодня')
    assert ev("count(st.done)===1 && st.fav.lernen && st.quizzes.lernen")
    assert 'Покупки' in p.locator('.hero h1').inner_text()
    clk('Пора повторить');clk('Показать пример');clk('Вспомнил');clk('Моя подготовка')
    assert ev('st.cards["lernen.c.2"].d-day()===1&&due().length===0')
    ev("st.cards['lernen.c.2'].d=day();startReview();rate(true)")
    assert ev('st.cards["lernen.c.2"].d-day()===3')
    ev("navigate('me');startReview(true);rate(false)")
    assert ev('st.cards["lernen.c.2"].d-day()===1')
    ev("navigate('list')")
    p.get_by_label('Поиск тем').fill('Архив')
    clk('Предки и архив');assert ev("id==='papers'");assert ev("readerBack() && query==='Архив'")
    clk('Фразы');p.get_by_label('Поиск фраз').fill('weil')
    assert ev("document.querySelectorAll('#examples article').length>0")
    p.get_by_label('Настройки чтения').click()
    clk('Крупный');clk('Тёмная тема');clk('Русский перевод');clk('Готово');p.reload()
    assert ev("st.scale===19 && st.night && !st.ru")
    print("Clicks, menus, search, draft escaping and persistence, SRS and quiz passed.",flush=True)
    ev("openTopic('shop','c')");p.get_by_label('Рассмотреть фото').click()
    p.locator('#overlay img').wait_for()
    assert ev("$('overlay').querySelector('img').naturalWidth>0")
    assert ev('readerBack()')
    issues=[]
    for w in [320,360,393,412]:
        p.set_viewport_size({'width':w,'height':785})
        ev("navigate('home');st.done={};st.last='lernen';render()")
        if w==320:snap('narrow')
        if w==393:snap('large')
        for size in (16,19):
            ev('st.scale='+str(size)+';st.ru='+('true' if size==16 else 'false')+';st.night='+('false' if size==16 else 'true')+';phraseQuery="";query="";filter="all";')
            res=ev("""()=>{let issues=[],checked=0;let test=()=>{
                render();checked++;let doc=document.documentElement;
                if(doc.scrollWidth>innerWidth+1)issues.push([page,id,tab,doc.scrollWidth,innerWidth]);
                let content=root.innerHTML;if(content.includes('undefined')||content.includes('[object Object]'))issues.push(['missing',page,id,tab]);
                if(page==='topic'&&document.querySelectorAll('.navtabs .on').length!=1)issues.push(['nav',id,tab]);
            };
            for(let key of ['home','list','me','bank','top','upgrade','duo']){page=key;test()}
            for(group=0;group<groups.length;group++){page='bank';test()}group=0;
            page='topic';for(let t of themes){id=t.id;
                for(let v of ['c',...(t.a.length?['a']:[]),...(t.slides.length?['slides']:[]),'draft']){tab=v;test()}
                if(t.pic&&t.pic.slice(0,20)!=='data:image/jpeg;base')issues.push(['photo',t.id])
            }return {checked,issues}}""")
            issues+=[(w,size,x) for x in res['issues']]
            print(w,size,res['checked'],'views',len(res['issues']),'issues',flush=True)
    print('Layout problems:',issues[:15],flush=True)
    assert ev("""()=>{let n=0;for(let t of themes){if(!t.a.length)continue;for(let hide of [true,false]){
         readTogether(t.id,hide);if(over.innerHTML.includes('undefined')||over.querySelectorAll('.pair').length<3)throw Error('Missing turn '+t.id);
         if(hide&&over.querySelectorAll('.repl>details').length!==t.path.length)throw Error('Dialogue visibility');
         closeSheet();n++
    }}return n}""")==184
    result=ev("""()=>{let n=0,all=0;st.ru=true;st.scale=16;for(let t of themes){
        if(!t.a.length)continue;
        page='topic';id=t.id;tab='a';render();startQuiz(id);
        for(let i=0;i<t.a.length;i++){
          let correct=order[qpos];let nodes=Array.from(document.querySelectorAll('.choice'));if(nodes.length!==3)throw Error('Missing answers '+id);
          let ok=nodes.find(b=>b.lastElementChild.textContent===t.a[correct][1]);if(!ok)throw Error('Bad answer set');
          let other=nodes.find(b=>b!==ok);(i===0?other:ok).click();
          if(!document.querySelector('#explanation')||!document.querySelector('.choice.good'))throw Error('Feedback absent');
          if(i===0&&!document.querySelector('.choice.bad'))throw Error('Incorrect answer unmarked');
          nextQuiz();n++;
        }if(answers.filter(Boolean).length!==t.a.length-1||!st.quizzes[t.id])throw Error('Score');back();all++;
      }return [n,all]}""")
    print('Question cards and tests', result)
    assert result==[283,92]
    assert ev('due().filter(k=>k.includes(".a.")).length')==92
    ev("navigate('bank');phraseQuery='';group=1;st.ru=true;render()")
    p.set_viewport_size({'width':393,'height':845})
    clk('Собрать пример');clk('Подсказка');snap('sentence')
    assert ev("puzzleIndex===4")
    p.locator('.puzzlePieces button').first.click()
    assert ev('''()=>{for(const n of puzzleIds){
        newPuzzle(n);document.querySelector('.puzzlePieces button[onclick="chooseBlock(1)"]').click();if(pickedParts.length)throw Error('wrong part counted');let size=pieces.length;
        for(let i=0;i<size;i++){document.querySelector('.puzzlePieces button[onclick="chooseBlock('+i+')"]').click();if(pickedParts.length!==i+1)throw Error('button');}
        if(!st.built[n]||!$('puzzle').innerText.includes('Фраза собрана'))throw Error('missing');
        if($('puzzle').querySelector('.de').textContent!==phrases[n][5].split('~')[0])throw Error('order');
    }closeSheet();return count(st.built)}''')==32
    # Exam ticket: every format, all steps, timer, checklist and result
    for f,n in (('goethe',4),('telc',4),('dtz',3)):
        for w in (320,393):
            p.set_viewport_size({'width':w,'height':785})
            ev('startTicket()');ev("drawTicket('"+f+"')")
            for i in range(n):
                assert ev('document.documentElement.scrollWidth<=innerWidth+1'),(f,i,w)
                assert 'undefined' not in p.locator('#root').inner_html(),(f,i)
                if ev("tk.steps[tk.i][0]!=='prep'"):
                    clk('Показать пример');assert p.locator('details .de').count()>0
                p.locator('.check').first.click();assert ev("tk.ok[tk.i+'.0']")
                ev('nextStep()')
            assert ' из ' in p.locator('.hero h1').inner_text() and ev('document.documentElement.scrollWidth<=innerWidth+1')
    ev("drawTicket('goethe')");assert ev('tk.pair[0]!==tk.pair[1]')
    p.locator('.choice').nth(1).click();assert ev('tk.pick===tk.pair[1]')
    p.locator('#play').click();p.wait_for_timeout(1300);assert ev('tk.left<900 && tk.left>890')
    p.locator('#play').click();v=ev('tk.left');p.wait_for_timeout(1200);assert ev('tk.left')==v
    p.locator('#play').click();ev('back()');assert ev('clock===null')
    drawn=ev("()=>{let c={};for(let i=0;i<20000;i++){let k=draw('talk');c[k]=(c[k]||0)+1}return [Object.keys(c).length,c.kita/c.cash]}")
    assert drawn[0]==40 and 5.5<drawn[1]<8.7,drawn
    ev("navigate('top');showReports()");assert p.locator('#overlay .box').count()==29;ev('closeSheet()')
    assert ev("ranked.every((t,i)=>!i||(ranked[i-1].n||0)>=(t.n||0))")
    print('Ticket, timer, ranking and report list passed.',flush=True)
    # Two learners, one phone: every talk, plan and discussion theme, all turns
    for w in (320,412):
        p.set_viewport_size({'width':w,'height':785})
        bad=ev("()=>{let bad=[];for(let t of themes.filter(t=>['talk','plan'].includes(t.type))){startDuo(t.id);for(let i=0;i<=10;i++){let h=$('root').innerHTML;if(h.includes('undefined')||document.documentElement.scrollWidth>innerWidth+1)bad.push([t.id,i]);if(i<10){let a=h.includes('участник А');if(a!==(i%2===0))bad.push([t.id,i,'turn']);duoStep(1)}}}return bad}")
        assert bad==[],bad[:5]
    ev("startDuo()");clk('Обсудить тему');assert 'участник А' in p.locator('#root').inner_text().replace('УЧАСТНИК','участник')
    clk('Передать ход');ev('du.i=10;render()');clk('Поменяться ролями');assert 'участник Б' in p.locator('#root').inner_text().replace('УЧАСТНИК','участник')
    print('Two-person conversation passed.',flush=True)
    print('All dialogues, 32 sentence puzzles and automatic mistake review passed.',flush=True)
    p.add_init_script("""window.Reader={full:()=>true,persist:s=>localStorage.setItem('test',s),read:()=>localStorage.getItem('test')||'{}',copy:s=>window.copied=s,theme:v=>window.theme=v,extras:()=>window.extras=true}""")
    p.reload();clk('Ещё тренировки');assert ev("window.extras")
    clk('Разобрать тему');clk('Мой текст');p.fill('#draft','Mein Text');clk('Скопировать')
    assert ev("window.copied==='Mein Text'");p.reload();assert ev("st.draft.kita==='Mein Text'")
    print('Plus controls and simulated Android bridge passed. Runtime errors',errors,flush=True)
    b.close()
    assert not errors and not issues
