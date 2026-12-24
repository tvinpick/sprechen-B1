// Typical mistakes of a learner in the recognised text. Only patterns that are never correct German:
// tests/grammar.js runs them over every correct sentence of the app and none may be reported.
const list_=s=>s.split(' '),oneOf=s=>'(?:'+s.split(' ').join('|')+')';
const modal='kann muss will soll darf möchte konnte musste wollte sollte durfte würde wird werde';
const being='bin bist ist sind seid war warst waren habe hast hat hatte hattest hatten',plain=new Set(list_(being+' '+modal));
const doing='finde findet denke denkt glaube glaubt mache macht gehe geht fahre fährt wohne wohnt arbeite arbeitet brauche braucht komme kommt lerne lernt spiele spielt esse isst trinke trinkt kaufe kauft sehe sieht spreche spricht lebe lebt gebe gibt nehme nimmt bleibe bleibt schlafe schläft liebe liebt mag magst verstehe versteht weiß kostet kenne kennt treffe trifft bekomme bekommt koche kocht schreibe schreibt lese liest helfe hilft heiße hoffe hofft feiere feiert reise reist';
const single=new Set(list_(being+' '+modal+' '+doing)),many=new Set(list_('haben können müssen wollen sollen dürfen möchten konnten mussten wollten sollten würden werden'));
const manyDo='feiern finden denken glauben machen gehen fahren wohnen arbeiten brauchen kommen lernen spielen essen trinken kaufen sehen sprechen leben geben nehmen bleiben schlafen verstehen treffen kochen schreiben lesen helfen reisen sitzen';
const often=new Set(list_(manyDo));
const pron=new Set(list_('ich du er sie es wir ihr man das')),det=new Set(list_('der die das ein eine mein meine dein deine sein seine ihr ihre unser unsere viele alle diese dieser dieses manche'));
const stops=new Set(list_('. , ! ? und oder aber denn weil dass wenn ob obwohl sondern damit als deshalb deswegen trotzdem dann bevor nachdem während'));
const heads={fem:'frau mutter tochter schwester oma tante familie wohnung freundin meinung stadt schule idee prüfung',masc:'mann vater sohn bruder opa onkel beruf chef hund urlaub',
 neuter:'problem kind auto buch beispiel thema haus geld wetter handy geschenk foto fahrrad'};
const cap=w=>w&&w[0].toUpperCase()+w.slice(1),low=w=>w&&w[0].toLowerCase()+w.slice(1);
const swapFirst=w=>[w[0],...w.slice(1)];
// Puts the verb at the end of the clause. w: words of the clause from the conjunction on, v: place of the verb
const verbLast=(w,v)=>[...w.slice(0,v),...w.slice(v+1),low(w[v])];
const comparative={gut:'besser',billig:'billiger',teuer:'teurer',schnell:'schneller',langsam:'langsamer',einfach:'einfacher',leicht:'leichter',schwer:'schwerer',schön:'schöner',wichtig:'wichtiger',groß:'größer',klein:'kleiner',interessant:'interessanter',bequem:'bequemer',gesund:'gesünder',alt:'älter',jung:'jünger',warm:'wärmer',ruhig:'ruhiger',praktisch:'praktischer',lang:'länger',spät:'später',früh:'früher'};
const toBe={habe:'bin',hast:'bist',hat:'ist',haben:'sind',hatte:'war',hatten:'waren'};
const moved='gegangen gefahren gekommen geblieben geflogen gewesen gereist aufgestanden eingeschlafen aufgewachsen angekommen zurückgekommen mitgekommen spazierengegangen gewandert ausgegangen';
const worked='gemacht gearbeitet gelernt gekauft gegessen getrunken geschlafen gespielt gelesen geschrieben gekocht gelebt studiert telefoniert eingekauft geholfen gesprochen';
const days='montag dienstag mittwoch donnerstag freitag samstag sonntag wochenende',lands='deutschland kasachstan russland kirgistan usbekistan polen österreich bayreuth berlin münchen';
const numbers='\\d+|zwei|drei|vier|fünf|sechs|sieben|acht|neun|zehn|elf|zwölf|\\S+zehn|\\S+zig|dreißig|\\S+und\\S+ig',E_='(?= [.,!?] | und | aber |  ?$)';

