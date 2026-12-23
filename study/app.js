const icons={
 back:'M19 12H5m6-6-6 6 6 6',next:'M5 12h14m-6-6 6 6-6 6',go:'M9 6l6 6-6 6',down:'M6 9l6 6 6-6',yes:'M4 12l5 5L20 6',
 book:'M2 5c4-1 7 0 10 2 3-2 6-3 10-2v14c-4-1-7 0-10 2-3-2-6-3-10-2zM12 7v14',
 exam:'M8 5H6a2 2 0 0 0-2 2v13a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2h-2M9 3h6a1 1 0 0 1 1 1v2a1 1 0 0 1-1 1H9a1 1 0 0 1-1-1V4a1 1 0 0 1 1-1zM8 14l3 3 5-6',
 pair:'M9 4a3.5 3.5 0 1 1-.01 0M2 20q0-6 7-6t7 6M16 4.5a3.5 3.5 0 0 1 0 6.6M18 14.4q4 1 4 5.6',
 help:'M12 2a10 10 0 1 1-.01 0M9 9.5a3 3 0 1 1 4.5 2.6c-1 .6-1.5 1.1-1.5 2.4M12 18h.01',
 sound:'M3 9h4l5-4v14l-5-4H3zM16 8a6 6 0 0 1 0 8M19 5a10 10 0 0 1 0 14',
 stop:'M7 7h10v10H7z',play:'M7 4v16l13-8z',slow:'M12 3a9 9 0 1 1-.01 0M12 7v5h4',
 mic:'M9 5a3 3 0 0 1 6 0v7a3 3 0 0 1-6 0zM5 10v2a7 7 0 0 0 14 0v-2m-7 9v3m-3 0h6',
 gear:'M4 7h9m5 0h2M4 17h2m5 0h9M15.5 4.5a2.5 2.5 0 1 1-.01 0M8.5 14.5a2.5 2.5 0 1 1-.01 0',
 star:'m12 3 3 6 6 1-4.5 4.5 1 6.5-5.5-3-5.5 3 1-6.5L3 10l6-1z',plan:'M4 6h16v15H4zM4 10h16M8 3v5m8-5v5m-8 6h3m2 0h3m-8 3h3',
 chat:'M21 11a8 8 0 0 1-8 8h-3l-6 3 1-5a8 8 0 0 1-2-6 8 8 0 0 1 8-8h2a8 8 0 0 1 8 8zM8 9h8m-8 4h5',
 photo:'M3 5h18v14H3zM3 17l6-6 5 5 3-3 4 4M15 9h.1',person:'M12 3a4 4 0 1 1-.01 0M4 21q0-6 8-6t8 6',
 text:'M5 4h14v17H5zM9 9h6m-6 4h6m-6 4h4',pen:'M4 16 16 4q2-2 4 0t0 4L8 20l-5 1zM14 6l4 4',loop:'M4 11a8 8 0 1 1 2 7M4 4v7h7',bulb:'M9 18c0-4-4-4-4-9a7 7 0 1 1 14 0c0 5-4 5-4 9zM10 21h4'};
