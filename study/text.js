// Shared by the page and by study/speech.js, so every sentence on screen has the same id as its recording.
const moves={
 talk:[
  ['Начни разговор','Назови тему, скажи своё мнение и спроси партнёра.',['Unser Thema ist …','Ich finde, dass …','Was meinen Sie?'],'speech-balloon'],
  ['Ответь и объясни','Согласись или возрази. Назови причину.',['Das sehe ich auch so, weil …','Das sehe ich etwas anders, denn …'],'thumbs-up'],
  ['Расскажи случай','Где, когда и что произошло.',['Letztes Jahr habe ich …','Bei uns war das so: …'],'open-book'],
  ['Спроси о рассказе','Повтори одно слово партнёра и спроси о нём.',['Sie haben von … erzählt.','Wirklich? Und was war dann?'],'red-question-mark'],
  ['Ответь и спроси о родине','Ответь коротко, потом задай вопрос.',['Am Ende hat …','Wie ist das in Ihrem Heimatland?'],'world-map'],
  ['Расскажи, как у вас','Сравни раньше и сейчас или город и село.',['Bei uns ist es üblich, dass …','Früher …, aber heute …'],'house'],
  ['Назови минус','Даже если вы согласны, найди слабое место.',['Ein Nachteil ist aber, dass …','Ich sehe noch ein Problem: …'],'minus'],
  ['Предложи решение','Скажи, что можно сделать.',['Das stimmt, aber man könnte …','Vielleicht wäre es besser, wenn …'],'light-bulb'],
  ['Сделай общий вывод','Собери мысли обоих в одну фразу.',['Dann sind wir uns einig: …','Wir finden also beide, dass …'],'handshake'],
  ['Подтверди и закончи','Добавь последнюю мысль.',['Ja, genau. Am wichtigsten ist, dass …','Das war ein interessantes Gespräch.'],'check-mark-button']],
 plan:[
  ['Предложи день','Назови, что вы планируете, и день.',['Wir sollen zusammen … planen.','Wie wäre es am …?'],'calendar'],
  ['Предложи другой день','Объясни, почему не можешь.',['Da kann ich leider nicht, weil …','Passt dir auch …?'],'counterclockwise-arrows-button'],
  ['Предложи место','Согласись на день и назови место.',['Ja, das passt mir gut.','Wollen wir uns … treffen?'],'round-pushpin'],
  ['Оцени идею','Назови плюс и задай вопрос.',['Gute Idee, dort ist es …','Aber wie kommen wir dorthin?'],'thinking-face'],
  ['Реши, как ехать','Предложи транспорт и причину.',['Am besten fahren wir mit …, weil …','Ist das für dich in Ordnung?'],'bus'],
  ['Раздели задачи','Одну возьми себе, одну дай партнёру.',['Ich kümmere mich um …','Könntest du bitte …?'],'raising-hands'],
  ['Спроси о деньгах','Согласись на задачу и обсуди цену.',['Klar, das mache ich.','Wie viel wollen wir ausgeben?'],'euro-banknote'],
  ['Назови запасной план','Что делать, если что-то пойдёт не так.',['Und was machen wir, wenn …?','Dann könnten wir …'],'umbrella-with-rain-drops'],
  ['Подведи итог','День, время, место, кто что делает.',['Also, wir treffen uns am … um …','Du …, und ich …'],'memo'],
  ['Подтверди и попрощайся','Проверь, всё ли обсудили.',['Haben wir alles?','Super, dann bis …!'],'waving-hand']]};
