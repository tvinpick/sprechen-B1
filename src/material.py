"""Additional German recordings are generated at build time only."""
from itertools import combinations
def enrich(lessons,extras,add):
    by_id={s['id']:s for s in lessons}
    def variant(topic,idx,key,de,ru,eg,tr,why):
        by_id[topic]['steps'][idx]['variants'][key]=[de,ru,eg,tr,why]
        add(de);add(eg)
    checks={}
    def ask(key,de,ru):
        checks[key]=[de,ru];add(de)
    for k,de,ru in [
        ('day','An welchem Tag hast du Zeit?','В какой день ты свободен?'),
        ('busy','Dann nehmen wir einen anderen Tag. Wann passt es dir?','Тогда выберем другой день. Когда тебе удобно?'),
        ('transport','Was schlägst du vor? Den Zug, das Auto oder den Bus?','Что предлагаешь? Поезд, машину или автобус?'),
        ('route','Wie möchtest du stattdessen fahren?','А как ты хотел бы поехать вместо этого?'),
        ('place','Wo treffen wir uns genau?','Где именно встретимся?'),
        ('price','Wie viel möchtest du insgesamt ausgeben?','Сколько всего ты хочешь потратить?'),
        ('over','Verstehe. Wie viel wäre für dich in Ordnung?','Понимаю. Какая сумма тебе подойдёт?'),
        ('spot','Was passt besser, der Park oder der See?','Что больше подходит, парк или озеро?'),
        ('item','Was möchtest du ihr schenken?','Что бы ты хотел ей подарить?'),
        ('stuff','Meinst du Kartons oder Werkzeug?','Ты имеешь в виду коробки или инструменты?'),
        ('when','Wann kannst du mir helfen?','Когда ты можешь помочь?'),
        ('food','Was bringst du selbst mit?','Что ты сам принесёшь?'),
        ('buy','Wer kann das Geschenk besorgen?','Кто сможет купить подарок?'),
        ('other','Das habe ich nicht ganz verstanden. Sag es bitte anders.','Я не совсем понял. Скажи, пожалуйста, по-другому.'),
        ('formal','Entschuldigung, könnten Sie das bitte anders formulieren?','Извините, не могли бы вы сказать это иначе?'),
    ]:ask(k,de,ru)
    days=[('mon','Montag','понедельник'),('tue','Dienstag','вторник'),('wed','Mittwoch','среду'),('thu','Donnerstag','четверг'),('fri','Freitag','пятницу'),('sat','Samstag','субботу'),('sun','Sonntag','воскресенье')]
    for (a,ad,ar),(b,bd,br) in combinations(days,2):
        ask(a+'_'+b,'Meinst du '+ad+' oder '+bd+'?','Ты имеешь в виду '+ar+' или '+br+'?')
    endings={}
    def say(k,de):
        endings[k]=de;add(de)
    for k,d,r in days:say('day.'+k,'Also, wir fahren am '+d+'.')
    for k,d in {
        'transport.train':'Wir nehmen den Zug.', 'transport.bus':'Wir fahren mit dem Bus.', 'transport.car':'Wir fahren mit dem Auto.',
        'place.market':'Wir treffen uns am Markt.', 'place.station':'Wir treffen uns am Bahnhof.', 'place.cafe':'Wir treffen uns im Café.',
        'place.busstop':'Wir treffen uns am Busbahnhof.', 'item.book':'Also, wir schenken Lena ein Buch.',
        'item.coupon':'Wir schenken Lena einen Gutschein.', 'price.small':'Wir geben zwanzig Euro aus.', 'price.big':'Wir geben dreißig Euro aus.',
        'buy.mine':'Du kaufst das Geschenk.', 'buy.both':'Wir kaufen das Geschenk zusammen.',
        'when.am':'Du hilfst mir am Vormittag.', 'when.pm':'Du hilfst mir am Nachmittag.',
        'stuff.boxes':'Du hast noch Kartons.', 'stuff.tools':'Du hast Werkzeug.',
        'food.meal':'Du bringst etwas zu essen mit.', 'food.drink':'Du bringst Getränke mit.',
        'rain.inside':'Wir essen bei mir.', 'rain.later':'Wir verschieben das Picknick.'
    }.items():say(k,d)
    for i in range(24):
        name=['null','ein','zwei','drei','vier','fünf','sechs','sieben','acht','neun','zehn','elf','zwölf','dreizehn','vierzehn','fünfzehn','sechzehn','siebzehn','achtzehn','neunzehn','zwanzig','einundzwanzig','zweiundzwanzig','dreiundzwanzig'][i]
        say('time.%02d:00'%i,'Wir treffen uns um '+name+' Uhr.')
    for k,d in [('07:45','Viertel vor acht'),('09:30','halb zehn'),('15:30','halb vier'),('16:30','halb fünf')]:
        say('time.'+k,'Wir treffen uns um '+d+'.')
    for k,de,ru in [('train','den Zug','поезд'),('car','das Auto','машину'),('bus','den Bus','автобус')]:
        variant('trip',1,'had_'+k,'Du hast schon ein Verkehrsmittel vorgeschlagen. Nehmen wir also '+de+'?',
            'Ты уже предложил транспорт. Значит, выбираем '+ru+'?',
            'Ja, genau. Das ist für mich am einfachsten.','Да, именно. Для меня это проще всего.',
            'Макс запомнил первое предложение. Можно его подтвердить или назвать другой транспорт.')
    variant('trip',2,'late','Auf der Strecke gibt es eine Baustelle. Wie kommen wir trotzdem nach Bamberg?',
        'На пути дорожные работы. Как мы всё же доберёмся до Бамберга?',
        'Wir könnten einen anderen Bus nehmen.','Мы могли бы сесть на другой автобус.',
        'Предложи запасной вариант. Könnten делает предложение мягче.')
    variant('trip',3,'timed','Gut. Wo genau wollen wir uns treffen?',
        'Хорошо. Где именно встретимся?', 'Wie wäre es vor dem Bahnhof?', 'Как насчёт встречи перед вокзалом?',
        'Время уже обсуждали. Теперь назови место. На вопрос wo после vor здесь нужен дательный падеж.')
    variant('gift',2,'amount','Gut, dann schauen wir, was wir dafür bekommen. Wer kauft das Geschenk?',
        'Хорошо, посмотрим, что можно купить за эти деньги. Кто купит подарок?',
        'Ich kann das Geschenk morgen besorgen.', 'Я могу купить подарок завтра.',
        'Ты предложил свою сумму. Теперь договоритесь, кто пойдёт за подарком.')
    for key,rows in {
     'pgerman':[
        ('pair','Welche Vorteile hat es, gemeinsam Deutsch zu lernen?','В чём плюсы совместного изучения немецкого?',
         'Wir können uns gegenseitig helfen und sofort neue Wörter ausprobieren.','Мы можем помогать друг другу и сразу пробовать новые слова.',
         'Назови конкретную пользу. Gegenseitig означает «друг другу».'),
        ('app','Welche Übung am Handy hilft Ihnen beim Sprechen besonders?','Какое упражнение на телефоне особенно помогает вам говорить?',
         'Ich nehme meine Stimme auf und vergleiche sie mit einem Beispiel.','Я записываю свой голос и сравниваю его с примером.',
         'Назови действие. У aufnehmen часть auf уходит в конец первой части фразы.'),
        ('time','Wie finden Sie im Alltag Zeit zum Lernen?','Как вы находите время на учёбу в повседневной жизни?',
         'Ich übe jeden Abend zehn Minuten, bevor ich ins Bett gehe.','Я занимаюсь каждый вечер десять минут перед сном.',
         'Уточни, как часто и как долго. После bevor глагол gehe стоит в конце.')],
     'ptraffic':[
        ('bike','Wie könnte Ihre Stadt das Radfahren sicherer machen?','Как в вашем городе можно сделать поездки на велосипеде безопаснее?',
         'Die Stadt könnte mehr Radwege bauen.','Город мог бы построить больше велодорожек.',
         'С könnte ты предлагаешь решение. Действие bauen стоит в конце.'),
        ('bus','Was müsste sich ändern, damit mehr Menschen den Bus nehmen?','Что нужно изменить, чтобы больше людей ездили на автобусе?',
         'Die Busse sollten abends häufiger fahren.','Вечером автобусы должны ходить чаще.',
         'Назови одно изменение. Häufiger значит «чаще».')],
     'pnet':[
        ('return','Was machen Sie, wenn ein Paket beschädigt ankommt?','Что вы делаете, если посылка приходит повреждённой?',
         'Ich mache ein Foto und schreibe dem Verkäufer.','Я делаю фото и пишу продавцу.',
         'Перечисли действия по порядку. Schreiben отвечает на вопрос «кому?».'),
        ('money','Wie vergleichen Sie die Preise im Internet?','Как вы сравниваете цены в интернете?',
         'Ich prüfe auch, wie viel der Versand kostet.','Я проверяю ещё и стоимость доставки.',
         'Добавь деталь. В косвенном вопросе kostet уходит в конец.')],
     'poffice':[
        ('family','Wie organisieren Sie die Arbeit, wenn Ihre Familie zu Hause ist?','Как вы организуете работу, когда семья дома?',
         'Wir vereinbaren feste Zeiten, in denen ich Ruhe brauche.','Мы договариваемся о времени, когда мне нужна тишина.',
         'Опиши правило, которое все понимают. In denen относится к нескольким промежуткам времени.'),
        ('team','Wie bleiben Sie im Homeoffice mit Ihrem Team in Kontakt?','Как вы поддерживаете связь с командой при работе из дома?',
         'Wir telefonieren jeden Morgen kurz miteinander.','Мы каждое утро ненадолго созваниваемся.',
         'Назови способ и частоту. Miteinander значит «друг с другом».')],
     'psports':[
        ('friends','Was machen Sie, wenn Ihre Freunde keine Zeit für Sport haben?','Что вы делаете, когда у друзей нет времени на спорт?',
         'Dann gehe ich allein laufen.','Тогда я иду бегать один.',
         'После dann поставь глагол gehe, затем ich.'),
        ('health','Wie bleiben Sie motiviert, wenn Sie müde sind?','Как вы сохраняете мотивацию, когда устали?',
         'Ich gehe wenigstens kurz spazieren, weil mir Bewegung guttut.','Я хотя бы недолго гуляю, потому что движение мне полезно.',
         'Слово wenigstens значит «хотя бы». Объясни причину через weil.')]
    }.items():
        for row in rows:variant('more_'+key,1,*row)
    profile=dict(id='micro',title='Проверка голоса',formal=False,steps=[])
    samples=[('Montag','понедельник'),('Sonntag','воскресенье'),('Samstag','суббота'),('Zug','поезд'),
        ('Bus','автобус'),('Auto','машина'),('Bahnhof','вокзал'),('Markt','рынок')]
    for de,ru in samples+samples:
        prompt=de+'.'
        add(prompt)
        profile['steps'].append(dict(slot='mic',variants={'base':[prompt,'Повтори слово «'+de+'» ('+ru+').',prompt,ru,'Говори в привычном темпе и с того же расстояния, что и во время урока.']}))
    return checks,endings,profile
