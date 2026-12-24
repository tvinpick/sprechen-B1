'use strict';
const $=id=>document.getElementById(id);
const root=$('root'), overlay=$('overlay');
const esc=s=>String(s??'').replace(/[<>&"']/g,x=>({'<':'&lt;','>':'&gt;','&':'&amp;','"':'&quot;',"'":'&#39;'}[x]));
const de=(s,cl='')=>'<div class="de '+cl+'" lang="de">'+esc(s)+'</div>';
const pick=a=>a[Math.floor(Math.random()*a.length)],sceneFor=id=>scenes.find(s=>s.id===id);
const fmt=t=>Math.floor(Math.max(0,t)/60).toString().padStart(2,'0')+':'+(Math.max(0,Math.floor(t))%60).toString().padStart(2,'0');
function day(d=new Date()){return Math.floor(Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())/86400000)}
function shortDate(t){let d=new Date(t*86400000);return d.getUTCDate()+' '+['янв','фев','мар','апр','мая','июн','июл','авг','сен','окт','ноя','дек'][d.getUTCMonth()]}
const exams={
 all:{name:'Общий',title:'Пока не знаю',sub:'Совместные планы и неожиданные вопросы',kinds:['plan','rescue'],parts:[],prep:0,time:0},
 dtz:{name:'DTZ',title:'DTZ · A2–B1',sub:'Deutsch-Test für Zuwanderer',kinds:['self','photo','plan','rescue'],parts:['Представиться и ответить на уточнение','Описать фото и рассказать о своём опыте','Обсудить и составить общий план'],prep:0,time:16,assess:'Важны выполнение задания, понятность произношения и интонации, беглость, грамматика и словарный запас.',ref:'g.a.s.t. · DTZ Übungssatz 1, октябрь 2026 г., с. 28–36, 44–46'},
 telc:{name:'telc B1',title:'telc Deutsch B1',sub:'Zertifikat Deutsch',kinds:['meet','discuss','plan','rescue'],parts:['Познакомиться и задать вопросы друг другу','Пересказать текст, обсудить мнения и свой опыт','Спланировать дело вместе и распределить задачи'],prep:20,time:15,assess:'Проверяют, как ты выражаешь мысли, выполняешь задачу и взаимодействуешь, насколько правильно и понятно говоришь.',ref:'telc Deutsch B1 · Zertifikat Deutsch, Übungstest 1, код 5061. Это отдельный экзамен от telc Deutsch A2·B1.'},
 goethe:{name:'Goethe',title:'Goethe-Zertifikat B1',sub:'Также ÖSD Zertifikat B1 (ZB1)',kinds:['guide','plan','talk','feedback','rescue'],parts:['Спланировать что-то вместе с партнёром','Выбрать одну из двух тем и выступить по пяти пунктам','Ответить на вопросы, дать отзыв и спросить партнёра'],prep:15,time:15,assess:'Проверяют выполнение задания, взаимодействие, словарный запас и уместность речи, грамматику и произношение. Выступай свободно, опираясь на ключевые слова.',ref:'Goethe-Institut · B1 Modellsatz Erwachsene, Sprechen. Для тренировки взят формат Goethe.'}
};
const kinds={guide:['По шагам','mic','mint'],life:['Переезд','person','blue'],plan:['Общий план','train','mint'],self:['О себе','person','blue'],photo:['Фото и опыт','photo','apricot'],meet:['Знакомство','chat','mint'],discuss:['Обсуждение','study','lilac'],talk:['Презентация','mic','blue'],feedback:['Отзыв и вопрос','chat','apricot'],rescue:['Неожиданности','ring','apricot']};
const skills={reason:'Объяснять причины',offer:'Предлагать решение',ask:'Задавать вопросы',close:'Завершать план',self:'Представляться',exp:'Делиться опытом',photo:'Описывать фото',summary:'Пересказывать мысль',say:'Выражать мнение',talk:'Выступать по плану',feedback:'Давать отзыв',repair:'Выходить из паузы'};
let toastID,toastTime=0;
function toast(msg,ms=3200){clearTimeout(toastID);$('toast').textContent=msg;toastID=setTimeout(()=>$('toast').textContent='',ms)}
const defaults=()=>({exam:'goethe',srs:{},days:{},done:{},cursor:{},mocks:[],auto:true,rate:100,hidden:false,last:null});
let st=defaults();
try{st=Object.assign(st,JSON.parse(localStorage.getItem('sprechen-v1')||'{}'))}catch(e){toast('На устройстве не удалось открыть прогресс.')}
function save(){try{localStorage.setItem('sprechen-v1',JSON.stringify(st))}catch(e){toast('Прогресс пока сохраняется только до закрытия приложения.')}}
const course=()=>exams[st.exam],available=()=>scenes.filter(s=>course().kinds.includes(s.kind));
const cardId=(s,i)=>s.id+'.'+i;
function allRefs(){return scenes.flatMap(s=>s.cards.map((c,i)=>({s,i,c,key:cardId(s,i),r:st.srs[cardId(s,i)]})))}
const records=()=>allRefs().filter(x=>x.r);
const due=()=>records().filter(x=>x.r.due<=day()).sort((a,b)=>a.r.due-b.r.due||a.r.level-b.r.level);
const today=()=>st.days[day()]||{n:0,sec:0,solo:0};
let page='home',filter='',listScroll=0,mode='menu',run=null,tempPrep=null,lastReport=null;
function iconBtn(n,fn,label,cls=''){return '<button class="iconbtn '+cls+'" aria-label="'+esc(label)+'" onclick="'+fn+'">'+ic(n)+'</button>'}
function btn(label,fn,ico='',cls='primary'){return '<button class="'+cls+'" onclick="'+fn+'">'+(ico?ic(ico,cls.includes('mini')?18:22):'')+label+'</button>'}
function row(title,desc,ico,fn,style='mint',suffix='',cls=''){return '<button class="listrow '+cls+'" onclick="'+fn+'"><span class="tile '+style+'">'+ic(ico,23)+'</span><span class="fill"><b>'+title+'</b><small>'+desc+'</small></span>'+suffix+ic('go',18)+'</button>'}
function meter(n,max){return '<div class="meter"><div style="width:'+Math.min(100,100*n/Math.max(1,max))+'%"></div></div>'}
function heading(t,action=''){return '<div class="heading between"><h2>'+t+'</h2>'+action+'</div>'}
function sel(){return `<button class="selector" onclick="selectExam()">${course().name} ${ic('down',16)}</button>`}
function nav(){return '<nav>'+[['home','Сегодня'],['study','Практика'],['exam','Экзамен'],['stat','Прогресс']].map(([n,label])=>`<button onclick="go('${n}')" class="${n===page?'sel':''}"><span>${ic(n,21)}</span>${label}</button>`).join('')+'</nav>'}
function titlebar(){return `<header class="top"><div class="row brand">${logo}<div>Sprechzeit <span>B1</span></div></div><div class="row" style="gap:2px">${sel()}${iconBtn('tune','settings()','Настройки')}</div></header>`}
function modal(title,html){
 overlay.innerHTML=`<div class="shade" onclick="if(event.target===this)closeSheet()"><section class="sheet" role="dialog" aria-modal="true" aria-label="${esc(title)}"><div class="between"><h2>${title}</h2>${iconBtn('x','closeSheet()','Закрыть','light')}</div>${html}</section></div>`;
 document.body.style.overflow='hidden';root.inert=true
}
function closeSheet(){overlay.innerHTML='';document.body.style.overflow='';root.inert=false;hush()}
function go(p,keep=false){
 closeSheet();release();run=null;mode='menu';tempPrep=null;
 if(p!=='study'||!keep)filter='';page=p;
 root.innerHTML='<section class="screen">'+titlebar()+({home,study,exam,stat})[p]()+'</section>'+nav();
 window.scrollTo(0,p==='study'&&keep?listScroll:0);
}
function profileRows(withAll=true){
return '<div class="list border">'+Object.entries(exams).filter(([id])=>withAll||id!=='all').map(([id,e])=>row(e.title,e.sub,id===st.exam?'yes':'exam',`setExam('${id}')`,id===st.exam?'mint':'light','',id===st.exam?'active':'')).join('')+'</div>'
}
function selectExam(){modal('Какой у тебя экзамен?','<p class="sm muted mb">Сверь название с приглашением. Пройденные задания сохранятся при смене формата.</p>'+profileRows()+'<div class="note mt">Если точного названия нет, выбери общий режим. Он начнётся с совместного планирования.</div>')}
function setExam(id){st.exam=id;save();filter='';listScroll=0;go(page)}
function settings(){
 modal('Настройки',`<div class="list border">
 ${row('Формат экзамена',course().title,'exam','selectExam()','mint')}
 ${row('Слушать при открытии',st.auto?'Озвучка включена':'Нажимай «Слушать» вручную','sound',"toggle('auto')",'blue',st.auto?ic('yes',19):'')}
 ${row('Скорость немецкой речи',st.rate===78?'Медленнее · 0,78×':'Обычная · 1×','clock',"toggle('rate')",'apricot')}
 ${row('Сначала на слух',st.hidden?'Текст можно открыть по кнопке':'Вопрос показан сразу','eye',"toggle('hidden')",'lilac',st.hidden?ic('yes',19):'')}</div>
 <div class="note mt"><b>На этом устройстве</b><p class="mt6">Микрофон включается только по нажатию. Запись доступна до смены задания или новой попытки. Распознавание немецкой речи работает без интернета и может ошибаться. В прогресс записываются только результаты и длительность.</p></div>
 <details class="item mt"><summary>Об этой версии</summary><p class="sm">Sprechzeit B1 · 2.0. Учебные сценарии составлены для самостоятельной практики. Это независимый тренажёр. Реплики заранее озвучены, часть ответвлений зависит от слов. Свободного диалога с ИИ здесь нет.</p><p class="sm mt">Немецкая речь — Piper, Thorsten Voice. Распознавание — Vosk small de 0.15. Фото — Pexels. Шрифт — Manrope. Лицензии в assets/notices и assets/www/OFL.txt.</p></details>
 ${window.Voice?btn("Открыть простой режим","Voice.simpleMode()","","secondary mt"):""}
 ${btn('Сбросить прогресс','askReset()','','link wide')}`)
}
function toggle(k){st[k]=k==='rate'?(st.rate===78?100:78):!st[k];save();settings()}
function askReset(){modal('Сбросить прогресс?','<p class="mb">История тренировок, повторы и настройки полного режима будут удалены.</p>'+btn('Оставить всё','closeSheet()')+btn('Да, сбросить всё','resetAll()','','link wide mt6'))}
function resetAll(){st=defaults();save();go('home')}
function recommend(){
 const pool=available(),last=sceneFor(st.last);
 if(last&&pool.includes(last)&&st.cursor[last.id]>0)return last;
 if(!st.done.first&&st.exam==='goethe')return sceneFor('first');
 if(st.last==='first'&&st.done.first&&!st.done.pgerman&&st.exam==='goethe')return sceneFor('pgerman');
 if(!st.done.trip&&st.exam==='all')return sceneFor('trip');
 const seq=course().kinds;
 let idx=last&&pool.includes(last)?(seq.indexOf(last.kind)+1)%seq.length:0;
 for(let j=0;j<seq.length;j++){let s=pool.find(x=>x.kind===seq[(j+idx)%seq.length]&&!st.done[x.id]);if(s)return s}
 return [...pool].sort((a,b)=>(st.done[a.id]||0)-(st.done[b.id]||0))[0]
}
function home(){
 let s=recommend(),n=today().n,ds=due(),i=st.cursor[s.id]||0, todo=ds.length;
 let isGuide=s.id==='first',goal=5;let banner=todo?'Время\nповторить':isGuide?'Моя первая\nпрезентация':s.id==='trip'?'Поездка в\nБамберг':s.title;
 let sub=todo?'Начни со сложного. Попробуй ответить без подсказки.':isGuide?'Как лучше учить немецкий? Собери выступление из пяти коротких ответов.':s.id==='trip'?'Макс предлагает субботу, а ты работаешь. Договоритесь о другом дне.':s.goal;
 let chosen=todo?ds.slice(0,4).length:s.cards.length-i;
 let rev=records().sort((a,b)=>a.r.due-b.r.due)[0];
 return `<div class="hi between"><div><h1>${n>=goal?'Цель выполнена!':'Привет, Александр!'}</h1><p class="muted">${n>=goal?'Сегодня ответов · '+n:'Цель на сегодня — 5 ответов'}</p></div><div class="donut" style="--per:${Math.min(n*20,100)}%"><span>${n>=goal?ic('yes',22):n+' / 5'}</span></div></div>
 <section class="hero"><div class="scene">${landscape()}<div class="tiny">${ic(todo?'loop':'mic',15)} ${todo?'ПОВТОРЕНИЕ':isGuide?'GOETHE B1':kinds[s.kind][0]} · ${chosen} ${chosen===1?'ШАГ':chosen===5?'ШАГОВ':'ШАГА'}</div><h1>${banner}</h1></div><div class="hero-bottom"><p>${sub}</p>${btn((todo?'Повторить сейчас':i?'Продолжить':isGuide?'Начать с первой фразы':'Начать разговор')+' '+ic('next',20),todo?'reviews()':"start('"+s.id+"')",'mic','primary pale')}</div></section>
 ${heading('Быстрый доступ',btn('Все темы',"go('study')",'','link'))}
 <div class="list border">${st.exam==='goethe'?row('Беседа о переезде','Семья, Казахстан, документы','person','lifeInfo()','blue'):''}${row('Если растерялся','Не понял вопрос или забыл слово','ring','showSos()','apricot')}
 ${row(todo?'Следующая тема':'Повторение',todo?s.title:rev?'Следующий раз · '+shortDate(rev.r.due):'Здесь появятся твои трудные фразы',todo?'chat':'loop',todo?"start('"+s.id+"')":'reviews()','mint')}</div>
 ${st.exam==='all'?btn('Выбрать формат экзамена','selectExam()','exam','link wide mt6'):btn('Как пройдёт мой экзамен',"go('exam')",'info','link wide mt6')}`
}
function study(){
 const subset=filter?scenes.filter(s=>s.kind===filter):course().kinds.flatMap(k=>scenes.filter(s=>s.kind===k));
 const labels=Object.keys(kinds);
 return `<h1 class="mt6">Практика</h1><p class="sm muted mt6">${filter?'Выбрано по теме':'Подборка для тебя · '+course().name}. Можно открыть любой раздел.</p><div class="chips">${[['','Мой формат'],...labels.map(k=>[k,kinds[k][0]])].map(([k,v])=>btn(v,"chooseKind('"+k+"')",'','chip '+(k===filter?'sel':''))).join('')}</div>
 ${btn('Случайная ситуация', "randomTopic()",'random','secondary')}
 ${heading('Ситуации · '+subset.length,btn('Фразы SOS','showSos()','ring','link'))}
 <div class="list border">${subset.map(s=>{let k=kinds[s.kind],p=st.cursor[s.id]||0;return row(s.title,k[0]+' · '+(p?'с шага '+(p+1):s.cards.length+' '+(s.cards.length===1?'шаг':s.cards.length===5?'шагов':'шага')),st.done[s.id]?'yes':k[1],"start('"+s.id+"')",st.done[s.id]?'mint':k[2])}).join('')}</div>`
}
function chooseKind(k){filter=k;listScroll=0;go('study',true)}
function randomTopic(){start(pick(filter?scenes.filter(s=>s.kind===filter):available()).id)}
function showSos(){
 if(isBusy())return;
 if(run&&run.sub==='prompt')run.help=true;
 modal('Если растерялся',`<p class="sm muted mb">Нажми на динамик, чтобы услышать фразу. Вежливое Sie подходит для экзаменатора.</p>
 ${!run?btn('Отработать в разговоре',"start('help')",'mic','primary mb'):''}
 ${sos.map(([q,t,tr])=>`<div class="item"><div class="between"><span class="caption green">${t}</span>${audioBtn(q)}</div>${de(q)}<p class="sm muted mt6">${tr}</p></div>`).join('')}`)
}
function reviews(){
 let d=due();
 if(d.length)return launch(d.slice(0,4).map(x=>[x.s.id,x.i]),'review');
 const rec=records().sort((a,b)=>a.r.due-b.r.due);
 modal('Повторение',`<div class="note">После ответа ты выбираешь, легко ли было говорить. Трудные фразы возвращаются сегодня. Для самостоятельных ответов интервал растёт от одного дня до трёх, семи, четырнадцати и тридцати дней.</div>
 ${rec.length?heading('Ближайшие повторы')+'<div class="list border">'+rec.slice(0,6).map(x=>row(x.s.title,skills[x.c.skill]+' · '+shortDate(x.r.due),'loop',"single('"+x.s.id+"',"+x.i+")")).join('')+'</div>':'<p class="mt mb">Пока повторять нечего. Начни с одного разговора.</p>'+btn('Первая тренировка',"start('"+recommend().id+"')",'mic')}`)
}
function single(id,i){launch([[id,i]],'review')}
function stat(){
 let all=Object.values(st.days),r=records(),d=due(),sum=key=>all.reduce((a,x)=>a+(x[key]||0),0),days=Array.from({length:7},(_,i)=>day()-6+i),max=Math.max(5,...days.map(t=>st.days[t]?.n||0));
 const seen=Object.keys(skills).filter(k=>r.some(x=>x.c.skill===k));
 return `<h1 class="mt6 mb">Твой прогресс</h1>
 <div class="card dark"><div class="between">${[['Ответы',sum('n')],['Без помощи',sum('solo')],['Записано',fmt(sum('sec'))]].map(([l,v])=>'<div><div class="big">'+v+'</div><div class="sm muted">'+l+'</div></div>').join('')}</div><p class="sm muted mt">Количество тренировочных ответов и время записи в минутах и секундах.</p></div>
 <div class="card mt"><div class="between mb"><h3>Последние 7 дней</h3><span class="badge">${days.filter(t=>st.days[t]).length} из 7</span></div><div class="week">${days.map(t=>{let n=st.days[t]?.n||0;return '<div class="day"><b>'+n+'</b><i class="'+(n?'':'zero')+'" style="height:'+Math.max(4,64*n/max)+'px"></i>'+['Вс','Пн','Вт','Ср','Чт','Пт','Сб'][new Date(t*86400000).getUTCDay()]+'</div>'}).join('')}</div></div>
 <div class="border mt">${row('Повторить · '+d.length,d.length?'Начать со сложных ответов':'Открыть расписание','loop','reviews()')}</div>
 ${heading('По навыкам')}<p class="sm muted mb">Доля последних попыток по каждому заданию, которые ты отметил как самостоятельные. Это самооценка, без прогноза баллов.</p>
 ${seen.length?'<div class="card stack">'+seen.map(k=>{let ss=r.filter(x=>x.c.skill===k),n=ss.filter(x=>x.r.free).length;return '<div><div class="between sm mb6"><b>'+skills[k]+'</b><span>'+n+' из '+ss.length+'</span></div>'+meter(n,ss.length)+'</div>'}).join('')+'</div>':btn('Попробовать разговор',"start('"+recommend().id+"')",'mic')}
 ${st.mocks.length?heading('Репетиции')+'<div class="card stack">'+st.mocks.slice(-6).reverse().map(m=>'<div class="between sm"><b>'+exams[m.exam].name+' · '+shortDate(m.date)+'</b><span>'+m.n+'/'+m.total+' ответов · '+fmt(m.duration)+'</span></div>').join('')+'</div>':''}`
}

let playing='',sound=null,uid=0,startedAt=0,voiceState='idle',duration=0,validAudio=false,pendingText=false,waitTime=0;
function hush(){
 if(window.Voice)Voice.hush();
 if(sound){sound.pause();sound=null}
 playing='';document.querySelectorAll('.playing').forEach(e=>e.classList.remove('playing'))
}
function release(){
 hush();uid++;if(window.Voice)Voice.clear();
 voiceState='idle';duration=0;validAudio=false;pendingText=false;
}
function isBusy(){return ['opening','recording','ending'].includes(voiceState)}
function audioBtn(q,sp=0,label=''){
 const k=voices[q];return `<button data-audio="${k}" aria-label="Слушать по-немецки" class="${label?'mini':'iconbtn'} light" onclick="speak('${k}',${sp})">${ic('sound',20)}${label}</button>`
}
function speak(key,speed=0,always=false){
 if(isBusy())return;
 const prev=playing;hush();
 if(prev===key+'-'+speed&&!always)return;
 playing=key+'-'+speed;
 document.querySelectorAll('[data-audio="'+key+'"]').forEach(el=>el.classList.add('playing'));
 if(window.Voice)Voice.listen(key,speed||st.rate);
 else if(key!=='own'){sound=new Audio('voice/'+key+'.mp3');sound.playbackRate=(speed||st.rate)/100;sound.onended=()=>hush();let currentSound=sound;sound.play().catch(()=>{if(sound!==currentSound)return;hush();toast('Не удалось воспроизвести. Нажми «Слушать».')})}
}
function start(id,again=false){
 let s=sceneFor(id),i=again?0:st.cursor[id]||0;
 let list=s.cards.map((c,k)=>[id,k]).slice(i);
 launch(list,'lesson')
}
function launch(list,kind,end=0){
 if(mode==='menu')listScroll=window.scrollY;
 closeSheet();release();
 run={list,kind,idx:0,log:[],started:Date.now(),end,help:false,hidden:st.hidden,exam:st.exam};
 mode='active';newTurn()
}
function isTest(){return run?.kind==='test'}
function getSc(){return sceneFor(run.list[run.idx][0])}
function getIndex(){return run.list[run.idx][1]}
function newTurn(){
 release();
 const s=getSc(),i=getIndex();
 const c=Object.assign({},s.cards[i]);
 let prev=run.log[run.log.length-1];
 if(c.branch&&run.kind!=='review'&&prev?.id===s.id){
   let text=prev.text.toLowerCase();
   if(s.id==='trip'&&i===3)text=run.log.find(x=>x.id==='trip'&&x.i===1)?.text?.toLowerCase()||'';
   let b=c.branch.find(x=>new RegExp('(^|[^a-zäöüß])('+x[0]+')($|[^a-zäöüß])','i').test(text));
   if(i===1){
     let day=window.Voice?.actualDay?.(text);
     if(day===undefined){
       for(const hit of text.matchAll(/montag|sonntag|freitag|samstag/g)){
         const rest=text.slice(hit.index+hit[0].length).split(/montag|sonntag|freitag|samstag|aber|stattdessen|wie wäre/)[0];
         if(!/nicht|keine zeit|muss.*arbeiten/.test(rest)&&!/(?:nicht|statt) (?:am )?$/.test(text.slice(0,hit.index)))day=hit[0];
       }
     }
     b=c.branch.find(x=>x[0]===({mon:'montag',sun:'sonntag',fri:'freitag'}[day]||day));
   }
   if(i===3&&window.Voice?.actualTransport)b=Voice.actualTransport(text)==='car'?c.branch[0]:null;
   else if(b&&i===3&&/zug|bahn|lieber nicht|kein auto/.test(text))b=null;
   if(b){c.q=b[1];c.ru=b[2];if(b[3]){c.ex=b[3];c.tr=b[4];c.lead='Ich bringe … mit.';c.idea='Возьми с собой еду и напитки. Подтверди, что Макс за рулём.';c.why='Сначала подтверди задачу партнёра, затем назови свою. Глагол mitbringen разделяется на bringe … mit.'}}
 }
 Object.assign(run,{c,help:false,hint:0,pieces:0,opened:false,show:!st.hidden,tr:false,typed:'',error:'',sub:'prompt'});
 displayTurn(true);
 if(st.auto||st.hidden)speak(voices[c.q],0,true)
}
function topOf(label,sub){
 let pct=run.list.map((_,j)=>'<i class="'+(j<run.idx?'ok':j===run.idx?'now':'')+'"></i>').join('');
 return `<header class="top">${iconBtn('x','leave()','Прервать занятие','light')}<div class="center fill"><strong>${label}</strong><div class="caption muted">${sub}</div></div>${isTest()?'<span id="clock" class="badge">'+fmt((run.end-Date.now())/1000)+'</span>':iconBtn('ring','showSos()','Фразы на случай паузы','apricot')}</header><div class="segments" style="margin-left:19px;margin-right:19px">${pct}</div>`
}
function stage(heading,body,dock,scroll=true){
 const y=window.scrollY;
 root.innerHTML='<section class="stage">'+heading+'<article>'+body+'</article><footer class="dock" id="dock">'+dock+'</footer></section>';
 if(scroll)window.scrollTo(0,0);else window.scrollTo(0,y)
}
function stageTop(){
 const s=getSc(),n=run.idx+1,m=run.list.length;
 const part=s.kind==='talk'&&getIndex()>0?3:s.kind==='plan'?(st.exam==='goethe'?1:3):s.kind==='feedback'?3:['self','meet'].includes(s.kind)?1:2;
 return topOf(s.title,(isTest()?'Часть '+part:run.kind==='review'?'Повторение':kinds[s.kind][0])+' · '+n+' из '+m)
}
function promptBox(){
 const c=run.c,s=getSc(),i=getIndex(),tester=['photo','self','guide','life','talk'].includes(s.kind);
 return `<div class="prompt"><div class="between"><div class="row">${avatar(tester)}<div><b style="font-size:15px">${s.kind==='guide'?'Тренер':s.kind==='life'?'Собеседник':tester?'Экзаменатор':'Макс'}</b><div class="caption muted">${s.kind==='guide'?'Задание':tester?'Вопрос':s.kind==='feedback'?'Фрагмент выступления':'Твой собеседник'}</div></div></div>
 ${!isTest()?btn(run.show?'На слух':'Текст','showText()','eye','mini light'):''}</div>
 ${run.show?de(c.q):'<div class="center mt mb">'+btn('Показать текст','showText()','eye','link')+'</div>'}
 ${run.tr?'<p class="tr">'+esc(c.ru)+'</p>':''}
 <div class="row" style="gap:7px;flex-wrap:wrap">${audioBtn(c.q,100,'Слушать')}
 ${isTest()?'':`<button class="mini light" onclick="speak('${voices[c.q]}',78)" aria-label="Слушать медленнее">0,78×</button>${btn(run.tr?'Скрыть':'Перевод','translateQ()','','link')}`}</div></div>`
}
function instructions(){
 const s=getSc(),i=getIndex();
 let html='';
 if(s.kind==='guide')return '<div class="tiny green mb6">Шаг '+(i+1)+' · '+run.c.step+'</div><h2 class="mb6">Как лучше учить немецкий?</h2><p class="sm muted">'+['Назови тему и порядок выступления.','Расскажи о своём опыте.','Приведи пример из жизни в Казахстане.','Сравни занятия дома и в группе.','Сделай вывод и поблагодари.'][i]+'</p>';
 if(isTest()&&s.kind==='talk'&&i>0){html+=de(s.de.split(' · ')[0],'note')}else if(isTest()||['talk','discuss','self'].includes(s.kind)&&i===0){
   if(!isTest()&&i===0&&s.kind!=='discuss')html+='<p class="sm muted mb6">'+s.goal+'</p>';
   html+=de(s.de,'note')
 }else if(!isTest())html+='<p class="muted" style="font-size:14px">'+esc(s.goal)+'</p>';
 if(s.pic&&i===0)html+='<button class="photo" aria-label="Рассмотреть фото" onclick="bigPhoto()"><img src="photos/'+s.pic+'.jpg" alt="Фото для описания"><span class="bubble">'+ic('zoom',17)+'</span></button>';
 if(!isTest()&&s.kind==='talk'&&i===0)html+='<div class="sm muted mt6">Тема и план · опыт · своя страна · плюсы и минусы, мнение · итог и благодарность</div>';
 return html
}
function bigPhoto(){if(isBusy())return;modal('Фото к заданию','<img src="photos/'+getSc().pic+'.jpg" alt="Фото для описания">')}
function highlight(t){return esc(t).replace(/(^|\s)(weil|würde|könnten|muss|damit|wenn|mir|kannst|kann|aber|deshalb|dann|wie wäre es mit)(?=\s|[.,?!]|$)/ig,'$1<mark>$2</mark>')}
function example(c){
 return `<div class="card mt"><div class="between mb6"><span class="tiny green">Один из вариантов</span>${audioBtn(c.ex)}</div>
 <div class="de example" lang="de">${highlight(c.ex)}</div><p class="sm muted mt6">${esc(c.tr)}</p>
 ${c.simple?`<div style="border-top:1px solid var(--line);margin-top:14px" class="mt"><div class="between mt6"><span class="tiny green">Можно проще</span>${audioBtn(c.simple[0])}</div>${de(c.simple[0])}<p class="sm muted mt6">${esc(c.simple[1])}</p></div>`:''}
 <div class="note mt"><b>Почему так</b><p class="mt6">${esc(c.why)}</p></div></div>`
}
function hints(){
 if(!run.hint||isTest())return '';
 return `<div class="hint" id="hint"><div class="between mb6"><span class="tiny">Подсказка · ${run.hint} из 3</span><button aria-label="Скрыть подсказку" onclick="hideHint()">${ic('x',20)}</button></div><p>${esc(run.c.idea)}</p>${run.hint>1?de(run.c.lead,'lead'):''}${run.hint<3?btn(run.hint===1?'Как начать по-немецки?':'Показать пример и разбор','moreHint()','','link mt6'):''}</div>${run.hint===3?example(run.c):''}`
}
function displayTurn(scroll=false){
 if(!run)return;run.sub='prompt';
 let text=instructions()+promptBox()+hints()+builderCard();
 stage(stageTop(),text,control(),scroll);
}
function showText(){if(isBusy())return;run.show=!run.show;displayTurn()}
function translateQ(){if(isBusy())return;run.tr=!run.tr;if(run.tr)run.help=true;displayTurn()}
function moreHint(){run.help=true;run.hint=Math.min(3,run.hint+1);let n=run.hint;displayTurn();let el=n===3?document.querySelector('article .card:last-child'):$('hint');if(el)el.scrollIntoView({block:'start',behavior:'smooth'})}
function hideHint(){run.hint=0;displayTurn(true)}
function control(){
 if(voiceState==='opening')return '<p class="center muted sm mb">Подключаю микрофон…</p>'+btn('Отменить','cancelVoice()','','secondary');
 if(voiceState==='recording')return (getSc().kind==='talk'&&getIndex()===0?'<p class="sm muted mb6">Ориентир для выступления · 3 минуты</p>':'')+'<div class="between"><span class="row sm"><i class="pulse"></i> Говори по-немецки</span><b id="recTime">'+fmt((Date.now()-startedAt)/1000)+'</b></div><div id="level"><div id="volume"></div></div>'+btn('Завершить ответ','stopVoice()','stop','primary record');
 if(voiceState==='ending')return '<p class="center pad">Завершаю запись…</p>';
 const limited=run.hint>0&&run.hint<3;
 return (run.error?'<div class="note notice mb6">'+run.error+'</div>':'')+btn('Ответить голосом','beginVoice()','mic')+
 '<div class="between mt6">'+(isTest()?btn('Пропустить','skipTurn()','','mini'):btn(run.hint===3?'Скрыть пример':limited?'Дальше':'Подсказка',run.hint===3?'hideHint()':'moreHint()','bulb','mini apricot'))+
 btn('Написать','typeAnswer()','write','mini light')+btn('Сказал вслух','spoke()','','mini')+'</div>'
}
function updateDock(){if($('dock'))$('dock').innerHTML=control()}
function cancelVoice(){release();updateDock()}
function beginVoice(){
 if(isBusy()||!run)return;
 if(!window.Voice){toast('Здесь доступен ввод текста. В APK есть запись голоса.');typeAnswer();return}
 release();run.error='';voiceState='opening';waitTime=Date.now();updateDock();Voice.begin(uid)
}
function stopVoice(){if(voiceState!=='recording')return;voiceState='ending';waitTime=Date.now();updateDock();Voice.stop()}
window.voiceEvent=(id,type,v)=>{
 if(type==='played'||type==='paused'||type==='soundError'){
   if(type==='soundError')toast('Звук недоступен. Ты можешь открыть текст вопроса.');
   hush();return
 }
 if(!run||id!==uid)return;
 if(type==='recording'){
  voiceState='recording';startedAt=Date.now();updateDock();if(innerHeight<690)$('dock').scrollIntoView({block:'end'})
 }else if(type==='volume'){
  if($('volume'))$('volume').style.width=Math.min(100,Math.sqrt((+v)/22000)*100)+'%'
 }else if(type==='error'||type==='denied'){
  voiceState='idle';run.error=type==='denied'?'Нет доступа к микрофону. В настройках Android открой Sprechzeit B1 → Разрешения → Микрофон. Можно также написать ответ.':'Не удалось записать ответ. Попробуй говорить дольше секунды или выбери «Написать».';
  updateDock()
 }else if(type==='stopped'){
  duration=Math.max(1,Math.round(Number(v)/1000));voiceState='recorded';validAudio=true;pendingText=true;waitTime=Date.now();run.typed='';draft()
 }else if((type==='text'||type==='offline')&&run.sub==='draft'){
  pendingText=false;
  if($('answer')&&!$('answer').value.trim())$('answer').value=v.trim();
  if($('recognition'))$('recognition').textContent=type==='offline'?'Распознавание недоступно. Прослушай запись или напиши ответ.':v.trim()?'Если телефон ослышался, поправь текст.':'Не удалось разобрать слова. Проверь запись или впиши ответ.';
 }
};
function typeAnswer(){hush();draft(true)}
function draft(focus=false){
 run.sub='draft';
 const v=validAudio;
 let html=`<div class="note mb">${de(run.c.q)}</div><div class="between"><h2>Твой ответ</h2>${v?btn(fmt(duration),"speak('own',100)",'play','mini mint'):''}</div>
 <p class="sm muted mt6" id="recognition">${pendingText?'Распознаю на телефоне…':v?'При необходимости поправь текст.':'Проговори фразу и напиши, что получилось.'}</p>
 <textarea id="answer" placeholder="По-немецки…" rows="4" lang="de" spellcheck="false" maxlength="4000">${esc(run.typed)}</textarea>
 <div class="between">${btn('Новая запись','retryMic()','mic','link')}${v?btn('Удалить запись','retry()','x','link'):''}</div>
 <p class="sm muted mt">Запись удалится при смене задания. ${isTest()?'Разбор откроется после всех частей.':'Проверка по словам даёт ориентир. Смысл и произношение оцени сам.'}</p>`;
 stage(stageTop(),html,btn(isTest()?'Следующая реплика':'Разобрать ответ','submit()','next')+(isTest()?btn('Пропустить','skipTurn()','','link wide'):btn('Вернуться к вопросу','retry()','','link wide')));
 if(focus)$('answer').focus()
}
function retryMic(){release();run.typed='';displayTurn(true);beginVoice()}
function retry(){release();run.typed='';run.tr=false;run.hint=0;run.opened=false;run.error='';displayTurn(true)}
function spoke(){hush();run.typed='';if(isTest())return proceed(null);feedback()}
function submit(){
 const typed=$('answer').value.trim();
 if(!typed&&!validAudio){toast('Напиши хотя бы одну фразу или запиши ответ.');return}
 if(!typed&&pendingText){toast('Ещё распознаю речь. Если нужно, впиши текст сам.');return}
 run.typed=typed;
 if(isTest())proceed(null);else feedback()
}
function skipTurn(){proceed(null,true)}


function analysisOf(c,txt){
 const v=txt.toLowerCase(),norm=' '+v.replace(/[^a-zäöüß0-9]+/g,' ').trim()+' ';
 const pieces=[
 ['Причина',/ (weil|denn|deshalb|darum|deswegen|damit) /],
 ['Предложение',/ (wie wäre|schlage|wir könnten|können wir|sollen wir|wollen wir|ich würde|wir sollten|ich könnte) /],
 ['Вопрос',/ (wie wäre|wann|woher|wie viel|warum|wer |was meinst|was denk|hast du|haben sie|kannst du|könnten sie|können wir|ist das|passt|geht es|einverstanden|was hältst)/],
 ['Личный пример',/ (zum beispiel|letzte|früher|bei mir|meine erfahrung|als kind|als ich|damals|gestern|ich habe|ich bin|wir haben|wir sind)/],
 ['Мнение',/ (ich finde|ich denke|meiner meinung|ich glaube|für mich|ich meine|mir gefällt|ich persönlich|ich mag|lieber) /],
 ['Связь мыслей',/ (aber|außerdem|zuerst|danach|dann|trotzdem|zum schluss|einerseits|andererseits) /],
 ['Предположение',/ (vielleicht|wahrscheinlich|vermutlich) /],
 ['Благодарность',/ (vielen dank|danke|dankeschön) /]
 ];
 let found=pieces.filter(([n,re])=>re.test(norm)||(n==='Вопрос'&&v.includes('?'))).map(x=>x[0]);
 let tip=c.idea,head='Проверь себя';
 if(v){
  let x=norm.match(/ weil ich (muss|kann|möchte) (arbeiten|lernen|fahren|kommen|gehen|einkaufen) /);
  if(x){head='Порядок слов после weil';tip='Для экзамена попробуй «weil ich '+x[2]+' '+x[1]+'». Сравни «Ich '+x[1]+' '+x[2]+'» и «weil ich '+x[2]+' '+x[1]+'». Слово «'+x[1]+'» переехало в конец причины.'}
  else if(/ (am samstag|am sonntag|danach|dann|zuerst) ich (kann|muss|möchte|habe|bin|gehe|fahre|arbeite) /.test(norm)){
   let [,a,b]=norm.match(/ (am samstag|am sonntag|danach|dann|zuerst) ich (kann|muss|möchte|habe|bin|gehe|fahre|arbeite) /);
   head='Когда время стоит первым';tip='Попробуй «'+a.replace('samstag','Samstag').replace('sonntag','Sonntag').replace(/^./,z=>z.toUpperCase())+' '+b+' ich …». После указания времени в таком предложении идёт глагол, а уже за ним ich.'
  }else if(c.q.startsWith('Wollen wir am Samstag nach Bamberg')&&!/ (sonntag|montag|dienstag|mittwoch|donnerstag|freitag|morgen|nächste|ander|später|stattdessen)/.test(norm)){
   head='Проверь, есть ли другой вариант';tip='Если ты только отказал, собеседник пока не знает, как быть дальше. Добавь конкретный день. Например, «Wie wäre es mit Sonntag?»'
  }else if(c.skill==='ask'&&!found.includes('Вопрос')){head='Передай слово партнёру';tip='В расшифровке я не нашёл явного вопроса. Если ты ещё его не задал, попробуй «Was meinst du?» или вежливо «Was meinen Sie?»'}
  else if(c.skill==='talk'&&norm.includes(' präsentation ')&&!found.includes('Благодарность')&&c.q.includes('Präsentation')&&!c.step){head='Как завершить выступление';tip='Проверь, есть ли в конце вывод и благодарность слушателям. Можно закончить словами «Vielen Dank fürs Zuhören».'}
 }
 return `<div class="note mt"><b>${head}</b><p class="mt6">${esc(tip)}</p></div>${found.length?'<div class="caption muted mt mb6">Возможные элементы ответа по словам</div><div class="tags">'+found.map(x=>'<span>'+x+'</span>').join('')+'</div>':''}`
}
function feedback(){
 hush();run.sub='feedback';
 const c=run.c;
 let head=`<div class="between"><h2>Разбор ответа</h2>${validAudio?btn(fmt(duration),"speak('own',100)",'play','mini mint'):''}</div>`;
 let html=head+`<div class="card mt"><div class="tiny green mb6">Твоя реплика</div>${run.typed?de(run.typed):'<p class="sm muted">Без расшифровки. Сравни свой ответ с примером.</p>'}
 <div class="between">${btn('Исправить текст','editDraft()','write','link')}${btn('Повторить','retry()','loop','link')}</div></div>
 ${analysisOf(c,run.typed)}${example(c)}
 <p class="sm muted mt">Можно сказать иначе. Сверь смысл и прослушай свой ответ. Тренажёр не ставит баллы за произношение.</p>`;
 stage(stageTop(),html,`<div class="center caption mb6">${run.help?'С подсказкой · ещё раз завтра':'Как получилось ответить?'}</div><div class="pair grade">${btn('Повторить сегодня','proceed(0)','','secondary')}${btn(run.help?'Дальше':'Получилось','proceed(1)','next')}</div>`)
}
function editDraft(){hush();draft(true)}
function noteResult(x,level){
 const todayId=day(),key=x.id+'.'+x.i,old=st.srs[key],free=level===1&&!x.help;
 const newLevel=free?Math.min(5,(old?.level||0)+1):0,days=level===0?0:([1,1,3,7,14,30][newLevel]);
 st.srs[key]={due:todayId+days,level:newLevel,free,tries:(old?.tries||0)+1};
 if(!st.days[todayId])st.days[todayId]={n:0,sec:0,solo:0};
 let d=st.days[todayId];d.n++;d.solo+=Number(free);d.sec+=x.sec;
 if(run.kind==='lesson'){
  st.last=x.id;st.cursor[x.id]=x.i+1;
  if(st.cursor[x.id]>=sceneFor(x.id).cards.length){st.done[x.id]=(st.done[x.id]||0)+1;st.cursor[x.id]=0}
 }
 x.free=free;x.due=todayId+days;save()
}
function proceed(level,skip=false){
 if(!run||mode!=='active')return;
 let x={c:run.c,id:getSc().id,i:getIndex(),text:skip?'':run.typed,help:run.help,sec:skip?0:duration,skip};
 run.log.push(x);
 if(!isTest())noteResult(x,level);
 run.idx++;
 if(run.idx===run.list.length)finish();else newTurn()
}
function finish(timed=false){
 if(!run||mode!=='active')return;
 release();closeSheet();mode='result';
 const log=run.log,hard=log.filter(x=>x.due===day()),free=log.filter(x=>x.free).length,sec=log.reduce((a,x)=>x.sec+a,0),n=log.filter(x=>!x.skip).length;
 let examDone=isTest(),guide=run.kind==='lesson'&&log[0]?.id==='first';
 if(examDone){
   st.mocks.push({date:day(),exam:run.exam,total:run.list.length,n,duration:Math.min(Math.round((Date.now()-run.started)/1000),course().time*60)});save()
 }
 let next=guide?sceneFor('pgerman'):recommend(),miss=run.list.length-n;
 let text=examDone?(timed?'Время вышло':'Репетиция завершена'):guide?'Пять шагов пройдены':'Готово, Александр!';
 const report=examDone?'<p class="muted mt6">Ответов '+n+' из '+run.list.length+' · осталось '+miss+'. Время '+fmt(st.mocks[st.mocks.length-1].duration)+'</p>':'<p class="muted mt6">Самостоятельно · '+free+' из '+n+' &nbsp; +'+n+' к цели</p>';
 let follow=examDone?'<div class="note mt">'+course().assess+' По очереди раскрой свои ответы ниже. Расшифровка может ошибаться. После выхода тексты удалятся.</div>':
 (guide?'<div class="note mt">Теперь собери пять частей в одну речь. Говори около трёх минут. В конце прозвучит вопрос по теме.</div>':
 '<div class="note mt">'+(hard.length?'Ещё раз сегодня · '+hard.length+'. Попробуй без примера.':'Ближайшее повторение · '+shortDate(Math.min(...log.map(x=>x.due)))+'. В следующий раз начни своими словами.')+'</div>');
 let action=examDone?btn('Закончить',"go('stat')",'yes'):guide?btn('Сказать всё целиком',"start('pgerman',true)",'mic'):hard.length?btn('Повторить сложное','repeatHard()','loop'):btn('Дальше · '+next.title,"start('"+next.id+"')",'next');
 const rows=(examDone?run.list.map(([id,i],j)=>log[j]||{id,i,c:sceneFor(id).cards[i],skip:true}):log).map((x,j)=>`<details class="item"><summary>${j+1}. ${x.c.step||skills[x.c.skill]} <span class="caption muted">${x.skip?'· пропуск':examDone?'':x.free?'· сам':'· повтор'}</span></summary>${de(x.c.q,'sm')}<p class="tr mt6">${esc(x.c.ru)}</p>${x.text?'<div class="tiny green mt mb6">Твой ответ</div>'+de(x.text):''}${analysisOf(x.c,x.text||'')}${example(x.c)}${btn('Отработать отдельно',"single('"+x.id+"',"+x.i+")",'mic','secondary mt')}</details>`).join('');
 root.innerHTML=`<section class="screen" style="padding-bottom:23px"><header class="top">${logo}<span class="badge">${examDone?course().name:sec?'Запись · '+fmt(sec):'Тренировка'}</span>${iconBtn('x',"go('home')",'На главную','light')}</header><h1>${text}</h1>${report}${follow}<div class="mt">${action}</div>${btn('На главную',"go('home')",'home','link wide mt6')}${heading('Разбор по шагам')}${rows}</section>`;
 window.scrollTo(0,0)
}
function repeatHard(){launch(run.log.filter(x=>x.due===day()).map(x=>[x.id,x.i]),'review')}
function leave(){
 if(isBusy()){if(voiceState==='recording')stopVoice();else if(voiceState==='opening')cancelVoice();return}
 if(mode==='result'||mode==='prep'){go(page,true);return}
 hush();
 modal('Выйти из занятия?',`<p class="mb">${isTest()?'Текущая репетиция не сохранится.':'Завершённые ответы уже сохранены. Текущая запись удалится.'}</p>${btn('Продолжить','closeSheet()')}${btn('Выйти',"go(page,true)",'','link wide mt6')}`)
}
function backInApp(){
 if(overlay.innerHTML){closeSheet();return true}
 if(mode!=='menu'){leave();return true}
 if(page==='home')return false;
 go('home');return true
}
function exam(){
 const e=course();
 if(st.exam==='all')return '<h1 class="mt6 mb">Репетиция</h1><p class="muted mb">Выбери формат. Если в задании есть презентация, попробуй Goethe B1. Уточни название по приглашению.</p>'+profileRows(false)+lifeEntry();
 return `<h1 class="mt6 mb">Репетиция экзамена</h1>
 <div class="card dark"><div class="tiny mb6" style="color:#b4edca">Устная часть</div><h2>${e.title}</h2><p class="sm mt muted">${e.prep?'Подготовка · '+e.prep+' мин':'Без подготовки'}<br>Разговор в паре · около ${e.time} мин</p>
 <ol>${e.parts.map(t=>'<li>'+t+'</li>').join('')}</ol>
 ${btn('Начать репетицию','prepare()','play','primary pale')}</div>
 <p class="note mt">Здесь ты отвечаешь один, партнёра заменяют записанные реплики. ${st.exam==='goethe'?'Вместо полной презентации партнёра прозвучит короткий отрывок. ':''}Таймер ограничивает время всей репетиции. Подсказки отключатся до разбора.</p>
 ${heading('Как готовиться')}<div class="card"><p class="sm">${e.assess}</p><p class="sm muted mt6">${e.ref}</p></div>
 ${st.exam==='goethe'?btn('Презентация по шагам',"start('first',true)",'mic','secondary mt'):''}${lifeEntry()}${btn('Другой формат','selectExam()','','link wide mt6')}`
}
function lifeEntry(){return '<div class="border mt">'+row('Беседа о переезде','Семья, Казахстан, документы','person','lifeInfo()','blue')+'</div>'}
function lifeInfo(){
 modal('Беседа о переезде','<div class="note mb">Здесь тренируем свободную речь. Это авторские ситуации, они не входят в пробник Goethe. Формат проверки языка зависит от твоего дела и запроса BVA.</div><div class="list border">'+scenes.filter(s=>s.kind==='life').map(s=>row(s.title,'3 вопроса · отвечай своими словами','chat',"start('"+s.id+"')",'mint')).join('')+'</div><p class="sm muted mt">Пользуйся только верными сведениями о своей семье. Если не помнишь дату, так и скажи. Для практики не нужно загружать документы.</p>')
}
function prepare(){
 const rand=k=>pick(scenes.filter(s=>s.kind===k)),s=rand('plan'),e=course();
 let list=st.exam==='dtz'?[rand('self'),rand('photo'),s]:st.exam==='telc'?[rand('meet'),rand('discuss'),s]:[s,rand('talk'),rand('feedback')];
 if(!e.prep)return beginExam(list);
 let opt=list[1],other=pick(scenes.filter(o=>o.kind==='talk'&&o!==opt));
 tempPrep={end:Date.now()+e.prep*60000,list,opts:[opt,other]};mode='prep';
 let page2=st.exam==='goethe'?`<h3 class="mt mb6">Выбери одну тему</h3>${tempPrep.opts.map((v,i)=>'<button class="choice secondary mt6 left" onclick="selectTalk('+i+')" id="opt'+i+'">'+v.de.split(' · ')[0]+'</button>').join('')}<div class="note mt6" lang="de">${opt.de.split(' · ').slice(1).join(' · ')}</div>`:'';
 let body=list.slice(0,st.exam==='goethe'?1:3).map((s,i)=>'<div class="card mb6"><span class="caption green">Teil '+(i+1)+'</span>'+de(s.de,'mt6')+'</div>').join('')+page2;
 stage('<header class="top">'+iconBtn('x','leave()','Выход','light')+'<h3>Подготовка</h3><span class="badge" id="clock">'+fmt(e.prep*60)+'</span></header>',body+'<p class="sm muted mt">Сделай короткие заметки на бумаге. Проговори ответ своими словами. Когда время истечёт, разговор начнётся автоматически.</p>',btn('Готов, начать разговор','beginExam(tempPrep.list)','play'));
 if(st.exam==='goethe')selectTalk(0)
}
function selectTalk(i){
 tempPrep.list[1]=tempPrep.opts[i];
 tempPrep.list[2]=pick(scenes.filter(s=>s.kind==='feedback'&&s.id.slice(1)!==tempPrep.list[1].id.slice(1)));
 tempPrep.opts.forEach((s,j)=>{$('opt'+j).innerHTML=(i===j?ic('yes',22):'')+esc(s.de.split(' · ')[0]);$('opt'+j).style.background=i===j?'#cbf3d9':'white'})
}
function beginExam(list){tempPrep=null;launch(list.flatMap(s=>s.cards.map((c,i)=>[s.id,i])),'test',Date.now()+course().time*60000)}
setInterval(()=>{
 let now=Date.now();
 if(voiceState==='recording'&&$('recTime'))$('recTime').textContent=fmt((now-startedAt)/1000);
 if(pendingText&&now-waitTime>14000){pendingText=false;if($('recognition'))$('recognition').textContent='Речь ещё обрабатывается. Можно сразу перейти к самопроверке.'}
 if(voiceState==='ending'&&now-waitTime>8000){cancelVoice();toast('Запись прервалась. Попробуй ещё раз.')}
 let e=mode==='prep'?tempPrep?.end:mode==='active'&&isTest()?run.end:0;
 if(e&&$('clock')){$('clock').textContent=fmt(Math.ceil((e-now)/1000));if(e<=now){if(mode==='prep')beginExam(tempPrep.list);else finish(true)}}
},300);
go('home');

function phrase(){
 if(getSc().kind!=='guide'||isTest())return null;
 return [
  [['Heute','spreche ich','darüber,','wie man','am besten','Deutsch lernt.'],'Сегодня я расскажу, как лучше учить немецкий.','После Heute сначала ставим действие spreche, затем ich. В части с wie действие lernt будет в конце.'],
  [['Am Anfang','habe ich','vor allem','neue Wörter','gelernt.'],'Сначала я в основном учил новые слова.','Habe и gelernt работают в паре. Первое ставь после слов о времени, второе завершает фразу.'],
  [['In Kasachstan','kenne ich','Menschen,','die Deutsch','in einem Kurs','lernen.'],'В Казахстане я знаю людей, которые учат немецкий на курсах.','После названия места поставь kenne. Слово die здесь значит «которые». В конце этого уточнения нужен глагол lernen.'],
  [['Ein Nachteil','ist,','dass mir','manchmal','ein Gesprächspartner','fehlt.'],'Один минус в том, что иногда мне не хватает собеседника.','В части с dass слово fehlt уходит в конец. Mir означает «мне».'],
  [['Damit','bin ich','am Ende','meiner Präsentation.','Vielen Dank','fürs Zuhören.'],'На этом я заканчиваю презентацию. Спасибо за внимание.','После Damit идёт bin. После Vielen Dank можно назвать, за что ты благодаришь.']
 ][getIndex()]
}
function builderCard(){
 if(!phrase()||run.hint)return '';
 if(!run.opened)return '<div class="border mt">'+row('Собрать фразу','Если трудно начать, сложи её из частей','study','openBuilder()','mint')+'</div>';
 let [parts,ru,why]=phrase(),n=run.pieces;
 let order=parts.length===6?[3,1,5,0,4,2]:[2,4,0,3,1];
 return `<div class="card mt" id="builder"><div class="between"><b>Собери фразу</b><button class="bubble light" aria-label="Закрыть" onclick="closeBuilder()">${ic('x',18)}</button></div><p class="sm muted mt6">${ru}</p>
 <div class="note mt de" lang="de">${parts.slice(0,n).join(' ')}${n<parts.length?' …':''}</div>
 ${n<parts.length?'<div class="chips">'+order.filter(i=>i>=n).map(i=>btn(parts[i],'piece('+i+')','','chip')).join('')+'</div><p class="caption green" id="nudge">Нажимай на части по порядку. Это один из возможных вариантов.</p>':'<p class="sm mt6">'+why+'</p><div class="row">'+btn('Скрыть и сказать','closeBuilder()','mic','link')+'</div>'}
 </div>`
}
function openBuilder(){if(isBusy())return;run.help=true;run.opened=true;run.pieces=0;displayTurn();$('builder')?.scrollIntoView({block:'nearest'})}
function closeBuilder(){if(isBusy())return;run.opened=false;displayTurn(true)}
function piece(i){
 if(isBusy())return;
 if(i!==run.pieces){$('nudge').textContent='В этом варианте дальше идёт «'+phrase()[0][run.pieces]+'». '+phrase()[2];return}
 run.pieces++;displayTurn();$('builder')?.scrollIntoView({block:'nearest'})
}