// id: [pattern over the lower-case words, repair of the words, what to know, number of the sample in «better»]
const slips=[
 {id:'last',t:'Глагол в конце',why:'После weil, dass, wenn и obwohl глагол уходит в самый конец.',eg:'Ich komme nicht, weil ich keine Zeit habe.',ru:'Я не приду, потому что у меня нет времени.'},
 {id:'second',t:'Глагол на втором месте',why:'Глагол всегда на втором месте. Если фраза началась не с ich, то ich идёт после глагола.',eg:'Am Montag arbeite ich lange.',ru:'В понедельник я работаю долго.'},
 {id:'after',t:'После придаточного',why:'Сначала придаточное, потом сразу глагол: Wenn …, gehe ich …',eg:'Wenn ich Zeit habe, gehe ich spazieren.',ru:'Когда у меня есть время, я иду гулять.'},
 {id:'also',t:'«Я тоже …»',why:'По-русски «я тоже думаю», по-немецки глагол сразу после ich.',eg:'Ich finde das auch gut.',ru:'По-моему, это тоже хорошо.',
  r:`(?<=^ |[.!?] |, und |, aber )ich (?:auch|immer|oft|manchmal|gern|gerne|heute|morgen|jetzt|nur|sehr|noch) ${oneOf('finde denke glaube mache gehe fahre wohne arbeite brauche komme lerne spiele esse trinke kaufe sehe spreche lebe nehme bleibe bin habe kann muss will möchte mag verstehe koche lese')} `,fix:w=>[w[0],low(w[2]),w[1]]},
 {id:'sein',t:'Прошедшее с sein',why:'Глаголы движения и bleiben берут sein: ich bin gegangen, gefahren, gekommen, geblieben.',eg:'Ich bin nach Hause gegangen.',ru:'Я пошёл домой.',
  r:` ${oneOf('habe hast hat haben')} (?:(?!${oneOf('mich dich sich uns auto wagen bus lkw motorrad traktor taxi und oder ist sind bin war waren gehört gesagt gesehen erzählt gedacht')} )[^ .,!?]+ ){0,6}${oneOf(moved)} (?!${oneOf('ist sind bin bist war waren wäre')} )`,fix:(w,l)=>[toBe[l[0]],...w.slice(1)]},
 {id:'haben',t:'Прошедшее с haben',why:'Обычные действия идут с haben: ich habe gemacht, gelernt, gearbeitet.',eg:'Ich habe viel gelernt.',ru:'Я много занимался.',
  r:` (?:ich bin|wir sind|bin ich|sind wir) (?:(?!und |oder )[^ .,!?]+ ){0,5}${oneOf(worked)} (?!worden )`,fix:(w,l)=>w.map((x,i)=>i<2&&l[i]==='bin'?'habe':i<2&&l[i]==='sind'?'haben':x)},
 {id:'mich',t:'Забытое mich',why:'Эти глаголы возвратные: sich interessieren für, sich freuen auf, sich kümmern um.',eg:'Ich interessiere mich für Sport.',ru:'Я интересуюсь спортом.',
  r:' (?:ich (?:interessiere (?:sehr )?für|freue (?:sehr )?(?:auf|über)|kümmere um|fühle (?:gut|schlecht|müde|krank|wohl)) )',fix:w=>[w[0],w[1],'mich',...w.slice(2)]},
 {id:'uns',t:'Встречаться — sich treffen',why:'Встречаться друг с другом — sich treffen: wir treffen uns.',eg:'Wir treffen uns in der Stadt.',ru:'Мы встречаемся в городе.',
  r:` wir treffen ${oneOf('am um in im vor bei heute morgen dort zu')} `,fix:w=>[w[0],w[1],'uns',...w.slice(2)]},
 {id:'uns2',as:'uns',r:` (?:wollen|können|sollen|könnten) wir ${oneOf('am um in im vor bei heute morgen dort')} (?:(?!${oneOf('uns freunde leute eine die ihn sie jemanden')} )[^ .,!?]+ ){0,6}treffen `,fix:w=>[w[0],w[1],'uns',...w.slice(2)]},
 {id:'age',t:'Возраст',why:'Возраст всегда с sein: ich bin 35 Jahre alt.',eg:'Ich bin 35 Jahre alt.',ru:'Мне 35 лет.',r:` ich habe (?:${numbers}) jahre(?: alt)?${E_}`,fix:w=>[w[0],'bin',w[2],'Jahre','alt']},
 {id:'more',t:'Сравнение без mehr',why:'Сравнение делает окончание -er, слово mehr не нужно: billiger, schneller, besser.',eg:'Das ist billiger.',ru:'Это дешевле.',
  r:`(?<!${oneOf('nicht nichts kein keine keinen nie niemand niemals')} (?:[^ .,!?]+ ){0,4})(?<= )mehr ${oneOf(Object.keys(comparative).join(' '))} `,fix:(w,l)=>[comparative[l[1]]]},
 {id:'wie',t:'als или wie',why:'После besser, mehr, billiger нужно als. Wie — только для одинакового: so gut wie.',eg:'Der Zug ist billiger als das Auto.',ru:'Поезд дешевле, чем машина.',
  r:` ${oneOf(Object.values(comparative).filter(x=>x!=='später'&&x!=='früher').join(' '))} wie ${oneOf('ich du er sie wir das die der ein eine im in am mit zu früher heute hier dort bei mein meine andere')} `,fix:w=>[w[0],'als',w[2]]},
 {id:'day',t:'Дни недели',why:'Дни недели и выходные — am: am Montag, am Wochenende.',eg:'Ich arbeite am Montag.',ru:'Я работаю в понедельник.',r:` (?:in|im) ${oneOf(days)}(?:vormittag|nachmittag|abend)? `,fix:w=>['am',w[1]]},
 {id:'clock',t:'Время',why:'Точное время — um: um 10 Uhr.',eg:'Wir treffen uns um zehn Uhr.',ru:'Мы встречаемся в десять часов.',r:` (?:am|im|an|in) (?:${numbers}) uhr `,fix:w=>['um',...w.slice(1)]},
 {id:'house',t:'nach Hause, zu Hause',why:'Куда — nach Hause, где — zu Hause.',eg:'Ich gehe jetzt nach Hause.',ru:'Я сейчас иду домой.',r:` (?:gehe|gehen|fahre|fahren) (?:ich |wir )?(?:dann |jetzt |heute |schnell )?zu hause${E_}`,fix:w=>[...w.slice(0,-2),'nach','Hause']},
 {id:'house2',as:'house',r:` (?:bin|sind|bleibe|bleiben|war) (?:ich |wir )?(?:heute |jetzt |gern |immer )?nach hause${E_}`,fix:w=>[...w.slice(0,-2),'zu','Hause']},
 {id:'to',t:'К людям — zu',why:'К людям — zu: zu meinen Eltern. Nach нужен для городов и стран.',eg:'Ich fahre zu meinen Eltern.',ru:'Я еду к родителям.',r:` (?:gehe|gehen|fahre|fahren|fährt|geht) (?:ich |wir |er |sie )?nach (?:meine|meinen|meiner|meinem|mein) `,fix:(w,l)=>[...w.slice(0,-2),'zu',['meine','mein'].includes(l.at(-1))?'meinen':w.at(-1)]},
 {id:'nach',t:'В страну — nach',why:'В страну или город без артикля — nach: nach Deutschland.',eg:'Ich möchte nach Deutschland umziehen.',ru:'Я хочу переехать в Германию.',r:` (?:möchte|möchten|will|wollen|muss|müssen|werde|werden|kann|können) (?:(?!${oneOf('und oder')} )[^ .,!?]+ ){0,5}(?:in|zu) ${oneOf(lands)} (?:fahren|umziehen|ziehen|gehen|fliegen)${E_}`,fix:w=>[...w.slice(0,-3),'nach',...w.slice(-2)]},
 {id:'from',t:'Откуда — aus',why:'Откуда родом — aus: ich komme aus Kasachstan.',eg:'Ich komme aus Kasachstan.',ru:'Я из Казахстана.',r:` (?:komme|kommen|kommt) (?:ich |wir |er |sie )?von (?:kasachstan|russland|kirgistan|usbekistan|deutschland) `,fix:w=>[...w.slice(0,-2),'aus',w.at(-1)]},
 {id:'week',t:'Как часто',why:'Как часто — pro Woche или in der Woche.',eg:'Ich mache zweimal pro Woche Sport.',ru:'Я занимаюсь спортом дважды в неделю.',r:' (?:[^ .,!?]*mal|stunden|tage) in (?:woche|monat|jahr|tag) ',fix:w=>[w[0],'pro',w[2]]},
 {id:'viele',t:'viele',why:'То, что можно посчитать, — viele: viele Leute, viele Kinder.',eg:'In der Stadt gibt es viele Leute.',ru:'В городе много людей.',r:` viel ${oneOf('leute kinder menschen freunde probleme sachen autos bücher wörter geschäfte')} `,fix:w=>['viele',w[1]]},
 {id:'viel',t:'viel',why:'То, что не считают, — viel: viel Zeit, viel Geld.',eg:'Ich habe heute viel Zeit.',ru:'У меня сегодня много времени.',r:`(?<!${oneOf('die das meine deine so')})(?<= )viele ${oneOf('geld zeit stress spaß wasser obst gemüse sport fleisch')} `,fix:w=>['viel',w[1]]},
 {id:'cold',t:'Мне холодно',why:'Ощущения говорят через mir: mir ist kalt, mir ist warm.',eg:'Mir ist kalt.',ru:'Мне холодно.',r:` ich bin (?:sehr |so )?(?:kalt|warm|heiß)${E_}`,fix:w=>['mir','ist',...w.slice(2)]},
 {id:'twice',t:'Лишнее bin',why:'Один глагол, а не два: ich arbeite, без bin.',eg:'Ich arbeite in einer Schule.',ru:'Я работаю в школе.',r:` ich bin ${oneOf('arbeite wohne lerne gehe mache habe komme lebe spreche finde denke fahre spiele')} `,fix:w=>[w[0],w[2]]},
 {id:'zu',t:'Лишнее zu',why:'После möchte, kann, muss, will частица zu не нужна.',eg:'Ich möchte heute nach Hause gehen.',ru:'Я хочу сегодня пойти домой.',r:` (?:ich|wir|man|er) (?:möchte|möchten|kann|können|muss|müssen|will|wollen|soll|sollen|darf|dürfen) (?:(?![^ ]+en )[^ .,!?]+ ){0,4}zu ${oneOf(manyDo)}${E_}`,fix:w=>[...w.slice(0,-2),w.at(-1)]},
 {id:'long',t:'Сколько времени — seit',why:'Действие ещё идёт — seit и дательный: seit zwei Jahren.',eg:'Ich lerne seit zwei Jahren Deutsch.',ru:'Я учу немецкий два года.',r:` ich (?:lerne|arbeite|wohne|lebe) (?:deutsch |hier |dort |schon ){0,2}(?:${numbers}) (?:jahre|monate)${E_}`,fix:w=>[...w.slice(0,-2),'seit',w.at(-2),w.at(-1)+'n']},
 {id:'meine',t:'mein или meine',why:'Слово женского рода — meine: meine Frau, meine Familie.',eg:'Meine Frau arbeitet im Krankenhaus.',ru:'Моя жена работает в больнице.',r:` mein ${oneOf(heads.fem)} `,fix:w=>[(w[0][0]==='M'?'M':'m')+'eine',w[1]]},
 {id:'mein',as:'meine',why:'Слово мужского рода — mein: mein Mann, mein Vater.',r:` meine ${oneOf(heads.masc)} `,fix:w=>[w[0].slice(0,-1),w[1]]},
 {id:'mit',t:'mit и дательный',why:'После mit всегда дательный: mit meiner Familie, mit meinem Mann, mit meinen Kindern.',eg:'Ich feiere mit meiner Familie.',ru:'Я праздную со своей семьёй.',
  r:` mit (?:mein ${oneOf(heads.masc+' '+heads.neuter)}|meine ${oneOf(heads.fem+' kinder kindern eltern freunde freunden kollegen')}) `,fix:(w,l)=>[w[0],l[1]==='mein'?'meinem':heads.fem.split(' ').includes(l[2])?'meiner':'meinen',{kinder:'Kindern',freunde:'Freunden'}[l[2]]||w[2]]},
 {id:'dem',t:'Транспорт — mit dem',why:'Транспорт — mit dem: mit dem Bus, mit dem Zug, mit dem Auto.',eg:'Ich fahre mit dem Bus.',ru:'Я еду на автобусе.',r:` mit (?:der|die|das) ${oneOf('bus zug auto fahrrad flugzeug taxi')} `,fix:w=>[w[0],'dem',w[2]]},
 {id:'das',t:'Слова с das',why:'Это слово среднего рода: das Problem, das Kind, das Auto.',eg:'Das Problem ist die Zeit.',ru:'Проблема — время.',r:`(?<!${oneOf('in mit an auf von')} )(?<= )(?:der|die) ${oneOf(heads.neuter)} `,fix:w=>[w[0][0]==='D'?'Das':'das',w[1]]},
 {id:'ein',t:'ein, а не eine',why:'Перед словом среднего рода — ein: ein Problem, ein Beispiel.',eg:'Das ist ein gutes Beispiel.',ru:'Это хороший пример.',r:` eine ${oneOf(heads.neuter)} `,fix:w=>[w[0].slice(0,-1),w[1]]},
 {id:'eine',t:'eine, а не ein',why:'Перед словом женского рода — eine: eine Idee, eine Frage.',eg:'Das ist eine gute Idee.',ru:'Это хорошая идея.',r:` ein ${oneOf('idee frage frau woche stadt wohnung familie möglichkeit meinung reise prüfung stunde')} `,fix:w=>[w[0]+'e',w[1]]}
];
const slipBy=Object.fromEntries(slips.map(s=>[s.id,s]));for(const s of slips)if(s.r)s.r=new RegExp(s.r,'g');
const openers=['deshalb','deswegen','darum','trotzdem','außerdem','dann','danach','später','heute','morgen','gestern','manchmal','vielleicht','zuerst','jetzt','leider','früher','abends','morgens','meiner meinung nach','in meinem land','in meinem heimatland','in meiner heimat','in meiner stadt','in kasachstan','in deutschland','in russland','bei uns',
 ...days.split(' ').map(d=>'am '+d),'im sommer','im winter','jeden tag','letzte woche','letztes jahr','nächste woche','nach der arbeit','nach der schule','in der stadt','auf dem dorf','zu hause'].map(x=>x.split(' '));
