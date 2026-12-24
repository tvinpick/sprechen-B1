// What the learner said: comparison with a sample, signs of a good answer, replies of the partner.
// No screen code here. Used by the page, study/speech.js and tests/talk.js.

// Question and answer pairs of a topic in the order of the conversation
function lines(t){
 const part=k=>{const [p,i]=k.split('.');return t[p][+i]},used=new Set();
 const out=(t.path||t.c.map((_,i)=>['c.'+i])).map(([k,q,r])=>{used.add(k);const v=part(k);return {q:q||v[4],r:r||v[5],v}});
 t.a.forEach((v,i)=>{if(!used.has('a.'+i))out.push({q:v[4],r:v[5],v})});
 if(['talk','life'].includes(t.type)&&!t.short&&t.c[4])out.push({v:t.c[4]});
 // Simple question and answer: [question, Russian, answer, Russian]
 out.filter(x=>x.q).forEach((x,i)=>{x.e=t.easy?.[i]});
 return out
}
const partner=t=>['plan','discuss'].includes(t.type)||t.id.startsWith('meet')?'woman-student':'teacher';
// A conversation with the phone. In some turns the learner asks and the phone answers.
const examiner=t=>['photo','self','life'].includes(t.type)&&!t.id.startsWith('meet');
function dialog(t,easy){
 const rows=lines(t).filter(x=>x.q).map(x=>easy?{...x,q:x.e[0],r:x.e[1],v:[x.v[0],x.e[2],x.e[3]],full:x}:x),n=rows.length;
 return rows.map((x,i)=>({...x,ask:['talk','plan'].includes(t.type)?i%3===2:t.type==='discuss'&&i===n-1}))
}

// Replies of the partner: [German, Russian]
const replies={
 du:{
  hello:[['Hallo! Wollen wir anfangen?','Привет! Начнём?']],
  lost:[['Entschuldigung, das habe ich nicht verstanden. Kannst du das bitte wiederholen?','Извини, я не поняла. Можешь, пожалуйста, повторить?'],['Kannst du das bitte noch einmal langsam sagen?','Можешь, пожалуйста, сказать это ещё раз медленно?']],
  more:[['Kannst du das ein bisschen genauer sagen?','Можешь сказать чуть подробнее?'],['Erzähl bitte noch ein bisschen mehr.','Расскажи, пожалуйста, ещё немного.']],
  again:[['Ja, natürlich.','Да, конечно.']],
  back:[['Ja, das passt mir gut.','Да, мне это подходит.'],['Ja, einverstanden.','Да, согласна.']],
  no:[['Ach so, das verstehe ich.','А, понятно.'],['Kein Problem.','Ничего страшного.']],
  why:[['Das ist ein guter Grund.','Это веская причина.']],
  story:[['Danke, das hilft uns.','Спасибо, это нам поможет.']],
  ok:[['Das klingt gut.','Звучит хорошо.'],['Gute Idee!','Хорошая идея!'],['Gut, so machen wir das.','Хорошо, так и сделаем.']],
  turn:[['Jetzt darfst du mich etwas fragen.','Теперь ты спроси меня о чём-нибудь.']],
  bye:[['Super, dann haben wir alles. Bis bald!','Отлично, тогда мы всё обсудили. До скорого!']]},
 sie:{
  hello:[['Guten Tag! Wollen wir anfangen?','Здравствуйте! Начнём?']],
  lost:[['Entschuldigung, das habe ich nicht verstanden. Können Sie das bitte wiederholen?','Извините, мне не всё понятно. Можете, пожалуйста, повторить?'],['Können Sie das bitte noch einmal langsam sagen?','Можете, пожалуйста, сказать это ещё раз медленно?']],
  more:[['Können Sie das ein bisschen genauer erklären?','Можете объяснить чуть подробнее?'],['Erzählen Sie bitte noch ein bisschen mehr.','Расскажите, пожалуйста, ещё немного.']],
  again:[['Ja, natürlich.','Да, конечно.']],
  back:[['Bei mir ist das ähnlich.','У меня похоже.'],['Ich sehe das auch so.','Я тоже так считаю.']],
  no:[['Ach so, das verstehe ich.','А, понятно.'],['Das kann ich gut verstehen.','Я вас хорошо понимаю.']],
  why:[['Das ist ein guter Grund.','Это веская причина.'],['Ja, das ist ein wichtiger Punkt.','Да, это важный момент.']],
  story:[['Danke, das ist ein gutes Beispiel.','Спасибо, это хороший пример.'],['Das ist ja interessant!','Как интересно!']],
  ok:[['Interessant, danke.','Интересно, спасибо.'],['Ach so, ich verstehe.','А, понятно.'],['Ja, das ist ein wichtiger Punkt.','Да, это важный момент.']],
  turn:[['Möchten Sie mich auch etwas fragen?','Хотите тоже о чём-нибудь меня спросить?']],
  bye:[['Vielen Dank für das Gespräch. Das war sehr interessant.','Большое спасибо за разговор. Было очень интересно.']]}};
