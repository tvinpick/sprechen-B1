// Writes build/speech.json: recording id -> German sentence, and the ids of the other voices:
// build/partner.json for the woman, build/examiner.json for the examiner of the sample exam.
// Run after study/data.py.
const fs=require('fs'),vm=require('vm');
const page=fs.readFileSync('final/B1-Themen.html','utf8');
const data=/const themes=.*;\n/.exec(page)[0];
const list=vm.runInNewContext("'use strict';"+data+fs.readFileSync('study/text.js','utf8')+fs.readFileSync('study/talk.js','utf8')+fs.readFileSync('study/grammar.js','utf8')+`
;const out={},by_={};
for(const [who,list] of [['',allGerman()],['p',partnerGerman()],['x',examinerGerman()]])for(const s of list.flatMap(sentences)){
 const k=clip(s,who),v=voiced(s);if(!v)continue;
 if(out[k]&&(out[k]!==v||by_[k]!==who))throw Error('Same id: '+v+' / '+out[k]);
 out[k]=v;by_[k]=who}
JSON.stringify([out,...['p','x'].map(w=>Object.keys(out).filter(k=>by_[k]===w))])`,{TextEncoder});
const [texts,her,his]=JSON.parse(list),size=x=>x.join('').length;
fs.mkdirSync('build',{recursive:true});fs.writeFileSync('build/speech.json',JSON.stringify(texts));fs.writeFileSync('build/partner.json',JSON.stringify(her));fs.writeFileSync('build/examiner.json',JSON.stringify(his));
console.log('Recordings',Object.keys(texts).length,'characters',size(Object.values(texts)),'of them by the partner',her.length,size(her.map(k=>texts[k])),'by the examiner',his.length);