const ic=(n,s=22)=>`<svg aria-hidden="true" width="${s}" height="${s}" viewBox="0 0 24 24" fill="${['play','stop'].includes(n)?'currentColor':'none'}" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="${icons[n]}"/></svg>`;
const $=id=>document.getElementById(id),by=Object.fromEntries(themes.map(t=>[t.id,t]));
const ranked=themes.filter(t=>t.type!=='guide').sort((a,b)=>(b.n||0)-(a.n||0));
const esc=s=>String(s??'').replace(/[<>&"']/g,k=>({'<':'&lt;','>':'&gt;','&':'&amp;','"':'&quot;',"'":'&#39;'}[k]));

// Saved data keeps the names of version 3.2, so earlier marks and own texts stay available.
const st=Object.assign({night:false,scale:17,ru:true,slow:false,done:{},steps:{},draft:{},last:'',tapped:false},load());
if(![15,17,20].includes(st.scale))st.scale=17;
function load(){try{return JSON.parse(window.Reader?.read?window.Reader.read():localStorage.getItem('themen-v3'))||{}}catch(_){return {}}}
let warned=false,toastTimer;
function save(){try{const raw=JSON.stringify(st);if(window.Reader?.persist)window.Reader.persist(raw);else localStorage.setItem('themen-v3',raw)}catch(_){if(!warned)toast('Этот браузер не сохраняет отметки. В приложении они сохранятся.');warned=true}}
function toast(t){clearTimeout(toastTimer);$('toast').textContent=t;toastTimer=setTimeout(()=>$('toast').textContent='',4000)}

// ---- Voice. A sentence plays on tap, a button plays its whole block.
let playing=null,token=0;
function hush(){
 token++;if(!playing)return;
 playing.els.forEach(e=>e.classList.remove('on'));
 if(playing.btn){playing.btn.innerHTML=playing.label;playing.btn.classList.remove('on')}
 playing=null;
 try{window.Reader?.hush?window.Reader.hush():window.speechSynthesis?.cancel()}catch(_){}
}
function play(els,slow,btn){
 const same=btn&&playing?.btn===btn;hush();if(same||!els.length)return;
 playing={els,i:0,slow:slow||st.slow,btn,label:btn?.innerHTML};
 if(btn){btn.innerHTML=ic('stop',20)+'<span>Стоп</span>';btn.classList.add('on')}
 speakNext()
}
function speakNext(){
 const p=playing,e=p.els[p.i],t=e.textContent,now=++token;
 p.els.forEach(x=>x.classList.toggle('on',x===e));
 if(p.els.length>2){const r=e.getBoundingClientRect();if(r.top<70||r.bottom>innerHeight-110)scrollBy({top:r.top-innerHeight/3,behavior:'smooth'})}
 if(window.Reader?.say){window.Reader.say(clip(t),!!p.slow,now);return}
 const s=window.speechSynthesis;if(!s||!window.SpeechSynthesisUtterance){spoken(now,false);return}
 const u=new SpeechSynthesisUtterance(voiced(t));u.lang='de-DE';u.rate=p.slow?.6:.9;
 const v=s.getVoices().find(x=>x.lang.replace('_','-').startsWith('de'));if(v)u.voice=v;
 u.onend=()=>spoken(now,true);u.onerror=()=>spoken(now,false);s.speak(u)
}
function spoken(n,ok){
 if(n!==token||!playing)return;
 if(!ok){hush();toast(window.Reader?.say?'Звук не включился. Попробуй ещё раз.':'В этом браузере нет немецкого голоса. В приложении он встроен.');return}
 if(++playing.i<playing.els.length)speakNext();else hush()
}
window.spoken=spoken;
function playBox(b,slow){play([...b.closest('[data-say]').querySelectorAll('.s')],slow,b)}
document.addEventListener('click',e=>{const s=e.target.closest?.('.s');if(!s)return;if(!st.tapped){st.tapped=true;save();document.querySelectorAll('.hint').forEach(x=>x.remove())}play([s])});
const de=(t,big='')=>`<p lang="de" class="de ${big}">${sentences(t).map(s=>`<span class="s" role="button" tabindex="0">${esc(s)}</span>`).join(' ')}</p>`;
document.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.classList?.contains('s'))e.target.click();if(e.key==='Escape')back()});
const ru=t=>!t?'':st.ru?`<p class="ru">${esc(t)}</p>`:`<details class="fold"><summary>Перевод</summary><p class="ru">${esc(t)}</p></details>`;
const told=t=>ru(translations[t]);
const ear=`<button class="ear" aria-label="Прослушать" onclick="playBox(this)">${ic('sound',22)}</button>`;
const listen=(label='Слушать')=>`<div class="sounds"><button class="listen" onclick="playBox(this)">${ic('sound',20)}<span>${label}</span></button><button class="listen quiet" onclick="playBox(this,1)">${ic('slow',20)}<span>Медленно</span></button></div>`;
const fold=(title,html,open)=>html?`<details class="fold" ${open?'open':''}><summary>${title}</summary>${html}</details>`:'';
const hint=()=>st.tapped?'':`<p class="hint">${ic('sound',18)} Нажми на любое немецкое предложение, и оно прозвучит</p>`;

