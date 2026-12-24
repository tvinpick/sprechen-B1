"""Every screen of every topic in a phone-sized browser, the voice bridge and the finished APK."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import json,re,subprocess,sys,zipfile
speech=json.loads(Path('build/speech.json').read_text())
page_file=Path('final/B1-Themen.html')
apk=Path('final/B1-Themen.apk')
if apk.exists():
    with zipfile.ZipFile(apk) as z:
        assert z.testzip() is None and z.read('assets/reader.html')==page_file.read_bytes()
        clips={i.filename[13:-4]:i for i in z.infolist() if i.filename.startswith('assets/voice/')}
        assert set(clips)==set(speech) and all(i.compress_type==0 and i.file_size>600 for i in clips.values())
    info=subprocess.run(['local/android-15/aapt2','dump','badging',str(apk)],capture_output=True,text=True,check=True).stdout
    assert re.findall(r"uses-permission: name='([^']+)'",info)==['android.permission.RECORD_AUDIO']
    with zipfile.ZipFile(apk) as z:assert {'lib/arm64-v8a/libsherpa-onnx-jni.so','assets/asr/encoder.onnx','assets/asr/tokens.txt'}<=set(z.namelist())
    assert apk.stat().st_size<140e6
    print('APK',apk.stat().st_size,'recordings',len(clips),'only the microphone, no internet',flush=True)
else:print('No APK, checking the page only')
local=Path('local/headless')
WIDTHS=((320,20),(360,17),(412,17)) if 'quick' not in sys.argv else ()
# Stands in for the Android side: remembers what was asked and answers like MediaPlayer
bridge="""window.calls=[];window.box=%s;window.Reader={read:()=>window.box,persist:s=>{window.box=s},theme(){},hush(){calls.push('hush')},say(c,slow,t){calls.push([c,slow,t])}%s}"""
ears=",listen(...a){calls.push(['listen',...a])},enough(){calls.push('enough')},forget(){calls.push('forget')},replay(t){calls.push(['replay',t])}"
check="""()=>{const h=document.querySelector('#root').textContent,bad=[];
 if(/undefined|NaN|\\[object/.test(h+document.querySelector('#bottom').textContent))bad.push('text');
 if(document.documentElement.scrollWidth>innerWidth+1)bad.push('wide');
 for(const b of document.querySelectorAll('button')){const r=b.getBoundingClientRect();if(r.width&&(r.height<44||r.right>innerWidth+1))bad.push('button '+b.textContent.slice(0,20)+' '+r.height)}
 for(const d of document.querySelectorAll('.de:not(.hide)')){
  let r=d.nextElementSibling?.matches('.ru')&&d.nextElementSibling.textContent;
  for(let u=d;!r&&(u=u.parentElement?.closest('[data-say],.turn,.exercise'));)r=u.querySelector(u.matches('.exercise')?'.ru':'.p-ru .ru, :scope>.ru')?.textContent;
  if(!r||r.trim().length<3)bad.push('no translation: '+d.textContent.slice(0,40))}
 for(const i of document.querySelectorAll('.art'))if(!getComputedStyle(i).webkitMaskImage.startsWith('url'))bad.push('no picture '+i.className);
 for(const x of document.querySelectorAll('.say'))if(!x.querySelector('.art'))bad.push('sentence without picture');
 for(const t of document.querySelectorAll('.tab span,.node b,.flow small'))if(t.scrollWidth>t.clientWidth+1&&getComputedStyle(t).display!=='inline')bad.push('cut '+t.textContent);
 for(const t of document.querySelectorAll('.tab')){const r=t.getBoundingClientRect(),q=t.firstElementChild.nextElementSibling.getBoundingClientRect();if(q.width&&(q.left<r.left||q.right>r.right))bad.push('tab text '+t.textContent)}
 const cut=document.createRange();for(const t of document.querySelectorAll('.tile b,h1,h2')){const n=t.lastChild;if(n?.nodeType===3)for(const m of n.data.matchAll(/[A-Za-zА-яЁёÄÖÜäöüß]{9,}/g)){cut.setStart(n,m.index);cut.setEnd(n,m.index+m[0].length);if(new Set([...cut.getClientRects()].map(r=>Math.round(r.top))).size>1)bad.push('broken word '+m[0]+' '+[...cut.getClientRects()].map(r=>r.width.toFixed(1)+'@'+r.top.toFixed(1)).join(', ')+' in '+t.clientWidth+' '+getComputedStyle(t).fontSize)}}
 for(const s of document.querySelectorAll('.s'))seen.add(clip(s.textContent,s.closest('[data-voice]')?.dataset.voice)+'|'+voiced(s.textContent));
 return bad}"""
with sync_playwright() as pw:
    # Letters of a phone are not fitted to pixels, a desktop may do it and makes words up to 14 percent wider
    b=pw.chromium.launch(executable_path=str(local) if local.exists() else None,args=['--no-sandbox','--font-render-hinting=none'])
    def start(state={},w=393,mic=False):
        p=b.new_page(viewport={'width':w,'height':800},is_mobile=True,has_touch=True)
        p.on('pageerror',lambda e:errors.append(str(e)));p.on('console',lambda m:errors.append(m.text) if m.type=='error' else None)
        p.add_init_script(bridge%(json.dumps(json.dumps(state)),ears if mic else ''));p.goto(page_file.absolute().as_uri());p.evaluate('window.seen=new Set()');return p
    errors=[]
    # 1. All screens
    views=0
    for w,size in WIDTHS:
        p=start({'scale':size},w,w!=412)
        shots=["home()","open_('xmain')",*(f"home();open_('xstories');swap({{f:'{f}'}})" for f in ('all','no','goethe','telc','dtz')),*(f"home();st.kind='{k}';open_('xscores')" for k in ('goethe','telc','dtz')),*(f"home();open_('{x}')" for x in ('xphrases','xlevel','xdont','xtopics','xplan','xwhich','me','ears','hard','model')),*(f"home();open_('modelPart',{{m:{m}}})" for m in range(-1,6)),*(f"home();view={{page:'modelRole',m:{m},w:'{w}',i:{i},said:{s}}};render()" for m,w in ((1,'t'),(3,'a'),(4,'a')) for i in (0,1) for s in ('null',"{text:'Ja, gern.',sec:2}",'{}')),"home();st.slips={last:[2,'weil ich habe keine Zeit','weil ich keine Zeit habe'],twice:[1,'Ich bin arbeite','Ich arbeite']};open_('slips')","home();open_('better',{i:0})","st.slips={};home();open_('slips')","home();open_('themes')","open_('pairStart')","open_('phrases')","open_('easy')","open_('vocab')","findWord('aus')","home();drillNew(1)","swap({i:5})","swap({won:true})","swap({i:20,won:false})","swap({won:true})","swap({i:view.q.length})","open_('secrets')","open_('sheet')","open_('reports')","open_('settings')","open_('plan')","st.date='2099-01-01';st.done.kita=1;st.due.kita=[1,0];home()","open_('plan')","st.date='';st.done={};st.due={};home()","open_('about')","startExam()"]
        shots+=["open_('group',{g:'%s'})"%g for g in p.evaluate('groups.map(g=>g[0])')]
        shots+=["open_('wordSet',{g:%d})"%g for g in range(p.evaluate('sets.length'))]
        shots+=["open_('phraseList',{g:%s})"%json.dumps(g,ensure_ascii=False) for g in p.evaluate('[...new Set(phrases.map(p=>p[0]))]')]
        shots+=["open_('guide',{k:'%s',i:%d})"%(k,i) for k,n in p.evaluate("themes.filter(t=>t.type==='guide').map(t=>[t.id,t.c.length])") for i in range(n)]
        shots+=["open_('better',{i:%d,pick:%d})"%(i,j) for i in range(p.evaluate('mistakes().length')) for j in (0,1,2)]
        # Exercises: about yourself, quick questions, a difficult partner, sounds
        shots+=["home();open_('mePick',{m:%d})"%i for i in range(p.evaluate('training.me.length'))]
        shots+=["st.name='Ivan';st.me={from:0,since:1,home:1,family:1,work:0,german:'Ich lerne mit einer App.',langs:2,free:6,goal:0};home();open_('me')","open_('meTell')","view.memo=true;render()","home();open_('blitz',{i:-1})"]
        shots+=["blitzNew(%s)"%o for o in ('true','false')]+["swap({i:%d,said:%s})"%(i,s) for i in range(10) for s in ('null',"{text:'ich finde das gut weil es hilft',sec:4}",'{}')]+["view.log=[{text:'ich finde das gut weil es hilft',sec:4}];swap({i:10,said:null})"]
        shots+=["home();open_('hardDo',{h:%d,i:%d,good:0,said:%s})"%(h,i,s) for h in range(p.evaluate('training.hard.length')) for i in range(6) for s in ('null',"{text:'darf ich etwas fragen',sec:4}",'{}')]
        shots+=["home();open_('fbDo',{k:'%s',i:%d,said:%s})"%(k,i,s) for k in ('garden','kita','bio') for i in range(4) for s in ('null',"{text:'danke für den vortrag',sec:4}",'{}')]
        shots+=["st.place='d';home();open_('me')","open_('mePick',{m:1})","home();open_('meTell')","st.exam='telc';home();open_('themes')","home();open_('pairStart')","st.exam='dtz';home();open_('themes')","home();open_('pairStart')","home();startExam('')","st.exam='goethe';home()"]
        for g in range(p.evaluate('training.sound.length')):shots+=["home();open_('earDo',{g:%d,i:-1})"%g,"earNew()","earPick(0)","swap({i:3,pick:undefined});earPick(1)","swap({i:8})"]
        for js in shots:
            p.evaluate(js);bad=p.evaluate(check);assert not bad,(w,js,bad);views+=1
        n=p.evaluate("()=>{const check=%s,bad=[];let n=0;const see=k=>{n++;const x=check();if(x.length)bad.push([k,view.page,view.i,x])};"%check+"""
          for(const t of ranked){home();openTheme(t.id);see(t.id);open_('whole',{k:t.id});see(t.id);open_('easy',{k:t.id});see(t.id);
           for(const [s] of steps(t)){home();openTheme(t.id);openStep(s);
            if(s==='speech'){for(let i=0;i<5;i++){swap({i});see(t.id)}open_('whole',{k:t.id,speech:1});see(t.id)}
            else if(s==='pair'){
             see(t.id);
             if(!examiner(t)){home();open_('pair',{k:t.id,i:0});for(let i=0;i<=10;i++){swap({i});for(const b of document.querySelectorAll('.tabs>.tabbar>.tab')){b.click();see(t.id)}}}
             for(const easy of [true,false]){st.easy=easy;home();solo(t.id);see(t.id);for(const b of document.querySelectorAll('.tab')){b.click();see(t.id)}const n=dialog(t).length,answer=i=>({text:clean(dialog(t,easy)[i].v[1]),sec:5});
             for(let i=0;i<n;i++){
              swap({i,said:null,reply:'',lost:0,more:0});see(t.id);for(const b of document.querySelectorAll('.tab')){b.click();see(t.id)}
              for(const h of [answer(i),{text:'',sec:0},{text:'ja',sec:1},{text:null,sec:3}]){swap({said:null,lost:0,more:0});dialog(t)[i].ask?soloAsked(h):soloSaid(h);see(t.id)}}
             swap({i:n});see(t.id)}}
            else if(s==='build')for(let i=0;i<tasks(t).length;i++){swap({i,won:false,put:[],no:[]});see(t.id);swap({won:true});see(t.id)}
            else for(let i=0;i<lines(t).length;i++){swap({i,show:s==='try'});see(t.id);for(const b of document.querySelectorAll('.tab')){b.click();see(t.id)}if(s==='try'){swap({show:false});see(t.id)}}}}
          for(const t of ranked.filter(t=>t.type==='talk')){home();startExam('goethe');ex.pair=[t.id,t.id];ex.i=0;render();see('choice '+t.id)}
          for(const f of ['goethe','telc','dtz'])for(let j=0;j<12;j++){home();startExam();drawTicket(f);while(ex.i<ex.steps.length){see(f);if(ex.i>=0&&j%2)keep(ex.i,[{text:'heute spreche ich über mein thema weil es interessant ist',sec:20}]);examNext()}see(f);markPoint(1,0);for(const b of document.querySelectorAll('.tab')){b.click();see(f)}}
          return [n,bad]}""")
        assert not n[1],(w,n[1][:5]);views+=n[0]
        said=dict(x.split('|',1) for x in p.evaluate('[...seen]'))
        missing=[v for k,v in said.items() if v and speech.get(k)!=v]
        assert not missing,missing[:10]
        print(w,size,'screens',n[0]+len(shots),'different sentences on screen',len(said),flush=True)
        p.close()
    # 2. A learner's way through one topic, touching only the big buttons, pictures and words
    p=start();big='#bottom .main'
    p.click('.hero .main');assert p.inner_text('h1')=='Детский сад или дом' and p.inner_text(big)=='Слушай'
    p.click(big);n=p.evaluate("lines(by.kita).length")
    for i in range(n):assert p.get_attribute('.bar','aria-valuenow')==str(i+1);p.click(big)
    assert p.locator('.node.ok').count()==1 and p.inner_text(big)=='Собери';p.click(big)
    jobs=p.evaluate("tasks(by.kita).map(x=>x.o?{good:x.o.findIndex(o=>o.s===x.s),kind:x.kind}:{w:x.w})");assert {j.get('kind') for j in jobs}=={'hear','mean',None}
    for j in jobs:
        assert not p.locator(big).count()
        if 'good' in j:
            assert p.locator('.hear .s').is_visible()==(j['kind']=='mean')
            p.locator('.choice button').nth((j['good']+1)%3).click();assert p.locator('.choice .wrong').count()==1 and not p.locator(big).count()
            p.locator('.choice button').nth(j['good']).click();assert p.locator('.hear .s').is_visible()
        else:
            wrong=j['w'][::-1]
            for x in wrong:p.locator('.words .word:enabled').get_by_text(x,exact=True).click()
            assert 'порядок другой' in p.inner_text('#root')
            while p.locator('.slots .word').count():p.locator('.slots .word').first.click()
            for x in j['w']:p.locator('.words .word:enabled').get_by_text(x,exact=True).click()
            assert p.locator('.slots.good').count()==1
        p.click(big)
    assert p.inner_text(big)=='Говори';p.click(big)
    for i in range(n):
        if p.locator('.cue').count():assert not p.locator('.talk.me').count();p.click(big)
        assert p.locator('.talk.me').count()==1;p.click(big)
    assert p.inner_text(big)=='Доклад';p.click(big)
    for i in range(5):assert f'Слайд {i+1}' in p.inner_text('.slide');p.click(big)
    assert 'Следующая тема' in p.inner_text(big) and p.evaluate("JSON.parse(box).done.kita===1")
    p.click(big);assert p.inner_text('h1')!='Детский сад или дом'
    assert p.evaluate("back()&&view.page==='home'") and p.evaluate('back()')==False
    # Every drawing opens, and the section with experience leads to topics and exercises
    blank=p.evaluate("Promise.all([...Object.keys(pics),...themes.map(t=>t.id)].map(async k=>{const i=new Image;i.src=by[k]?.pic||drawn(k);await i.decode().catch(()=>{});return i.naturalWidth>100?'':k})).then(x=>x.filter(Boolean))");assert not blank,blank
    p.click('.row3');p.click('.tile:has-text("Истории с экзамена")');n=p.evaluate('xp.stories.length');assert p.locator('.story').count()==n>=27
    p.click('.filter button:has-text("Не сдали")');assert p.locator('.story').count()==p.locator('.r-no').count()==6
    p.click('.filter button:has-text("telc")');p.locator('.links .pill').last.click();assert p.evaluate('view.page')=='topic' and p.evaluate("back()&&view.page==='xstories'&&view.f==='telc'")
    p.evaluate("home();open_('xscores')");p.click('.filter button:has-text("DTZ")');assert '1 ноября 2026' in p.inner_text('#root') and p.evaluate("JSON.parse(box).kind==='dtz'");p.click(big);assert p.evaluate("view.page==='exam'&&ex.f==='dtz'")
    p.evaluate("home();open_('xplan')");p.locator('.tick').nth(1).click();assert p.locator('.day.done').count()==1 and p.evaluate("JSON.parse(box).plan14[1]")
    for i in range(p.locator('.day .pill').count()):p.evaluate("home();open_('xplan')");p.locator('.day .pill').nth(i).click();assert p.evaluate("view.page!=='xplan'")
    # Every topic has exercises whose three pictures differ
    odd=p.evaluate("ranked.filter(t=>tasks(t).some(x=>x.kind==='hear'&&(x.o.length!==3||new Set(x.o.map(o=>o.p.join())).size!==3||!x.o.includes(x.o.find(o=>o.s===x.s))))).map(t=>t.id)");assert not odd,odd
    lost=p.evaluate("()=>{const all=Object.values(areas).flatMap(a=>a[2].split(' '));return [themes.filter(t=>t.type==='talk'&&all.filter(k=>k===t.id).length!==1).map(t=>t.id),all.filter(k=>by[k]?.type!=='talk')]}");assert lost==[[],[]],lost
    few=p.evaluate("ranked.filter(t=>!tasks(t).length).map(t=>t.id)");print('Topics without exercises',few)
    # Tabs: closed at first, one open at a time, the open one stays for the next answer
    p.evaluate("home();openTheme('kita');openStep('learn')");me='.talk.me '
    assert not p.locator('.panel:visible').count()
    p.click(me+'.t-ru');assert p.locator(me+'.p-ru').is_visible()
    p.click(me+'.t-tip');assert p.locator(me+'.p-tip').is_visible() and not p.locator(me+'.p-ru').is_visible()
    p.click(big);assert p.locator(me+'.p-tip').is_visible() and p.locator(me+'.t-tip').get_attribute('aria-expanded')=='true'
    p.click(me+'.t-tip');assert not p.locator('.panel:visible').count()
    # A simpler answer stands next to its own question, not next to the question of the exam
    lone=p.evaluate("()=>{const bad=[];st.easy=false;for(const t of ranked){home();solo(t.id);const rows=dialog(t,false);for(let i=0;i<rows.length;i++){swap({i,said:null,reply:''});if(!document.querySelector('.p-easy').textContent.includes(rows[i].e[0]))bad.push([t.id,i])}}st.easy=true;return bad}");assert not lone,lone
    # In the exam the partner's talk is another topic than mine, and the sample praises that talk
    for _ in range(20):
        got=p.evaluate("()=>{home();startExam('goethe');ex.i=ex.steps.length-1;render();return [theirs().id,ex.pick,document.querySelector('.p-eg').textContent.includes(sentences(praise(theirs()))[0]),document.querySelector('.p-said').textContent.length]}")
        assert got[0]!=got[1] and got[2] and got[3]>200,got
    p.evaluate("ex=null;st.name='Iwan';st.me={from:0,since:1,german:'Ich lerne mit einer App.'};home();open_('meTell')");assert 'Меня зовут Iwan. Я из Казахстана.' in p.locator('.p-ru').first.text_content() and 'Твоя фраза' in p.locator('.p-ru').first.text_content()
    p.evaluate("st.name='';st.me={};home();open_('vocab');findWord('aus')");assert p.locator('#found .s').first.text_content().startswith('aus')
    note=lambda said,sample:p.evaluate("([a,b])=>freeBox({text:a,sec:3},b).includes('class=\"note\"')",[said,sample])
    assert note('ja gut','Ja, weil es dort ruhig ist und alles nah liegt.') and not note('ja das passt','Ja, das passt.') and not note('wann kommst du',None)
    # Mistakes in a spoken answer: shown with the repair, counted once, listed among one's own mistakes, gone after a tap
    p.evaluate("()=>{home();st.slips={};st.easy=false;solo('kita');swap({i:0,said:{text:'Ich finde das gut, weil die Kinder sind dort zusammen.',sec:9},reply:'why'});render()}")
    assert p.locator('.slip').count()==1 and 'weil die Kinder dort zusammen sind' in p.locator('.slip b').text_content() and p.evaluate("st.slips.last[0]")==1
    p.evaluate("()=>{st.slips={};swap({said:{text:'Wir treffen am Montag. Wir treffen am Samstag. Ich finde das gut, weil es ist billig.',sec:9}})}");assert p.locator('.slip').count()==2 and p.evaluate("JSON.stringify(Object.values(st.slips).map(x=>x[0]))")=='[1,1]';p.evaluate("st.slips={last:[1,'a','b']}")
    p.evaluate("()=>{swap({said:{text:'Ich finde das gut, weil die Kinder dort zusammen sind.',sec:9}})}");assert not p.locator('.slip').count() and p.evaluate("Object.keys(st.slips).join()")=='last'
    p.evaluate("home();open_('better',{i:0})");p.locator('.again.top').click();assert p.evaluate("view.page")=='slips' and p.locator('.slip').count()==1
    p.locator('.card>.pill').click();assert not p.locator('.slip').count() and p.evaluate("Object.keys(st.slips).length")==0;p.evaluate("st.easy=true")
    # The sample exam: every part can be heard and played, each speaker has a voice of his own
    for m in range(p.evaluate("model.length")):
        p.evaluate("m=>{home();open_('model');open_('modelPart',{m})}",m);kinds=p.evaluate("[...new Set([...document.querySelectorAll('.talk .s')].map(e=>e.closest('[data-voice]').dataset.voice))].sort().join()")
        assert kinds==',p,x' or kinds=='p,x' or kinds==',x',kinds
        for who in p.evaluate("m=>['t','a'].filter(w=>model[m][4].some(x=>x[0]===w))",m):
            p.evaluate("([m,w])=>{home();open_('model');open_('modelPart',{m});modelPlay(w)}",[m,who]);turns=0
            while p.locator('.cue').count():
                assert p.locator('.bottom,#bottom').first.is_visible();p.evaluate("swap({said:{text:'Ja, gern.',sec:2}})");assert p.locator('.same').count()==1 and p.locator('.talk.me').count()==1;p.evaluate("modelNext()");turns+=1
            assert turns==p.evaluate("([m,w])=>model[m][4].filter(x=>x[0]===w).length",[m,who]) and 'Роль сыграна' in p.locator('#root').text_content()
        p.locator('#bottom .main').click();assert p.evaluate("view.page")==('model' if m==p.evaluate("model.length")-1 else 'modelPart')
    # A talk from memory shows the picture and the first words, keeps silent and opens a sentence on a tap (reported by the user: no pictures there)
    p.evaluate("home();openTheme('kita');openStep('speech')");p.click('.pill.wide');n=p.evaluate('calls.length')
    assert p.locator('.slide>.stage').is_visible() and p.locator('.recall .start').count()==p.locator('.recall .say').count()>3 and not p.locator('.recall .de:visible').count()
    p.locator('.recall .say').nth(1).click();assert p.locator('.recall .de:visible').count()==1 and p.locator('.recall .s.on').count()==1
    p.click(big);assert 'Слайд 2' in p.inner_text('.slide') and not p.locator('.recall .de:visible').count() and p.locator('.s.on').count()==0
    assert p.evaluate("Promise.all([0,1,2,3,4].map(i=>{swap({i});return document.querySelector('.slide>.stage').src})).then(x=>new Set(x).size)")==4
    p.click('.pill.wide');assert not p.locator('.recall').count()
    # About yourself: choose sentences, keep an own one, hear the whole story
    p.evaluate("home();open_('me')");assert not p.locator(big).count();p.fill('.ask-name input','Ivan')
    for i in (0,1,4):p.locator('.row').nth(i).click();p.locator('.card .pill').first.click()
    p.locator('.row').nth(2).click();p.fill('textarea','Ich wohne in Bayreuth.');p.click(big);assert p.evaluate("JSON.parse(box).me.home==='Ich wohne in Bayreuth.'&&JSON.parse(box).me.from===0")
    p.click(big);assert all(x in p.inner_text('.slide') for x in ('Ich heiße Ivan.','aus Kasachstan','Ich wohne in Bayreuth.','Woher kommen Sie?'));p.locator('.sounds .ear').first.click()
    assert speech[p.evaluate('calls.at(-1)[0]')]=='Ich komme aus Kasachstan.' and 'noch in Kasachstan' in p.inner_text('.slide')
    p.click(big);assert p.evaluate("view.page==='blitz'&&view.list.length===10&&new Set(view.list.map(x=>x[0])).size===10")
    # Sounds: eight words, one mistake, the best result stays
    p.evaluate("home();open_('ears')");p.locator('.row').nth(3).click();p.click(big)
    for i in range(8):
        k=p.evaluate('view.q[view.i][1]');c=p.evaluate('calls.at(-1)[0]');w=p.locator('.words2 button b').nth(k).inner_text()
        assert speech[c]==w and not p.locator(big).count();p.locator('.words2 button').nth(k if i else 1-k).click();assert p.locator('.words2 .good').count()==1 and p.locator('.words2 .wrong').count()==(0 if i else 1);p.click(big)
    assert '7 из 8' in p.inner_text('h1') and p.evaluate("JSON.parse(box).ears[3]===7");p.click(big);assert p.evaluate("view.page==='ears'")
    # 3. Voice: the first phrase plays by itself, a tap plays one sentence, a button plays the block, a second tap stops it
    p.evaluate("st.tapped=false;home();openTheme('kita');openStep('speech')");assert speech[p.evaluate('calls.at(-1)[0]')]==p.locator('.say .s').first.inner_text()
    p.evaluate('spoken(calls.at(-1)[2],false)');assert not p.inner_text('#toast') and not p.locator('.s.on').count()
    p.evaluate("home();openTheme('kita');openStep('learn')");assert p.locator('.hint').count()==1
    p.evaluate("swap({i:4})");k=p.evaluate("lines(by.kita).findIndex(x=>sentences(x.v[1]).length>1)");p.evaluate(f'swap({{i:{k}}})');p.evaluate('hush();calls.length=0')
    s=p.locator('.say .s').nth(1);text=s.inner_text();p.locator('.say').nth(1).locator('.art').first.click();c=p.evaluate('calls.at(-1)')
    assert speech[c[0]]==text and c[1] is False and p.locator('.s.on').count()==1 and p.locator('.hint').count()==0
    p.evaluate('spoken(calls.at(-1)[2],true)');assert p.locator('.s.on').count()==0
    p.locator('.sounds .ear').first.click();total=p.evaluate("[...document.querySelectorAll('.say .s')].filter(x=>!x.closest('.panel')).length");heard=[]
    while p.locator('.s.on').count():
        assert p.locator('.sounds .ear.on').count()==1
        c=p.evaluate('calls.at(-1)');heard.append(speech[c[0]]);assert p.locator('.s.on').inner_text()==heard[-1]
        p.evaluate('spoken(calls.at(-1)[2],true)')
    assert len(heard)==total>1 and p.locator('.panel .s').count()>1 and not p.locator('.ear.on').count()
    p.locator('.sounds .slow').click();assert p.evaluate('calls.at(-1)[1]') is True
    p.locator('.sounds .slow').click();assert p.evaluate("calls.at(-1)==='hush'") and not p.locator('.s.on').count()
    p.locator('.ear').first.click();old=p.evaluate('calls.at(-1)[2]');p.evaluate('back()')
    assert p.evaluate("calls.at(-1)==='hush'");k=p.evaluate('calls.length');p.evaluate(f'spoken({old},true)');assert p.evaluate('calls.length')==k
    p.locator('.ear').first.click();p.evaluate('spoken(calls.at(-1)[2],false)');assert 'Звук не включился' in p.inner_text('#toast')
    p.evaluate("st.auto=false;calls.length=0;openStep('learn')");assert not p.evaluate("calls.some(c=>c!=='hush')")
    # The translation of a task is the task itself in Russian, not a hint (reported by the user on the birthday task)
    p.evaluate("home();startExam();drawTicket('goethe');ex.plan='party';ex.steps[1][3]='party';examNext();render()");p.locator('.card .t-ru').first.click()
    assert p.locator('.card .p-ru').first.inner_text()=='Коллега отмечает день рождения, и вы организуете небольшой праздник. Обсудите место, время, еду и подарок.'
    pairs=p.evaluate("themes.filter(t=>t.type!=='guide'&&t.type!=='life').flatMap(t=>{const x=twoTexts(t);return (x?[x.title,x.text]:[t.de]).map(d=>[d,translations[d]])})")
    for d,r in pairs:
        assert r and (len(d)<45 or .6<len(r)/len(d)<1.5) and abs(p.evaluate('t=>sentences(t).length',d)-len(re.findall(r'[.?!](?= |$)',r) or [1]))==0,(d,r)
    # 4. Exam clock and draw
    p.evaluate("home();startExam()");assert p.locator('.route>div').count()==4 and 'Goethe-Zertifikat' in p.inner_text('#root')
    p.click('.second:has-text("Другой экзамен")');p.click('.exams button:has-text("DTZ")');assert p.locator('.route>div').count()==3 and p.evaluate("JSON.parse(box).exam==='dtz'&&mine().some(t=>t.type==='photo')")
    p.evaluate("home();open_('themes')");assert p.locator('.tiles').nth(1).locator('.tile').count()==1
    p.evaluate("home();open_('settings')");p.click('.filter button:has-text("Goethe")');assert p.evaluate("st.exam==='goethe'&&mine().every(t=>['talk','plan'].includes(t.type))&&dayPlan().left===mine().filter(t=>!isDone(t)).length&&mine().length>90")
    p.evaluate("home();open_('themes')");assert p.locator('.tiles').nth(1).locator('.tile').count()==3
    p.evaluate("home();startExam()");p.click(big);p.click('#tick');p.wait_for_timeout(1300);assert 890<p.evaluate('ex.left')<900
    p.click('#tick');v=p.evaluate('ex.left');p.wait_for_timeout(700);assert p.evaluate('ex.left')==v
    p.locator('.tile').nth(1).click();assert p.evaluate('ex.pick===ex.pair[1]&&ex.pair[0]!==ex.pair[1]')
    p.click('#tick');p.evaluate('back()');assert p.evaluate('clock===null')
    drawn=p.evaluate("()=>{const c={};for(let i=0;i<20000;i++){const k=draw('talk');c[k]=(c[k]||0)+1}return [Object.keys(c).length,c.kita/c.cash]}")
    assert drawn[0]==p.evaluate("themes.filter(t=>t.type==='talk').length")>=60 and 5.3<drawn[1]<9,drawn
    # 5. Data of version 3.2 stays, own text is saved, settings work
    p=start({'done':{'lernen':1},'draft':{'kita':'Mein <b>Text</b>'},'scale':16,'stars':{'kita.c.0':1},'last':'lernen'})
    assert p.evaluate("isDone(by.lernen)&&st.scale===17") and 'Начать' in p.inner_text('.hero') and p.evaluate("nextTheme('lernen').t") in p.inner_text('.hero')
    p.evaluate("openTheme('kita')");p.click('.t-own');assert p.input_value('textarea')=='Mein <b>Text</b>'
    p.fill('textarea','Neu');assert p.evaluate("JSON.parse(box).draft.kita==='Neu'&&JSON.parse(box).stars['kita.c.0']===1")
    p.evaluate("home();open_('settings')")
    for x in ('Сразу показывать перевод','Озвучивать сразу','Говорить медленнее','Светлая тема'):p.get_by_text(x,exact=True).click()
    assert p.evaluate("st.tr&&!st.auto&&st.slow&&document.documentElement.classList.contains('light')")
    p.evaluate("home();openTheme('kita');openStep('learn')");assert p.locator('.talk.me .p-ru').is_visible()
    p.click('.talk.me .t-ru');p.click('.talk.me .t-ru');assert p.locator('.talk.me .p-ru').is_visible()
    # 6. Microphone: repeating a sample, a free answer, a talk with the phone, the exam with a review
    p=start({'auto':False,'easy':False},mic=True);call="calls.filter(c=>c[0]==='listen').at(-1)"
    def speak(text,sec=4,kind='text'):
        no=p.evaluate(call+'[1]');p.evaluate(f"heard({no},'on','');heard({no},'volume','40');heard({no},'partial','ich')")
        assert p.locator('[data-state=on]').count()==1 and p.inner_text('.live')=='ich'
        p.evaluate(f"heard({no},'work','{sec*1000}')");p.evaluate("([n,k,t])=>heard(n,k,t)",[no,kind,text])
    p.evaluate("openTheme('kita');openStep('learn')");p.locator('[aria-label="Повторить вслух"]').click()
    speak('ja ich finde den kindergarten für die kinder gut');assert '9 из 10' in p.inner_text('.result') and p.locator('.same .no').inner_text()=='meisten'
    p.get_by_text('Послушать себя').click();t=p.evaluate("calls.at(-1)");assert t[0]=='replay' and p.locator('.pill.on').count()==1;p.evaluate(f'spoken({t[1]},true)');assert not p.locator('.pill.on').count()
    p.get_by_text('Ещё раз').click();p.evaluate('back()');assert p.evaluate("calls.at(-1)==='forget'||calls.at(-2)==='forget'") and p.evaluate('mic===null')
    p.evaluate("heard(micNo,'text','zu spät')") # an answer that comes after leaving must change nothing
    p.evaluate("openStep('try')");p.click('.talkbtn');speak('ich finde das gut weil kinder dort freunde finden')
    assert 'Связки: weil' in p.inner_text('.chips') and p.locator('.talk.me').is_visible();p.click(big);assert p.locator('.talkbtn').is_visible() and not p.locator('.chips').count()
    p.click('.talkbtn');speak('','0' and 0,'denied');assert 'Разреши микрофон' in p.inner_text('#toast') and p.locator('.talkbtn').is_visible()
    p.evaluate("home();solo('kita')");p.click(big);her=set(json.loads(Path('build/partner.json').read_text()))
    p.locator('.talk .ear').first.click();assert p.evaluate('calls.at(-1)[0]') in her
    p.click('.talkbtn');speak('');assert 'nicht verstanden' in p.inner_text('#root')
    p.click('.talkbtn');speak('ja');assert 'genauer' in p.inner_text('#root') or 'mehr' in p.inner_text('#root')
    p.click('.talkbtn');speak('ich finde den kindergarten gut weil die kinder dort freunde finden');assert 'Grund' in p.inner_text('#root') or 'Punkt' in p.inner_text('#root')
    p.click(big);p.click('.talkbtn');speak('können sie das bitte wiederholen');assert 'natürlich' in p.inner_text('#root');p.click('.talkbtn');speak('dort lernen kinder zu spielen und zu teilen');p.click(big)
    assert 'Теперь спрашиваешь ты' in p.inner_text('#root');p.click('.talkbtn');speak('waren sie selbst im kindergarten');assert 'mit vier Jahren' in p.inner_text('#root')
    n=p.evaluate("dialog(by.kita).length")
    for i in range(2,n):p.evaluate('soloNext()')
    assert 'Поговорили' in p.inner_text('#root') and 'слов' in p.inner_text('#root') and p.evaluate("st.steps.kita.pair===1")
    p.evaluate("home();startExam();drawTicket('goethe');examNext();examNext()");p.click('.timer .talkbtn');assert p.evaluate(call)[2:]==[0,240] and p.evaluate('!!clock')
    speak('ich schlage vor dass wir am samstag fahren und ich kaufe das essen',30);assert 'Записано 13 слов' in p.inner_text('.micnote');p.evaluate('if(clock)toggleClock()')
    p.click(big);p.click('.timer .talkbtn');no=p.evaluate(call+'[1]');p.evaluate(f"heard({no},'on','')");p.click(big);assert p.evaluate("calls.includes('enough')")
    p.evaluate(f"heard({no},'work','90000');heard({no},'text','heute spreche ich über den kindergarten vielen dank')");p.click(big)
    assert p.evaluate('points(1)')==[True,False,False,True,False] and p.evaluate('points(2)')==[True,False,False,False,True]
    p.locator('.point').nth(1).click();assert p.evaluate('points(1)[1]') and '5 из 13' in p.inner_text('.score')
    # The simple talk: short questions and answers, a short answer is enough
    p.evaluate("home();solo('zoo')");p.locator('.seg button').first.click();assert p.evaluate('JSON.parse(box).easy===true');p.click(big)
    assert 'Gehen Sie gern in den Zoo?' in p.inner_text('#root');p.click('.talkbtn');speak('ja mit meiner tochter');assert p.evaluate("view.reply")=='ok'
    p.click('.t-how') if p.locator('.t-how').count() else None;p.click(big);p.evaluate('soloNext()');assert 'Вы любите фильмы о животных?' in p.inner_text('#root')
    p.click('.t-how');assert 'Sehen Sie gern Filme über Tiere?' in p.inner_text('.p-how');p.click('.talkbtn');speak('sehen sie gern filme über tiere');assert 'im Zoo ist es schöner' in p.inner_text('#root')
    # A difficult partner: the right move is recognised, every sample contains it
    lost=p.evaluate("training.hard.flatMap(h=>h[5].filter(x=>!hardWords[h[0]].test(' '+clean(x[3])+' ')).map(x=>x[3]))");assert not lost,lost
    p.evaluate("home();open_('hard')");p.locator('.tile').nth(2).click();p.click('.talkbtn');speak('entschuldigung darf ich etwas fragen');assert 'Вход в разговор' in p.inner_text('.verdict');p.click(big)
    p.click('.talkbtn');speak('ja');assert 'не услышан' in p.inner_text('.verdict');p.click(big)
    for i in range(3):p.evaluate('swap({said:{}})');p.click(big)
    assert '1 из 5' in p.inner_text('#root') and p.evaluate("!!st.steps['hard-talker']")
    # Part three of Goethe: the talk sounds without its text, the praise and the question are recognised
    p.evaluate("home();st.auto=true;open_('fbDo',{k:'garden',i:0})");n=len(p.evaluate("sentences(by.garden.slides.slice(1).map(v=>v[1]).join(' '))"));c=p.evaluate("calls.filter(c=>c!=='hush').at(-1)[0]")
    assert speech[c]==p.evaluate("sentences(by.garden.slides[1][1])[0]") and p.locator('[data-auto] .s').count()==n and not p.locator('.said:visible').count()
    p.click(big);p.click('.talkbtn');speak('das beispiel mit den tomaten hat mir gefallen wie oft sind sie im garten');assert p.locator('.check .on').count()==2;p.click(big)
    p.click('.talkbtn');speak('tomaten sind leicht');p.click(big);assert 'до 16 баллов' in p.inner_text('#root');p.evaluate('st.auto=false')
    # What fits only before or after moving to Germany
    p.evaluate("home();st.place='k';open_('mePick',{m:1})");a=p.inner_text('#root');p.evaluate("st.place='d';render()");b2=p.inner_text('#root');assert 'Astana' in a and 'seit zwei Jahren' not in a and 'Astana' not in b2 and 'seit zwei Jahren' in b2;p.evaluate("st.place='k'")
    # Quick questions: the answer is counted
    p.evaluate("home();open_('blitz',{i:-1})");p.click(big);p.click('.talkbtn');speak('ich finde das gut weil kinder dort freunde finden');assert 'weil' in p.inner_text('.chips');p.click(big)
    for i in range(9):p.evaluate('swap({said:{}})');p.click(big)
    assert '9 слов' in p.inner_text('#root') and 'weil' in p.inner_text('#root')
    # Words: new ones are shown first, a mistake asks the word again and leaves it unknown, the others come back later
    p.evaluate("home();open_('vocab')");p.fill('.find','umzug');assert p.locator('.entry').count()>=1 and 'переезд' in p.inner_text('#found') and not p.locator('#sets').is_visible();p.fill('.find','')
    assert p.locator('#sets').is_visible();p.evaluate('drillNew(3)');w=p.evaluate('view.list');assert len(w)==10 and p.evaluate('view.q.map(x=>x[0]).join()')==','.join((['card']*5+['mean']*5)*2+['back']*10)
    right="choices(wordBy[view.q[view.i][1]],4).findIndex(o=>o.de===view.q[view.i][1])";wrong=False
    while p.evaluate('view.i<view.q.length'):
        if p.evaluate("view.q[view.i][0]")!='card':
            k=p.evaluate(right);assert p.locator('.choice button').count()==4
            if not wrong:p.locator('.choice button').nth((k+1)%4).click();assert not p.locator(big).count() and p.locator('.choice .wrong').count()==1;wrong=p.evaluate('view.q[view.i][1]')
            p.locator('.choice button').nth(k).click();assert p.locator('.choice .good').count()==1
        p.click(big)
    assert p.evaluate('learned()')==9 and p.evaluate('w=>st.words[w]',wrong)==0 and p.evaluate('w=>st.wait[w]-today()',w[1])==1 and '9 слов' in p.inner_text('#root')
    p.click(big);assert p.evaluate('view.list')[0]==wrong
    p.evaluate("for(const k in st.wait)st.wait[k]=today();drillNew(4,1)");assert p.evaluate('view.list.filter(k=>knows(wordBy[k])).length')==6
    same=p.evaluate("deck.filter(w=>[3,4].some(n=>{const o=choices(w,n);return o.length!==n||new Set(o.map(x=>x.ru)).size!==n||o.filter(x=>x.de===w.de).length!==1})).map(w=>w.de)");assert not same,same[:20]
    bare=p.evaluate("ranked.filter(t=>wordsIn(lines(t).map(x=>x.v[1]).join(' '),14).length<4).map(t=>t.id)");print('Topics with few words',bare)
    p.evaluate("home();open_('pair',{k:'street',i:0})");p.locator('.notes .point').nth(1).click();p.click(big);assert p.locator('.notes .on').count()==1 and p.locator('.notes .point').nth(1).get_attribute('aria-pressed')=='true'
    p.evaluate("home();solo('street')");assert not p.locator('.notes .on').count()
    # 7. Plan: a finished topic comes back the next day, then after three days
    p=start({});p.evaluate("for(const s of ['learn','build','try','speech'])finishStep(by.kita,s)");assert p.evaluate("st.due.kita[0]-today()")==1 and p.evaluate('st.day[1]')==1
    p.evaluate("st.due.kita[0]=today();home()");p.click('.again');assert p.evaluate("view.s==='try'&&view.k==='kita'")
    p.evaluate("finishStep(by.kita,'try')");assert p.evaluate("st.due.kita[0]-today()")==3
    p.evaluate("home();open_('plan')");day=p.evaluate("new Date((today()+13)*864e5).toISOString().slice(0,10)");p.fill('input[type=date]',day);p.locator('input[type=date]').dispatch_event('change')
    assert '13 дней' in p.inner_text('.days').replace('\n',' ') and p.evaluate('dayPlan().need')==5
    assert not errors,errors
    print('Screens',views,'way through a topic, voice, exam, saved data: passed')
