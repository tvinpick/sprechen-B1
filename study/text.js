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
 plan:[['Предложи','Ich schlage vor, dass …'],['Оцени идею партнёра','Gute Idee! Das passt mir gut.'],['Возрази и дай замену','Das ist schwierig. Wie wäre es mit …?'],['Раздели задачи','Ich kümmere mich um … Und du?'],['Подведи итог','Also, wir treffen uns am …']],
 talk:[['Назови тему','Heute spreche ich über …'],['Расскажи случай из жизни','Letzte Woche habe ich …'],['Расскажи о своей стране','In meinem Heimatland …'],['Назови плюс и минус','Ein Vorteil ist, dass …'],['Поблагодари','Vielen Dank fürs Zuhören!']],
 fb:[['Похвали деталь','Mir hat gefallen, dass …'],['Задай вопрос','Eine Frage habe ich noch: …'],['Ответь на вопрос о своём докладе','Ja, denn …']],
 self:[['Имя и город','Ich heiße … und wohne in …'],['Работа','Von Beruf bin ich …'],['Вопрос партнёру','Und wie ist das bei Ihnen?']],
 photo:[['Где это и кто там','Auf dem Bild sehe ich …'],['Предположение','Ich vermute, dass …'],['Свой опыт','Das kenne ich auch.'],['Как в твоей стране','In meinem Heimatland …']],
 discuss:[['Перескажи свой текст','In meinem Text geht es um …'],['Скажи своё мнение','Ich sehe das anders, weil …'],['Приведи пример','Zum Beispiel …'],['Спроси партнёра','Wie sehen Sie das?']]};
// What to do in a task, shown as pictures
const flows={
 prep:[['memo','Пиши слова'],['light-bulb','Одна мысль'],['person-standing','Один пример']],
 plan:[['calendar','Когда'],['round-pushpin','Где'],['raising-hands','Кто что делает'],['check-mark-button','Итог']],
 talk:[['microphone','Тема'],['person-standing','Мой опыт'],['world-map','Моя страна'],['balance-scale','Плюс и минус'],['clapping-hands','Спасибо']],
 fb:[['thumbs-up','Похвали'],['red-question-mark','Спроси'],['speech-balloon','Ответь']],
 self:[['waving-hand','Имя'],['house','Город'],['office-worker','Работа'],['red-question-mark','Спроси']],
 photo:[['eyes','Что видно'],['thinking-face','Догадка'],['person-standing','Мой опыт'],['world-map','Моя страна']],
 discuss:[['open-book','Мой текст'],['speech-balloon','Моё мнение'],['person-standing','Пример'],['red-question-mark','Спроси']]};
const praise=t=>t.fb?.[1]||'Mir hat Ihr Vortrag gefallen, besonders das Beispiel aus Ihrem Alltag. Eine Frage habe ich noch: '+t.a[0][4];
const praiseRu=t=>t.fb?.[2]||'Мне понравился ваш доклад, особенно пример из жизни. У меня ещё есть вопрос: '+t.a[0][5];
function sentences(s){
 return String(s||'').split(/(?<=[^\d][.!?]["“»]?)\s+(?=["„«]?[A-ZÄÖÜ])|(?<=…)\s+(?=(?:Dann|Zum Schluss|Heute|Andererseits|Und du)\b)| \/ |(?<=\?) – /).filter(Boolean)
}
// What the voice says: no dots for missing words, no list signs
function voiced(s){return s.replace(/ · /g,', ').replace(/[«»]/g,'').replace(/\s*…\s*([?!.:])/g,'$1').replace(/^[\s…,]+/,'').replace(/[\s…,:–]+$/,'').replace(/\s*…,?\s*/g,', ').trim()}
function clip(s){let h=2166136261;for(const c of new TextEncoder().encode(voiced(s))){h^=c;h=Math.imul(h,16777619)}return (h>>>0).toString(16).padStart(8,'0')}
// «Title · Anna — «text»» in discussions
function twoTexts(t){const m=/^(.*?) · (.*?) — «(.*)»$/s.exec(t.de);return m?{title:m[1],name:m[2],text:m[3]}:null}
function allGerman(){
 const out=[];
 for(const t of themes){
  const x=twoTexts(t);out.push(t.q,...(x?[x.title,x.text]:t.type==='guide'?[]:[t.de]));
  for(const v of [...t.c,...t.a])out.push(v[1],v[4],v[6]);
  for(const p of t.path||[])out.push(p[1]);
  for(const v of t.slides)out.push(v[1]);
  if(t.type==='talk')out.push(praise(t));
  if(t.better)out.push(t.better[1])
 }
 for(const p of phrases)out.push(p[2],(p[5]||'').split('~')[0]);
 for(const b of better)out.push(b[1]);
 for(const m of Object.values(moves).flat())out.push(...m[2]);
 for(const c of Object.values(checks).flat())out.push(c[1]);
 return out.filter(Boolean)
}

// Pictures for a sentence: up to three, things before actions, actions before feelings
const pictureRules=rules.map(([k,words,p])=>[k,new RegExp('(?<![A-Za-zÄÖÜäöüß])(?:'+words.replace(/\\b/g,'(?![A-Za-zÄÖÜäöüß])')+')'),p]);
function picturesOf(text,spare){
 const hits=[];
 for(const [k,r,p] of pictureRules){const m=r.exec(text);if(m&&!hits.some(x=>x.k===k))hits.push({k,p,at:m.index})}
 const good=hits.filter(x=>x.p<3);
 const use=(good.length?good:hits).sort((a,b)=>a.p-b.p||a.at-b.at).slice(0,3).sort((a,b)=>a.at-b.at).map(x=>x.k);
 return use.length||!spare?use:[spare]
}
// Russian translation of the same sentence, or of the whole text if the sentences do not match
function russian(de,ru){
 const a=sentences(de),b=String(ru||'').split(/(?<=[.!?…]["“»]?)\s+(?=["„«–]?[А-ЯЁA-Z])/);
 return a.length===b.length?b:a.map((_,i)=>i?'':ru)
}
