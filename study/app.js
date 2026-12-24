const icons={
 back:'M19 12H5m6-6-6 6 6 6',
 next:'M5 12h14m-6-6 6 6-6 6',
 yes:'M4 12l5 5L20 6',
 sound:'M3 9h4l5-4v14l-5-4H3zM16 8a6 6 0 0 1 0 8M19 5a10 10 0 0 1 0 14',
 stop:'M7 7h10v10H7z',
 play:'M7 4v16l13-8z',
 slow:'M12 3a9 9 0 1 1-.01 0M12 7v5h4',
 gear:'M4 7h9m5 0h2M4 17h2m5 0h9M15.5 4.5a2.5 2.5 0 1 1-.01 0M8.5 14.5a2.5 2.5 0 1 1-.01 0',
 chat:'M21 11a8 8 0 0 1-8 8h-3l-6 3 1-5a8 8 0 0 1-2-6 8 8 0 0 1 8-8h2a8 8 0 0 1 8 8zM8 9h8m-8 4h5',
 text:'M5 4h14v17H5zM9 9h6m-6 4h6m-6 4h4',
 pen:'M4 16 16 4q2-2 4 0t0 4L8 20l-5 1zM14 6l4 4',
 loop:'M4 11a8 8 0 1 1 2 7M4 4v7h7',
 lang:'M3 5h12M9 3v2M5 8q2 5 7 7M13 5Q11 14 3 17m10 4 4-11 4 11m-6.5-4h5',

 play2:'M12 3a9 9 0 1 1-.01 0M10 8.5v7l6-3.5z',
 card:'M3 6h18v12H3zM3 10h18M7 15h3',
 mic:'M12 3a3 3 0 0 1 3 3v6a3 3 0 0 1-6 0V6a3 3 0 0 1 3-3zM5.5 11.5a6.5 6.5 0 0 0 13 0M12 18v3.5M8.5 21.5h7',
 date:'M4 6h16v15H4zM4 10.5h16M8 3v5M16 3v5M8.5 15l2.5 2.5 4.5-4.5',
 headphones:'M4 14v-2a8 8 0 0 1 16 0v2M4 14h3v6H5a1 1 0 0 1-1-1zM20 14h-3v6h2a1 1 0 0 0 1-1z',
 book:'M12 6c-2-1.6-5-2-9-2v14c4 0 7 .4 9 2 2-1.6 5-2 9-2V4c-4 0-7 .4-9 2zM12 6v14',
 smile:'M12 3a9 9 0 1 1-.01 0M8 14q4 4 8 0M9 9v.6M15 9v.6',
 bulb:'M9 18c0-4-4-4-4-9a7 7 0 1 1 14 0c0 5-4 5-4 9zM10 21h4',
 x:'M6 6l12 12M6 18 18 6'};