// ---- Screens. Each returns [title, content, bottom buttons].
let view={page:'home'},hist=[];
function open_(page,more={}){view.y=scrollY;hist.push(view);view={page,...more};render()}
function swap(more){Object.assign(view,more);view.y=0;render()}
function back(){
 hush();stopClock();
 if(!hist.length)return false;
 view=hist.pop();render();return true
}
window.readerBack=back;
function home(){hist=[];view={page:'home'};render()}
function render(){
 hush();
 document.documentElement.classList.toggle('night',st.night);document.documentElement.style.setProperty('--size',st.scale+'px');
 document.querySelector('[name=theme-color]').content=st.night?'#101e1d':'#f6f6f0';try{window.Reader?.theme(st.night)}catch(_){}
 const [title,body,bottom='']=pages[view.page]();
 $('root').innerHTML=(view.page==='home'?`<header><b class="brand">Немецкий B1</b><button class="round" aria-label="Настройки" onclick="open_('settings')">${ic('gear')}</button></header>`:`<header><button class="round" aria-label="Назад" onclick="back()">${ic('back')}</button><b>${body.includes('<h1>')?'':esc(title)}</b></header>`)+body;
 $('bottom').innerHTML=bottom;
 scrollTo(0,view.y||0)
}
const main=(label,fn,icon='next')=>`<button class="main" onclick="${fn}">${label}${icon?ic(icon,22):''}</button>`;
const side=(label,fn,icon)=>`<button class="side" aria-label="${label}" onclick="${fn}">${ic(icon,22)}</button>`;
const second=(label,fn)=>`<button class="second" onclick="${fn}">${label}</button>`;
const row=(title,sub,icon,fn,color='mint',end='go')=>`<button class="row" onclick="${fn}"><span class="pic ${color}">${ic(icon,25)}</span><span class="grow"><b>${esc(title)}</b>${sub?`<small>${esc(sub)}</small>`:''}</span><span class="end ${end}">${ic(end,20)}</span></button>`;
const bar=(i,n)=>`<div class="bar" role="progressbar" aria-valuenow="${i}" aria-valuemax="${n}"><i style="width:${100*i/n}%"></i></div>`;
const plural=(n,a,b,c)=>n+' '+(n%10===1&&n%100!==11?a:n%10>1&&n%10<5&&(n%100<12||n%100>14)?b:c);

const groups=[
 ['often','Чаще всего на экзамене','Начни отсюда','star','tint',t=>t.n>1],
 ['talk','Сказать своё мнение','Ответы и короткий доклад','chat','mint',t=>t.type==='talk'],
 ['plan','Спланировать вдвоём','Поездка, праздник, помощь','plan','mint',t=>t.type==='plan'],
 ['discuss','Обсудить два текста','Каждый пересказывает свой','text','mint',t=>t.type==='discuss'],
 ['photo','Описать картинку','Что видишь и свой опыт','photo','mint',t=>t.type==='photo'],
 ['self','Рассказать о себе','Знакомство, семья, переезд','person','mint',t=>['self','life'].includes(t.type)]];
const isDone=t=>!!st.done[t.id];
function nextTheme(k){const i=ranked.findIndex(t=>t.id===k);return [...ranked.slice(i+1),...ranked.slice(0,i+1)].find(t=>!isDone(t))||ranked[(i+1)%ranked.length]}

// Question and answer pairs of a topic in the order of the conversation
function lines(t){
 const part=k=>{const [p,i]=k.split('.');return t[p][+i]},used=new Set();
 const out=(t.path||t.c.map((_,i)=>['c.'+i])).map(([k,q,r])=>{used.add(k);const v=part(k);return {q:q||v[4],r:r||v[5],v}});
 t.a.forEach((v,i)=>{if(!used.has('a.'+i))out.push({q:v[4],r:v[5],v})});
 if(['talk','life'].includes(t.type)&&!t.short&&t.c[4])out.push({v:t.c[4]});
 return out
}
const steps=t=>[
 ['learn','Послушай ответы',plural(lines(t).length,'пример','примера','примеров')+' с переводом','sound'],
 ['try','Ответь сам','Скажи вслух, потом проверь себя','mic'],
 ...(t.slides.length?[['speech','Выучи доклад','5 частей, около двух минут','text']]:[]),
 ...(['talk','plan','discuss'].includes(t.type)?[['pair','Поговорите вдвоём','По очереди с партнёром','pair']]:[])];