const manners=t=>t.type==='plan'||t.id==='meet'?'du':'sie';

const clean=s=>String(s||'').toLowerCase().replace(/ß/g,'ss').replace(/[^a-zäöü]+/g,' ').trim();
const count=s=>clean(s)?clean(s).split(' ').length:0;
// Decides what the partner says to an answer. The recogniser gives plain words without punctuation.
function react(text,lost=0,more=0,easy=false){
 const s=' '+clean(text)+' ',has=r=>r.test(s);
 if(!s.trim())return lost<2?'lost':'ok';
 if(count(text)<10&&has(/ (wiederholen|nochmal|wie bitte|nicht verstanden|langsamer|was bedeutet|was heisst) | noch (ein)?mal (bitte |sagen )?$|^ noch einmal /))return 'again';
 if(count(text)<(easy?2:4)&&!more&&!has(/ (ja|nein) .* /))return 'more';
 if(has(/ (und (du|sie|ihnen|dir|euch)|einverstanden|was (meinst|denkst|hältst) du|was (meinen|denken|halten) sie|passt (das|dir|ihnen|es)|in ordnung|(okay|ok) für dich|oder was) (?:\S+ ){0,4}$/))return 'back';
 if(has(/ (weil|denn|deshalb|deswegen|darum|damit) /))return 'why';
 if(has(/ (zum beispiel|letzte[nrs]? (woche|jahr|monat|winter|sommer)|früher|als ich|vor .{3,12} (jahren|wochen|tagen)) /))return 'story';
 if(has(/^ (nein|leider) | (leider|geht nicht|kann ich nicht|weiss ich nicht|weiss nicht) /))return 'no';
 return 'ok'
}

// Longest common row of words
function commonWords(a,b){
 const d=a.map(()=>[]),at=(i,j)=>i<0||j<0?0:d[i][j],hit=new Set();
 a.forEach((x,i)=>b.forEach((y,j)=>d[i][j]=x&&x===y?at(i-1,j-1)+1:Math.max(at(i-1,j),at(i,j-1))));
 for(let i=a.length-1,j=b.length-1;i>=0&&j>=0;)if(a[i]&&a[i]===b[j]){hit.add(i--);j--}else if(at(i-1,j)>=at(i,j-1))i--;else j--;
 return hit
}
// Words of the sample that were heard. A word counts if it is the same or if most of its letters are in place;
// letters are aligned without spaces, so «Online-Kurs» equals «online kurs».
function compare(sample,heard){
 const parts=voiced(sample).split(/\s+/).map(w=>({w,l:clean(w).replace(/ /g,'')}));
 const a=parts.map(p=>p.l).join(''),b=clean(heard).replace(/ /g,''),n=a.length,m=b.length,W=m+1,d=new Uint16Array((n+1)*W);
 for(let j=0;j<=m;j++)d[j]=j;
 for(let i=1;i<=n;i++){d[i*W]=i;for(let j=1;j<=m;j++)d[i*W+j]=Math.min(d[(i-1)*W+j]+1,d[i*W+j-1]+1,d[(i-1)*W+j-1]+(a[i-1]!==b[j-1]))}
 const at=new Array(n).fill(-9);
 for(let i=n,j=m;i&&j;){
  const v=d[i*W+j],x=d[(i-1)*W+j-1];
  if(a[i-1]===b[j-1]&&v===x)at[--i]=--j;
  else if(v===x+1){i--;j--}else if(v===d[(i-1)*W+j]+1)i--;else j--
 }
 const same=commonWords(parts.map(p=>p.l),clean(heard).split(' '));let k=0;
 return parts.map(({w,l},no)=>{
  const h=at.slice(k,k+=l.length),good=h.filter(x=>x>=0).length;let run=0,best=0;
  h.forEach((x,i)=>{run=x>=0&&i&&h[i-1]===x-1?run+1:x>=0?1:0;best=Math.max(best,run)});
  return {w,ok:!l||same.has(no)||(l.length<4?best===l.length:good>=l.length*.7&&best>=3)}
 })
}
const share=r=>r.length?r.filter(x=>x.ok).length/r.length:0;

