const icons={
 home:'M3 10l9-7 9 7v9a2 2 0 0 1-2 2h-4v-7H9v7H5a2 2 0 0 1-2-2z',
 study:'M2 5c4-1 7 0 10 2 3-2 6-3 10-2v14c-4-1-7 0-10 2-3-2-6-3-10-2zM12 7v14',
 exam:'M8 5H6a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2h-2M9 3h6a1 1 0 0 1 1 1v2a1 1 0 0 1-1 1H9a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1zM8 14l3 3 5-6',
 stat:'M4 20v-6a1 1 0 0 1 1-1h1a1 1 0 0 1 1 1v6zM11 20V9a1 1 0 0 1 1-1h1a1 1 0 0 1 1 1v11zM18 20V4a1 1 0 0 1 1-1h1a1 1 0 0 1 1 1v16z',
 mic:'M9 5a3 3 0 0 1 6 0v7a3 3 0 0 1-6 0zM5 10v2a7 7 0 0 0 14 0v-2m-7 9v3m-3 0h6',
 next:'M5 12h14m-6-6 6 6-6 6',back:'M19 12H5m6-6-6 6 6 6',go:'M9 6l6 6-6 6',down:'M6 9l6 6 6-6',x:'M6 6l12 12M6 18 18 6',
 yes:'M4 12l5 5L20 6', clock:'M12 3a9 9 0 1 1-.01 0M12 7v5l3 2',
 tune:'M3 7h3m5 0h10M3 17h10m5 0h3M8.5 4.5a2.5 2.5 0 1 1-.01 0M15.5 14.5a2.5 2.5 0 1 1-.01 0',
 sound:'M3 9h4l5-4v14l-5-4H3zM16 8a6 6 0 0 1 0 8M19 5a10 10 0 0 1 0 14',
 loop:'M3 10a9 9 0 1 1 2 8M3 4v6h6M12 8v5l3 2',
 bulb:'M9 18c0-4-4-4-4-9a7 7 0 1 1 14 0c0 5-4 5-4 9zM10 21h4M12 18v-6l-2-2m2 2 2-2',
 chat:'M21 11a8 8 0 0 1-8 8h-3l-6 3 1-5a8 8 0 0 1-2-6 8 8 0 0 1 8-8h2a8 8 0 0 1 8 8zM8 9h8m-8 4h5',
 ring:'M12 2a10 10 0 1 1-.01 0M12 8a4 4 0 1 1-.01 0M5 5l4 4m6 6 4 4m0-14-4 4m-6 6-4 4',
 write:'M4 16 16 4q2-2 4 0t0 4L8 20l-5 1zM14 6l4 4M12 21h9',
 play:'M7 4v16l13-8z', stop:'M6 6h12v12H6z', random:'M3 6h2c6 0 8 12 14 12h2m-3-3 3 3-3 3M3 18h2q2 0 5-4m4-5q3-3 5-3h2m-3-3 3 3-3 3',
 photo:'M3 5h18v14H3zM3 17l6-6 5 5 3-3 4 4M15 9h.1',
 person:'M12 3a4 4 0 1 1-.01 0M4 21q0-6 8-6t8 6',
 train:'M6 17V6q0-3 3-3h6q3 0 3 3v11q0 1-2 1H8q-2 0-2-1zM6 11h12M9 15h.2M15 15h.2M9 18l-3 3m9-3 3 3',
 flag:'M5 22V4c6-4 8 4 15 0v11c-7 4-9-4-15 0',
 sun:'M12 7a5 5 0 1 1-.01 0M12 2v1m0 18v1M2 12h1m18 0h1M5 5l1 1m12 12 1 1M5 19l1-1M18 6l1-1',
 flash:'M13 2 4 14h7l-1 8 10-13h-7z', info:'M12 2a10 10 0 1 1-.01 0M12 11v5m0-9h.01',
 lang:'M3 5h12M9 3v2M5 8q2 5 7 7M13 5Q11 14 3 17m10 4 4-11 4 11m-6.5-4h5',
 eye:'M2 12q10-15 20 0-10 15-20 0M12 9a3 3 0 1 1-.01 0',
 zoom:'M3 9V3h6m6 0h6v6M3 15v6h6m6 0h6v-6',
 star:'m12 3 3 6 6 1-4.5 4.5 1 6.5-5.5-3-5.5 3 1-6.5L3 10l6-1z'
};
function ic(n,s=22){return '<svg aria-hidden="true" class="i" width="'+s+'" height="'+s+'" viewBox="0 0 24 24" fill="'+(['play','stop'].includes(n)?'currentColor':'none')+'" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="'+icons[n]+'"/></svg>'}