const ic=(n,s=22)=>`<svg aria-hidden="true" width="${s}" height="${s}" viewBox="0 0 24 24" fill="${['play','stop'].includes(n)?'currentColor':'none'}" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="${icons[n]}"/></svg>`;
const $=id=>document.getElementById(id),by=Object.fromEntries(themes.map(t=>[t.id,t]));
const ranked=themes.filter(t=>t.type!=='guide').sort((a,b)=>(b.n||0)-(a.n||0));
const esc=s=>String(s??'').replace(/[<>&"']/g,k=>({'<':'&lt;','>':'&gt;','&':'&amp;','"':'&quot;',"'":'&#39;'}[k]));

// Saved data keeps the names of version 3.2, so earlier marks and own texts stay available.
const st=Object.assign({night:false,scale:17,tr:false,auto:true,open:'',slow:false,done:{},steps:{},draft:{},last:'',tapped:false,date:'',due:{},day:[0,0],quiz:0,row:[0,0],words:{},wait:{},easy:true},load());
if(![15,17,20].includes(st.scale))st.scale=17;
function load(){try{return JSON.parse(window.Reader?.read?window.Reader.read():localStorage.getItem('themen-v3'))||{}}catch(_){return {}}}
let warned=false,toastTimer;
function save(){try{const raw=JSON.stringify(st);if(window.Reader?.persist)window.Reader.persist(raw);else localStorage.setItem('themen-v3',raw)}catch(_){if(!warned)toast('Этот браузер не сохраняет отметки. В приложении они сохранятся.');warned=true}}
function toast(t){clearTimeout(toastTimer);$('toast').textContent=t;toastTimer=setTimeout(()=>$('toast').textContent='',4000)}

// ---- Voice. A sentence plays on tap, a button plays its whole block.
let playing=null,token=0;
function hush(){
 if(mic)micCancel();
 token++;if(!playing)return;
 playing.els.forEach(e=>e.classList.remove('on'));
 if(playing.btn){playing.btn.innerHTML=playing.label;playing.btn.classList.remove('on')}
 playing=null;
 try{window.Reader?.hush?window.Reader.hush():window.speechSynthesis?.cancel()}catch(_){}
}
function play(els,slow,btn,quiet){
 const same=btn&&playing?.btn===btn;hush();if(same||!els.length)return;
 playing={els,i:0,slow:slow||st.slow,btn,quiet,label:btn?.innerHTML};
 if(btn){btn.innerHTML=ic('stop',22)+'<span>Стоп</span>';btn.classList.add('on')}
 speakNext()
}
function speakNext(){
 const p=playing,e=p.els[p.i],t=e.textContent,now=++token;
 p.els.forEach(x=>x.classList.toggle('on',x===e));
 if(p.els.length>2){const r=e.getBoundingClientRect();if(r.top<70||r.bottom>innerHeight-110)scrollBy({top:r.top-innerHeight/3,behavior:'smooth'})}
 if(window.Reader?.say){window.Reader.say(clip(t,e.closest('[data-voice]')?.dataset.voice),!!p.slow,now);return}
 const s=window.speechSynthesis;if(!s||!window.SpeechSynthesisUtterance){spoken(now,false);return}
 const u=new SpeechSynthesisUtterance(voiced(t));u.lang='de-DE';u.rate=p.slow?.6:.9;
 const v=s.getVoices().find(x=>x.lang.replace('_','-').startsWith('de'));if(v)u.voice=v;
 u.onend=()=>spoken(now,true);u.onerror=()=>spoken(now,false);s.speak(u)
}
function spoken(n,ok){
 if(n!==token||!playing)return;
 if(!ok){const q=playing.quiet;hush();if(!q)toast(window.Reader?.say?'Звук не включился. Попробуй ещё раз.':'В этом браузере нет немецкого голоса. В приложении он встроен.');return}
 if(++playing.i<playing.els.length)speakNext();else hush()
}
window.spoken=spoken;
// The last recording of the learner
function replay(b){
 const same=playing?.btn===b;hush();if(same)return;
 playing={els:[],i:0,btn:b,label:b.innerHTML};b.innerHTML=ic('stop',20)+'<span>Стоп</span>';b.classList.add('on');window.Reader.replay(++token)
}
// Tabs under a card have their own buttons, so the card itself does not read them out
const autoLines=()=>[...document.querySelectorAll('[data-auto] .s')].filter(x=>!x.closest('.panel'));
function playAll(b){play(autoLines(),false,b)}
function playBox(b,slow){const box=b.closest('[data-say]');play([...box.querySelectorAll('.s')].filter(x=>x.closest('[data-say]')===box),slow,b)}
document.addEventListener('click',e=>{
 const s=e.target.closest?.('.s')||e.target.closest?.('.say')?.querySelector('.s');if(!s)return;
 if(!st.tapped){st.tapped=true;save();document.querySelectorAll('.hint').forEach(x=>x.remove())}play([s])});
document.addEventListener('keydown',e=>{if(e.key==='Enter'&&e.target.classList?.contains('s'))e.target.click();if(e.key==='Escape')back()});
// Plays everything marked for this screen right after a tap on the main button
function autoplay(){if(st.auto)play(autoLines(),false,$('all'),true)}

// ---- Microphone. The app records and recognises speech without the internet. A browser cannot, so every screen works without it too.
let mic=null,micNo=0;
const takes={},canHear=()=>!!window.Reader?.listen;
const micBox=(label,call)=>`<div class="mic"><button class="talkbtn" aria-label="Говорить" onclick="${call}">${ic('mic',36)}</button><b class="micnote">${label}</b><p class="live" lang="de"></p></div>`;
// done({text,sec}); text is null when the words could not be recognised
function micTap(b,done,{pause=2600,max=90}={}){
 if(mic?.box===b.closest('.mic')){micStop();return}
 hush();
 mic=takes[++micNo]={no:micNo,box:b.closest('.mic'),done,idle:b.closest('.mic').querySelector('.micnote').innerHTML};
 paintMic('wait','Готовлю микрофон');window.Reader.listen(micNo,pause,max)
}
function paintMic(state,note,m=mic){
 if(!m)return;m.box.dataset.state=state;m.box.querySelector('.micnote').innerHTML=note;
 m.box.querySelector('.talkbtn').innerHTML=ic(state==='on'?'stop':'mic',36)
}
function micStop(){if(mic?.box.dataset.state==='on')window.Reader.enough()}
function micCancel(){const m=mic;mic=null;delete takes[m.no];window.Reader.forget();paintMic('',m.idle,m)}
// Lets the last words be recognised while the next screen is already open
function micLeave(){if(mic?.box.dataset.state==='on'){mic=null;window.Reader.enough()}}
function heard(no,type,data){
 const m=takes[no];if(!m)return;
 if(type==='on')paintMic('on','Говори. Нажми, когда закончишь',m);
 else if(type==='volume')m.box.style.setProperty('--v',data/100);
 else if(type==='partial')m.box.querySelector('.live').textContent=data;
 else if(type==='work'){m.sec=Math.round(data/1000);paintMic('wait','Разбираю запись',m)}
 else{
  delete takes[no];if(mic===m)mic=null;paintMic('',m.idle,m);m.box.querySelector('.live').textContent='';
  if(type==='text'||type==='sound')m.done({text:type==='text'?data:null,sec:m.sec||0});
  else toast(type==='denied'?'Разреши микрофон в настройках телефона, тогда приложение тебя услышит.':'Микрофон не включился. Проверь, не занят ли он другим приложением.')
 }
}
window.heard=heard;
const replayPill=()=>`<button class="pill" onclick="replay(this)">${ic('play',18)}<span>Послушать себя</span></button>`;
const noWords=h=>h.text===null?'Голос записан, но распознать слова не получилось.':h.text?'':'Слов не слышно. Поднеси телефон ближе и скажи ещё раз.';
// Reading aloud: which words of the sample were heard
function sameBox(h,text){
 if(noWords(h))return `<p class="note">${noWords(h)}</p>`;
 const w=compare(text,h.text),n=w.filter(x=>x.ok).length,good=n>=w.length*.8;
 return `<p class="same" lang="de">${w.map(x=>`<span class="${x.ok?'yes':'no'}">${esc(x.w)}</span>`).join(' ')}</p><p class="verdict">${art(good?'star':'flexed-biceps')}<b>${good?'Отлично слышно':'Ещё разок'}: ${n} из ${w.length}</b></p>`
}
// Free answer: the words, their number, links and key words of the sample
function freeBox(h,text){
 if(noWords(h))return `<p class="note">${noWords(h)}</p>`;
 const links=linksIn(h.text),keys=text?keysOf(text).filter(k=>saidKey(k,h.text)):[],chip=(a,b)=>`<span class="chip">${a}${b}</span>`;
 return `<b class="label">Приложение услышало</b><p class="said" lang="de">${esc(h.text)}</p><div class="chips">${chip(plural(count(h.text),'слово','слова','слов'),h.sec?' за '+h.sec+' сек':'')}${links.length?chip('Связки: ',`<i lang="de">${links.join(', ')}</i>`):''}${keys.length?chip('Как в образце: ',`<i lang="de">${keys.map(esc).join(', ')}</i>`):''}</div>${count(h.text)<6?'<p class="note">Коротко. Добавь причину: weil …</p>':links.length?'':'<p class="note">Попробуй связать мысли: weil, aber, deshalb.</p>'}`
}
// Microphone under a sample: repeat it and see the words
function repeatTap(b){
 const box=b.closest('[data-say]'),to=box.querySelector('.repeat'),text=[...box.querySelectorAll('.lines .s')].map(x=>x.textContent).join(' ');
 const again=()=>{to.innerHTML=micBox('Повтори вслух','');const k=to.querySelector('.talkbtn');k.onclick=()=>micTap(k,h=>{to.innerHTML=`<div class="result">${sameBox(h,text)}<div class="sounds">${replayPill()}<button class="pill" data-again>${ic('mic',20)}<span>Ещё раз</span></button></div></div>`;to.querySelector('[data-again]').onclick=again},{pause:2200,max:60});k.click()};
 again()
}

// ---- Building blocks
const art=(k,c='')=>`<i class="art a-${k} ${c}" role="img"></i>`;
const cover=(id,c='')=>`<span class="cover ${c}">${covers[id].map(k=>art(k)).join('')}</span>`;
// The drawn scene of a topic; tasks with a picture show that picture
const scene=(t,c='')=>t.pic?`<img class="stage ${c}" src="${t.pic}" alt="">`:`<div class="stage sc-${t.id} ${c}"></div>`;
const spare=t=>t?covers[t.id][0]:'speech-balloon';
const de=(t,big='')=>`<p lang="de" class="de ${big}">${sentences(t).map(s=>`<span class="s" role="button" tabindex="0">${esc(s)}</span>`).join(' ')}</p>`;
// German text cut into sentences, each with its own picture
const lines_=(text,t,icon=sentences(text).length>1?ic('sound',18):'')=>`<div class="lines">${sentences(text).map(s=>`<div class="say">${(k=>k.length>1?`<span class="duo">${art(k[0])}${art(k[1])}</span>`:art(k[0]))(picturesOf(s,spare(t)))}<p lang="de" class="de"><span class="s" role="button" tabindex="0">${esc(s)}</span></p>${icon}</div>`).join('')}</div>`;
const ear=(slow)=>`<button class="ear ${slow?'slow':''}" aria-label="${slow?'Прослушать медленно':'Прослушать'}" onclick="playBox(this,${slow?1:0})">${slow?'<b>0,7×</b>':ic('sound',24)}</button>`;
const sounds=(more='')=>`<div class="sounds">${ear()}${ear(1)}${canHear()?`<button class="ear slow" aria-label="Повторить вслух" onclick="repeatTap(this)">${ic('mic',24)}</button>`:''}${more}</div><div class="repeat"></div>`;
const ruText=t=>t?`<p class="ru">${esc(t)}</p>`:'';
const told=t=>ruText(translations[t]);
// Tabs that open under a card. A sticky tab stays open on the next card too.
function tabs(list,sticky){
 list=list.filter(x=>x&&x[3]);if(!list.length)return '';
 const open=k=>sticky&&st.open===k||k==='ru'&&st.tr&&(!sticky||!list.some(x=>x[0]===st.open));
 return `<div class="tabs"><div class="tabbar n${list.length}">${list.map(([k,l,i])=>`<button class="tab t-${k} ${open(k)?'on':''}" aria-expanded="${open(k)}" onclick="openTab(this,'${k}',${sticky?1:0})">${ic(i,19)}<span>${l}</span></button>`).join('')}</div>${list.map(([k,,,h])=>`<div class="panel p-${k}" data-k="${k}" ${open(k)?'':'hidden'}>${h}</div>`).join('')}</div>`
}
function openTab(b,k,sticky){
 const box=b.closest('.tabs'),was=b.classList.contains('on');
 for(const x of box.querySelector('.tabbar').children){x.classList.remove('on');x.setAttribute('aria-expanded',false)}
 for(const p of box.children)if(p.dataset.k)p.hidden=was||p.dataset.k!==k;
 if(!was){b.classList.add('on');b.setAttribute('aria-expanded',true)}
 if(sticky){st.open=was?'':k;save()}
}
// Words with a coloured article: der blue, die red, das green
const wordText=w=>{const m=/^(der|die|das|sich) (.*)$/.exec(w),rest=m?m[2]:w,k=rest.indexOf(', ');return (m?`<i class="${m[1]}">${m[1]}</i> `:'')+esc(k<0?rest:rest.slice(0,k))+(k<0?'':`<em>${esc(rest.slice(k))}</em>`)};
const wordRow=w=>`<div class="say wordrow" data-say>${art(picturesOf(w.de,'open-book')[0])}<div class="grow"><p lang="de" class="de"><span class="s" role="button" tabindex="0">${wordText(w.de)}</span></p>${ruText(w.ru)}</div>${ic('sound',18)}</div>`;
const wordTab=(text,most)=>['voc','Слова','book',wordsIn(text,most).map(wordRow).join('')];
const T={ru:h=>['ru','Перевод','lang',h],tip:h=>['tip','Подсказка','bulb',h],eg:h=>['eg','Пример','chat',h],start:h=>['start','Как начать','play2',h],task:h=>['task','Задание','text',h]};
// Simple question and answer to the same thought: [question, Russian, answer, Russian]
const phraseRow=(d,r)=>`<div class="line" data-say><div class="grow">${de(d)}${ruText(r)}</div>${ear()}</div>`;
const easyPair=e=>`<div class="easy"><small>Вопрос</small>${phraseRow(e[0],e[1])}<small>Ответ</small>${phraseRow(e[2],e[3])}</div>`;
const easyTab=(html,name='Проще')=>['easy',name,'smile',html];
const answerTabs=(x,sticky)=>tabs([T.ru(ruText(x.v[2])),easyTab(x.e&&easyPair(x.e)),['tip','Совет','bulb',x.v[3]&&`<p>${esc(x.v[3])}</p>`],wordTab(x.v[1],5)],sticky);
const sample=(g,r,t)=>`<div class="unit" data-say>${lines_(g,t)}${tabs([T.ru(ruText(r))])}</div>`;
const flow=k=>`<div class="flow">${flows[k].map(([a,l])=>`<span>${art(a)}<small>${l}</small></span>`).join('')}</div>`;
const hint=()=>st.tapped?'':`<p class="hint">${art('waving-hand')} Нажми на фразу, и она прозвучит</p>`;

// ---- Screens. Each returns [title, content, bottom buttons].
let view={page:'home'},hist=[];
function open_(page,more={}){view.y=scrollY;hist.push(view);view={page,...more};render();autoplay()}
function swap(more){Object.assign(view,more);view.y=0;render();autoplay()}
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
 $('root').innerHTML=(view.page==='home'?`<header><b class="brand">Немецкий B1</b>${st.row[1]>1&&st.row[0]>=today()-1?`<span class="streak">${art('fire')}${plural(st.row[1],'день','дня','дней')}</span>`:''}<button class="round" aria-label="Настройки" onclick="open_('settings')">${ic('gear')}</button></header>`:`<header><button class="round" aria-label="Назад" onclick="back()">${ic('back')}</button>${view.n?`<div class="grow">${bar(view.at,view.n)}</div>`:`<b>${esc(title)}</b>`}</header>`)+body;
 $('bottom').innerHTML=bottom;
 scrollTo(0,view.y||0)
}
const main=(label,fn,icon='next')=>`<button class="main" onclick="${fn}">${label}${icon?ic(icon,22):''}</button>`;
const side=(label,fn,icon)=>`<button class="side" aria-label="${label}" onclick="${fn}">${ic(icon,22)}</button>`;
const second=(label,fn)=>`<button class="second" onclick="${fn}">${label}</button>`;
const bar=(i,n)=>`<div class="bar" role="progressbar" aria-valuenow="${i}" aria-valuemax="${n}"><i style="width:${100*i/n}%"></i></div>`;
const plural=(n,a,b,c)=>n+' '+(n%10===1&&n%100!==11?a:n%10>1&&n%10<5&&(n%100<12||n%100>14)?b:c);
const tile=(title,pic,fn,c,sub='',done,look='')=>`<button class="tile ${look} c${c%6}" onclick="${fn}">${pic}<b>${esc(title)}</b>${sub?`<small>${sub}</small>`:''}${done?`<span class="ok">${ic('yes',18)}</span>`:''}</button>`;
const card=(t,i,sub='',done)=>`<button class="tile shot c${i%6}" onclick="openTheme('${t.id}')">${scene(t)}<b>${esc(t.t)}</b>${sub?`<small>${sub}</small>`:''}${done?`<span class="ok">${ic('yes',18)}</span>`:''}</button>`;
const big=(pic,title,text='')=>`<section class="big">${pic}<h1>${title}</h1>${text?`<p>${text}</p>`:''}</section>`;
// The progress bar replaces the title in the header
function progress(at,n){view.at=at;view.n=n;return ''}

const areas={
 family:['Семья и дети','family','kita dinner mama clothes dating siblings generations fathers wedding sweets feste kids'],
 school:['Школа и учёба','school','lernen studium pcschool fremd coed uniform schoolsport homework cookclass phoneschool online music'],
 work:['Работа и деньги','money-bag','office nap sidejob cash used shopping open24 moneygift stress volunteer'],
 home:['Дом, еда, здоровье','pot-of-food','chores food veggie fastfood breakfast smoke animals wg garden sports'],
 trip:['Город и поездки','airplane','car living reisen bus abroad bikework camping fly plastic zoo'],
 media:['Техника и досуг','mobile-phone','infonet tv social ebooks ki dream']};
const groups=[
 ['often','Самые частые','star',t=>t.n>1],
 ...Object.entries(areas).map(([k,[l,p,ids]])=>[k,l,p,t=>ids.split(' ').includes(t.id)]),
 ['plan','Планируем вдвоём','calendar',t=>t.type==='plan'],['discuss','Два мнения','open-book',t=>t.type==='discuss'],
 ['photo','Описываем картинку','camera',t=>t.type==='photo'],['self','О себе и семье','waving-hand',t=>['self','life'].includes(t.type)]];
const isDone=t=>!!st.done[t.id];
function nextTheme(k){const i=ranked.findIndex(t=>t.id===k);return [...ranked.slice(i+1),...ranked.slice(0,i+1)].find(t=>!isDone(t))||ranked[(i+1)%ranked.length]}

// Two kinds of exercises made from the answers: find the picture and put the words in order
const memo={};
function tasks(t){
 if(memo[t.id])return memo[t.id];
 const all=lines(t).flatMap(({v})=>sentences(v[1]).map((s,i)=>({s,r:russian(v[1],v[2])[i],p:picturesOf(s)}))).filter(x=>x.r&&!x.s.includes('…'));
 const hear=[],order=[];
 for(const x of all.filter(x=>x.p.length)){
  const other=all.filter(y=>y.p.length&&!y.p.some(k=>x.p.includes(k)));
  const two=other.find(y=>other.some(z=>z!==y&&!z.p.some(k=>y.p.includes(k))));if(!two)continue;
  const three=other.find(z=>z!==two&&!z.p.some(k=>two.p.includes(k))),n=parseInt(clip(x.s).slice(0,4),16)%3,o=[two,three];o.splice(n,0,x);
  hear.push({kind:'hear',...x,o})
 }
 for(const x of all){const w=x.s.replace(/[.!?]$/,'').split(' ');if(w.length>3&&w.length<9&&new Set(w).size===w.length)order.push({kind:'order',...x,w,end:/[.!?]$/.exec(x.s)?.[0]||''})}
 const known=wordsIn(lines(t).map(x=>x.v[1]).join(' '),30).filter(w=>w.de.includes(','));
 const out=[];for(let i=0;i<3;i++){if(i<2&&known[i*3])out.push(wordTask(known[i*3]));if(hear[i*2])out.push(hear[i*2]);const o=order.filter(x=>!out.some(y=>y.s===x.s));if(o.length)out.push(o[0])}
 return memo[t.id]=out.length>2?out:[]
}
// The dictionary: words of the topics first, then the other words of the levels A1-B1 by theme, with an example
const sets=[['Слова из тем','books'],...vocab],deck=[...words.map(([de,ru])=>({de,ru,g:0})),...vocab.flatMap(([,,list],g)=>list.map(([de,ru,ex,er])=>({de,ru,ex,er,g:g+1})))];
const wordBy=Object.fromEntries(deck.map(w=>[w.de,w])),knows=w=>st.words[w.de]>0,learned=(list=deck)=>list.filter(knows).length;
const kindOf=w=>/^(der|die|das) /.test(w.de)?1:/, (hat|ist) /.test(w.de)?2:3,senses=w=>w.ru.toLowerCase().split(/[,;(]\s*/).map(x=>x.replace(')','').trim());
// A word and others of the same kind and theme whose meanings differ, always in the same order
function choices(w,n){
 const near=x=>x!==w&&kindOf(x)===kindOf(w)&&!senses(x).some(r=>senses(w).includes(r)),pool=deck.filter(x=>x.g===w.g&&near(x)),key=x=>clip(w.de+x.de),out=[w];
 for(const x of (pool.length<n+3?deck.filter(near):pool).map(x=>[key(x),x]).sort((a,b)=>a[0]<b[0]?-1:1))if(out.length<n&&!out.some(y=>senses(y).some(r=>senses(x[1]).includes(r))))out.push(x[1]);
 return out.sort((a,b)=>key(a)<key(b)?-1:1)
}
function wordTask(w,kind='mean',n=3){return {kind,s:w.de,r:w.ru,p:picturesOf(w.de),o:choices(wordBy[w.de],n).map(x=>({s:x.de,r:x.ru,p:[]}))}}
const steps=t=>[
 ['learn','Слушай','headphone','Послушай вопросы и ответы'],
 ...(tasks(t).length?[['build','Собери','puzzle-piece','Найди картинку и составь фразу']]:[]),
 ['try','Говори','microphone','Ответь сам, картинки подскажут'],
 ...(t.slides.length?[['speech','Доклад','teacher','5 слайдов, как на экзамене']]:[]),
 ['pair','Разговор',examiner(t)?'speech-balloon':'friends','С телефоном или вдвоём']];
const stepDone=(t,s)=>!!(st.steps[t.id]?.[s]||(st.done[t.id]&&!st.steps[t.id]));
function finishStep(t,s){
 (st.steps[t.id]??={})[s]=1;
 const d=st.due[t.id],now=today();
 if(st.row[0]!==now)st.row=[now,st.row[0]===now-1?st.row[1]+1:1];
 if(!st.done[t.id]&&steps(t).every(([k])=>k==='pair'||stepDone(t,k))){st.done[t.id]=1;st.due[t.id]=[now+1,0];st.day=[now,(st.day[0]===now?st.day[1]:0)+1]}
 else if(d&&d[0]<=now&&s==='try')st.due[t.id]=[now+gaps[Math.min(d[1]+1,gaps.length-1)],d[1]+1];
 save()
}
// A finished topic comes back after a day, then after ever longer pauses
const gaps=[1,3,7,14,30],today=()=>Math.floor((Date.now()-new Date().getTimezoneOffset()*6e4)/864e5);
const dueNow=()=>ranked.filter(t=>st.due[t.id]?.[0]<=today()).sort((a,b)=>st.due[a.id][0]-st.due[b.id][0]);
const examDay=()=>/^\d{4}-\d\d-\d\d$/.test(st.date)?Math.round(Date.parse(st.date+'T00:00:00Z')/864e5):0;
function dayPlan(){
 const left=ranked.filter(t=>!isDone(t)).length,days=examDay()-today(),done=st.day[0]===today()?st.day[1]:0;
 // The last three days are for repeating
 return {left,days,done,need:days>0?Math.min(5,Math.max(1,Math.ceil((left+done)/Math.max(1,days-3)))):1}
}
function openTheme(k){st.last=k;save();view.y=scrollY;hist.push(view);view={page:'topic',k};render()}
function replaceTheme(k){st.last=k;save();view={page:'topic',k};render()}
function openStep(s){const k=view.k;if(s==='pair'&&examiner(by[k]))return solo(k);open_(s==='try'||s==='learn'?'lesson':s==='pair'?'with':s,{k,s,i:0})}
const picture=(t,low)=>`<img class="photo ${low?'low':''}" src="${t.pic}" alt="Картинка к заданию">`;
const bubble=(who,html,auto)=>`<div class="talk ${who}"><span class="face">${art(who==='me'?'man-student':who)}</span><section class="bubble" ${who==='woman-student'?'data-voice="p"':''} data-say ${auto?'data-auto':''}>${html}</section></div>`;
const asks=(who,de_,ru,auto,big)=>bubble(who,`<div class="line"><div class="grow">${de(de_,big)}</div>${ear()}</div>${tabs([T.ru(ruText(ru))])}`,auto);
const mistakes=()=>[...better,...ranked.filter(t=>t.better).map(t=>t.better)];
const cheer=(title,text)=>big(`<span class="cover wide">${art('trophy')}${art('party-popper')}${art('star')}</span>`,title,text);

const pages={
home(){
 const cur=by[st.last]&&by[st.last].type!=='guide'?by[st.last]:null,t=cur&&!isDone(cur)?cur:cur?nextTheme(cur.id):[by.kita,...ranked].find(t=>!isDone(t))||by.kita;
 const all=ranked.length,done=ranked.filter(isDone).length,due=dueNow(),p=dayPlan();
 return ['',`<section class="hero" onclick="openTheme('${t.id}')">${scene(t)}<h1>${esc(t.t)}</h1><button class="main light">${cur&&!isDone(cur)?'Продолжить':'Начать'}${ic('next',22)}</button></section>
 <div class="tiles three">${tile('Темы',art('books'),"open_('themes')",0)}${tile('Разговор',art('friends'),"open_('pairStart')",2)}${tile('Экзамен',art('stopwatch'),"startExam()",1)}${tile('Секреты',art('key'),"open_('secrets')",5)}${tile('Слова',art('open-book'),"open_('phrases')",3)}${tile('Ошибки',art('magnifying-glass-tilted-left'),"open_('better',{i:st.quiz%mistakes().length})",4)}</div>
 ${due.length?`<button class="again" onclick="open_('lesson',{k:'${due[0].id}',s:'try',i:0})">${cover(due[0].id,'small')}<span class="grow"><small>Повтори сегодня${due.length>1?' · ещё '+(due.length-1):''}</small><b>${esc(due[0].t)}</b></span>${ic('loop',22)}</button>`:''}
 <button class="score" onclick="open_('plan')">${art(p.days>0?'calendar':'trophy')}<span class="grow"><b>${p.days>0?`До экзамена ${plural(p.days,'день','дня','дней')}`:`Готово ${done} из ${all}`}</b><small>${p.days>0?`Сегодня новых тем: ${p.done} из ${p.need}`:'Составить план до экзамена'}</small>${bar(p.days>0?Math.min(p.done,p.need):done,p.days>0?p.need:all)}</span>${ic('next',20)}</button>`]
},
plan(){
 const p=dayPlan(),due=dueNow(),all=ranked.length,later=ranked.filter(t=>st.due[t.id]?.[0]>today()).length;
 return ['План до экзамена',`<section class="card date">${art('calendar')}<label class="grow"><b>Когда экзамен?</b><input type="date" value="${esc(st.date)}" onchange="st.date=this.value;save();render()"></label></section>
 ${p.days>0?`<section class="days"><b>${p.days}</b> <span>${plural(p.days,'день','дня','дней').replace(/^\d+ /,'')} до экзамена</span></section>`:''}
 <div class="score">${art('light-bulb')}<div class="grow"><b>${p.left?p.days>0?`Новых тем в день: ${p.need}`:'Хватит одной новой темы в день':'Все темы пройдены'}</b><small>${p.left?p.need===5&&p.days>0&&p.left>5*p.days?'Все не успеть, поэтому первыми идут самые частые':p.days>3?'Последние три дня оставь на повторение':'Повторяй то, что уже знаешь':'Повторяй и сдавай пробный экзамен'}</small></div></div>
 <div class="score">${art('trophy')}<div class="grow"><b>Готово ${all-p.left} из ${all}</b>${bar(all-p.left,all)}</div></div>
 <h2>Повторить сегодня</h2>${due.length?`<div class="tiles">${due.slice(0,8).map((t,i)=>tile(t.t,scene(t),`open_('lesson',{k:'${t.id}',s:'try',i:0})`,i,'',false,'shot')).join('')}</div>`:`<p class="sub">${later?'На сегодня всё. Темы вернутся через день, три, неделю, две и месяц.':'Пройденные темы вернутся сюда через день, три, неделю, две и месяц.'}</p>`}`,
 main('Новая тема',`openTheme('${(ranked.find(t=>!isDone(t))||ranked[0]).id}')`)]
},
themes(){return ['Темы',`<div class="tiles">${groups.map(([k,a,p,f],i)=>{const x=ranked.filter(f);return tile(a,art(p),`open_('group',{g:'${k}'})`,i,x.filter(isDone).length+' / '+x.length)}).join('')}</div>`]},
group(){
 const [k,a,,f]=groups.find(g=>g[0]===view.g);
 return [a,`<div class="tiles">${ranked.filter(f).map((t,i)=>card(t,i,k==='often'?plural(t.n,'отзыв','отзыва','отзывов'):'',isDone(t))).join('')}</div>${k==='often'?second('Откуда эти темы',"open_('reports')"):''}`]
},
topic(){
 const t=by[view.k],list=steps(t),x=twoTexts(t),now=list.find(([s])=>s!=='pair'&&!stepDone(t,s)),after=nextTheme(t.id),own=t.type==='talk'||t.type==='life';
 const text=own?t.q:x?x.text:t.de,r=own?t.r:translations[text];
 return ['',`<section class="big">${t.pic?picture(t):scene(t,'wide')}<h1>${esc(t.t)}</h1></section>
 <div class="path">${list.map(([s,l,p])=>`<button class="node ${stepDone(t,s)?'ok':now&&now[0]===s?'now':''}" onclick="openStep('${s}')"><span>${art(p)}${stepDone(t,s)?`<em>${ic('yes',16)}</em>`:''}</span><b>${l}</b></button>`).join('')}</div>
 <section class="card" data-say><div class="line"><div class="grow">${de(text,x?'':'mid')}</div>${ear()}</div>${tabs([T.ru(ruText(r)),T.tip(t.goal&&t.type!=='photo'&&`<p>${esc(t.goal)}</p>`),wordTab(lines(t).map(x=>x.v[1]).join(' '),14)])}</section>
 ${tabs([['own',st.draft[t.id]?'Мой текст':'Записать своё','pen',`<textarea aria-label="Мой текст" rows="6" placeholder="Напиши здесь свои предложения. Они сохранятся в телефоне." oninput="st.draft['${t.id}']=this.value;save()">${esc(st.draft[t.id]||'')}</textarea>`]])}${second(ic('headphones',22)+' Слушать всю тему подряд',`open_('whole',{k:'${t.id}'})`)}${second(ic('smile',22)+' Простые вопросы и ответы',`open_('easy',{k:'${t.id}'})`)}`,
 now?main(now[1],`openStep('${now[0]}')`):main('Следующая тема',`replaceTheme('${after.id}')`)]
},
lesson(){
 const t=by[view.k],all=lines(t),x=all[view.i],own=view.s==='try',v=x.v,shown=!own||view.show||!x.q,first=view.i===0,text=twoTexts(t),last=view.i+1===all.length,h=view.heard;
 const q=x.q?asks(partner(t),x.q,x.r,!view.show):'';
 const a=shown?`${h?`<section class="card">${freeBox(h,v[1])}<div class="sounds">${replayPill()}</div></section><p class="or">Образец</p>`:''}${bubble('me',`${lines_(v[1],t)}${sounds()}${answerTabs(x,1)}`,!own||view.show&&!h||!x.q)}`
  :`<section class="cue"><b>Ответь вслух</b><div>${[...new Set(sentences(v[1]).flatMap(s=>picturesOf(s,spare(t))))].slice(0,5).map(k=>art(k)).join('')}</div>${canHear()?micBox('Нажми и говори','micTap(this,h=>swap({heard:h,show:true}))'):''}</section>`;
 return [progress(view.i+1,all.length),`${first?hint():''}${t.pic?picture(t,!first):''}${text&&first?`<section class="card" data-say><b class="label">Твой текст</b><div class="line"><div class="grow">${de(text.text)}</div>${ear()}</div>${tabs([T.ru(told(text.text))])}</section>`:''}${q}${a}`,
 (first?'':side('Предыдущий','swap({i:view.i-1,show:false,heard:null})','back'))+(shown?main(last?'Готово':'Дальше','lessonNext()',last?'yes':'next'):canHear()?second('Показать ответ','swap({show:true})'):main('Показать ответ','swap({show:true})',''))]
},
easy(){
 const t=by[view.k],who=k=>k?'woman-student':'man-student';
 return ['Простые фразы',`<p class="sub center">${t?`${esc(t.t)}. Короткие вопросы партнёру и ответы ему.`:'Подходят к любой теме. Выучи по две-три из каждой группы.'}</p><div data-auto>${t
  ?lines(t).filter(x=>x.e).map(({e})=>`<section class="card">${easyPair(e)}</section>`).join('')
  :bank.map(([g,pic,list])=>`<section class="card"><div class="line head">${art(pic)}<h2>${esc(g)}</h2></div>${list.map(x=>`<div class="unit">${phraseRow(...x)}</div>`).join('')}</section>`).join('')}</div>`,
 `<button class="main" id="all" onclick="playAll(this)">Слушать всё${ic('sound',22)}</button>`]
},
whole(){
 const t=by[view.k],talk=view.speech,rows=talk?t.slides:lines(t);
 return [t.t,`<p class="sub center">Слушай и повторяй. Нажми на фразу, чтобы услышать её отдельно.</p><div data-auto>${talk
  ?t.slides.map((v,i)=>`<section class="slide"><header>${art(flows.talk[i][0])}<div><small>Слайд ${i+1}</small><h1>${esc(v[0])}</h1></div></header><div data-say>${lines_(v[1],t)}${tabs([T.ru(ruText(v[2]))])}</div></section>`).join('')
  :rows.map(x=>(x.q?asks(partner(t),x.q,x.r):'')+bubble('me',`${lines_(x.v[1],t)}${tabs([T.ru(ruText(x.v[2]))])}`)).join('')}</div>`,
 `<button class="main" id="all" onclick="playAll(this)">Слушать всё${ic('sound',22)}</button>`]
},
build(){
 const t=by[view.k],all=tasks(t),x=all[view.i],last=view.i+1===all.length,next=main(last?'Готово':'Дальше','buildNext()',last?'yes':'next');
 progress(view.i+(view.won?1:0),all.length);
 if(x.kind!=='order')return ['',`<div class="exercise">${choose(x)}</div>`,view.won?next:''];
 const put=view.put||[],bank=x.w.map((w,i)=>i).sort((a,b)=>clip(x.w[a]+x.s)<clip(x.w[b]+x.s)?-1:1);
 return ['',`<div class="exercise"><h1 class="ask">Составь фразу</h1><section class="cue"><div>${(x.p.length?x.p:[spare(t)]).map(k=>art(k)).join('')}</div><p class="ru">${esc(x.r)}</p></section>
  <div class="slots ${view.won?'good':view.bad?'wrong':''}" lang="de" data-say ${view.won?'data-auto':''}>${view.won?`<p class="de mid"><span class="s">${esc(x.s)}</span></p>`:put.map((n,j)=>`<button class="word" onclick="wordBack(${j})">${esc(x.w[n])}</button>`).join('')||'<small>Нажимай слова по порядку</small>'}</div>
  ${view.won?'':`<div class="words" lang="de">${bank.map(n=>`<button class="word" ${put.includes(n)?'disabled':''} onclick="wordPut(${n})">${esc(x.w[n])}</button>`).join('')}</div>`}${view.bad?`<p class="ru center">В примере порядок другой. Переставь слова или посмотри ответ.</p>`:''}</div>`,view.won?next:view.bad?second('Показать ответ','swap({won:true,bad:false})'):'']
},
speech(){
 const t=by[view.k],v=t.slides[view.i],last=view.i===4,[pic]=flows.talk[view.i];
 return [progress(view.i+1,5),`<section class="slide"><header>${art(pic)}<div><small>Слайд ${view.i+1}</small><h1>${esc(v[0])}</h1></div></header><div data-say data-auto class="${view.memo?'memo':''}">${lines_(v[1],t)}${sounds(`<button class="pill ${view.memo?'on':''}" onclick="view.memo=!view.memo;view.y=scrollY;render()">${ic('card',20)}<span>${view.memo?'Показать текст':'По картинкам'}</span></button>`)}${tabs([T.ru(ruText(v[2])),T.tip(`<p>${esc(v[3])}</p>`),wordTab(v[1],8)],1)}</div></section>${second(ic('headphones',22)+' Весь доклад подряд',`open_('whole',{k:'${t.id}',speech:1})`)}`,
 (view.i?side('Предыдущий','swap({i:view.i-1})','back'):'')+main(last?'Готово':'Дальше',last?`finishStep(by['${t.id}'],'speech');back()`:'swap({i:view.i+1})',last?'yes':'next')]
},
pairStart(){return ['Разговор',`<h2 class="first">${art('mobile-phone')} С телефоном</h2><p class="sub">${canHear()?'Партнёрша в телефоне говорит, слушает и отвечает.':'В приложении партнёрша слышит ответы. Здесь она только говорит.'}</p>
 <div class="tiles">${tile('Обсудить тему',art('thinking-face'),"solo(draw('talk'))",2)}${tile('Спланировать',art('calendar'),"solo(draw('plan'))",4)}${tile('Два мнения',art('open-book'),"solo(draw('discuss'))",3)}${tile('Описать картинку',art('camera'),"solo(draw('photo'))",0)}</div>
 <h2>${art('friends')} Вдвоём с человеком</h2><p class="sub">Положите телефон между собой. Он скажет, чья очередь.</p>
 <div class="tiles">${tile('Обсудить тему',art('speech-balloon'),"pairNew('talk')",5)}${tile('Спланировать',art('memo'),"pairNew('plan')",1)}</div>${second(ic('smile',22)+' Простые вопросы и ответы',"open_('easy')")}${second('Советы для разговора',"open_('guide',{k:'together',i:0})")}`]},
with(){return ['Разговор',`${big(scene(by[view.k],'wide'),esc(by[view.k].t))}<div class="exams"><button class="c2" onclick="solo('${view.k}')"><b>С телефоном<small>Партнёрша спрашивает и отвечает</small></b><span>${art('mobile-phone')}${art('woman-student')}</span></button>
 <button class="c3" onclick="open_('pair',{k:'${view.k}',i:0})"><b>Вдвоём<small>Телефон подсказывает ходы</small></b><span>${art('man-student')}${art('woman-student')}</span></button></div>`]},
solo(){
 const t=by[view.k],free=view.exam===undefined,easy=free&&st.easy,rows=dialog(t,easy),x=rows[view.i],who=examiner(t)?'teacher':'woman-student',how=replies[manners(t)],n=rows.length,text=twoTexts(t);
 if(view.i<0){
  const task=t.type==='plan'?t.de:text?.text;
  return [who==='teacher'?'Разговор с экзаменатором':'Разговор с партнёршей',`${t.pic?picture(t):scene(t,'wide')}<h1 class="ask lead">${esc(t.t)}</h1><p class="sub center">${who==='teacher'?'Он спрашивает, ты отвечаешь вслух.':'Она спрашивает и отвечает. Иногда спрашиваешь ты.'}${canHear()?' Говори после нажатия на микрофон, запись остановится сама.':''}</p>`
   +(free?`<div class="seg">${[[1,'Просто','Короткие фразы'],[0,'Как на экзамене','Фразы уровня B1']].map(([on,a,b])=>`<button class="${easy==on?'on':''}" aria-pressed="${easy==on}" onclick="st.easy=${!!on};save();view.y=scrollY;render()"><b>${a}</b><small>${b}</small></button>`).join('')}</div>`:'')
   +(task?`<section class="card" data-say data-auto><b class="label">${text?'Твой текст':'Задание'}</b><div class="line"><div class="grow">${de(task)}</div>${ear()}</div>${tabs([T.ru(told(task))])}</section>`:'')+notes(t),main('Начать разговор','swap({i:0})')]
 }
 progress(Math.min(view.i+1,n),n);
 const says=(k,auto)=>{const [d,r]=how[k][(k==='lost'?view.lost-1:view.i)%how[k].length];return asks(who,d,r,auto)};
 if(!x){
  const all=view.log.filter(Boolean),words=all.reduce((a,h)=>a+count(h.text),0),links=[...new Set(all.flatMap(h=>linksIn(h.text)))];
  return ['',cheer('Поговорили!',words?`Получилось ${plural(words,'слово','слова','слов')} на немецком`:'Повтори разговор завтра, пойдёт легче')+(links.length?`<section class="card"><b class="label">Слова-связки, которые прозвучали</b><p class="said" lang="de">${links.join(', ')}</p></section>`:'')+asks(who,...how.bye[0],1)+second('Ещё раз',`swap({i:-1,log:[],said:null,lost:0,more:0})`),main('Готово','back()','yes')]
 }
 const intro=view.i===0&&!view.said,h=view.said,k=view.reply;
 let body='',foot='';
 const talk=(label,fn)=>canHear()?`<section class="cue slim">${micBox(label,`micTap(this,h=>${fn}(h))`)}</section>`:'';
 if(x.ask){
  body=`<section class="cue"><b>Теперь спрашиваешь ты</b><p class="ru">${esc(x.r)}</p>${h||!canHear()?'':micBox('Нажми и спроси','micTap(this,h=>soloAsked(h))')}</section>${tabs([['how','Как спросить','bulb',phraseRow(x.q,x.r)],easy?['eg','Уровень B1','chat',phraseRow(x.full.q,x.full.r)]:easyTab(phraseRow(x.e[0],x.e[1]))])}`;
  if(h)body+=(h.text?bubble('me',freeBox(h)):'')+bubble(who,`${lines_(x.v[1],t)}<div class="sounds">${ear()}${ear(1)}</div>${tabs([T.ru(ruText(x.v[2]))])}`,1);
  foot=h?main('Дальше','soloNext()'):canHear()?second('Готово',"soloAsked({text:'',sec:0})"):main('Готово',"soloAsked({text:'',sec:0})")
 }else{
  const unit=(d,r)=>`<div class="unit" data-say>${lines_(d,t)}${sounds()}${ruText(r)}</div>`;
  const helps=easy?[['how','Что ответить','bulb',unit(x.v[1],x.v[2])],['eg','Уровень B1','chat',unit(x.full.v[1],x.full.v[2])]]:[T.tip(x.v[3]&&`<p>${esc(x.v[3])}</p>`),easyTab(unit(x.e[2],x.e[3])),['eg','Пример','chat',unit(x.v[1],x.v[2])]];
  const again=['lost','more','again'].includes(k);
  body=(intro?`<div class="mini">${says('hello',1)}</div>`:'')+asks(who,x.q,x.r,!h||k==='again','mid')
   +(h?(h.text?bubble('me',`${freeBox(h,x.v[1])}<div class="sounds">${replayPill()}</div>`):h.text===null&&!h.skip?`<p class="note">${noWords(h)}</p>`:'')+says(k,k!=='again'):'')
   +(!h||again?talk(again?'Скажи ещё раз':'Нажми и ответь','soloSaid'):'')+tabs(helps);
  foot=h&&!again?main(view.i+1===n?'Закончить':'Дальше','soloNext()'):canHear()?second('Пропустить','soloNext()'):main('Готово',"soloSaid({text:null,sec:0,skip:1})")
 }
 return ['',(t.pic?picture(t,view.i>0):`<div class="topic">${cover(t.id,'small')}<b>${esc(t.t)}</b></div>`)+body,foot]
},
pair(){
 const t=by[view.k],plan=t.type==='plan',list=moves[plan?'plan':'talk'],x=twoTexts(t),done=view.i>=list.length;
 progress(Math.min(view.i+1,list.length),list.length);
 if(done)return ['',cheer('Разговор закончен','Поменяйтесь ролями или возьмите другую тему.')+second('Другая тема',`pairNew('${plan?'plan':'talk'}',1)`),main('Поменяться ролями','swap({i:0,turned:!view.turned})','loop')];
 const [name,task,starts,pic]=list[view.i],a=(view.i%2===0)!==!!view.turned,text=plan?t.de:x?x.title:t.q||t.de;
 return ['',`<div class="two"><span class="${a?'on':''}">${art('man-student')}<b>Первый</b></span>${cover(t.id)}<span class="${a?'':'on'}">${art('woman-student')}<b>Второй</b></span></div>
 <section class="turn ${a?'a':'b'}">${art(pic)}<h1>${name}</h1><p>${task}</p></section>
 ${tabs([T.start(starts.map(s=>`<div class="line" data-say><div class="grow">${de(s)}${told(s)}</div>${ear()}</div>`).join('')),T.task(`<b class="label">${esc(t.t)}</b><div class="line" data-say><div class="grow">${de(text)}${ruText(plan||x||!t.q?translations[text]:t.r)}</div>${ear()}</div>`),easyTab(lines(t).filter(x=>x.e).map(x=>easyPair(x.e)).join('')),T.eg([...t.c.slice(0,3),t.a[0]].map(v=>sample(v[1],v[2],t)).join(''))],1)}${notes(t)}`,
 (view.i?side('Предыдущий ход','swap({i:view.i-1})','back'):'')+main(view.i+1===list.length?'Закончить':'Передать ход','pairNext()')]
},
vocab(){
 const n=learned(),due=deck.filter(w=>knows(w)&&dueWord(w)).length,g=sets.findIndex((_,g)=>deck.some(w=>w.g===g&&!knows(w)));
 return ['Слова B1',`<section class="score">${art('trophy')}<span class="grow"><b>Выучено ${n} из ${deck.length}</b><small>${due?`Пора повторить: ${due}`:'Каждый день по десять слов'}</small>${bar(n,deck.length)}</span></section>
 <input class="find" type="search" aria-label="Найти слово" placeholder="Найти слово" oninput="findWord(this.value)"><div id="found"></div>
 <div class="tiles" id="sets">${sets.map(([t,pic],i)=>{const all=deck.filter(w=>w.g===i),k=learned(all);return tile(t,art(pic),`open_('wordSet',{g:${i}})`,i,`${k} из ${all.length}`,k===all.length)}).join('')}</div>`,main('Учить 10 слов',`drillNew(${g<0?0:g},1)`)]
},
wordSet(){
 const all=deck.filter(w=>w.g===view.g);
 return [sets[view.g][0],`<p class="sub center">Выучено ${learned(all)} из ${all.length}. Нажми на слово, чтобы услышать.</p>${all.map(wordCard).join('')}`,main('Учить 10 слов',`drillNew(${view.g})`)]
},
drill(){
 const n=view.q.length;progress(Math.min(view.i+(view.won?1:0),n),n);
 if(view.i>=n)return ['',cheer('Десять слов готово',`Всего выучено ${plural(learned(),'слово','слова','слов')} из ${deck.length}`)+view.list.map(k=>wordCard(wordBy[k])).join(''),main('Ещё десять',`drillNew(${view.g},${view.mix?1:0})`,'loop')];
 const [kind,k]=view.q[view.i],w=wordBy[k];
 if(kind==='card')return ['',`<div class="exercise"><h1 class="ask">Новое слово</h1><section class="card new" data-say data-auto><p class="center">${art(picturesOf(w.ex||w.de,sets[w.g][1])[0])}</p><div class="center"><p lang="de" class="de big"><span class="s" role="button" tabindex="0">${wordText(w.de)}</span></p>${ruText(w.ru)}</div>${w.ex?`<div class="lines">${de(w.ex)}${ruText(w.er)}</div>`:''}<div class="sounds center">${ear()}${ear(1)}</div></section></div>`,main('Запомнил','drillNext()')];
 return ['',`<div class="exercise">${choose(wordTask(w,kind,4))}${view.won&&w.ex?`<section class="card" data-say><div class="line"><div class="grow">${de(w.ex)}${ruText(w.er)}</div>${ear()}</div></section>`:''}</div>`,view.won?main('Дальше','drillNext()'):'']
},
phrases(){
 const pic={'Если растерялся':'ring-buoy','Начать ответ':'speech-balloon','Причина и результат':'link','Показать на примере':'framed-picture','Сравнить и возразить':'balance-scale','Договориться':'handshake','Презентация':'microphone','Семья и документы':'family'};
 const names=[...new Set(phrases.map(p=>p[0]))],first='Если растерялся';
 return ['Слова и фразы',`<button class="again top" onclick="open_('vocab')">${art('open-book')}<span class="grow"><b>Слова B1</b><small>Выучено ${learned()} из ${deck.length}</small></span>${ic('next',22)}</button><div class="tiles">${[first,...names.filter(n=>n!==first)].map((n,i)=>tile(n,art(pic[n]),`open_('phraseList',{g:'${n}'})`,i)).join('')}</div>`]
},
secrets(){
 const order='prep day points first stories boost react together unknown help sounds'.split(' ');
 return ['Секреты экзамена',`<button class="again top" onclick="open_('sheet')">${art('memo')}<span class="grow"><b>Шпаргалка</b><small>Все главные фразы на одном экране</small></span>${ic('next',22)}</button><div class="tiles">${order.map((k,i)=>tile(by[k].t,scene(by[k]),`open_('guide',{k:'${k}',i:0})`,i,'',!!st.steps[k]?.read,'shot')).join('')}</div>${second('Откуда эти темы и отзывы',"open_('reports')")}`]
},
sheet(){
 const row=(de_,ru)=>`<div class="unit" data-say><div class="line"><div class="grow">${de(de_)}${ruText(ru)}</div>${ear()}</div></div>`;
 const part=(pic,title,list)=>`<section class="card"><div class="line head">${art(pic)}<h2>${title}</h2></div>${list.map(x=>row(...x)).join('')}</section>`,of=k=>checks[k].map(x=>[x[1],translations[x[1]]]);
 return ['Шпаргалка',`<p class="sub center">Главные фразы на один вечер. Прочитай, послушай и повтори вслух.</p><div data-auto>${part('calendar','Планирование',[...of('plan'),['Haben wir alles?',translations['Haben wir alles?']],['Super, dann bis …!',translations['Super, dann bis …!']]])}${part('microphone','Доклад',of('talk'))}${part('speech-balloon','Отзыв и вопрос',of('fb'))}${part('camera','Картинка',of('photo'))}${part('ring-buoy','Если растерялся',phrases.filter(p=>p[0]==='Если растерялся').map(p=>[p[2],p[3]]))}</div>`,
 `<button class="main" id="all" onclick="playAll(this)">Слушать всё${ic('sound',22)}</button>`]
},
phraseList(){return [view.g,`${hint()}${phrases.filter(p=>p[0]===view.g).map(p=>{const [eg,er]=(p[5]||'').split('~');return `<section class="card" data-say><div class="line">${art(picturesOf(eg||p[2],'speech-balloon')[0])}<div class="grow"><small>${esc(p[1])}</small>${de(p[2],'mid')}</div>${ear()}</div>${tabs([T.ru(ruText(p[3])),T.eg(eg&&sample(eg,er)),T.tip(p[1]!==view.g&&p[4]&&!p[4].startsWith('Используй, когда нужно выиграть')&&`<p>${esc(p[4])}</p>`)])}</section>`}).join('')}`]},
guide(){
 const t=by[view.k],v=t.c[view.i],last=view.i+1===t.c.length;
 return [progress(view.i+1,t.c.length),`${big(view.i?art(picturesOf(v[1],spare(t))[0]):scene(t,'wide'),esc(v[0]),esc(v[3]))}${v[4]?asks('woman-student',v[4],v[5]):''}${bubble('me',`${lines_(v[1],t)}${sounds()}${tabs([T.ru(ruText(v[2]))],1)}`,1)}`,
 (view.i?side('Предыдущий','swap({i:view.i-1})','back'):'')+(last?main('Готово',`(st.steps['${t.id}']??={}).read=1;save();back()`,'yes'):main('Дальше','swap({i:view.i+1})'))]
},
better(){
 const all=mistakes(),[bad,good,r,why]=all[view.i],last=view.i+1===all.length;
 const o=parseInt(clip(good).slice(0,2),16)%2?[good,bad]:[bad,good];progress(view.i+1,all.length);
 return ['',`<h1 class="ask">${['Как лучше сказать?','Верно!','Лучше так'][view.pick||0]}</h1><p class="center">${art(['thinking-face','party-popper','light-bulb'][view.pick||0])}</p><div class="options" lang="de">${view.pick?`<div class="wrong">${ic('x',22)}<span>${esc(bad)}</span></div>`:o.map(x=>`<button onclick="swap({pick:${x===good?1:2}})">${esc(x)}</button>`).join('')}</div>
 ${view.pick?`<section class="card good" data-say data-auto><div class="line">${ic('yes',22)}<div class="grow">${de(good,'mid')}</div>${ear()}</div>${tabs([T.ru(ruText(r)),T.tip(`<p>${esc(why)}</p>`)],1)}</section>`:''}`,view.pick?main('Дальше',`st.quiz=${last?0:view.i+1};save();swap({i:st.quiz,pick:0})`):'']
},
reports(){return ['Откуда темы',`<p class="sub">${reports.length} отзывов с открытых страниц, собраны 23 декабря 2026 года. Проверить их нельзя, и это не вероятность. Организаторы экзаменов такую статистику не публикуют.</p>
 ${reports.map(([,exam,when,place,a,b,src,note])=>`<section class="card"><small>${esc(exam)} · ${esc(when)}${place==='не указан'?'':' · '+esc(place)}</small><p>${[...a,...b].map(k=>esc(by[k].t)).join(', ')||esc(note)}</p>${note&&(a.length||b.length)?`<p class="note">${esc(note)}</p>`:''}<p class="note">${esc(sources[src][0])}</p></section>`).join('')}
 <h2>Страницы с отзывами и советами</h2><section class="card">${Object.values(sources).map(([t,u])=>`<p class="note">${esc(t)}<br><span class="copy">${esc(u)}</span></p>`).join('')}</section>`]},
settings(){
 const flip=(k,a,b)=>`<button class="row" role="switch" aria-checked="${!!st[k]}" onclick="st['${k}']=!st['${k}'];save();view.y=scrollY;render()"><span class="grow"><b>${a}</b><small>${b}</small></span><i class="switch ${st[k]?'on':''}"></i></button>`;
 return ['Настройки',`<div class="sizes">${[[15,'Мелкий'],[17,'Обычный'],[20,'Крупный']].map(([n,l])=>`<button class="${st.scale===n?'on':''}" onclick="st.scale=${n};save();render()"><b style="font-size:${n+2}px">Аа</b>${l}</button>`).join('')}</div>
 ${flip('tr','Сразу показывать перевод','Иначе он откроется по кнопке')}${flip('auto','Озвучивать сразу','Фраза звучит, когда открывается')}${flip('slow','Говорить медленнее','Все фразы звучат медленно')}${flip('night','Тёмная тема','Для вечера')}
 ${second('Об экзамене и приложении',"open_('about')")}`]
},
about(){return ['О приложении',`<section class="card"><p>Это неофициальное пособие. Примеры придуманы, баллов оно не ставит. На экзамене и в документах говори о себе только правду.</p><p>Речь распознаёт сам телефон, без интернета. Запись никуда не отправляется, новая стирает старую. Приложение понимает слова, но не оценивает произношение и грамматику и может ошибаться.</p><p>Отметки и твои тексты хранятся только в этом телефоне. Если удалить приложение, они пропадут.</p></section>
 <section class="card"><p class="note">Официальные образцы: bfu.goethe.de/b1_mod/sprechen.php, shop.telc.net (Deutsch B1), gast.de (Deutsch-Test für Zuwanderer).</p><p class="note">Иллюстрации: Microsoft Fluent Emoji, лицензия MIT. Фотографии: Pexels. Шрифт: Manrope, SIL OFL 1.1.</p><p class="note">Немецкие голоса: Piper, Thorsten Voice и Kerstin, CC0. Их создала программа, поэтому отдельные слова могут звучать неточно. Распознавание: Vosk, Apache 2.0.</p></section>`]},
exam(){
 if(!ex)return ['',`${big(`<span class="cover wide">${art('stopwatch')}${art('teacher')}${art('memo')}</span>`,'Какой у тебя экзамен?','Название написано в приглашении')}
 <div class="exams">${Object.entries(formats).map(([k,[a,b]],i)=>`<button class="c${i}" onclick="drawTicket('${k}')"><b>${a}</b><span>${b.map(x=>art(x)).join('')}</span></button>`).join('')}</div>`];
 if(ex.i<0)return ['',`<h1>Как пройдёт экзамен</h1><div class="route">${ex.steps.map(([kind,min,title],n)=>`<div><span>${art(examArt[kind])}</span><div class="grow"><b>${title}</b><small>${examWho[kind]}</small></div><em>${min} мин</em></div>`).join('')}</div>`,main('Начать','examNext()')];
 if(ex.i===ex.steps.length){
  const ids=[...new Set([ex.plan,ex.pick,...ex.steps.map(s=>s[3])].filter(Boolean))],list=ex.steps.map((x,i)=>i).filter(i=>ex.steps[i][0]!=='prep');
  const all=list.flatMap(points),good=all.filter(Boolean).length;
  return ['',cheer('Экзамен пройден',canHear()?'Приложение отметило то, что расслышало. Нажми на пункт, если оно ошиблось.':'Отметь, что получилось сказать.')
   +`<div class="score">${art('trophy')}<div class="grow"><b>${good} из ${all.length} пунктов</b>${bar(good,all.length)}</div></div>`
   +list.map(i=>{const [kind,min,title]=ex.steps[i],h=ex.said[i],p=points(i);return `<section class="card check"><div class="line">${art(examArt[kind])}<div class="grow"><b>${title}</b><small>${h?.wait?'Разбираю запись…':h?.text?plural(count(h.text),'слово','слова','слов')+(h.sec?' · '+clockText(h.sec)+' из '+clockText(min*60):''):canHear()?'Записи нет':clockText(min*60)}</small></div></div>
    ${checks[kind].map(([a],j)=>`<button class="point ${p[j]?'on':''}" aria-pressed="${p[j]}" onclick="markPoint(${i},${j})"><i>${ic('yes',16)}</i><span>${a}</span></button>`).join('')}
    ${h?.sec&&h.sec<min*36?'<p class="note">Времени осталось много. Добавь случай из жизни и причину с weil.</p>':''}
    ${tabs([h?.text&&['said','Что слышно','sound',`<p class="said" lang="de">${esc(h.text)}</p>`],['words','Что сказать','bulb',checks[kind].filter((_,j)=>!p[j]).map(([a,b])=>`<div class="unit" data-say><small>${a}</small><div class="line"><div class="grow">${de(b)}${told(b)}</div>${ear()}</div></div>`).join('')]])}</section>`}).join('')
   +`<h2>Повтори эти темы</h2><div class="tiles">${ids.map((k,i)=>card(by[k],i)).join('')}</div>`,main('Новый билет',`drawTicket('${ex.f}')`,'loop')]
 }
 const [kind,,title,key]=ex.steps[ex.i],t=by[kind==='talk'||kind==='fb'?ex.pick:key],plan=by[ex.plan],x=t&&twoTexts(t);
 progress(ex.i+1,ex.steps.length);
 const box=(label,k,d,r=translations[d],more=[])=>`<section class="card" data-say><b class="label">${label}</b><div class="line">${k?cover(k,'small'):''}<div class="grow">${de(d)}</div>${ear()}</div>${tabs([T.ru(ruText(r)),...more])}</section>`;
 const more=kind==='prep'?[]:[['words','Что сказать','bulb',checks[kind].map(([a,b])=>`<div class="unit" data-say><small>${a}</small><div class="line"><div class="grow">${de(b)}${told(b)}</div>${ear()}</div></div>`).join('')],T.eg(sampleRows(kind,t).map(([a,b])=>sample(a,b,t)).join(''))];
 let task;
 if(kind==='prep')task=box('Что планируете вдвоём',plan.id,plan.de)+notes(plan).replace('Отмечай, что уже решили','Запиши по слову к каждому')+(ex.pair?`<h2>Выбери тему доклада</h2><div class="tiles">${ex.pair.map((k,i)=>`<button class="tile shot c${i+2} ${ex.pick===k?'picked':''}" aria-pressed="${ex.pick===k}" onclick="ex.pick='${k}';view.y=scrollY;render()">${scene(by[k])}<b lang="de">${esc(by[k].de)}</b><small>${esc(translations[by[k].de])}</small>${ex.pick===k?`<span class="ok">${ic('yes',18)}</span>`:''}</button>`).join('')}</div>`:box('Твой текст для обсуждения',ex.other,twoTexts(by[ex.other]).text));
 else if(kind==='fb')task=box('Партнёр спрашивает тебя',t.id,t.a[0][4],t.a[0][5],more);
 else task=(t.pic?picture(t):'')+box({talk:'Тема доклада',discuss:'Твой текст'}[kind]||'Задание',t.pic?'':t.id,x?x.text:t.de,undefined,more)+(kind==='plan'?notes(t):'');
 return ['',`<h1 class="ask">${title}</h1><p class="sub center">${examDo[kind]}</p>${flow(kind)}<section class="timer"><span id="clock" role="timer">${showTime()}</span>${kind==='prep'||!canHear()?`<button id="tick" class="pill on" onclick="toggleClock()">${ic(clock?'stop':'play',20)}<span>${clock?'Пауза':'Старт'}</span></button>`:micBox(takeNote(ex.i),'examTalk(this)')}</section>${['plan','discuss'].includes(kind)?second('Говорить с телефоном',`solo('${key}',${ex.i})`):''}${task}`,
 main(ex.i+1===ex.steps.length?'Закончить':'Дальше','examNext()')]
}};
function lessonNext(){
 const t=by[view.k];
 if(view.i+1<lines(t).length)swap({i:view.i+1,show:false,heard:null});
 else{finishStep(t,view.s);back()}
}
function choose(x){
 const word=x.kind!=='hear',back=x.kind==='back',show=view.won||x.kind==='mean';
 return `<h1 class="ask">${back?'Как это по-немецки?':word?'Что это значит?':'Что ты слышишь?'}</h1>${back?`<p class="mean">${esc(x.r)}</p>`:''}<div class="hear" data-say ${back&&!view.won?'hidden':'data-auto'}>${ear()}${ear(1)}<p lang="de" class="de ${show?'':'hide'}"><span class="s">${word?wordText(x.s):esc(x.s)}</span></p>${x.kind==='mean'&&/^(der|die|das) /.test(x.s)?'<small><b class="der">der</b> синий · <b class="die">die</b> красный · <b class="das">das</b> зелёный</small>':''}</div>
  <div class="choice ${word?'text':''}">${x.o.map((o,j)=>`<button class="${view.won&&o.s===x.s?'good':view.no?.includes(j)?'wrong':''}" ${word?'':`aria-label="Картинка ${j+1}"`} onclick="hearPick(${j})">${back?`<span lang="de">${wordText(o.s)}</span>`:word?esc(o.r):o.p.map(k=>art(k)).join('')}</button>`).join('')}</div><p class="ru center" ${view.won&&!word?'':'hidden'}>${esc(x.r)}</p>`
}
// Ten words at a time: words to repeat first, then new ones. New words are shown before they are asked.
const dueWord=w=>(st.wait[w.de]||0)<=today();
function drillNew(g=0,mix=0){
 const mine=deck.filter(w=>w.g===g),old=deck.filter(w=>(mix||w.g===g)&&knows(w)&&dueWord(w)).slice(0,mix?6:10),fresh=mine.filter(w=>!knows(w)),some=[...old,...fresh].slice(0,10);
 const list=(some.length?some:mine.slice().sort(()=>Math.random()-.5).slice(0,10)).map(w=>w.de),q=[];
 for(let i=0;i<list.length;i+=5){const five=list.slice(i,i+5);for(const k of five)if(!knows(wordBy[k]))q.push(['card',k]);for(const k of five)q.push(['mean',k])}
 for(const k of list)q.push(['back',k]);
 const more={i:0,g,mix,list,q,won:false,no:[],missed:[]};
 view.page==='drill'?swap(more):open_('drill',more)
}
// A mistake asks the word again in the end. A word known without mistakes comes back after 1, 3, 7, 14, 30 and 60 days.
function drillNext(){
 const [kind,k]=view.q[view.i],missed=view.missed;
 if(kind!=='card'){
  if(view.no.length){missed.push(k);view.q.push([kind,k]);st.words[k]=0;delete st.wait[k]}
  else if(kind==='back'&&!missed.includes(k)){const n=st.words[k]=(st.words[k]||0)+1;st.wait[k]=today()+[1,3,7,14,30,60][Math.min(n,6)-1]}
  save()
 }
 swap({i:view.i+1,won:false,no:[]})
}
const wordCard=w=>`<section class="card entry" data-say><div class="line"><div class="grow"><p lang="de" class="de"><span class="s" role="button" tabindex="0">${wordText(w.de)}</span></p>${ruText(w.ru)}</div>${knows(w)?`<i class="known">${ic('yes',18)}</i>`:''}${ear()}</div>${w.ex?`<div class="eg">${de(w.ex)}${ruText(w.er)}</div>`:''}</section>`;
function findWord(text){
 const k=text.trim().toLowerCase(),hits=k.length<2?[]:deck.filter(w=>w.de.toLowerCase().includes(k)||w.ru.toLowerCase().includes(k)).sort((a,b)=>a.de.length-b.de.length).slice(0,20);
 $('sets').hidden=k.length>1;$('found').innerHTML=k.length<2?'':hits.length?hits.map(wordCard).join(''):'<p class="sub center">Такого слова нет в списке.</p>'
}
function hearPick(j){
 if(view.won)return;const x=view.page==='drill'?wordTask(wordBy[view.q[view.i][1]],view.q[view.i][0],4):tasks(by[view.k])[view.i];
 if(x.o[j].s===x.s)swap({won:true});else{(view.no??=[]).push(j);view.y=scrollY;render()}
}
function wordPut(n){
 const x=tasks(by[view.k])[view.i],put=view.put=[...(view.put||[]),n];view.y=scrollY;view.bad=false;
 if(put.length<x.w.length)return render();
 if(put.map(i=>x.w[i]).join(' ')===x.w.join(' '))swap({won:true});else{view.bad=true;render()}
}
function wordBack(j){view.put=view.put.filter((_,i)=>i!==j);view.bad=false;view.y=scrollY;render()}
function buildNext(){
 const t=by[view.k];
 if(view.i+1<tasks(t).length)swap({i:view.i+1,won:false,bad:false,put:[],no:[]});
 else{finishStep(t,'build');back()}
}
// Notes of a planning card; a tap marks what is already settled, the marks stay for the whole talk
let settled={};
function settle(b,i){settled.on[i]=b.classList.toggle('on');b.setAttribute('aria-pressed',settled.on[i])}
function notes(t){
 if(!t.notes)return '';
 if(settled.k!==t.id)settled={k:t.id,on:{}};
 return `<section class="card notes"><b class="label">Пункты карточки. Отмечай, что уже решили</b>${t.notes.map(([d,r],i)=>`<button class="point ${settled.on[i]?'on':''}" aria-pressed="${!!settled.on[i]}" onclick="settle(this,${i})"><i>${ic('yes',16)}</i><span><b lang="de">${esc(d)}</b> <small>${esc(r)}</small></span></button>`).join('')}</section>`
}
// Conversation with the phone
function solo(k,exam){if(exam===undefined)settled={};open_('solo',{k,i:-1,log:[],said:null,lost:0,more:0,exam})}
function soloSaid(h){
 const reply=h.text===null?'ok':react(h.text,view.lost,view.more,view.exam===undefined&&st.easy);
 if(h.text)view.log.push(h);
 swap({said:h,reply,lost:(view.lost||0)+(reply==='lost'),more:(view.more||0)+(reply==='more')})
}
function soloAsked(h){if(h.text)view.log.push(h);swap({said:h})}
function soloNext(){
 const t=by[view.k];
 if(view.i+1===dialog(t).length){finishStep(t,'pair');if(view.exam!==undefined&&view.log.length)keep(view.exam,view.log)}
 swap({i:view.i+1,said:null,reply:'',lost:0,more:0})
}
// Topics from reports come up more often, but every topic is possible.
function draw(type,skip=''){
 const pool=themes.filter(t=>t.type===type&&t.id!==skip),w=t=>1+2*(t.n||0);
 let x=Math.random()*pool.reduce((s,t)=>s+w(t),0);
 return (pool.find(t=>(x-=w(t))<0)||pool[0]).id
}
function pairNew(type,again){const k=draw(type,view.k);again?swap({k,i:0,turned:false}):open_('pair',{k,i:0})}
function pairNext(){const t=by[view.k];swap({i:view.i+1});if(view.i===10)finishStep(t,'pair')}

let ex=null,clock=null;
const formats={goethe:['Goethe-Zertifikat',['calendar','microphone','speech-balloon']],telc:['telc Deutsch B1',['waving-hand','open-book','calendar']],dtz:['DTZ',['waving-hand','camera','calendar']]};
const examArt={prep:'memo',plan:'calendar',talk:'microphone',fb:'speech-balloon',self:'waving-hand',discuss:'open-book',photo:'camera'};
const examWho={prep:'Каждый сам, можно писать',plan:'Предлагаете и соглашаетесь',talk:'Говоришь один',fb:'О докладе партнёра',self:'Рассказываешь о себе',discuss:'Рассказываете и спорите',photo:'Говоришь с экзаменатором'};
const examDo={prep:'Посмотри задания и сделай заметки',plan:'Предлагай, соглашайся, возражай',talk:'Пять слайдов по порядку',fb:'Партнёр закончил доклад. Твоя очередь',self:'Коротко, потом спроси партнёра',discuss:'Перескажи свой текст и обсудите тему',photo:'Опиши и расскажи о своём опыте'};
function startExam(){ex=null;open_('exam')}
function drawTicket(f){
 const plan=draw('plan'),P=n=>['plan',n,'Планируете вдвоём',plan];
 if(f==='goethe'){const a=draw('talk');ex={f,plan,pair:[a,draw('talk',a)],pick:a,steps:[['prep',15,'Подготовка'],P(3),['talk',3,'Твой доклад'],['fb',2,'Отзыв и вопрос']]}}
 else if(f==='telc'){const d=draw('discuss');ex={f,plan,other:d,steps:[['prep',20,'Подготовка'],['self',3,'Знакомство','meet2'],['discuss',6,'Обсуждаете тему',d],P(6)]}}
 else ex={f,plan,steps:[['self',3,'О себе','about'],['photo',6,'Картинка',draw('photo')],P(6)]};
 ex.i=-1;settled={};ex.said=[];ex.marks=[];delete view.n;resetClock();view.y=0;render()
}
function sampleRows(kind,t){return kind==='talk'?t.slides.map(v=>[v[1],v[2]]):kind==='fb'?[[praise(t),praiseRu(t)],[t.a[0][1],t.a[0][2]]]:[...t.c,...(kind==='discuss'?t.a:[])].map(v=>[v[1],v[2]])}
function stopClock(){clearInterval(clock);clock=null}
function resetClock(){stopClock();const s=ex.steps[ex.i];ex.left=s?s[1]*60:0}
const clockText=n=>Math.floor(n/60)+':'+String(n%60).padStart(2,'0'),showTime=()=>clockText(ex.left);
// What was said in a step of the exam and which points were heard
const takeNote=i=>ex.said[i]?.text?`Записано ${plural(count(ex.said[i].text),'слово','слова','слов')}. Можно добавить`:'Начать говорить';
function keep(i,log){const h=ex.said[i]||{text:'',sec:0};ex.said[i]={text:[h.text,...log.map(x=>x.text)].filter(Boolean).join(' '),sec:h.sec+log.reduce((a,x)=>a+x.sec,0)}}
function examTalk(b){
 if(mic){micStop();if(clock)toggleClock();return}
 const run=ex,i=ex.i;
 micTap(b,h=>{
  if(ex!==run)return;keep(i,[h]);if(view.page!=='exam')return;
  if(ex.i===i){const n=document.querySelector('.micnote');if(n)n.innerHTML=h.text?takeNote(i):noWords(h)}else if(ex.i===ex.steps.length)swap({})
 },{pause:0,max:ex.steps[i][1]*60+60});
 if(!clock)toggleClock()
}
function points(i){
 const [kind,,,key]=ex.steps[i],s=clean(ex.said[i]?.text),name=kind==='discuss'?clean(twoTexts(by[key]).name):'';
 return checks[kind].map(([,,r],j)=>ex.marks[i]?.[j]??!!(s&&(r.test(s)||name&&!j&&s.includes(name))))
}
function markPoint(i,j){const p=points(i);(ex.marks[i]??=[])[j]=!p[j];view.y=scrollY;render()}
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
function examNext(){
 if(mic?.box.dataset.state==='on'){keep(ex.i,[]);micLeave()}
 ex.i++;delete view.n;resetClock();view.y=0;render()
}
render();