const stepDone=(t,s)=>!!(st.steps[t.id]?.[s]||(st.done[t.id]&&!st.steps[t.id]));
function finishStep(t,s){(st.steps[t.id]??={})[s]=1;if(steps(t).every(([k])=>k==='pair'||stepDone(t,k)))st.done[t.id]=1;save()}
function openTheme(k){st.last=k;save();open_('topic',{k})}
function replaceTheme(k){st.last=k;save();view={page:'topic',k};render()}
function openStep(s){const k=view.k;s==='speech'?open_('speech',{k}):s==='pair'?open_('pair',{k,i:0}):open_('lesson',{k,s,i:0})}
const partner=t=>['plan','discuss'].includes(t.type)||t.id.startsWith('meet')?'Партнёр':'Вопрос';
const picture=t=>t.pic?`<img class="photo" src="${t.pic}" alt="Фотография к заданию">`:t.scene?`<div class="card plain"><small>Представь картинку</small><p>${esc(t.scene)}</p></div>`:'';

const pages={
home(){
 const cur=by[st.last]&&by[st.last].type!=='guide'?by[st.last]:null,t=cur&&!isDone(cur)?cur:cur?nextTheme(cur.id):by.kita;
 const all=ranked.length,done=ranked.filter(isDone).length;
 return ['',`<section class="hero"><small>${cur&&!isDone(cur)?'Продолжить тему':cur?'Следующая тема':'Начни с этой темы'}</small><h1>${esc(t.t)}</h1><button class="main light" onclick="openTheme('${t.id}')">${cur&&!isDone(cur)?'Продолжить':'Начать'}${ic('next',22)}</button></section>
 ${row('Все темы',`Готово ${done} из ${all}`,'book',"open_('themes')")}
 ${row('Говорить вдвоём','Один телефон, говорите по очереди','pair',"open_('pairStart')",'violet')}
 ${row('Пробный экзамен','Билет и таймер','exam',"startExam()",'tint')}
 ${row('Полезные фразы','Если забыл слово или не понял','help',"open_('phrases')")}`]
},
themes(){return ['Все темы',`<h1>Что потренируем?</h1>${groups.map(([k,a,b,i,c,f])=>{const x=ranked.filter(f);const n=x.filter(isDone).length;return row(a,n?`Готово ${n} из ${x.length}`:b,i,`open_('group',{g:'${k}'})`,c)}).join('')}`]},
group(){
 const [k,a,,icon,color,f]=groups.find(g=>g[0]===view.g);
 return [a,`<h1>${a}</h1>${k==='often'?`<p class="sub">По ${reports.length} отзывам сдававших. Билеты меняются, поэтому другие темы тоже нужны.</p>`:''}
 ${ranked.filter(f).map(t=>row(t.t,t.n?'В отзывах '+plural(t.n,'раз','раза','раз'):'',icon,`openTheme('${t.id}')`,isDone(t)?'done':color,isDone(t)?'yes':'go')).join('')}
 ${k==='often'?second('Откуда эти данные',"open_('reports')"):''}`]
},
topic(){
 const t=by[view.k],list=steps(t),x=twoTexts(t),now=list.find(([s])=>s!=='pair'&&!stepDone(t,s)),after=nextTheme(t.id);
 const task=t.type==='talk'||t.type==='life'?de(t.q,'big')+ru(t.r):x?`<small>Твой текст. Его автор ${esc(x.name)}</small>${de(x.text)}${told(x.text)}`:de(t.de)+told(t.de)+(t.goal&&t.type!=='photo'?`<p class="note"><b>Подсказка.</b> ${esc(t.goal)}</p>`:'');
 return [t.t,`<h1>${esc(t.t)}</h1>${picture(t)}<section class="card plain" data-say><div class="line"><div class="grow">${task}</div>${ear}</div></section>
 ${list.map(([s,a,b],i)=>`<button class="row step ${stepDone(t,s)?'ok':now&&now[0]===s?'now':''}" onclick="openStep('${s}')"><span class="num">${stepDone(t,s)?ic('yes',20):i+1}</span><span class="grow"><b>${a}</b><small>${b}</small></span><span class="end go">${ic('go',20)}</span></button>`).join('')}
 ${fold(st.draft[t.id]?'Мой текст':'Записать свой вариант',`<textarea aria-label="Мой текст" rows="6" placeholder="Напиши здесь свои предложения. Они сохранятся в телефоне." oninput="st.draft['${t.id}']=this.value;save()">${esc(st.draft[t.id]||'')}</textarea>`,!!st.draft[t.id])}`,
 now?main(Object.keys(st.steps[t.id]||{}).length?now[1]:'Начать',`openStep('${now[0]}')`):main('Следующая тема',`replaceTheme('${after.id}')`)]
},
lesson(){
 const t=by[view.k],all=lines(t),x=all[view.i],own=view.s==='try',v=x.v,shown=!own||view.show||!x.q,first=view.i===0;
 const q=x.q?`<section class="card ask" data-say><small>${partner(t)}</small><div class="line"><div class="grow">${de(x.q)}${ru(x.r)}</div>${ear}</div></section>`:'';
 const tip=v[3]?`<p>${esc(v[3])}</p>`:'',easy=v[6]?`<div data-say><small>Можно сказать проще</small><div class="line"><div class="grow">${de(v[6])}${ru(v[7])}</div>${ear}</div></div>`:'';
 const a=shown?`<section class="card answer" data-say><small>${x.q?own?'Пример ответа':'Можно ответить так':'Спроси партнёра'}</small>${de(v[1],'big')}${ru(v[2])}${listen()}</section>${fold('Как это построить',tip+easy)}`
  :`<section class="card wait">${ic('mic',34)}<b>Ответь вслух</b><p>Хватит одного-двух предложений</p></section>`;
 const text=twoTexts(t);
 return [t.t,`<div class="count"><span>${own?'Ответь сам':'Послушай ответы'}</span><b>${view.i+1} из ${all.length}</b></div>${bar(view.i+1,all.length)}${shown&&!own?hint():''}
 ${t.type==='photo'?picture(t):''}${text&&first?`<section class="card plain" data-say><small>Твой текст</small><div class="line"><div class="grow">${de(text.text)}${told(text.text)}</div>${ear}</div></section>`:''}${q}${a}`,
 (first?'':side('Предыдущий','swap({i:view.i-1,show:false})','back'))+(shown?main(view.i+1===all.length?'Готово':'Дальше','lessonNext()',view.i+1===all.length?'yes':'next'):main('Показать ответ','swap({show:true})',''))]
},
speech(){
 const t=by[view.k];
 return [t.t,`<div data-say><h1>Доклад</h1><p class="sub">Сначала послушай целиком. Потом читай вслух по частям и замени примеры своими.</p>${listen('Слушать весь доклад')}
 ${hint()}${t.slides.map((v,i)=>`<section class="card" data-say><div class="line top"><small class="grow">${i+1}. ${esc(v[0])}</small>${ear}</div>${de(v[1])}${ru(v[2])}</section>`).join('')}</div>`,main('Готово',`finishStep(by['${t.id}'],'speech');back()`,'yes')]
},
pairStart(){return ['Говорить вдвоём',`<h1>Говорить вдвоём</h1><p class="sub">Положите телефон между собой. Он показывает, чья очередь и что сказать.</p>
 ${row('Обсудить тему','Мнения и примеры из жизни','chat',"pairNew('talk')",'violet')}
 ${row('Спланировать вместе','День, место, кто что делает','plan',"pairNew('plan')",'violet')}
 ${row('Как вести разговор','Если партнёр молчит или говорит слишком много','bulb',"open_('guide',{k:'together'})",'tint')}`]},
pair(){
 const t=by[view.k],plan=t.type==='plan',list=moves[plan?'plan':'talk'],x=twoTexts(t);
 if(view.i>=list.length)return ['Говорить вдвоём',`<section class="card wait good">${ic('yes',38)}<b>Разговор закончен</b><p>Теперь поменяйтесь ролями или возьмите другую тему.</p></section>${second('Другая тема',`pairNew('${plan?'plan':'talk'}',1)`)}`,main('Поменяться ролями','swap({i:0,turned:!view.turned})','loop')];
 const [name,task,starts]=list[view.i],a=(view.i%2===0)!==!!view.turned;
 return [t.t,`<div class="count"><span>Ход</span><b>${view.i+1} из ${list.length}</b></div>${bar(view.i+1,list.length)}
 <section class="card plain" data-say><div class="line"><div class="grow">${plan?de(t.de)+told(t.de):x?de(x.title)+told(x.title):de(t.q)+ru(t.r)}</div>${ear}</div></section>
 <section class="card turn ${a?'a':'b'}" data-say><small>Говорит ${a?'первый':'второй'}</small><h2>${name}</h2><p>${task}</p><p class="start">Можно начать так</p>${starts.map(s=>de(s)+told(s)).join('')}</section>
 ${fold('Подсказать готовый ответ',t.c.slice(0,4).concat(t.a.slice(0,1)).map(v=>`<div class="sample" data-say><div class="line"><div class="grow">${de(v[1])}${ru(v[2])}</div>${ear}</div></div>`).join(''))}`,
 (view.i?side('Предыдущий ход','swap({i:view.i-1})','back'):'')+main(view.i+1===list.length?'Закончить':'Передать ход','pairNext()')]
},
phrases(){
 const names=[...new Set(phrases.map(p=>p[0]))],first='Если растерялся',order=[first,...names.filter(n=>n!==first)];
 return ['Полезные фразы',`<h1>Полезные фразы</h1>${order.map(n=>row(n,plural(phrases.filter(p=>p[0]===n).length,'фраза','фразы','фраз'),n===first?'help':'chat',`open_('phraseList',{g:'${n}'})`,n===first?'tint':'mint')).join('')}
 <h2>Советы</h2>${row('Частые ошибки','Как сказать правильно','pen',"open_('mistakes')",'violet')}
 ${themes.filter(t=>t.type==='guide').map(t=>row(t.t,'','bulb',`open_('guide',{k:'${t.id}'})`,'violet')).join('')}`]
},
phraseList(){return [view.g,`<h1>${esc(view.g)}</h1>${hint()}${phrases.filter(p=>p[0]===view.g).map(p=>{const [eg,er]=(p[5]||'').split('~');return `<section class="card" data-say><small>${esc(p[1])}</small><div class="line"><div class="grow">${de(p[2],'big')}${ru(p[3])}</div>${eg?'':ear}</div>${eg?`<div class="line sample"><div class="grow">${de(eg)}${ru(er)}</div>${ear}</div>`:''}</section>`}).join('')}`]},
guide(){const t=by[view.k];return [t.t,`<h1>${esc(t.t)}</h1><p class="sub">${esc(t.goal)}</p>${hint()}${t.c.map(v=>`<section class="card"><h2>${esc(v[0])}</h2><p>${esc(v[3])}</p>${v[4]?`<div class="sample" data-say><small>Тебе говорят</small><div class="line"><div class="grow">${de(v[4])}${ru(v[5])}</div>${ear}</div></div>`:''}<div class="sample" data-say>${v[4]?'<small>Ты отвечаешь</small>':''}<div class="line"><div class="grow">${de(v[1])}${ru(v[2])}</div>${ear}</div></div></section>`).join('')}`]},
mistakes(){
 const one=([bad,good,r,why])=>`<section class="card" data-say><p lang="de" class="bad">${esc(bad)}</p><div class="line"><div class="grow">${de(good,'big')}${ru(r)}</div>${ear}</div><p class="note">${esc(why)}</p></section>`;
 return ['Частые ошибки',`<h1>Частые ошибки</h1><p class="sub">Зачёркнуто то, как говорить не стоит. Ниже правильный вариант.</p>${[...better,...ranked.filter(t=>t.better).map(t=>t.better)].map(one).join('')}`]
},
reports(){return ['Откуда данные',`<h1>Отзывы сдававших</h1><p class="sub">Собраны 23 декабря 2026 года из ${reports.length} отзывов на открытых страницах. Проверить их нельзя, и это не вероятность. Организаторы экзаменов такую статистику не публикуют.</p>
 ${reports.map(([,exam,when,place,a,b,src,note])=>`<section class="card"><small>${esc(exam)} · ${esc(when)}${place==='не указан'?'':' · '+esc(place)}</small><p>${[...a,...b].map(k=>esc(by[k].t)).join(', ')||esc(note)}</p>${note&&(a.length||b.length)?`<p class="note">${esc(note)}</p>`:''}<p class="note">${esc(sources[src][0])}</p></section>`).join('')}
 <h2>Страницы</h2><section class="card">${Object.values(sources).map(([t,u])=>`<p class="note">${esc(t)}<br><span class="copy">${esc(u)}</span></p>`).join('')}</section>`]},
settings(){
 const flip=(k,a,b)=>`<button class="row" role="switch" aria-checked="${!!st[k]}" onclick="st['${k}']=!st['${k}'];save();view.y=scrollY;render()"><span class="grow"><b>${a}</b><small>${b}</small></span><i class="switch ${st[k]?'on':''}"></i></button>`;
 return ['Настройки',`<h1>Настройки</h1><h2>Размер текста</h2><div class="sizes">${[[15,'Мелкий'],[17,'Обычный'],[20,'Крупный']].map(([n,l])=>`<button class="${st.scale===n?'on':''}" onclick="st.scale=${n};save();render()">${l}</button>`).join('')}</div>
 ${flip('ru','Показывать перевод','Если выключить, перевод откроется по нажатию')}${flip('slow','Говорить медленнее','Все фразы звучат медленно')}${flip('night','Тёмная тема','Для вечера')}
 ${row('Об экзамене и приложении','','help',"open_('about')")}`]
},
about(){return ['О приложении',`<h1>Об экзамене</h1><section class="card"><p>В Goethe-Zertifikat B1 вы вместе планируете, потом каждый делает доклад и отвечает на вопросы.</p><p>В telc Deutsch B1 вы знакомитесь, обсуждаете два текста и вместе планируете.</p><p>В DTZ нужно рассказать о себе, описать картинку и вместе спланировать.</p><p>Какой у тебя экзамен, написано в приглашении.</p></section>
 <h2>О приложении</h2><section class="card"><p>Это неофициальное пособие. Примеры придуманы, баллов оно не ставит. На экзамене и в документах говори о себе только правду.</p><p>Отметки и твои тексты хранятся только в этом телефоне. Если удалить приложение, они пропадут.</p></section>
 <h2>Материалы</h2><section class="card"><p class="note">Официальные образцы: bfu.goethe.de/b1_mod/sprechen.php, shop.telc.net (Deutsch B1), gast.de (Deutsch-Test für Zuwanderer).</p><p class="note">Немецкий голос: Piper, Thorsten Voice, CC0. Его создала программа, поэтому отдельные слова могут звучать неточно. Фотографии: Pexels. Шрифт: Manrope, SIL OFL 1.1.</p></section>`]},
exam(){
 if(!ex)return ['Пробный экзамен',`<h1>Какой у тебя экзамен?</h1><p class="sub">Название написано в приглашении. Говори вслух, время примерное.</p>${Object.entries(formats).map(([k,[a,b]])=>row(a,b,'exam',`drawTicket('${k}')`,'tint')).join('')}`];
 if(ex.i===ex.steps.length){
  const ids=[...new Set([ex.plan,ex.pick,...ex.steps.map(s=>s[3])].filter(Boolean))];
  return ['Пробный экзамен',`<section class="card wait good">${ic('yes',38)}<b>Экзамен пройден</b><p>Повтори темы, в которых было трудно.</p></section>${ids.map(k=>row(by[k].t,'','book',`openTheme('${k}')`)).join('')}`,main('Новый билет',`drawTicket('${ex.f}')`,'loop')]
 }
 const [kind,,title,key]=ex.steps[ex.i],t=by[kind==='talk'||kind==='fb'?ex.pick:key],plan=by[ex.plan],x=t&&twoTexts(t);
 const box=(label,d,r=translations[d])=>`<section class="card plain" data-say><small>${label}</small><div class="line"><div class="grow">${de(d)}${fold('Перевод',`<p class="ru">${esc(r)}</p>`)}</div>${ear}</div></section>`;
 let task;
 if(kind==='prep')task=`<p class="sub">Запиши короткие слова, а не целые предложения.</p>${box('Планирование',plan.de)}`+(ex.pair?`<h2>Выбери тему доклада</h2>${ex.pair.map(k=>`<button class="row pick ${ex.pick===k?'now':''}" aria-pressed="${ex.pick===k}" onclick="ex.pick='${k}';view.y=scrollY;render()"><span class="grow"><b lang="de">${esc(by[k].de)}</b><small>${esc(translations[by[k].de])}</small></span>${ex.pick===k?ic('yes',22):''}</button>`).join('')}`:box('Твой текст',twoTexts(by[ex.other]).text));
 else if(kind==='fb')task=`<p class="sub">Партнёр закончил доклад. Похвали одну деталь и задай вопрос. Потом ответь на вопрос о своём докладе.</p>${box('Вопрос о твоём докладе',t.a[0][4],t.a[0][5])}`;
 else task=(kind==='photo'?picture(t):'')+(kind==='talk'?box('Тема доклада',t.de):x?box('Твой текст',x.text):box('Задание',t.de));
 return [formats[ex.f][0],`<div class="count"><span>${title}</span><b>${ex.i+1} из ${ex.steps.length}</b></div>${bar(ex.i+1,ex.steps.length)}${task}
 <section class="card timer"><span id="clock" role="timer">${showTime()}</span><button id="tick" class="listen" onclick="toggleClock()">${ic(clock?'stop':'play',20)}<span>${clock?'Пауза':'Старт'}</span></button></section>
 ${kind==='prep'?'':fold('Что нужно сказать',checks[kind].map(([a,b])=>`<div class="sample"><small>${a}</small>${de(b)}${told(b)}</div>`).join(''))+fold('Пример ответа',sampleRows(kind,t).map(([a,b])=>`<div class="sample" data-say><div class="line"><div class="grow">${de(a)}${ru(b)}</div>${ear}</div></div>`).join(''))}`,
 main(ex.i+1===ex.steps.length?'Закончить':'Дальше','examNext()')]
}};
function lessonNext(){
 const t=by[view.k];
 if(view.i+1<lines(t).length)swap({i:view.i+1,show:false});
 else{finishStep(t,view.s);back()}
}
// Topics from reports come up more often, but every topic is possible.
function draw(type,skip=''){
 const pool=themes.filter(t=>t.type===type&&t.id!==skip),w=t=>1+2*(t.n||0);
 let x=Math.random()*pool.reduce((s,t)=>s+w(t),0);
 return (pool.find(t=>(x-=w(t))<0)||pool[0]).id
}
function pairNew(type,again){const k=draw(type,view.k);again?swap({k,i:0,turned:false}):open_('pair',{k,i:0})}
function pairNext(){const t=by[view.k];swap({i:view.i+1});if(view.i===10){finishStep(t,'pair')}}