// The end of a clause that starts at i: the next stop or the next subject with its verb
function clauseEnd(l,i){let k=i;while(k<l.length&&!stops.has(l[k])&&!(k>i+1&&pron.has(l[k])&&l[k]!=='das'&&l[k]!=='sie'&&l[k]!=='ihr'&&(single.has(l[k+1])||many.has(l[k+1]))))k++;return k}
// Returns [{id, said, right, why, eg}], the most telling first
function slipsIn(text,most=9){
 const w=String(text||'').replace(/[;:]/g,',').replace(/[–—„“"«»()]/g,' ').replace(/([.,!?])/g,' $1 ').split(/\s+/).filter(Boolean),l=w.map(x=>x.toLowerCase()),out=[],taken=new Set();
 const show=a=>{const s=a.join(' ').replace(/ ([.,!?])/g,'$1');return s},startAt=i=>!i||/^[.!?]$/.test(l[i-1]);
 const add=(id,from,to,right)=>{for(let k=from;k<to;k++)if(taken.has(k))return;for(let k=from;k<to;k++)taken.add(k);const s=slipBy[id];
  if(startAt(from))right=[cap(right[0]),...right.slice(1)];
  out.push({id:s.as||id,said:show(w.slice(from,to)),right:show(right),why:s.why||slipBy[s.as].why,eg:s.eg||slipBy[s.as].eg,at:from})};
 // The subject that starts at i: how many words it takes
 const verb_=(x,more)=>single.has(x)||many.has(x)||more&&often.has(x),subject=(i,more)=>pron.has(l[i])&&verb_(l[i+1])?1:det.has(l[i])&&l[i+1]!=='bisschen'&&!stops.has(l[i+1])&&!single.has(l[i+1])&&verb_(l[i+2],more)?2:0;
 l.forEach((x,i)=>{
  if(['weil','dass','wenn','obwohl'].includes(x)||x==='als'&&['ich','wir','er','mein','meine'].includes(l[i+1])){
   const n=subject(i+1),v=i+1+n,verb=l[v],end=clauseEnd(l,v+1),rest=l.slice(v+1,end),tail=rest.at(-1);
   // «weil wir haben müssen»: these forms are also infinitives, then the clause ends with another verb
   if(n&&rest.length&&!(x==='als'&&!/^(war|waren|hatte|hatten|konnte|musste|wollte|bin)$/.test(verb))&&!(single.has(tail)&&(rest.length===1||!plain.has(verb)))&&!(many.has(verb)&&many.has(tail)))
    // The end of a long clause is a guess, so only its beginning is shown
    add('last',i,end,rest.length<9?verbLast(w.slice(i,end),v-i):[...w.slice(i,v),'…',low(w[v])])
  }
  const opener=openers.find(o=>o.every((y,k)=>l[i+k]===y));
  if(opener&&(startAt(i)||l[i-1]==='und'&&(i===1||startAt(i-1)||l[i-2]===','))){
   const s=i+opener.length,n=l[s]==='sie'||l[s]==='das'||l[s]==='ihr'?0:subject(s,1)||+(['kinder','alle','leute','viele'].includes(l[s])&&verb_(l[s+1],1));
   if(n)add('second',i,s+n+1,[...w.slice(i,s),low(w[s+n]),low(w[s]),...w.slice(s+1,s+n)])
  }
  // Wenn …, ich gehe …
  if(['wenn','als','weil','obwohl'].includes(x)&&startAt(i)){
   const c=l.indexOf(',',i),stop=l.findIndex((y,k)=>k>i&&/^[.!?]$/.test(y)),s=c+1;
   if(c>i+2&&(stop<0||c<stop)&&['ich','wir','er','man','es'].includes(l[s])&&verb_(l[s+1],l[s]==='wir')&&!/^wenn (du mich fragst|sie mich fragen|ich ehrlich bin)/.test(l.slice(i,c).join(' ')))
    add('after',c-1,s+2,[w[c-1],',',low(w[s+1]),low(w[s])])
  }
 });
 const s=' '+l.join(' ')+' ',place=k=>s.slice(0,k+1).split(' ').length-2;
 for(const rule of slips)if(rule.r)for(const m of s.matchAll(rule.r)){
  const lead=m[0].length-m[0].trimStart().length,from=place(m.index+lead-1),n=m[0].trim().split(' ').length;
  add(rule.id,from,from+n,rule.fix(w.slice(from,from+n),l.slice(from,from+n)))
 }
 return out.sort((a,b)=>a.at-b.at).slice(0,most)
}
