from pathlib import Path
import json
def compile_duo(courses,add,vo):
 root=Path(__file__).parent
 lessons=[]
 extras={'example':'Zum Beispiel.', 'again':'Noch einmal, bitte.', 'close':'Danke für das Gespräch. Bis bald!', 'finish':'Vielen Dank für Ihre Antworten. Damit sind wir am Ende.', 'clarify':'An welchem Tag hast du Zeit? Nenne bitte einen Wochentag.', 'transport':'Möchtest du mit dem Bus, mit dem Zug oder mit dem Auto fahren?', 'repeat':'Entschuldigung, das habe ich nicht verstanden. Noch einmal, bitte.'}
 for row in (root/'duo.txt').read_text().splitlines():
  if not row.strip():continue
  name,*rest=row.split('|')
  if name.startswith('@'):
   title,group,task=rest;sc=dict(id=name[1:],title=title,group=group,task=task,formal=group!='Общий план',steps=[])
   lessons.append(sc)
  else:
   if not name.startswith('+'):
    assert len(rest)==5,(name,rest)
    step=dict(slot=name,variants={});sc['steps'].append(step)
    v='base'
   else:
    v=name[1:]
    if len(rest)==2:rest+=step['variants']['base'][2:]
   assert len(rest)==5,(name,rest)
   step['variants'][v]=rest
   for k in [rest[0],rest[2]]:add(k)
 for s in sorted(courses,key=lambda v:['first','pgerman','ptraffic'].index(v['id']) if v['id'] in ['first','pgerman','ptraffic'] else 10):
  if s['kind'] not in ['talk','guide','life','rescue','feedback','meet','self']:continue
  group={'talk':'Презентация','guide':'Пять шагов','life':'Жизнь и переезд','rescue':'Если растерялся','feedback':'Отзыв и вопрос','meet':'Знакомство','self':'О себе'}[s['kind']]
  steps=[]
  for i,c in enumerate(s['cards']):
   slot='long' if i==0 and s['kind']=='talk' else '-'
   steps.append(dict(slot=slot,variants={'base':[c['q'],c['ru'],c['ex'],c['tr'],c['why'] or c['idea']]}))
  lessons.append(dict(id='more_'+s['id'],title=s['title'],group=group,task=s['goal'],formal=s['kind'] not in ['meet','feedback'],steps=steps))
 from material import enrich
 checks,endings,profile=enrich(lessons,extras,add)
 for a in extras.values():add(a)
 (root/'www'/'duo.json').write_text(json.dumps(dict(list=lessons,extra=extras,audio=vo,checks=checks,endings=endings,profile=profile),ensure_ascii=False))
 print('Topics',len(lessons),'questions',sum(len(q['variants']) for sc in lessons for q in sc['steps']),flush=True)

