// Writes build/speech.json: recording id -> German sentence, and build/partner.json: ids spoken by the woman's voice.
// Run after study/data.py.
const fs=require('fs'),vm=require('vm');
const page=fs.readFileSync('final/B1-Themen.html','utf8');
const data=/const themes=.*;\n/.exec(page)[0];
const list=vm.runInNewContext("'use strict';"+data+fs.readFileSync('study/text.js','utf8')+fs.readFileSync('study/talk.js','utf8')+`
;const out={},her=new Set();
for(const [who,list] of [['',allGerman()],['p',partnerGerman()]])for(const s of list.flatMap(sentences)){
 const k=clip(s,who),v=voiced(s);if(!v)continue;
 if(out[k]&&(out[k]!==v||her.has(k)!==!!who))throw Error('Same id: '+v+' / '+out[k]);
 out[k]=v;if(who)her.add(k)}
JSON.stringify([out,[...her]])`,{TextEncoder});
const [texts,her]=JSON.parse(list),size=x=>x.join('').length;
fs.mkdirSync('build',{recursive:true});fs.writeFileSync('build/speech.json',JSON.stringify(texts));fs.writeFileSync('build/partner.json',JSON.stringify(her));
console.log('Recordings',Object.keys(texts).length,'characters',size(Object.values(texts)),'of them by the partner',her.length,size(her.map(k=>texts[k])));