// Small words that make an answer coherent
const linkWords=['weil','denn','deshalb','dass','wenn','aber','trotzdem','obwohl','ausserdem','zum beispiel','zuerst','danach','dann','früher','damit','sondern','meiner meinung nach','einerseits','andererseits','zum schluss'];
function linksIn(text){const s=' '+clean(text)+' ';return linkWords.filter(w=>s.includes(' '+w+' ')).map(w=>w.replace('ausserdem','außerdem'))}
// The most telling words of a sample: nouns first, then long words
const dull=new Set('heute morgen gestern manchmal vielleicht zusammen eigentlich natürlich ungefähr einfach immer wieder'.split(' '));
function keysOf(sample){
 const all=sentences(sample).flatMap(s=>voiced(s).split(/\s+/).map((w,i)=>({w:w.replace(/[^A-Za-zÄÖÜäöüß-]/g,''),i}))).filter(x=>x.w.length>3);
 const nouns=all.filter(x=>x.i&&/^[A-ZÄÖÜ]/.test(x.w)&&!/^(Sie|Ihnen|Ihre?[mnrs]?)$/.test(x.w)),rest=all.filter(x=>/^[a-zäöü]/.test(x.w)&&x.w.length>6&&!dull.has(x.w));
 return [...new Set([...nouns,...rest].map(x=>x.w))].slice(0,5)
}
function saidKey(word,text){const w=clean(word).replace(/ /g,''),s=clean(text).replace(/ /g,'');return s.includes(w.length>6?w.slice(0,Math.ceil(w.length*.75)):w)}

// Dictionary words that occur in a text, in the order of appearance
const wordRules=words.map(([de,ru,p])=>({de,ru,r:new RegExp('(?<![A-Za-zÄÖÜäöüß-])(?:'+p+')(?![A-Za-zÄÖÜäöüß-])',/^[a-zäöü]/.test(p)?'i':'')}));
function wordsIn(text,most=6){
 const s=String(text||'');
 return wordRules.map(w=>({...w,at:s.search(w.r)})).filter(w=>w.at>=0).sort((a,b)=>a.at-b.at).slice(0,most)
}

// Everything the woman's voice says: [text]. The man's voice reads the rest.
const examinerGerman=()=>model.flatMap(m=>m[4]).filter(x=>x[0]==='e').map(x=>x[1]);
function partnerGerman(){
 const out=Object.values(replies.du).concat(Object.values(replies.sie)).flat().map(x=>x[0]);
 for(const t of themes){
  if(t.type==='guide'){for(const v of t.c)out.push(v[4]);continue}
  if(examiner(t))continue;
  for(const x of dialog(t)){out.push(x.q);if(x.ask)out.push(x.v[1])}
  for(const x of dialog(t,true))out.push(x.ask?x.v[1]:x.q)
 }
 for(const h of training.hard)out.push(...h[5].map(x=>x[0]));
 out.push(...model.flatMap(m=>m[4]).filter(x=>x[0]==='a').map(x=>x[1]));
 return out.filter(Boolean)
}