const checks={
 plan:[['Предложи','Ich schlage vor, dass …',/schlage|vorschlag|wie wäre|wollen wir|können wir|könnten wir|lass uns|sollen wir|möchtest du|was hältst du|wir könnten|ich bin für|am besten/],['Оцени идею партнёра','Gute Idee! Das passt mir gut.',/gute idee|schöne idee|passt|klingt gut|einverstanden|finde ich (gut|super|toll)|super|gern|in ordnung|du hast recht/],['Возрази и дай замену','Das ist schwierig. Wie wäre es mit …?',/schwierig|leider|lieber|nicht so gut|geht nicht|kann ich nicht|zu (teuer|spät|früh|weit|viel)|\baber\b|stattdessen/],['Раздели задачи','Ich kümmere mich um … Und du?',/kümmer|ich (bringe|kaufe|mache|backe|reserviere|besorge|frage|koche|schreibe|organisiere|rufe)|könntest du|kannst du|besorg/],['Подведи итог','Also, wir treffen uns am …',/\balso\b|zusammenfass|wir treffen uns|so machen wir|haben wir alles|dann (bis|machen|treffen)|abgemacht|alles klar/]],
 talk:[['Назови тему','Heute spreche ich über …',/spreche|vortrag|präsentation|thema|geht es um/],['Расскажи случай из жизни','Letzte Woche habe ich …',/letzte|früher|als ich|\bvor\b.{2,20}(jahr|woche|monat|tag)|\b(war|hatte|musste|konnte|wollte)\b|erfahrung|einmal|\b(habe|bin)\b.*\bge[a-z]+(t|en)\b/],['Расскажи о своей стране','In meinem Heimatland …',/heimat|bei uns|in meinem land|kasachstan|russland|ukraine/],['Назови плюс и минус','Ein Vorteil ist, dass …',/vorteil|nachteil|einerseits|andererseits|positiv|negativ|gut daran|schlecht daran/],['Поблагодари','Vielen Dank fürs Zuhören!',/dank|zuhören|aufmerksamkeit/]],
 fb:[['Похвали деталь','Mir hat gefallen, dass …',/gefallen|gefällt|interessant|spannend|gut gemacht|danke für|beispiel|geschichte|vorschlag|vergleich|idee|sie haben (über|von)|(finde|fand) ich/],['Задай вопрос','Eine Frage habe ich noch: …',/frage|haben sie|sind sie|würden sie|können sie|finden sie|machen sie|glauben sie|\b(hat|haben|ist|sind|gefällt) (ihr|ihnen|das|die)|\b(was|wie|warum|wann|wo|welche[rs]?)\b/],['Ответь на вопрос о своём докладе','Ja, denn …',/\b(denn|weil|nein|ja)\b/]],
 self:[['Имя и город','Ich heiße … und wohne in …',/heisse|mein name|wohne|komme aus|ich bin/],['Работа','Von Beruf bin ich …',/beruf|arbeit|lerne|studier|ausbildung|haushalt/],['Вопрос партнёру','Und wie ist das bei Ihnen?',/und (sie|ihnen|du|dir)\b|bei ihnen|woher|was machen sie|haben sie/]],
 photo:[['Где это и кто там','Auf dem Bild sehe ich …',/bild|foto|ich sehe|vordergrund|hintergrund|links|rechts|vorne/],['Предположение','Ich vermute, dass …',/vermute|vielleicht|wahrscheinlich|glaube|denke|könnte|sieht .*aus/],['Свой опыт','Das kenne ich auch.',/kenne|ich auch|bei mir|letzte|früher|als ich|\bmir\b|erfahrung|\b(war|hatte|musste)\b/],['Как в твоей стране','In meinem Heimatland …',/heimat|bei uns|in meinem land|kasachstan|russland|ukraine/]],
 discuss:[['Перескажи свой текст','In meinem Text geht es um …',/text|geht es um|meint|sagt|findet|erzählt/],['Скажи своё мнение','Ich sehe das anders, weil …',/finde|meinung|denke|glaube|sehe (ich )?das|ich würde|würde ich|lieber|gefällt mir|mir gefällt|gebe .*recht/],['Приведи пример','Zum Beispiel …',/beispiel|letzte|bei mir|einmal|früher|als ich|\b(war|hatte|musste)\b/],['Спроси партнёра','Wie sehen Sie das?',/und (sie|ihnen|du|dir)\b|wie sehen sie|was (meinen|denken|sagen) sie|bei ihnen|finden sie|sind wir uns einig|wäre das/]]};
// What to do in a task, shown as pictures
const flows={
 prep:[['memo','Пиши слова'],['light-bulb','Одна мысль'],['person-standing','Один пример']],
 plan:[['calendar','Когда'],['round-pushpin','Где'],['raising-hands','Кто что делает'],['check-mark-button','Итог']],
 talk:[['microphone','Тема'],['person-standing','Мой опыт'],['world-map','Моя страна'],['balance-scale','Плюс и минус'],['clapping-hands','Спасибо']],
 fb:[['thumbs-up','Похвали'],['red-question-mark','Спроси'],['speech-balloon','Ответь']],
 self:[['waving-hand','Имя'],['house','Город'],['office-worker','Работа'],['red-question-mark','Спроси']],
 photo:[['eyes','Что видно'],['thinking-face','Догадка'],['person-standing','Мой опыт'],['world-map','Моя страна']],
 discuss:[['open-book','Мой текст'],['speech-balloon','Моё мнение'],['person-standing','Пример'],['red-question-mark','Спроси']]};