let ex=null,clock=null;
const formats={goethe:['Goethe-Zertifikat B1','Планирование, доклад, вопросы'],telc:['telc Deutsch B1','Знакомство, обсуждение, планирование'],dtz:['DTZ','О себе, картинка, планирование']};
function startExam(){ex=null;open_('exam')}
function drawTicket(f){
 const plan=draw('plan'),P=n=>['plan',n,'Планирование вдвоём',plan];
 if(f==='goethe'){const a=draw('talk');ex={f,plan,pair:[a,draw('talk',a)],pick:a,steps:[['prep',15,'Подготовка'],P(3),['talk',3,'Твой доклад'],['fb',2,'Отзыв и вопрос']]}}
 else if(f==='telc'){const d=draw('discuss');ex={f,plan,other:d,steps:[['prep',20,'Подготовка'],['self',3,'Знакомство','meet2'],['discuss',6,'Обсуждение вдвоём',d],P(6)]}}
 else ex={f,plan,steps:[['self',3,'О себе','about'],['photo',6,'Картинка',draw('photo')],P(6)]};
 ex.i=0;resetClock();view.y=0;render()
}
function sampleRows(kind,t){return kind==='talk'?t.slides.map(v=>[v[1],v[2]]):kind==='fb'?[[praise(t),praiseRu(t)],[t.a[0][1],t.a[0][2]]]:[...t.c,...(kind==='discuss'?t.a:[])].map(v=>[v[1],v[2]])}
function stopClock(){clearInterval(clock);clock=null}
function resetClock(){stopClock();const s=ex.steps[ex.i];ex.left=s?s[1]*60:0}
const showTime=()=>Math.floor(ex.left/60)+':'+String(ex.left%60).padStart(2,'0');
function tickLabel(){const b=$('tick');if(b)b.innerHTML=ic(clock?'stop':'play',20)+`<span>${clock?'Пауза':ex.left?'Продолжить':'Ещё раз'}</span>`}
function toggleClock(){
 if(clock){stopClock();tickLabel();return}
 if(!ex.left)ex.left=ex.steps[ex.i][1]*60;
 const end=Date.now()+ex.left*1000;
 clock=setInterval(()=>{const c=$('clock');if(!c)return stopClock();
  ex.left=Math.max(0,Math.ceil((end-Date.now())/1000));c.textContent=showTime();
  if(!ex.left){stopClock();tickLabel();toast('Время вышло. Закончи фразу.')}},250);
 tickLabel()
}
function examNext(){ex.i++;resetClock();view.y=0;render()}
render();
