// Checks study/talk.js with the real texts. Run after study/data.py: node tests/talk.js
const fs=require('fs'),vm=require('vm'),assert=require('assert');
const data=/const themes=.*;\n/.exec(fs.readFileSync('final/B1-Themen.html','utf8'))[0];
const x=vm.runInNewContext("'use strict';"+data+fs.readFileSync('study/text.js','utf8')+fs.readFileSync('study/talk.js','utf8')+';({themes,checks,replies,sentences,compare,share,react,linksIn,keysOf,saidKey,dialog,lines,praise,clean,count,manners})',{TextEncoder});
const eq=(a,b)=>assert.deepEqual(JSON.parse(JSON.stringify(a)),b);
// Comparison
const marks=(a,b)=>x.compare(a,b).map(r=>+r.ok).join('');
eq(marks('Ich kaufe das Essen, und du kümmerst dich um die Karte.','ich kaufe das essen und du kümmerst dich um die karte'),'11111111111');
eq(marks('Was fehlt Ihnen beim Online-Kurs?','was fehlt ihnen beim online kurs'),'11111');
eq(marks('Ich habe die Straße gesehen.','ich habe die strasse gesehen'),'11111');
eq(marks('Wir fahren am Samstag mit dem Zug.','wir fahren am samstag'),'1111000');
assert(x.share(x.compare('Wir fahren am Samstag mit dem Zug.','meine tochter hat gestern im garten gespielt'))<.3);
eq(marks('Ja, ich finde den Kindergarten für die meisten Kinder gut.','ja ich finde den kindergarten für die kinder gut'),'1111111011');
eq(x.compare('Guten Tag!','').map(r=>r.ok),[false,false]);
// Replies
for(const [text,asked,want] of [['',0,'lost'],['',2,'ok'],['ja',0,'more'],['ja',1,'ok'],['können sie das bitte wiederholen',0,'again'],['wie bitte',0,'again'],
 ['ich schlage samstag vor passt dir das',0,'back'],['wir könnten mit dem zug fahren was meinst du',0,'back'],['ich finde das gut weil kinder dort freunde finden',0,'why'],
 ['letztes jahr war ich in den bergen',0,'story'],['nein das geht leider nicht',0,'no'],['wir treffen uns am bahnhof um acht',0,'ok']])assert.equal(x.react(text,asked,asked),want,text);
eq([x.react('ja',0,0,true),x.react('in kasachstan',0,0,true),x.react('in kasachstan')],['more','ok','more']);
for(const how of Object.values(x.replies)){assert.deepEqual(Object.keys(how),Object.keys(x.replies.du));for(const [de,ru] of Object.values(how).flat())assert(/^[A-ZÄÖÜ].*[.!?]$/.test(de)&&/[а-я]/.test(ru),de)}
// Every sample answer satisfies the partner, contains its own key words and passes the comparison with itself
let n=0;const odd=[];
for(const t of x.themes.filter(t=>t.type!=='guide'))for(const r of x.dialog(t)){
 const a=r.v[1],k=x.react(a);n++;if(['lost','again'].includes(k))odd.push([k,a]);
 assert.equal(x.share(x.compare(a,x.clean(a))),1,a);for(const w of x.keysOf(a))assert(x.saidKey(w,x.clean(a)),w+' / '+a)
}
// The simple version: short, in the same order, and it satisfies the partner too
for(const t of x.themes.filter(t=>t.type!=='guide')){
 const full=x.dialog(t),easy=x.dialog(t,true);assert.equal(easy.length,t.easy.length,t.id);
 easy.forEach((r,i)=>{assert.equal(r.ask,full[i].ask);const q=x.count(r.q),a=x.count(r.v[1]);assert(q<=11&&a<=10,r.q+' / '+r.v[1]);
  const k=x.react(r.v[1],0,0,true);if(['lost','again'].includes(k)||k==='more'&&a>1)odd.push([k,r.v[1]]);assert.equal(x.share(x.compare(r.v[1],x.clean(r.v[1]))),1,r.v[1])})
}
assert(!odd.length,JSON.stringify(odd));
// The points of the exam checklist are found in the model answers
const rate={};
const see=(kind,text)=>x.checks[kind].forEach(([label,,r])=>{const c=rate[kind+': '+label]??=[0,0];c[1]++;if(r.test(x.clean(text)))c[0]++});
for(const t of x.themes){
 if(t.type==='talk'){see('talk',t.slides.map(v=>v[1]).join(' '));see('fb',x.praise(t)+' '+t.a[0][1])}
 else if(['plan','discuss','photo'].includes(t.type))see(t.type,[...t.c,...t.a].map(v=>v[1]).join(' '))
}
assert(Object.entries(rate).filter(([k])=>k.startsWith('talk')).every(([,[a,b]])=>a===b));
const low=Object.entries(rate).filter(([,[a,b]])=>a<b*.7);
for(const [k,[a,b]] of Object.entries(rate))console.log(k,a+'/'+b);
// An unrelated sentence must not tick the points of a talk
eq(x.checks.talk.map(([,,r])=>r.test('die katze liegt auf dem sofa')),[false,false,false,false,false]);
console.log('Talk logic passed,',n,'turns, weak points:',low.map(x=>x[0]).join('; ')||'none');
