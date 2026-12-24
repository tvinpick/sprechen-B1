// Every German text and its Russian translation as the page shows them. Run after study/data.py.
const fs=require('fs'),vm=require('vm');
const page=fs.readFileSync('final/B1-Themen.html','utf8'),data=/const themes=.*;\n/.exec(page)[0];
const [P,talks]=JSON.parse(vm.runInNewContext("'use strict';"+data+fs.readFileSync('study/text.js','utf8')+fs.readFileSync('study/talk.js','utf8')+fs.readFileSync('study/grammar.js','utf8')+`
;const P=[],add=(w,d,r)=>{if(d)P.push([w,d,r||''])};
for(const t of themes){const x=twoTexts(t),w=t.type+'/'+t.id;
 if(t.type!=='guide'){add(w,t.q,t.r);if(x){add(w,x.title,translations[x.title]);add(w,x.text,translations[x.text])}else add(w,t.de,translations[t.de])}
 for(const v of [...t.c,...t.a]){add(w,v[1],v[2]);add(w,v[4],v[5]);if(v[6])add(w,v[6],v[7])}
 for(const p of t.path||[])if(p[1])add(w,p[1],p[2]);
 for(const e of t.easy||[]){add(w,e[0],e[1]);add(w,e[2],e[3])}
 for(const v of t.slides)add(w,v[1],v[2]);if(t.fb)add(w,t.fb[1],t.fb[2]);for(const n of t.notes||[])add(w,n[0],n[1])}
for(const p of phrases){add('phrase',p[2],p[3]);const [a,b]=(p[5]||'').split('~');add('phrase',a,b)}
for(const l of [better,themes.map(t=>t.better).filter(Boolean)])for(const b of l)add('better',b[1],b[2]);
for(const e of Object.values(xp.exams))for(const x of e.say)add('xp',x[1],x[2]);
for(const x of [...xp.phrases,...xp.call])add('xp',x[1],x[2]);for(const x of [...xp.level,...xp.grammar])add('xp',x[2],x[3]);
for(const m of training.me)for(const x of m[3])add('me',x[0],x[1]);for(const x of training.follow){add('follow',x[0],x[1]);add('follow',x[2],x[3])}
for(const g of training.sound){add('sound',g[2],g[3]);for(const x of g[4]){add('sound',x[0],x[1]);add('sound',x[2],x[3])}}
for(const s of slips)if(s.eg)add('slip',s.eg,s.ru);for(const m of model)for(const x of m[4])if(x[0]!=='+')add('model/'+m[0],x[1],x[2]);
for(const h of training.hard)for(const x of h[5]){add('hard',x[0],x[1]);add('hard',x[3],x[4])}
for(const how of Object.values(replies))for(const l of Object.values(how))for(const x of l)add('reply',x[0],x[1]);
for(const g of bank)for(const x of g[2])add('bank',x[0],x[1]);
for(const w of words)add('word',w[0],w[1]);for(const g of vocab)for(const w of g[2]){add('voc',w[0],w[1]);add('voc',w[2],w[3])}
for(const c of [...Object.values(checks).flat()])add('check',c[1],translations[c[1]]);
for(const m of Object.values(moves).flat())for(const s of m[2])add('move',s,translations[s]);
JSON.stringify([P,themes.filter(t=>t.fb).map(t=>[t.id,t.fb[1],[t.de,...t.slides.slice(1).map(v=>v[1])].join(' ')])])`,{TextEncoder})),bad=[];
const ru=s=>new RegExp('(?<![а-яё])(?:'+s+')(?![а-яё])','i'),polite=ru('вы|вам|вас|вами|ваш[а-яё]*'),close=ru('ты|тебе|тебя|тобой|тво[а-яё]*');
const units='ноль|один|два|три|четыре|пять|шесть|семь|восемь|девять|десять|одиннадцать|двенадцать'.split('|');
for(const [w,d,r] of P){
 const no=t=>bad.push(`${w}: ${t}: ${d} = ${r}`);
 if(!/[а-яё]/i.test(r)&&/[a-zäöü]/i.test(d))no('no translation');
 if(/[a-zäöüß,] (Sie|Ihnen|Ihre?[mnrs]?)(?![a-zäöüß])/.test(d)&&close.test(r))no('Sie, but ты');
 if(/(^|[^a-zäöüß])(du|dir|dich|dein[emnrs]*)(?![a-zäöüß])/i.test(d)&&polite.test(r))no('du, but вы');
 if(/ {2}|[а-яё][a-z]|[a-z][а-яё]| [,.!?]/i.test(r.replace(/ …|… /g,'')))no('typing');
 for(const n of d.match(/\d+/g)||[])if(!r.includes(n)&&!ru(units[n]||'-').test(r))no('number '+n);
}
// Praise names something the partner has heard in the talk
const common=new Set('Ihr Ihre Ihren Ihrer Ihnen Mir Ich Die Das Den Der Von Es In Sie Sehr Beispiel Idee Vorschlag Geschichte Vortrag Vergleich'.split(' '));
for(const [k,fb,talk] of talks){
 const nouns=(fb.split(/(?<=[.!?]) /)[0].match(/[A-ZÄÖÜ][a-zäöüß]+/g)||[]).filter(x=>!common.has(x)),low=talk.toLowerCase();
 for(const x of nouns)if(!low.includes(x.toLowerCase().slice(0,5))&&!low.includes(x.toLowerCase().slice(-7)))bad.push(`${k}: praise for «${x}» that is not in the talk: ${fb}`)
}
if(bad.length){console.log(bad.join('\n'));process.exit(1)}
console.log('Translations passed,',P.length,'texts,',talks.length,'talks with praise');
