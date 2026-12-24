// The check of spoken answers: finds every mistake of tests/wrong.txt, repairs it, and finds nothing in the correct German of the app.
// Run after study/data.py and study/speech.js.
const fs=require('fs');
const {mistakes,slipBy}=new Function(fs.readFileSync('study/grammar.js','utf8')+';return {mistakes:slipsIn,slipBy}')(),bad=[],used=new Set();
for(const l of fs.readFileSync('tests/wrong.txt','utf8').trim().split('\n')){
 const [id,wrong,right]=l.split('|'),m=mistakes(wrong).find(x=>x.id===id);used.add(id);
 if(!m||m.right!==right){bad.push(`${id}: ${wrong} gave ${JSON.stringify(m)}`);continue}
 const fixed=wrong.replace(m.said,m.right);if(fixed===wrong||mistakes(fixed).length)bad.push('Still wrong after the repair: '+fixed+' '+JSON.stringify(mistakes(fixed)));
}
for(const s of Object.values(slipBy))if(!used.has(s.as||s.id))bad.push('No example for '+s.id);
const good=Object.values(JSON.parse(fs.readFileSync('build/speech.json')));
for(const t of good){const m=mistakes(t);if(m.length)bad.push('Correct, but reported: '+t+' '+JSON.stringify(m))}
if(bad.length){console.log(bad.join('\n'));process.exit(1)}
console.log('Grammar passed,',used.size,'kinds of mistakes,',good.length,'correct sentences without a remark');