Object.assign(icons,{save:'M6 4Q6 3 8 3H16Q18 3 18 5V21L12 17L6 21Z',search:'M3 10a7 7 0 1 0 14 0a7 7 0 1 0-14 0M15 15l6 6',bag:'M4 8h16l1 13H3zM8 9V7a4 4 0 0 1 8 0v2',phone:'M6 4q0-2 2-2h8q2 0 2 2v16q0 2-2 2H8q-2 0-2-2zM11 18h2',desk:'M4 5h16v12H4zM2 20h20',book:icons.study,house:icons.home,run:'M8 5a8 8 0 1 0 8 14M12 5a6 6 0 0 1 6 6M2 12h19M12 4c-4 5-4 12 0 16M12 4c4 5 4 12 0 16',food:'M6 3v6a3 3 0 1 0 6 0V3M9 3v18M19 3c-3 3-4 6-4 11h4m0-11v18',plus:'M4 12h16M12 4v16',arrow:'M10 6l6 6-6 6',pen:icons.write,flip:'M4 11a8 8 0 1 1 2 7M4 4v7h7',copy:'M9 8h11v13H9zM5 16H3V3h11v2'})
const $=id=>document.getElementById(id),root=$('root'),nav=$('nav'),over=$('overlay');
const by=Object.fromEntries(themes.map(x=>[x.id,x])),types={all:'Все',talk:'Презентации',life:'Семья и переезд',plan:'Планы вдвоём',self:'О себе',discuss:'Обсуждения',photo:'По фото',guide:'Шпаргалки'};
const st=Object.assign({night:false,scale:16,ru:true,done:{},last:'kita',resume:{},fav:{},stars:{},draft:{},cards:{},days:{},quizzes:{},seen:{},built:{}},load());
function load(){try{return JSON.parse(window.Reader?.read?window.Reader.read():localStorage.getItem('themen-v3'))||{}}catch(_){return {}}}
const ranked=[...themes].sort((a,b)=>(b.n||0)-(a.n||0));
let page='home',id='kita',tab='c',filter='all',group=0,hist=[],query='',toastTimer,queue=[],qpos=0,stashed=false,ready=0,wrong=0;
function esc(s){return String(s??'').replace(/[<>&"']/g,k=>({'<':'&lt;','>':'&gt;','&':'&amp;','"':'&quot;',"'":'&#39;'}[k]))}
function day(){let d=new Date();return Math.floor(Date.UTC(d.getFullYear(),d.getMonth(),d.getDate())/86400000)}
function save(){try{let raw=JSON.stringify(st);if(window.Reader?.persist)window.Reader.persist(raw);else localStorage.setItem('themen-v3',raw)}catch(e){if(!stashed)toast('Это окно не сохраняет прогресс. Для сохранения открой приложение.');stashed=true}}
function touch(){st.days[day()]=1;save()}
function toast(t){clearTimeout(toastTimer);$('toast').textContent=t;toastTimer=setTimeout(()=>$('toast').textContent='',2900)}
function prefs(){document.documentElement.classList.toggle('night',st.night);document.documentElement.style.setProperty('--size',st.scale+'px');document.querySelector('[name=theme-color]').content=st.night?'#101e1d':'#f6f6f0';try{window.Reader?.theme(st.night)}catch(_){}}
function plusEdition(){try{return !!window.Reader?.full()}catch(_){return false}}
const fmt=K=>Object.keys(K).filter(k=>K[k]), count=K=>fmt(K).length, due=()=>Object.keys(st.cards).filter(k=>st.cards[k].d<=day()&&lookup(k)),de=t=>`<p lang="de" class="de">${esc(t)}</p>`;
function btn(title,fn,cls='',icon=''){return `<button type="button" class="action ${cls}" onclick="${fn}">${title}${icon?ic(icon,20):''}</button>`}
function icon(name,fn,label,cls=''){return `<button class="icon ${cls}" aria-label="${esc(label)}" title="${esc(label)}" onclick="${fn}">${ic(name,21)}</button>`}
function item(a,b,n,fn,style='mint',pic=''){return `<button class="item" onclick="${fn}">${pic?'<img alt="" class="miniimg" src="'+pic+'">':'<span class="avatar '+style+'">'+ic(n)+'</span>'}<span class="grow"><b>${esc(a)}</b>${b?'<span class="small">'+esc(b)+'</span>':''}</span><span class="arrow">${ic('go',18)}</span></button>`}
function heading(t,label='',cmd=''){return `<div class="section between"><h2>${t}</h2>${label?`<button class="link" onclick="${cmd}">${label} ${ic('go',14)}</button>`:''}</div>`}
function head(backLabel=''){return `<header>${backLabel?icon('back','back()','Назад')+'<span class="center">'+backLabel+'</span>':'<div class="brand"><span class="logo">'+ic('study',22)+'</span>Sprechzeit <i>B1</i></div>'}
<div class="inline">${page==='topic'?icon('save',`favorite('${id}',this)`,'Сохранить тему',st.fav[id]?'on':''):''}<button aria-label="Настройки чтения" class="icon" onclick="settings()">Aa</button></div></header>`}
function meter(n,m){return `<div class="meter"><span style="width:${Math.round(100*n/m)}%"></span></div>`}
function oneTopic(t){
 let type=types[t.type],g=st.done[t.id]?'Разобрано':st.fav[t.id]?'Сохранено':t.short?'Короткий доклад':t.type==='talk'?'5 шагов и презентация':t.type==='life'?t.a.length+' уточняющих вопросов':t.c.length+' примера';
 if(!st.done[t.id]&&t.c.length>4&&!t.slides.length&&t.type!=='life')g=t.c.length+' примеров';
 if(t.n)g+='  ·  '+said(t.n).toLowerCase();
 return item(t.t,((t.type==='talk'||t.n)&&!st.done[t.id]?g:type+'  ·  '+g),st.done[t.id]?'yes':t.art,`openTopic('${t.id}')`,['life','plan'].includes(t.type)?'tint':t.type==='talk'?'mint':'violet',t.pic)
}
function navigate(p,backable=false){
 closeSheet();if(backable)hist.push({page,id,tab,filter,group,query,y:scrollY});else{hist=[];filter='all';query='';group=0}
 page=p;render()
}
function restore(){let r=hist.pop();page=r.page;id=r.id;tab=r.tab;filter=r.filter;group=r.group;query=r.query;render(r.y)}
function back(){
 if(over.innerHTML){closeSheet();return true}
 stopClock();
 if(hist.length){restore();return true}
 if(page!=='home'){navigate('home');return true}
 return false
}
window.readerBack=back;
function render(y=0){
 prefs();
 let current=page==='topic'?'list':page==='review'||page==='quiz'?'me':page==='top'?'list':page==='upgrade'?'bank':page;
 root.innerHTML=({home,list,bank,topic,me,review,quiz,duo,top:ranking,ticket,upgrade})[page]();
 nav.innerHTML=['review','quiz','ticket','duo'].includes(page)?'':[['home','home','Сегодня'],['list','study','Темы'],['bank','chat','Фразы'],['me','save','Моё']].map(([p,i,label])=>`<button class="${current===p?'on':''}" onclick="navigate('${p}')"><span>${ic(i,21)}</span>${label}${p==='me'&&due().length?'<i class="dot"></i>':''}</button>`).join('');
 window.scrollTo(0,y)
}
function closeSheet(){over.innerHTML='';document.body.style.overflow='';root.inert=false;nav.inert=false}
function sheet(title,text){
 over.innerHTML=`<div class="sheetbg" onclick="if(event.target===this)closeSheet()"><section class="sheet" role="dialog" aria-modal="true" aria-label="${esc(title)}"><div class="between"><h2>${title}</h2>${icon('x','closeSheet()','Закрыть')}</div>${text}</section></div>`;
 document.body.style.overflow='hidden';root.inert=true;nav.inert=true
}
document.addEventListener('keydown',e=>{if(e.key==='Escape')back()});
function home(){
 let t=by[st.last]||by.kita,done=count(st.done),n=due().length;
 if(st.done[t.id])t=ranked.find(z=>z.type==='talk'&&!st.done[z.id])||ranked.find(z=>!st.done[z.id])||t;
 const example=t.q&&!t.short?t:by.kita;
 const go=`openTopic('${t.id}','${st.resume[t.id]||'c'}')`;
 return head()+`<div class="between" style="margin:3px 1px 14px"><span class="topline">Привет, Александр!</span><button class="inline small" onclick="navigate('me')">${ic('yes',16)} ${done} из ${themes.length} тем</button></div>
 <div class="hero"><div class="art">${$('art').innerHTML}</div><span class="badge">${ic('study',16)} ${st.seen[t.id]?'Продолжить':done?'Следующая тема':'Первая тема'}</span><h1>${esc(t.t)}</h1><p class="fine">${t.n?said(t.n):t.short?'Короткий доклад  ·  3 вопроса':t.slides.length?'5 шагов  ·  3 вопроса  ·  презентация':types[t.type]+'  ·  '+t.c.length+(t.c.length>4?' шагов':' шага')}</p>
 ${btn(st.seen[t.id]?'Продолжить разбор':'Разобрать тему',go,'lime','next')}</div>
 ${n?item('Пора повторить','Карточек на сегодня — '+n,'loop','startReview()','tint'):''}
 <div class="duo gap"><button class="tint" onclick="navigate('top',true)">${ic('stat',26)}Топ тем<small>Что попадалось людям</small></button><button class="violet" onclick="startTicket()">${ic('random',26)}Вытянуть билет<small>Как на экзамене, с таймером</small></button></div>
 <div class="gap">${item('Говорить вдвоём','Один телефон, два участника, ход за ходом','chat',"startDuo()",'mint')}</div>
 ${heading('Как развить ответ')}
 <section id="mini" class="box">${mini(0,example.id)}</section>
 ${t.path?item('Диалог по ролям',t.t,'chat',`readTogether('${t.id}')`,'violet'):''}
 ${heading('Что разобрать дальше','Все темы',"navigate('list')")}
 <div class="duo"><button class="mint" onclick="groupList('talk')">${ic('study',26)}Презентации<small>${themes.filter(x=>x.slides.length).length} готовых докладов</small></button><button class="tint" onclick="groupList('life')">${ic('house',26)}Семья и переезд<small>Казахстан и архив</small></button></div>
 ${oneTopic(by.hike)}${oneTopic(by.unknown)}${item('Скажи лучше','Частые ошибки и удачная замена','bulb',"navigate('upgrade',true)",'violet')}
 ${item('Если растерялся','Как выиграть время и уточнить вопрос','bulb',"openTopic('help')",'violet')}
 ${plusEdition()?item('Ещё тренировки','Голосовые беседы и пробный экзамен','mic','openPlus()'):''}
 <button class="link" onclick="about()">${ic('info',17)} Об экзамене и материалах</button>`
}
function mini(i,k='kita'){
 let t=by[k],x=t.c.slice(0,i+1);
 return `<p class="tag">Пример · ${esc(t.de)}</p><p class="question xs" lang="de">${esc(t.q)}</p>
 <div class="switch gap">${['Коротко','+ Причина','+ Пример'].map((l,n)=>`<button class="${n===i?'on':''}" onclick="$('mini').innerHTML=mini(${n},'${k}')">${l}</button>`).join('')}</div>
 <div class="appear"><p class="german gap" lang="de">${x.map((a,j)=>j===i&&i?'<span class="chunk">'+a[1]+'</span>':a[1]).join(' ')}</p>${translation(x.map(a=>a[2]).join(' '))}
 <div class="line"></div><div class="between"><button class="why" onclick="explain('${k}.c.${i}')">${ic('bulb',18)} Почему так?</button><button class="link" onclick="${i<2?`$('mini').innerHTML=mini(${i+1},'${k}')`:`openTopic('${k}','a')`}">${['Дальше','Ещё пример','Вопросы'][i]} ${ic('next',16)}</button></div></div>`
}
function groupList(t){filter=t;query='';navigate('list',true)}
function openPlus(){if(plusEdition())window.Reader.extras()}
function list(){
 return head()+`<h1>Темы <span class="quiet">${themes.length}</span></h1>
 ${item('Топ тем из отзывов','Что попадалось на настоящих экзаменах','stat',"navigate('top',true)",'tint')}
 <div class="search gap">${ic('search',20)}<input type="search" value="${esc(query)}" aria-label="Поиск тем" placeholder="Например, семья или Familie" oninput="query=this.value;$('result').innerHTML=results()"></div>
 <div class="tabs gap">${Object.entries(types).map(([k,v])=>`<button class="${k===filter?'on':''}" onclick="filter='${k}';query='';render()">${v}</button>`).join('')}</div><div id="result">${results()}</div>`
}
function results(){
 const q=query.toLowerCase().trim();
 let out='';
 for(let k of Object.keys(types).slice(1)){
    if(filter!=='all'&&filter!==k)continue;
    let items=ranked.filter(t=>t.type===k&&[t.t,t.de,t.q,t.r,t.goal,types[k],...t.c.flat(),...t.a.flat(),...t.slides.flat()].join(' ').toLowerCase().includes(q));
    if(items.length)out+=heading(types[k]+' · '+items.length)+items.map(oneTopic).join('')
 }
 return out||`<div class="empty">В этом разделе совпадений нет.<button class="action ghost gap" onclick="filter='all';query='';render()">Показать все темы</button></div>`
}

function openTopic(k,where='c'){
 hist.push({page,id,tab,filter,group,query,y:scrollY});id=k;page='topic';tab=where;st.last=id;st.seen[id]=1;st.resume[id]=tab;touch();render()
}
function favorite(k,b){
 st.fav[k]=!st.fav[k];b.classList.toggle('on',st.fav[k]);toast(st.fav[k]?'Тема добавлена в «Моё»':'Тема убрана из избранного');save()
}
function translation(s){
 if(!s)return '';
 return st.ru?`<div class="ru">${esc(s)}</div>`:`<details><summary class="langbtn">${ic('lang',15)} Перевод</summary><div class="ru">${esc(s)}</div></details>`
}
function lookup(key){
 let [k,part,n]=key.split('.');
 if(k==='ph'){let a=phrases[+part];if(!a)return null;return[a[1],a[2],a[3],a[4]]}
 if(!by[k])return null;
 return n==null?by[k][part]:by[k][part]?.[+n]
}
function explain(k){
 let v=lookup(k);sheet(v[0],`<section class="box">${de(v[1])}<div class="ru">${esc(v[2])}</div><div class="note gap"><b>Почему так?</b>${esc(v[3])}</div>${btn(st.stars[k]?'Убрать из повторения':'На повтор',`toggle('${k}');closeSheet()`,'ghost gap','loop')}</section>`)
}
function star(k){
 return `<button aria-label="${st.stars[k]?'Убрать из повторения':'Добавить в повторение'}" class="icon ${st.stars[k]?'on':'plain'}" onclick="toggle('${k}',this)">${ic('star',21)}</button>`
}
function toggle(k,b=null){
 if(st.stars[k]){delete st.stars[k];delete st.cards[k];toast('Убрано из повторения')}
 else{st.stars[k]=1;st.cards[k]={d:day(),lv:0};toast('Карточка сохранена в «Моё»')}
 if(b){b.classList.toggle('on',!!st.stars[k]);b.classList.toggle('plain',!st.stars[k]);b.setAttribute('aria-label',st.stars[k]?'Убрать из повторения':'Добавить в повторение')}
 touch();
 if(page==='me'||page==='home')render(scrollY)
}
function why(v,show=false){
 if(!v[3])return '';
 return `<details ${show?'open':''}><summary class="why">${ic('bulb',17)} Почему так?<span class="arr">${ic('down',15)}</span></summary><div class="note">${esc(v[3])}</div></details>`
}
function card(k,j=0,mode='normal'){
 let v=lookup(k);
 let header=`<div class="row">${j?`<span class="num">${j}</span>`:''}<h3 class="grow">${esc(v[0])}</h3>${star(k)}</div>`;
 let qa=v[4]?`<div class="prompt xs"><div lang="de" class="question">${esc(v[4])}</div>${translation(v[5])}</div>`:'';
 let answer=`<div class="gap">${v[4]?'<div class="tag step">Вариант ответа</div>':''}${de(v[1])}${translation(v[2])}</div>${v[6]?`<details class="gap"><summary class="link">Можно проще ${ic('down',14)}</summary>${de(v[6])}${translation(v[7])}</details>`:''}${why(v,j===1&&mode!=='fold')}`;
 return `<section class="box article">${header}${qa}${mode==='fold'?`<details><summary class="link gap">Как ответить ${ic('down',17)}</summary>${answer}</details>`:answer}</section>`
}
function switchTab(to){
 tab=to;st.resume[id]=to;save();render()
}
function topic(){
 let t=by[id],hasQ=t.a.length>0;
 let tabs=[['c','Разбор'],...(hasQ?[['a','Вопросы']]:[]),...(t.slides.length?[['slides','Доклад']]:[]),['draft','Мой текст']];
 if(!tabs.some(x=>x[0]===tab))tab='c';
 let list=`<div class="tabs navtabs ${tabs.length===4?'four':tabs.length===3?'three':''}">${tabs.map(([v,n])=>`<button class="${tab===v?'on':''}" onclick="switchTab('${v}')">${n}</button>`).join('')}</div>`
 return head(types[t.type])+`<h1>${esc(t.t)}</h1>${t.q?`<p lang="de" class="sub xs">${esc(t.de)}</p>`:''}${list}<div class="appear">${tab==='c'?breakdown(t):tab==='slides'?speech(t):tab==='a'?branches(t):draft(t)}</div>`
}
function breakdown(t){
 let full=t.c.map(c=>c[1]).join(' '),ru=t.c.map(c=>c[2]).join(' '),n=['papers','settle'].includes(id)?4:t.c.length;
 if(t.c.length!==n){full=t.c.slice(0,n).map(c=>c[1]).join(' ');ru=t.c.slice(0,n).map(c=>c[2]).join(' ')}
 return `${t.q?`<div class="panel mint gap"><div class="tag step">Вопрос</div><div class="question" lang="de">${esc(t.q)}</div>${translation(t.r)}</div>`:`<p class="sub gap">${esc(t.goal)}</p>
 ${t.pic?`<button aria-label="Рассмотреть фото" onclick="zoomPhoto()" class="gap" style="width:100%"><img class="photo" src="${t.pic}" alt="Учебная фотография"></button>`:''}
 ${t.scene?`<div class="panel tint gap"><div class="tag step">Представь картинку</div><p>${esc(t.scene)}</p></div>`:''}
 ${['plan','discuss','meet','self'].includes(t.type)?`<div lang="de" class="panel mint gap">${esc(t.de)}</div>`:''}`}
 ${t.type==='life'?`<div class="note gap">Учебные примеры. Используй только свои факты. Для ответа на интервью можно остановиться после основной мысли.</div>`:''}
 ${t.c.map((c,i)=>card(id+'.c.'+i,i+1)).join('')}
 ${t.alt?heading('Можно ответить иначе')+card(id+'.alt'):''}
 ${t.extra?card(id+'.extra'):''}
 ${t.better?heading('Скажи лучше')+upgradeCard(t.better):''}
 ${t.q?`<details class="box"><summary class="between"><span>Весь ответ подряд</span><span class="arr">${ic('down',20)}</span></summary><div class="gap">${de(full)}${translation(ru)}</div></details>`:''}
 ${t.a.length?btn('Что спросят дальше?',`switchTab('a')`,'space','next'):btn('Составить свой вариант',`switchTab('draft')`,'space','write')}
 ${progressBtn(t)}`
}
function zoomPhoto(){sheet('Рассмотри детали',`<img class="photo gap" src="${by[id].pic}" alt="">`)}
function branches(t){
 return `${item('Диалог по ролям','Прочитай целиком или скрой ответы','chat',`readTogether('${t.id}')`,'violet')}
 <div class="panel mint gap"><div class="tag step">Следующий вопрос</div><p>Представь, что уже ответил. Выбери продолжение и попробуй придумать ответ до того, как откроешь пример.</p></div>
 ${t.a.map((c,i)=>card(id+'.a.'+i,i+1,'fold')).join('')}
 ${btn('Подбери ответ по смыслу',`startQuiz('${id}')`,'space','flash')}
 ${t.fb?heading('После чужого выступления')+card(id+'.fb'):''}
 ${btn(t.slides.length?'Перейти к презентации':'Написать свой вариант',t.slides.length?`switchTab('slides')`:`switchTab('draft')`,'ghost gap','next')}
 ${progressBtn(t)}`
}
function speech(t){
 return `<p class="sub gap">Пример из пяти частей. Сохрани структуру и замени учебные детали своей историей.</p>
 <div class="switch box gap" style="padding:5px;margin:12px 0"><button class="on" onclick="setSpeech(0,this)">По частям</button><button onclick="setSpeech(1,this)">Весь текст</button><button onclick="setSpeech(2,this)">По памяти</button></div>
 <div class="pres" id="pres">${speechContent(t,0)}</div>
 ${btn('Свой доклад',`switchTab('draft')`,'space','write')}
 ${btn('Вопросы после доклада',`switchTab('a')`,'ghost gap','next')}${progressBtn(t)}`
}
function setSpeech(n,b){
 Array.from(b.parentElement.children).forEach((el,i)=>el.classList.toggle('on',i===n));
 $('pres').innerHTML=speechContent(by[id],n)
}
function speechContent(t,n){
 if(n===0)return t.slides.map((v,i)=>card(id+'.slides.'+i,i+1)).join('');
 if(n===1)return `<section class="box speechall"><div class="tag">Beispiel · ${t.slides.map(v=>v[1]).join(' ').split(/\s+/).length} слов</div>${t.slides.map(v=>`<div class="gap">${de(v[1])}</div>`).join('')}<details class="gap"><summary class="link">Русский перевод ${ic('down',16)}</summary>${t.slides.map(v=>`<p class="ru">${esc(v[2])}</p>`).join('')}</details></section>`;
 return `<p class="sub">Сначала восстанови мысль по заголовку. Открой немецкий текст, чтобы свериться.</p>${t.slides.map((v,i)=>`<details class="box"><summary class="row"><i class="num">${i+1}</i><span class="grow">${esc(v[0])}</span><span class="arr">${ic('down',17)}</span></summary><div class="gap">${de(v[1])}${translation(v[2])}</div></details>`).join('')}`
}
function progressBtn(t){
 return `<div class="box space"><div class="between"><span class="small">Разобрано тем</span><b>${count(st.done)} / ${themes.length}</b></div><div class="gap">${meter(count(st.done),themes.length)}</div><button class="action ghost gap" onclick="complete()">${ic(st.done[t.id]?'yes':'study',19)} ${st.done[t.id]?'Разобрано · отменить':'Отметить тему разобранной'}</button>
 ${st.done[t.id]?btn('Следующая тема','nextTopic()','gap','next'):''}</div>`
}
function complete(){
 st.done[id]=!st.done[id];touch();render(scrollY);toast(st.done[id]?'Разбор засчитан':'Отметка снята')
}
function nextTopic(){let i=ranked.findIndex(t=>t.id===id);let t=[...ranked.slice(i+1),...ranked.slice(0,i)].find(t=>!st.done[t.id])||ranked[(i+1)%ranked.length];openTopic(t.id)}
function draft(t){
 const blocks=t.slides.length?t.slides:t.c,note=st.draft[id]||'';
 return `<div class="panel mint gap"><div class="tag step">Черновик</div><p>Открой подсказку и напиши свой вариант. Текст сохраняется на этом устройстве.</p></div>
 <div class="tabs gap">${blocks.map((x,i)=>`<button aria-label="${esc(x[0])}" onclick="idea(${i},this)">${i+1}. ${esc(x[0])}</button>`).join('')}</div>
 <div id="idea"></div>
 <textarea class="gap" style="min-height:230px" lang="de" spellcheck="false" id="draft" placeholder="${esc(t.slides.length?'Heute spreche ich über …':t.c[0][1].split(' ').slice(0,3).join(' ')+' …')}" aria-label="Мой текст" oninput="keepDraft(this)">${esc(note)}</textarea>
 <div class="between"><span id="words" class="small">${wordInfo(note)}</span><button class="link" onclick="copyDraft()">${ic('copy',17)} Скопировать</button></div>
 <button class="action ghost gap" onclick="showDraft()">Прочитать мой текст</button>
 <p class="small gap">Не записывай номера документов или другие личные данные. Черновики видны тому, кто пользуется этим устройством.</p>
 ${progressBtn(t)}`
}
function wordInfo(s){return 'Слов · '+(s.trim()?s.trim().split(/\s+/).length:0)}
function keepDraft(b){st.draft[id]=b.value;touch();$('words').textContent=wordInfo(b.value)+(stashed?'':' · сохранено')}
function idea(i,b){
 let t=by[id],v=(t.slides.length?t.slides:t.c)[i];
 Array.from(b.parentNode.children).forEach((x,j)=>x.classList.toggle('on',i===j));
 $('idea').innerHTML=`<div class="box">${de(v[1])}${translation(v[2])}<div class="between"><button class="link" onclick="insert(${i})">${ic('plus',17)} Вставить в конец</button><button class="link" onclick="$('idea').innerHTML=''">Скрыть</button></div></div>`
}
function insert(i){let t=by[id],v=(t.slides.length?t.slides:t.c)[i],b=$('draft');b.value=(b.value.trimEnd()?b.value.trimEnd()+'\n\n':'')+v[1];keepDraft(b);b.focus();b.scrollTop=b.scrollHeight}
function showDraft(){let s=$('draft').value;if(!s.trim())return toast('Сначала напиши хотя бы одну фразу');sheet('Мой текст',`<div lang="de" class="box sample">${esc(s)}</div>`)}
async function copyDraft(){const b=$('draft');if(!b.value.trim())return toast('Черновик пока пуст');try{if(window.Reader?.copy){window.Reader.copy(b.value)}else if(navigator.clipboard?.writeText){await navigator.clipboard.writeText(b.value)}else{b.select();if(!document.execCommand('copy'))throw Error()}toast('Текст скопирован')}catch(e){b.focus();b.select();toast('Текст выделен. Выбери «Копировать».')}}


let groups=Array.from(new Set(phrases.map(x=>x[0]))),phraseQuery='';
function bank(){
 return head()+`<h1>Фразы по задаче</h1><p class="sub xs">От первой мысли до встречного вопроса</p>\n ${item('Скажи лучше','Частые ошибки и удачная замена','bulb',"navigate('upgrade',true)",'violet')}
 ${item('Собери фразу','Готово · '+count(st.built)+' из '+puzzleIds.length,'write','newPuzzle()','tint')}
 <div class="search gap">${ic('search',20)}<input type="search" value="${esc(phraseQuery)}" placeholder="Например, weil или цель" aria-label="Поиск фраз" oninput="phraseQuery=this.value;$('examples').innerHTML=phraseCards()"></div>
 <div class="tabs gap">${groups.map((g,i)=>`<button class="${i===group&&!phraseQuery?'on':''}" onclick="group=${i};phraseQuery='';render()">${g}</button>`).join('')}</div>
 <div id="examples" class="space">${phraseCards()}</div>`
}
function phraseCards(){
 let cards=phrases.map((v,i)=>[v,i]).filter(([v])=>phraseQuery.trim()?v.join(' ').toLowerCase().includes(phraseQuery.trim().toLowerCase()):v[0]===groups[group]);
 return heading(phraseQuery?'Найдено · '+cards.length:groups[group])+cards.map(([v,i])=>{
 let [g,title,german,ru,tip,sample]=v,[d,r]=sample.split('~');
 return `<article class="box"><div class="between"><div class="tag">${esc(title)}</div>${star('ph.'+i)}</div>
 ${de(german)}${translation(ru)}
 ${d?`<div class="panel mint gap"><p lang="de" style="font-size:1rem;font-weight:720">${esc(d)}</p>${translation(r)}</div>`:''}
 ${g==='Если растерялся'?'':`<div class="small gap">${esc(tip)}</div><button class="link" onclick="newPuzzle(${i})">${ic('write',16)} Собрать пример</button>`}</article>`
 }).join('')+(cards.length?'':'<p class="empty">Попробуй другое слово или выбери задачу выше.</p>')
}
function me(){
 let marked=count(st.stars),todo=due().length,topics=themes.filter(t=>st.fav[t.id]),written=themes.filter(t=>st.draft[t.id]?.trim()),done=count(st.done);
 let recent=Object.keys(st.seen).filter(k=>by[k]&&!st.done[k]);
 let q=Object.values(st.quizzes).filter(Boolean).length;
 return head()+`<h1>Моя подготовка</h1><div class="box">
 <div class="between"><div><div class="big">${done} / ${themes.length}</div><div class="small xs">Тем разобрано</div></div><div><div class="big">${count(st.days)}</div><div class="small xs">Дней занятий</div></div><div><div class="big">${q}</div><div class="small xs">Мини-тестов</div></div></div>
 <div class="space">${meter(done,themes.length)}</div></div>
 ${heading('Повторение')}
 <section class="panel mint"><div class="between"><b>${marked?'Сохранено карточек · '+marked:'Сохраняй полезные фразы'}</b>${ic('star',21)}</div>
 <p style="margin-top:7px">${marked?(todo?'Сегодня пора повторить '+todo+'.':'На сегодня всё. Можно потренироваться ещё раз.'):'Нажми звёздочку рядом с примером. Мы покажем перевод и предложим вспомнить немецкую фразу.'}</p>
 ${marked?btn(todo?'Повторить сегодня':'Вспомнить все',`startReview(${todo===0})`,'gap','loop'):btn('Выбрать фразы',"navigate('bank')",'gap','next')}</section>
 <div class="small gap">Интервалы повторений — 1, 3, 7, 14 и 30 дней. Если ошибёшься в мини-тесте, здесь появится карточка. После повторения сложные фразы вернутся завтра.</div>
 ${marked?`<details class="box"><summary class="between">Все карточки · ${marked} ${ic('down',16)}</summary>${fmt(st.stars).map(k=>{let v=lookup(k);if(!v)return '';let n=st.cards[k].d-day();return `<div class="line"></div><div class="row"><div class="small grow">${n<=0?'Сегодня':'Повтор через '+n+' дн.'}</div>${star(k)}</div>${de(v[1])}${translation(v[2])}`}).join('')}</details>`:''}
 ${written.length?heading('Мои тексты')+written.map(t=>item(t.t,wordInfo(st.draft[t.id]),'write',`openTopic('${t.id}','draft')`,'violet')).join(''):''}
 ${heading('Избранные темы')+ (topics.length?topics.map(oneTopic).join(''):item('Сохрани тему закладкой','Закладка находится над названием темы','save',"navigate('list')"))}
 ${recent.length?heading('Начатые темы')+recent.map(k=>oneTopic(by[k])).join(''):''}
 ${done?heading('Разобранные темы')+themes.filter(x=>st.done[x.id]).map(oneTopic).join(''):''}
 ${item('Настройки чтения','Размер текста, переводы, оформление','tune','settings()')}
 ${plusEdition()?item('Ещё тренировки','Голосовые беседы и режим экзамена','mic','openPlus()'):''}
 ${item('О материалах','Форматы экзамена и источники','info','about()','tint')}`
}
function startReview(all=false){
 queue=(all?fmt(st.stars):due()).filter(k=>lookup(k));
 if(!queue.length)return navigate('bank');
 qpos=0;ready=0;wrong=0;navigate('review',true)
}
function review(){
 if(qpos===queue.length)return head('Повторение')+`<div class="hero"><span class="badge">${ic('yes',17)} Готово</span><h1>Повторение завершено</h1><p class="fine">Вспомнил · ${ready} &nbsp; Ещё потренирую · ${wrong}</p>${btn('Моя подготовка',"navigate('me')",'lime','next')}</div>`;
 let k=queue[qpos],v=lookup(k);
 return head('Повторение')+`<div class="between"><span class="tag">Вспомни по-немецки</span><b>${qpos+1} / ${queue.length}</b></div><div class="gap">${meter(qpos,queue.length)}</div>
 <section class="box"><div class="tag">${esc(v[0])}</div>${v[4]?`<p lang="de" class="prompt gap">${esc(v[4])}</p>`:''}
 <div class="german gap">${esc(v[2])}</div>
 <textarea placeholder="Можно ответить про себя или написать здесь" aria-label="Мой вариант" lang="de" class="gap"></textarea>
 <button class="action gap" onclick="this.classList.add('hide');$('answer').classList.remove('hide')">Показать пример</button><div id="answer" class="hide"><div class="line"></div>
 ${de(v[1])}${why(v)}<p class="small gap">Формулировка может отличаться. Важно передать тот же смысл.</p>
 ${btn('Вспомнил','rate(true)','gap','yes')+btn('Ещё потренирую','rate(false)','soft gap','loop')}</div></section>`
}
function rate(ok){
 const k=queue[qpos],s=st.cards[k];if(!s)return;
 if(ok){if(s.d<=day())s.lv=Math.min(5,s.lv+1);ready++}else{s.lv=0;wrong++}
 if(!ok||s.d<=day())s.d=day()+[1,1,3,7,14,30][s.lv];
 qpos++;touch();render()
}
let order=[],answers=[],picked=null;
function startQuiz(k){
 let a=by[k].a;order=a.map((r,i)=>i);qpos=0;answers=[];picked=null;
 for(let n=order.length-1;n>0;n--){let j=Math.floor(Math.random()*(n+1));[order[n],order[j]]=[order[j],order[n]]}
 id=k;navigate('quiz',true)
}
function quiz(){
 let t=by[id],a=t.a;
 if(qpos===order.length){
  let score=answers.filter(Boolean).length;
  return head('Проверка')+`<div class="hero"><span class="badge">По смыслу</span><h1>${score} из ${order.length}</h1><p class="fine">${score===order.length?'Ты подобрал подходящий ответ ко всем вопросам.':'Просмотри ещё раз вопросы, в которых было трудно выбрать.'}</p>
  ${btn('Вернуться к теме','back()','lime','back')}</div>
  ${order.map((n,i)=>answers[i]?'':card(id+'.a.'+n)).join('')}${btn('Ещё раз',`historyQuiz('${id}')`,'space ghost','loop')}`
 }
 let n=order[qpos],opts=[n,(n+1)%a.length,(n+2)%a.length].sort((a,b)=>(a*5+qpos)%7-(b*5+qpos)%7),c=a[n];
 return head(t.t)+`<div class="between"><span class="tag">Что подходит по смыслу?</span><b>${qpos+1} / ${a.length}</b></div><div class="gap">${meter(qpos,a.length)}</div>
 <div class="box"><p class="german" lang="de">${esc(c[4])}</p><details><summary class="langbtn">Перевод вопроса</summary><p class="ru">${esc(c[5])}</p></details>
 ${opts.map((j,i)=>`<button class="choice ${picked!=null?(j===n?'good':picked===j?'bad':''):''}" onclick="pick(${j})"><b>${String.fromCharCode(i+65)}</b><span lang="de">${esc(a[j][1])}</span></button>`).join('')}
 ${picked==null?'':`<div id="explanation" class="panel gap ${picked===n?'mint':'tint'}"><h3>${picked===n?'Точно по смыслу':'Здесь спрашивают о другом'}</h3>
 ${picked!==n?`<p class="gap">Выбранная фраза больше подходит к вопросу «${esc(a[picked][5])}».</p><p class="small">Карточка добавлена в «Моё» для повторения.</p>`:''}
 <p class="gap">${esc(c[3])}</p><p>${esc(c[2])}</p></div>
 ${btn(qpos+1===a.length?'К результату':'Следующий вопрос','nextQuiz()','gap','next')}`}</div>`
}
function pick(j){
 if(picked!==null)return;picked=j;
 if(j!==order[qpos]){
   const k=id+'.a.'+order[qpos];st.stars[k]=1;st.cards[k]={d:day(),lv:0};touch()
 }
 render(scrollY);$('explanation')?.scrollIntoView({block:'nearest'})
}
function nextQuiz(){
 if(picked===null)return;
 answers.push(order[qpos]===picked);qpos++;picked=null;
 if(qpos===order.length)st.quizzes[id]=true;touch();render()
}
function historyQuiz(k){back();startQuiz(k)}


function settings(){
 sheet('Настройки чтения',`<p class="sub gap">Размер текста</p><div class="switch gap">${[15,16,19].map((n,i)=>`<button class="${st.scale===n?'on':''}" onclick="change('scale',${n})">${['Меньше','Обычный','Крупный'][i]}</button>`).join('')}</div>
 ${[['ru','Русский перевод','Можно убирать перевод и открывать его по касанию.'],['night','Тёмная тема','Для чтения при слабом освещении.']].map(([k,a,b])=>`<button class="item" role="switch" aria-checked="${st[k]}" onclick="change('${k}',${!st[k]})"><span class="grow"><b>${a}</b><span class="small">${b}</span></span><i class="toggle ${st[k]?'on':''}"></i></button>`).join('')}
 ${item('Как заниматься','Метод и форматы экзамена','info','about()','tint')}
 ${plusEdition()?item('Ещё тренировки','Микрофон, диалоги и пробный экзамен','mic','openPlus()'):''}
 ${btn('Готово','closeSheet()','gap')}`)
}
function change(k,v){st[k]=v;save();let y=scrollY;closeSheet();render(y);settings()}
function about(){
 sheet('Как заниматься',`<div class="box text"><h3>Сначала одна мысль</h3><p class="gap">Выбери тему и прочитай короткий ответ. Добавь «почему» и один случай из жизни. В разделе «Вопросы» попробуй продолжить мысль, потом сравни свой ответ с примером.</p>
 <p>Если тебе нужна презентация, открой «Доклад». Прочитай пять частей, оставь только заголовки и напиши свой вариант в «Мой текст».</p>
 <p>Звёздочка сохраняет отдельную карточку для повторения. Закладка добавляет в «Моё» всю тему.</p></div>
 <div class="box text"><h3>Ориентир для подготовки</h3><p class="gap">В образце Goethe-Zertifikat B1 есть совместное планирование, презентация по пяти пунктам, вопросы и отзыв. Полезно готовить и собственные ответы, и вопросы к собеседнику.</p>
 <p>Для telc Deutsch B1 пригодятся знакомство, обсуждение двух мнений и планы. Для DTZ — рассказ о себе, фото и личный опыт, договорённости.</p>
 <p>Формат проверяй по приглашению. Темы о Казахстане и архиве — отдельная языковая практика. Учебные истории вымышлены. Указывай только правдивые сведения о себе.</p></div>
 <div class="box text"><h3>Откуда рейтинг тем</h3><p class="gap">Рейтинг собран 23 декабря 2026 года из ${reports.length} отзывов на открытых страницах. Это рассказы людей, проверить их нельзя. Организаторы экзаменов такую статистику не публикуют.</p>${btn('Открыть отзывы','closeSheet();showReports()','ghost gap','chat')}</div>
 <div class="box small"><h3>Официальные образцы</h3><p class="gap">Goethe-Institut · Goethe-Zertifikat B1, Modellsatz Erwachsene, Sprechen<br>bfu.goethe.de/b1_mod/sprechen.php</p>
 <p>telc · Deutsch B1, Übungstest 1<br>shop.telc.net · раздел Deutsch B1</p>
 <p>g.a.s.t. · DTZ, Übungssatz 2 Erwachsene<br>gast.de · Deutsch-Test für Zuwanderer</p>
 <p>Диалоги, примеры и упражнения в приложении авторские. Задания для самопроверки не дают официальной оценки. Фотографии из Pexels. Шрифт Manrope, SIL OFL 1.1.</p></div>
 <div class="box text"><h3>Мои данные</h3><p class="gap">Черновики и прогресс хранятся на устройстве. В браузере они зависят от его настроек. При удалении данных приложения они могут пропасть.</p></div>
 ${btn('Понятно','closeSheet()','gap')}`)
}
window.addEventListener('error',e=>{if(root.innerHTML==='')root.textContent='Не удалось открыть учебник. Открой файл в современном браузере.'});


function readTogether(k,hidden=false){
  const t=by[k];
  if(!t?.path)return;
  const lines=t.path.map(([part,prompt,ru],n)=>{
    const v=lookup(k+'.'+part);
    const answer=`${de(v[1])}${translation(v[2])}${why(v)}`;
    return `<article class="pair"><div class="spk"><span class="tag">Собеседник · ${n+1}</span>${de(prompt||v[4])}${translation(ru||v[5])}</div>
    <div class="repl">${hidden?`<details><summary class="link">Открыть ответ ${ic('down',15)}</summary>${answer}</details>`:`<span class="tag">Пример ответа</span>${answer}`}</div></article>`
  }).join('');
  sheet('Диалог по ролям',`<p class="sub gap">${esc(t.t)}</p>
    <div class="switch gap"><button class="${!hidden?'on':''}" onclick="readTogether('${k}',false)">Читать целиком</button><button class="${hidden?'on':''}" onclick="readTogether('${k}',true)">Скрыть ответы</button></div>
    ${hidden?'<p class="small gap">Прочитай вопрос и сначала придумай одну фразу. Нажми «Открыть ответ», чтобы свериться.</p>':''}
    ${t.type==='life'?'<p class="note gap">Это учебная история. В личном рассказе используй только свои факты.</p>':''}
    ${t.pic?`<img class="photo gap" src="${t.pic}" alt="Фотография для обсуждения">`:''}
    ${t.scene?`<p class="box small">${esc(t.scene)}</p>`:''}
    ${t.type==='discuss'?`<p class="box small" lang="de">${esc(t.de)}</p>`:''}
    ${lines}
    ${btn('Другие вопросы',`moreQuestions('${k}')`,'gap','next')}
    ${btn('Закрыть','closeSheet()','ghost gap')}`)
}


function moreQuestions(k){closeSheet();if(page==='topic'&&id===k)switchTab('a');else openTopic(k,'a')}
const puzzleIds=phrases.map((p,i)=>p[6]?i:-1).filter(i=>i>=0);
let puzzleIndex=0, pieces=[], pickedParts=[], helpUsed=false;
function newPuzzle(i=null){
  puzzleIndex=i==null?(puzzleIds.find(n=>!st.built[n])??0):i;
  const atoms=phrases[puzzleIndex][6];
  pieces=atoms.map((_,n)=>n);pickedParts=[];helpUsed=false;
  for(let n=pieces.length-1;n>0;n--){let j=Math.floor(Math.random()*(n+1));[pieces[n],pieces[j]]=[pieces[j],pieces[n]]}
  if(pieces.every((v,n)=>v===n))pieces.reverse();
  sheet('Собери фразу','<div id="puzzle"></div>');
  puzzleView()
}
function chooseBlock(n){
  if(pickedParts.length===pieces.length)return;
  if(n===pickedParts.length){pickedParts.push(n);helpUsed=false;if(pickedParts.length===pieces.length){st.built[puzzleIndex]=true;touch();if(page==='bank')render(scrollY)}puzzleView()}
  else puzzleView(true)
}
function puzzleView(miss=false){
  let [g,task,rule,ru,note,sample,atoms]=phrases[puzzleIndex];
  const next=puzzleIds.find(i=>i>puzzleIndex&&!st.built[i])??puzzleIds.find(i=>!st.built[i])??((puzzleIndex+1)%puzzleIds.length);
  const pos=pickedParts.length,solved=pos===atoms.length;
  $('puzzle').innerHTML=`<div class="between"><div class="tag">${esc(task)}</div><span class="small">${puzzleIndex+1} / ${puzzleIds.length}</span></div>
    <p class="gap">${esc(sample.split('~')[1])}</p>
    <div class="panel mint gap"><p lang="de" class="de" aria-live="polite">${esc(atoms.slice(0,pos).join(' '))}${solved?'':' <span class="placeholder">…</span>'}</p>${meter(pos,atoms.length)}</div>
    ${solved?`<section class="box"><div class="between"><b>Фраза собрана</b>${star('ph.'+puzzleIndex)}</div><p class="gap">${esc(note)}</p><p class="small gap">Собрано примеров · ${count(st.built)} из ${puzzleIds.length}</p></section>
      ${btn('Следующая фраза',`newPuzzle(${next})`,'gap','next')}${btn('Собрать ещё раз',`newPuzzle(${puzzleIndex})`,'ghost gap','loop')}`:`
    <p class="small gap">Собери вариант из учебника по порядку. В разговоре можно сказать и по-другому.</p>
    <div class="tabs gap puzzlePieces">${pieces.map(n=>`<button lang="de" ${n<pos?'disabled':''} onclick="chooseBlock(${n})">${esc(atoms[n])}</button>`).join('')}</div>
    ${miss||helpUsed?`<div class="note gap" aria-live="polite">${miss?'В этом примере дальше идёт другой фрагмент. ':''}${esc(note)}${helpUsed?`<br>Дальше поставь <b lang="de">${esc(atoms[pos])}</b>`:''}</div>`:''}
    <div class="between"><button class="link" onclick="helpUsed=true;puzzleView()">${ic('bulb',17)} Подсказка</button>
    <button class="link" onclick="newPuzzle(${(puzzleIndex+1)%puzzleIds.length})">Пропустить ${ic('go',16)}</button></div>`}`
}

function said(n){return 'В отзывах '+n+' '+(n%10===1&&n%100!==11?'раз':n%10>1&&n%10<5&&(n%100<12||n%100>14)?'раза':'раз')}
function ranking(){
 const seen=ranked.filter(t=>t.n),max=seen[0].n;
 const block=(title,types,note)=>{const a=seen.filter(t=>types.includes(t.type));return heading(title+' · '+a.length)+`<p class="sub">${note}</p>`+a.map(t=>`<button class="item rank" onclick="openTopic('${t.id}')"><span class="num">${t.n}</span><span class="grow"><b>${esc(t.t)}</b><span class="small" lang="de">${esc(t.type==='talk'?t.de:types.includes('photo')?'Bild':'Gemeinsam planen')}</span><span class="bar"><i style="width:${100*t.n/max}%"></i></span></span><span class="arrow">${ic(st.done[t.id]?'yes':'go',18)}</span></button>`).join('')};
 const extra=themes.filter(t=>t.type==='talk'&&!t.n);
 return head('Топ тем')+`<h1>Что попадалось на экзаменах</h1>
 <p class="sub xs">Число показывает, в скольких отзывах названа тема. Всего отзывов ${reports.length}.</p>
 <div class="note gap"><b>Как этим пользоваться</b>Начни сверху, но не останавливайся на первых пяти. Отзывов немного, они за разные годы, и это не вероятность. Билеты меняются, поэтому учи схему ответа, а не текст наизусть.</div>
 ${btn('Посмотреть отзывы и источники','showReports()','ghost gap','chat')}
 ${block('Доклады',['talk'],'Для экзамена Гёте. Обычно дают две темы на выбор.')}
 ${block('Планирование вдвоём',['plan'],'Есть во всех форматах: Гёте, telc и DTZ.')}
 ${btn('Тренировать вдвоём','startDuo()','ghost gap','chat')}
 ${block('Картинки',['photo'],'Нужны только для DTZ. В Гёте и telc Deutsch B1 описания картинки нет.')}
 ${heading('Без отзывов, но в списках')}<p class="sub">Эти темы встречаются в сборниках для подготовки или в официальных образцах. Среди собранных отзывов их нет.</p>${extra.map(oneTopic).join('')}
 ${btn('Вытянуть билет','startTicket()','space','random')}`
}
function showReports(){
 const names=a=>a.map(k=>by[k]).map(t=>`<button class="link" onclick="closeSheet();openTopic('${t.id}')">${esc(t.t)}</button>`).join(' ');
 sheet('Отзывы сдававших',`<p class="sub gap">Краткий пересказ. Нажми на тему, чтобы её разобрать.</p>${reports.map(([k,exam,when,place,a,b,src,note])=>`<section class="box"><div class="tag">${esc(exam)} · ${esc(when)}</div>${place==='не указан'?'':`<p class="small xs">Место: ${esc(place)}</p>`}<div class="tagline">${names([...a,...b])}</div>${note?`<p class="small xs">${esc(note[0].toUpperCase()+note.slice(1))}</p>`:''}<p class="small xs">${esc(sources[src][0])}</p></section>`).join('')}
 <section class="box small"><h3>Адреса страниц</h3>${Object.values(sources).map(([t,u])=>`<p class="gap">${esc(t)}<br><span class="copyable">${esc(u)}</span></p>`).join('')}</section>`)
}
function upgradeCard([bad,good,ru,why]){
 return `<section class="box"><p lang="de" class="weak">${esc(bad)}</p><details class="xs"><summary class="link">Как сказать лучше ${ic('down',16)}</summary>${de(good)}<div class="ru">${esc(ru)}</div><div class="note gap">${esc(why)}</div></details></section>`
}
function upgrade(){
 return head('Скажи лучше')+`<h1>Скажи лучше</h1><p class="sub xs">Прочитай слабый вариант, исправь его вслух, потом открой ответ.</p>
 ${heading('Для любого экзамена · '+better.length)}${better.map(upgradeCard).join('')}
 ${heading('По темам')}${ranked.filter(t=>t.better).map(t=>`<p class="tag gap">${esc(t.t)}</p>`+upgradeCard(t.better)).join('')}`
}

// Exam ticket. Topics from reports are drawn more often, but every topic can come up.
let tk=null,clock=null;
function stopClock(){clearInterval(clock);clock=null}
function draw(type,skip=''){
 const pool=themes.filter(t=>t.type===type&&t.id!==skip),w=t=>1+2*(t.n||0);
 let x=Math.random()*pool.reduce((s,t)=>s+w(t),0);
 return (pool.find(t=>(x-=w(t))<0)||pool[0]).id
}
const formats={goethe:['Goethe-Zertifikat B1','Планирование, доклад, отзыв'],telc:['telc Deutsch B1','Знакомство, обсуждение, планирование'],dtz:['DTZ','О себе, картинка, планирование']};
function startTicket(){stopClock();tk=null;navigate('ticket',true)}
function drawTicket(f){
 const plan=draw('plan');let steps;
 if(f==='goethe'){const a=draw('talk'),b=draw('talk',a);steps=[['prep',15,'Подготовка',null],['plan',3,'Teil 1 · Планирование',plan],['talk',3,'Teil 2 · Доклад',null],['fb',2,'Teil 3 · Отзыв и вопросы',null]];tk={f,steps,pair:[a,b],pick:a,plan}}
 else if(f==='telc'){const d=draw('discuss');steps=[['prep',20,'Подготовка',null],['self',3,'Teil 1 · Знакомство','meet2'],['discuss',6,'Teil 2 · Обсуждение',d],['plan',6,'Teil 3 · Планирование',plan]];tk={f,steps,plan,other:d}}
 else{const d=draw('photo');steps=[['self',3,'Teil 1 · О себе','about'],['photo',6,'Teil 2 · Картинка и опыт',d],['plan',6,'Teil 3 · Планирование',plan]];tk={f,steps,plan}}
 tk.i=0;tk.ok={};resetClock();render()
}
function resetClock(){stopClock();const s=tk.steps[tk.i];tk.left=s?s[1]*60:0}
function showTime(){return Math.floor(tk.left/60)+':'+String(tk.left%60).padStart(2,'0')}
function toggleClock(b){
 if(clock){stopClock();b.innerHTML=ic('play',18)+' Продолжить';return}
 if(!tk.left)tk.left=tk.steps[tk.i][1]*60;
 const end=Date.now()+tk.left*1000;b.innerHTML=ic('stop',18)+' Пауза';
 clock=setInterval(()=>{const c=$('clock');if(!c||page!=='ticket')return stopClock();
  tk.left=Math.max(0,Math.ceil((end-Date.now())/1000));c.textContent=showTime();
  if(!tk.left){stopClock();$('play').innerHTML=ic('loop',18)+' Заново';toast('Время вышло. Закончи фразу и отметь, что получилось.');try{navigator.vibrate?.(250)}catch(_){}}},250)
}
const checks={
 prep:[['Записал слова, а не готовые предложения',''],['Есть одна мысль к каждому слайду или пункту',''],['Придумал один случай из жизни','']],
 plan:[['Предложил сам','Ich schlage vor, dass …'],['Отреагировал на идею','Gute Idee! Das passt mir gut.'],['Вежливо возразил и дал замену','Das ist schwierig. Wie wäre es mit …?'],['Разделил задачи','Ich kümmere mich um … Und du?'],['Подвёл итог','Also, wir treffen uns am …']],
 talk:[['Назвал тему и план','Heute spreche ich über …'],['Рассказал случай из жизни','Letzte Woche habe ich …'],['Сказал о своей стране','In meinem Heimatland …'],['Назвал плюс, минус и мнение','Ein Vorteil ist, dass …'],['Закончил и поблагодарил','Vielen Dank fürs Zuhören!']],
 fb:[['Похвалил конкретную деталь','Mir hat gefallen, dass …'],['Задал партнёру вопрос','Eine Frage habe ich noch: …'],['Ответил на вопрос двумя предложениями','Ja, denn … Zum Beispiel …']],
 self:[['Имя, город, семья','Ich heiße … und wohne in …'],['Работа и языки','Von Beruf bin ich …'],['Спросил в ответ','Und wie ist das bei Ihnen?']],
 photo:[['Где это и кто там','Auf dem Bild sehe ich …'],['Что делают люди','Der Mann hält … in der Hand.'],['Предположение','Ich vermute, dass …'],['Свой опыт','Das kenne ich auch. Einmal …'],['Как в своей стране','In meinem Heimatland …']],
 discuss:[['Пересказал мнение из текста','Anna sagt, dass …'],['Сказал своё мнение с причиной','Ich sehe das anders, weil …'],['Привёл пример','Zum Beispiel …'],['Спросил партнёра','Wie sehen Sie das?']]};
function ticket(){
 if(!tk)return head('Билет')+`<h1>Вытянуть билет</h1><p class="sub xs">Темы из отзывов выпадают чаще. Говори вслух, пример открывай только в конце.</p>${Object.entries(formats).map(([k,[a,b]])=>item(a,b,'exam',`drawTicket('${k}')`,k==='goethe'?'mint':'tint')).join('')}
 <div class="note gap"><b>Какой формат выбрать</b>Смотри в приглашении на экзамен. DTZ сдают в Германии в конце интеграционного курса. За границей обычно сдают Goethe-Zertifikat.</div><p class="small gap">Время примерное. Оно ориентировано на образцы, а не на конкретный экзаменационный центр.</p>`;
 if(tk.i===tk.steps.length)return ticketEnd();
 const [kind,min,title,key]=tk.steps[tk.i],k=kind==='talk'||kind==='fb'?tk.pick:key,t=by[k];
 const plan=by[tk.plan],pic=x=>x.pic?`<img class="photo gap" src="${x.pic}" alt="Учебная фотография">`:x.scene?`<p class="gap">Представь картинку. ${esc(x.scene)}</p>`:'';
 let task;
 if(kind==='prep'){task=`<div class="tag step">Планирование</div><p lang="de">${esc(plan.de)}</p>`+(tk.pair?`<div class="tag step gap">Выбери тему доклада</div>${tk.pair.map((x,i)=>`<button class="choice ${tk.pick===x?'good':''}" aria-pressed="${tk.pick===x}" onclick="tk.pick='${x}';render(scrollY)"><b>${'AB'[i]}</b><span lang="de">${esc(by[x].de)}</span></button>`).join('')}`:`<div class="tag step gap">Обсуждение</div><p lang="de">${esc(by[tk.other].de)}</p>`)}
 else if(kind==='fb')task=`<p>Представь, что эту тему рассказал партнёр. Скажи отзыв и задай вопрос. Потом ответь на вопрос о своём докладе.</p><p lang="de" class="question gap">${esc(t.de)}</p><p lang="de" class="gap">${esc(t.a[tk.pair.indexOf(tk.pick)][4])}</p>`;
 else task=`<p lang="de" class="question">${esc(t.de)}</p>${pic(t)}`;
 const n=checks[kind].filter((_,i)=>tk.ok[tk.i+'.'+i]).length;
 return head(formats[tk.f][0])+`<div class="between"><span class="tag">${title}</span><b>${tk.i+1} / ${tk.steps.length}</b></div><div class="gap">${meter(tk.i,tk.steps.length)}</div>
 <section class="box">${task}</section>
 <div class="box between"><span id="clock" class="big" role="timer">${showTime()}</span><button id="play" class="action timer" onclick="toggleClock(this)">${ic(clock?'stop':'play',18)} ${clock?'Пауза':'Старт'}</button></div>
 ${heading('Отметь, что получилось')}<div id="checks">${checks[kind].map(([a,b],i)=>`<button class="item check" role="checkbox" aria-checked="${!!tk.ok[tk.i+'.'+i]}" onclick="mark(${i},this)"><span class="num">${ic('yes',17)}</span><span class="grow"><b>${a}</b>${b?`<span class="small" lang="de">${b}</span>`:''}</span></button>`).join('')}</div>
 ${kind==='prep'?'':`<details class="box"><summary class="between">Показать пример <span class="arr">${ic('down',18)}</span></summary>${sampleFor(kind,t)}</details>`}
 ${btn(tk.i+1===tk.steps.length?'Закончить':'Дальше','nextStep()','space','next')}`
}
function sampleFor(kind,t){
 const rows=kind==='talk'?t.slides:kind==='fb'?[...(t.fb?[t.fb]:[['Отзыв','Mir hat Ihr Vortrag gefallen, besonders das Beispiel aus Ihrem Alltag. Eine Frage habe ich noch: '+t.a[0][4],'Мне понравился ваш доклад, особенно пример из жизни. У меня ещё есть вопрос: '+t.a[0][5]]]),t.a[tk.pair.indexOf(tk.pick)]]:kind==='discuss'?[...t.c,...t.a]:t.c;
 return rows.map(v=>`<div class="line"></div><p class="tag">${esc(v[0])}</p>${v[4]?`<p lang="de" class="small">${esc(v[4])}</p>`:''}${de(v[1])}${translation(v[2])}`).join('')
}
function mark(i,b){const k=tk.i+'.'+i;tk.ok[k]=!tk.ok[k];b.setAttribute('aria-checked',tk.ok[k])}
function nextStep(){tk.i++;resetClock();if(tk.i===tk.steps.length)touch();render()}
function ticketEnd(){
 const all=tk.steps.flatMap(([kind,,title],s)=>checks[kind].map(([a,b],i)=>[title,a,b,tk.ok[s+'.'+i]])),miss=all.filter(x=>!x[3]);
 const ids=[...new Set([tk.plan,...(tk.pair?[tk.pick]:[]),...tk.steps.map(s=>s[3]).filter(Boolean)])];
 return head('Билет')+`<div class="hero"><span class="badge">${ic('yes',17)} Билет пройден</span><h1>${all.length-miss.length} из ${all.length}</h1><p class="fine">Столько пунктов ты отметил сам. Это не экзаменационный балл.</p>${btn('Новый билет',`drawTicket('${tk.f}')`,'lime','random')}</div>
 ${miss.length?heading('Что добавить в следующий раз')+miss.map(([t,a,b])=>`<div class="box"><div class="tag">${esc(t)}</div><p class="xs">${a}</p>${b?`<p lang="de" class="de">${b}</p>`:''}</div>`).join(''):''}
 ${heading('Разобрать эти темы')}${ids.map(k=>oneTopic(by[k])).join('')}`
}

// Two learners share one phone and take turns. The app gives the move, they supply the content.
let du=null;
const moves={
 talk:[
  ['Начни разговор','Назови тему, скажи своё мнение и спроси партнёра.',['Unser Thema ist …','Ich finde, dass …','Was meinen Sie?']],
  ['Ответь и объясни','Согласись или возрази. Обязательно назови причину.',['Das sehe ich auch so, weil …','Das sehe ich etwas anders, denn …']],
  ['Расскажи случай','Где, когда и что произошло. Хватит трёх предложений.',['Letztes Jahr habe ich …','Bei uns war das so: …']],
  ['Зацепись за рассказ','Повтори одно слово партнёра и спроси о нём.',['Sie haben von … erzählt.','Wirklich? Und was war dann?']],
  ['Ответь и спроси о родине','Ответь двумя предложениями, потом переведи разговор дальше.',['Am Ende hat …','Wie ist das in Ihrem Heimatland?']],
  ['Расскажи, как принято у вас','Сравни раньше и сейчас или город и село.',['Bei uns ist es üblich, dass …','Früher …, aber heute …']],
  ['Назови минус','Даже если вы согласны, найди слабое место.',['Ein Nachteil ist aber, dass …','Ich sehe noch ein Problem: …']],
  ['Предложи решение','Признай проблему и скажи, что можно сделать.',['Das stimmt, aber man könnte …','Vielleicht wäre es besser, wenn …']],
  ['Сделай общий вывод','Собери мысли обоих в одну фразу.',['Dann sind wir uns einig: …','Wir finden also beide, dass …']],
  ['Подтверди и закончи','Добавь последнюю мысль или пожелание.',['Ja, genau. Am wichtigsten ist, dass …','Das war ein interessantes Gespräch.']]],
 plan:[
  ['Начни планировать','Назови задачу и предложи день.',['Wir sollen zusammen … planen.','Wie wäre es am …?']],
  ['Возрази против дня','Объясни, почему не можешь, и предложи другой.',['Da kann ich leider nicht, weil …','Passt dir auch …?']],
  ['Согласись и предложи место','Подтверди день и переходи к следующему пункту.',['Ja, das passt mir gut.','Wollen wir uns … treffen?']],
  ['Оцени идею','Назови плюс и один вопрос.',['Gute Idee, dort ist es …','Aber wie kommen wir dorthin?']],
  ['Реши вопрос с дорогой','Предложи транспорт и причину.',['Am besten fahren wir mit …, weil …','Ist das für dich in Ordnung?']],
  ['Раздели задачи','Возьми одну задачу и дай одну партнёру.',['Ich kümmere mich um …','Könntest du bitte …?']],
  ['Согласись и спроси о деньгах','Подтверди свою задачу и обсуди цену.',['Klar, das mache ich.','Wie viel wollen wir ausgeben?']],
  ['Назови запасной план','Что делать, если что-то пойдёт не так.',['Und was machen wir, wenn …?','Dann könnten wir …']],
  ['Подведи итог','День, время, место и кто что делает.',['Also, wir treffen uns am … um …','Du …, und ich …']],
  ['Подтверди и попрощайся','Проверь, ничего ли не забыли.',['Haben wir alles?','Super, dann bis …!']]]};
function startDuo(k){du=k?{k,i:0}:null;navigate('duo',true)}
function duoPick(type){const now=du?.k;du={k:draw(type,now),i:0};render()}
function duoStep(n){du.i+=n;if(du.i===10)touch();render()}
function duo(){
 if(!du)return head('Вдвоём')+`<h1>Говорить вдвоём</h1><p class="sub xs">Положите телефон между собой. Приложение подсказывает, чей ход и что сделать, а говорите вы сами.</p>
 ${item('Обсудить тему','Мнения, случаи, возражения, вывод','chat',"duoPick('talk')",'mint')}
 ${item('Спланировать вместе','День, место, задачи, итог','train',"duoPick('plan')",'tint')}
 ${heading('Два текста на одну тему')}<p class="sub">Так устроена вторая часть telc B1. Каждый пересказывает свой текст, потом обсуждаете.</p>${themes.filter(t=>t.type==='discuss').map(oneTopic).join('')}
 ${heading('Сначала прочитай')}${oneTopic(by.together)}`;
 const t=by[du.k],plan=t.type==='plan',list=moves[plan?'plan':'talk'];
 if(du.i>=list.length)return head('Вдвоём')+`<div class="hero"><span class="badge">${ic('yes',17)} Разговор закончен</span><h1>${esc(t.t)}</h1><p class="fine">Теперь поменяйтесь ролями или возьмите новую тему.</p>${btn('Поменяться ролями','du.swap=!du.swap;du.i=0;render()','lime','loop')}</div>${btn('Новая тема',`duoPick('${t.type}')`,'gap','random')}${btn('Разобрать эту тему',`openTopic('${t.id}')`,'ghost gap','book')}
 ${heading('Обсудите вдвоём')}<div class="box text"><p>Кто говорил дольше? Каждый ли задал хотя бы два вопроса? Какое слово не вспомнилось?</p></div>`;
 const [name,task,starts]=list[du.i],a=(du.i%2===0)!==!!du.swap;
 return head('Вдвоём')+`<div class="between"><span class="tag">${esc(t.t)}</span><b>${du.i+1} / ${list.length}</b></div><div class="gap">${meter(du.i,list.length)}</div>
 <p lang="de" class="question gap">${esc(plan?t.de:t.q||t.de)}</p><p class="sub xs">${esc(plan?t.goal:t.r)}</p>
 <section class="panel gap ${a?'mint':'violet'}"><div class="tag">Говорит участник ${a?'А':'Б'}</div><h2 class="xs">${name}</h2><p class="xs">${task}</p>${starts.map(x=>`<p lang="de" class="de gap">${esc(x)}</p>`).join('')}</section>
 <details class="box"><summary class="between">Подсказка с готовыми фразами <span class="arr">${ic('down',18)}</span></summary>${[...t.c.slice(0,4),t.a[0]].map(v=>`<div class="line"></div><p class="tag">${esc(v[0])}</p>${de(v[1])}${translation(v[2])}`).join('')}</details>
 ${btn(du.i+1===list.length?'Закончить':'Передать ход','duoStep(1)','space','next')}
 ${du.i?btn('Назад на ход','duoStep(-1)','ghost gap'):btn('Другая тема',`duoPick('${t.type}')`,'ghost gap','random')}`
}
render()
