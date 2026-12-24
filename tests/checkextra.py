from playwright.sync_api import sync_playwright
from pathlib import Path
import tempfile,zipfile,json,os
with sync_playwright() as pw,tempfile.TemporaryDirectory() as tmp:
 z=zipfile.ZipFile('final/B1-Themen-Plus.apk')
 assert z.testzip()==None
 for n in z.namelist():
  if n.startswith('assets/www/'): z.extract(n,tmp)
 page=Path(tmp)/'assets/www/index.html'
 b=pw.chromium.launch(executable_path=str(Path('local/headless').absolute()) if Path('local/headless').exists() else None,args=['--no-sandbox','--disable-gpu','--autoplay-policy=no-user-gesture-required'])
 p=b.new_page(viewport={'width':360,'height':763},has_touch=True,is_mobile=True)
 errors=[]
 p.on('pageerror',lambda e: errors.append(str(e)))
 p.set_default_timeout(2200)
 p.goto(page.as_uri())
 ev=p.evaluate
 ev('st.auto=false;start("first")')
 for i in range(5):
  ev("openBuilder();piece(3)")
  assert ev('run.pieces')==0
  l=ev('phrase()[0].length')
  if i==0:
   p.wait_for_timeout(340);p.screenshot(path='build/puzzle.png')
  for j in range(l):ev('piece('+str(j)+')')
  assert ev('run.pieces')==l
  ev("closeBuilder();spoke();proceed(1)")
 print('5 interactive phrases OK')
 print(ev("""()=>{let states=[];for(let s of scenes){for(let i=0;i<s.cards.length;i++){single(s.id,i);moreHint();moreHint();moreHint();typeAnswer();$('answer').value='Das ist ein Test.';submit();proceed(0);if(mode!=='result')throw Error('Missing');states.push(s.id+i);}}return states.length}"""))
 ev("go('exam');prepare();tempPrep.end=Date.now()-1")
 p.wait_for_timeout(400)
 assert ev("mode")=='active'
 ev('run.end=Date.now()-100')
 p.wait_for_timeout(400)
 assert ev('mode')=='result'
 print('Both timers ok.')
 ev("go('home');window.Voice={listen(){},hush(){},begin(id){voiceEvent(id,'denied','')},clear(){},stop(){}};start('family');beginVoice();")
 assert ev("voiceState")=='idle' and ev("run.error").startswith("Нет доступа")
 print('Permission denial ok.')
 print('Errors',errors)
 assert not errors
 b.close()