const meEnd=['Und Sie? Woher kommen Sie?','А вы? Откуда вы?'];
const praise=t=>t.fb?.[1]||'Mir hat Ihr Vortrag gefallen, besonders das Beispiel aus Ihrem Alltag. Eine Frage habe ich noch: '+t.a[0][4];
const praiseRu=t=>t.fb?.[2]||'Мне понравился ваш доклад, особенно пример из жизни. У меня ещё есть вопрос: '+t.a[0][5];
function sentences(s){
 return String(s||'').split(/(?<=[^\d][.!?]["“»]?)\s+(?=["„«]?[A-ZÄÖÜ])|(?<=…)\s+(?=(?:Dann|Zum Schluss|Heute|Andererseits|Und du)\b)| \/ |(?<=\?) – /).filter(Boolean)
}
// What the voice says: no dots for missing words, no list signs
function voiced(s){return s.replace(/ · /g,', ').replace(/[«»]/g,'').replace(/\s*…\s*([?!.:])/g,'$1').replace(/^[\s…,]+/,'').replace(/[\s…,:–]+$/,'').replace(/\s*…,?\s*/g,', ').trim()}
// Recordings of the second voice have their own ids
function clip(s,who=''){let h=2166136261;for(const c of new TextEncoder().encode((who&&who+':')+voiced(s))){h^=c;h=Math.imul(h,16777619)}return (h>>>0).toString(16).padStart(8,'0')}
// «Title · Anna — «text»» in discussions
function twoTexts(t){const m=/^(.*?) · (.*?) — «(.*)»$/s.exec(t.de);return m?{title:m[1],name:m[2],text:m[3]}:null}
function allGerman(){
 const out=[];
 for(const t of themes){
  const x=twoTexts(t);out.push(t.q,...(x?[x.title,x.text]:t.type==='guide'?[]:[t.de]));
  for(const v of [...t.c,...t.a])out.push(v[1],v[4],v[6]);
  for(const p of t.path||[])out.push(p[1]);
  for(const e of t.easy||[])out.push(e[0],e[2]);
  for(const v of t.slides)out.push(v[1]);
  if(t.type==='talk')out.push(praise(t));
  if(t.better)out.push(t.better[1])
 }
 for(const p of phrases)out.push(p[2],(p[5]||'').split('~')[0]);
 for(const b of better)out.push(b[1]);
 for(const e of Object.values(xp.exams))for(const x of e.say)out.push(x[1]);
 for(const x of xp.phrases)out.push(x[1]);
 for(const x of [...xp.level,...xp.grammar])out.push(x[2]);
 for(const x of xp.call)out.push(x[1]);
 for(const m of training.me)out.push(...m[3].map(x=>x[0]));
 for(const x of training.follow)out.push(x[0],x[2]);
 for(const g of training.sound)out.push(g[2],...g[4].flatMap(x=>[x[0],x[2]]));
 for(const h of training.hard)out.push(...h[5].map(x=>x[3]));
 out.push(meEnd[0],...slips.map(s=>s.eg),...model.flatMap(m=>m[4]).filter(x=>x[0]==='t').map(x=>x[1]));
 for(const m of Object.values(moves).flat())out.push(...m[2]);
 for(const c of Object.values(checks).flat())out.push(c[1]);
 out.push(...Object.values(replies.sie).flat().map(x=>x[0]));
 out.push(...words.map(w=>w[0]),...bank.flatMap(g=>g[2]).map(x=>x[0]),...vocab.flatMap(g=>g[2]).flatMap(w=>[w[0],w[2]]));
 return out.filter(Boolean)
}

// Pictures for a sentence: up to three, things before actions, actions before feelings
const pictureRules=rules.map(([k,words,p])=>[k,new RegExp('(?<![A-Za-zÄÖÜäöüß])(?:'+words.replace(/\\b/g,'(?![A-Za-zÄÖÜäöüß])')+')'),p]);
function picturesOf(text,spare){
 const hits=[];
 for(const [k,r,p] of pictureRules){const m=r.exec(text);if(m&&!hits.some(x=>x.k===k))hits.push({k,p,at:m.index})}
 const good=hits.filter(x=>x.p<3);
 const use=(good.length?good:hits).sort((a,b)=>a.p-b.p||a.at-b.at).slice(0,3).sort((a,b)=>a.at-b.at).map(x=>x.k);
 return use.length||!spare?use:[/\?$/.test(text)?'red-question-mark':spare]
}
// Russian translation of the same sentence, or of the whole text if the sentences do not match
function russian(de,ru){
 const a=sentences(de),b=String(ru||'').split(/(?<=[.!?…]["“»]?)\s+(?=["„«–]?[А-ЯЁA-Z])/);
 return a.length===b.length?b:a.map((_,i)=>i?'':ru)
}
