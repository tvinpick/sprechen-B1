"""Runs the APK on an Android emulator: starts it, plays a recording, speaks into the microphone and reads the result.
Needs adb with a running emulator, build/emulator.apk and pip install websocket-client."""
from pathlib import Path
import json,re,subprocess,sys,time,urllib.request
import websocket
app='de.sprechzeit.b1.praxis';out=Path('build/screens');out.mkdir(parents=True,exist_ok=True)
def sh(*a,check=True):return subprocess.run(['adb',*a],capture_output=True,text=True,check=check).stdout
def shot(name):(out/(name+'.png')).write_bytes(subprocess.run(['adb','exec-out','screencap','-p'],capture_output=True,check=True).stdout)
def crash():
    log=sh('logcat','-d','-s','AndroidRuntime:E','NemeckijB1:*','*:F')
    print(log[-3000:]);return 'FATAL EXCEPTION' in log
sh('install','-r','build/emulator.apk');sh('logcat','-c')
print(sh('shell','am','start','-W','-n',app+'/.BookActivity'))
for _ in range(60):
    names=[l.split('@')[1].strip() for l in sh('shell','cat','/proc/net/unix').splitlines() if 'webview_devtools_remote' in l]
    if names:break
    time.sleep(2)
else:crash();sys.exit('No page')
sh('forward','tcp:9333','localabstract:'+names[0]);time.sleep(4)
page=next(x for x in json.load(urllib.request.urlopen('http://localhost:9333/json')) if x['type']=='page')
ws=websocket.create_connection(page['webSocketDebuggerUrl'],timeout=120,suppress_origin=True);n=0
def js(code):
    global n;n+=1
    ws.send(json.dumps({'id':n,'method':'Runtime.evaluate','params':{'expression':code,'awaitPromise':True,'returnByValue':True}}))
    while True:
        r=json.loads(ws.recv())
        if r.get('id')==n:break
    r=r['result']
    if 'exceptionDetails' in r:raise RuntimeError(r['exceptionDetails'])
    return r['result'].get('value')
print('WebView',js('navigator.userAgent'));shot('1-home')
# Recordings of both voices
for who in ('',"p"):
    text,ms=js("""new Promise(done=>{const t=Object.values(replies.sie).flat()[1][0],at=Date.now(),old=window.spoken;
      window.spoken=(n,ok)=>{window.spoken=old;done([ok?t:'failed',Date.now()-at])};token+=1;Reader.say(clip(sentences(t)[0],'%s'),false,token)})"""%who)
    print('Plays',who or 'main',text,ms);assert text!='failed' and ms>800
js("window.spoken=spoken;st.auto=false;home();openTheme('kita');openStep('learn')");time.sleep(4);shot('2-lesson')
# The question about the microphone appears; the answer comes from the shell
js("window.said=null;hush();repeatTap(document.querySelector('.me .sounds .ear:last-child'))");time.sleep(3);shot('3-permission')
focus=sh('shell','dumpsys','window');assert 'permissioncontroller' in focus.lower(),'No question about the microphone'
for _ in range(5):
    print(sh('shell','uiautomator','dump','/data/local/tmp/ui.xml',check=False).strip())
    ui=sh('shell','cat','/data/local/tmp/ui.xml',check=False)
    m=re.search(r'permission_allow_foreground_only_button"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',ui)
    if m:x1,y1,x2,y2=map(int,m.groups());sh('shell','input','tap',str((x1+x2)//2),str((y1+y2)//2));break
    time.sleep(2)
def state():return js("document.querySelector('.mic')?.dataset.state||''"),js("document.querySelector('.micnote')?.textContent||''")
def wait(code,seconds,what):
    for i in range(seconds):
        x=js(code)
        if x:return x
        time.sleep(1)
    shot('stuck');crash();sys.exit(what+' '+str(state()))
def say(selector):
    # Plays the recordings of the sample into the virtual microphone
    ids=js(f"[...document.querySelectorAll('{selector}')].map(x=>clip(x.textContent))");names=''
    for k in ids:names+=f"file '../local/voice/{k}.ogg'\n"
    Path('build/say.txt').write_text(names)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i','build/say.txt','build/say.wav'],check=True)
    subprocess.run(['paplay','--device=virtual','build/say.wav'],check=False)
at=time.time();wait("document.querySelector('.mic')?.dataset.state==='on'",90,'The microphone did not start');print('Microphone ready after',round(time.time()-at),'s')
shot('4-recording')
print(subprocess.run(['pactl','list','short','source-outputs'],capture_output=True,text=True).stdout or 'The emulator does not listen')
say('.me .lines .s')
text=wait("document.querySelector('.repeat .result')?.textContent",40,'No result')
print('Result:',text);time.sleep(1);shot('5-result')
print('Replay',js("""new Promise(done=>{const old=window.spoken;window.spoken=(n,ok)=>{window.spoken=old;done(ok)};Reader.replay(++token)})"""))
heard=js("[document.querySelectorAll('.same .yes').length,document.querySelectorAll('.same span').length]");print('Words heard',heard)
# A turn of the talk with the phone: the question sounds, the answer is recognised, the partner reacts
js("home();solo('kita');swap({i:1})");time.sleep(2);js("document.querySelector('.p-eg').hidden=false")
js("hush();document.querySelector('.talkbtn').click()");wait("document.querySelector('.mic')?.dataset.state==='on'",30,'No microphone in the talk');say('.p-eg .lines .s')
wait("view.said?1:0",40,'No reply');time.sleep(2);shot('6-talk');print('The partner heard:',js("view.said.text"),'| reply:',js("view.reply"))
# The exam keeps recording while the next step opens
js("home();startExam();drawTicket('goethe');examNext();examNext()");time.sleep(1);js("document.querySelector('.talkbtn').click()");wait("document.querySelector('.mic')?.dataset.state==='on'",30,'No microphone in the exam')
subprocess.run(['paplay','--device=virtual','build/say.wav'],check=False);shot('7-exam');js("examNext()");time.sleep(6);print('Exam heard:',js("JSON.stringify(ex.said[1])"))
js("home()");shot('8-end')
assert not crash(),'Crash'
js("openTheme('kita')")
sh('shell','input','keyevent','4');time.sleep(1);print('After back:',js('view.page'))
sys.exit(0 if heard[0]>=heard[1]*.7>0 else 'The microphone test did not hear the sample')
