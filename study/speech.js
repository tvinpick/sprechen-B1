// Writes build/speech.json: recording id -> German sentence. Run after study/data.py.
const fs=require('fs'),vm=require('vm');
const page=fs.readFileSync('final/B1-Themen.html','utf8');
const data=/const themes=.*;\n/.exec(page)[0];
const list=vm.runInNewContext("'use strict';"+data+fs.readFileSync('study/text.js','utf8')+`
;const out={};for(const s of allGerman().flatMap(sentences)){const k=clip(s),v=voiced(s);if(!v)continue;if(out[k]&&out[k]!==v)throw Error('Same id: '+v+' / '+out[k]);out[k]=v}
JSON.stringify(out)`,{TextEncoder});
fs.mkdirSync('build',{recursive:true});fs.writeFileSync('build/speech.json',list);
const all=Object.values(JSON.parse(list));console.log('Recordings',all.length,'characters',all.join('').length);
