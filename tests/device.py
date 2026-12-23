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
def state():return js("document.querySelector('.mic')?.dataset.state||''"),js("document.querySelector('.micnote')?.textContent||document.querySelector('.repeat')?.textContent||''")
for i in range(90):
    s=state()
    if i%5==0:print(i,s,flush=True)
    if s[0]=='on':break
    time.sleep(1)
else:shot('4-stuck');crash();sys.exit('The microphone did not start')
shot('4-recording')
sample=js("[...document.querySelectorAll('.me .lines .s')].map(x=>x.textContent).join(' ')");clip=js("clip(document.querySelector('.me .lines .s').textContent)")
print('Sample:',sample)
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f'local/voice/{clip}.ogg','build/say.wav'],check=True)
print(subprocess.run(['pactl','list','short','source-outputs'],capture_output=True,text=True).stdout or 'The emulator does not listen')
subprocess.run(['paplay','--device=virtual','build/say.wav'],check=False)
for i in range(40):
    text=js("document.querySelector('.repeat .result')?.textContent||''")
    if text:break
    time.sleep(1)
print('Result:',text);time.sleep(1);shot('5-result')
if not text:print(state());js("Reader.enough()");time.sleep(8);print(state(),js("document.querySelector('.repeat')?.textContent"));shot('6-late')
print('Replay',js("""new Promise(done=>{const old=window.spoken;window.spoken=(n,ok)=>{window.spoken=old;done(ok)};Reader.replay(++token)})"""))
assert not crash(),'Crash'
heard=js("document.querySelectorAll('.same .yes').length"),js("document.querySelectorAll('.same span').length")
print('Words heard',heard)
sh('shell','input','keyevent','4');time.sleep(1);print('After back:',js('view.page'))
sys.exit(0 if text else 'Nothing was recognised')
