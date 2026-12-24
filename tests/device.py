"""Runs the APK on an Android emulator: starts it, plays a recording, speaks into the microphone and reads the result.
Needs adb with a running emulator started with -grpc 8554, build/emulator.apk and
pip install websocket-client grpcio-tools."""
from pathlib import Path
import json,os,re,subprocess,sys,time,urllib.request
import faulthandler
import grpc
from grpc_tools import protoc
import websocket
# The emulator takes sound for its microphone over gRPC
sdk=Path(os.environ.get('ANDROID_HOME','/usr/local/lib/android/sdk'))/'emulator/lib';gen=Path('build/grpc');gen.mkdir(parents=True,exist_ok=True)
assert protoc.main(['','-I'+str(sdk),'-I'+str(Path(protoc.__file__).parent/'_proto'),'--python_out='+str(gen),'--grpc_python_out='+str(gen),str(sdk/'emulator_controller.proto')])==0
sys.path.insert(0,str(gen))
import emulator_controller_pb2 as pb,emulator_controller_pb2_grpc as rpc
emulator=rpc.EmulatorControllerStub(grpc.insecure_channel('localhost:8554'))
def speak(file='build/say.raw'):
    pcm=bytes(9600)+Path(file).read_bytes()+bytes(96000);form=pb.AudioFormat(samplingRate=16000,channels=0,format=1)
    # The emulator sometimes never answers here, so every attempt has its own limit
    for attempt in range(3):
        try:emulator.injectAudio((pb.AudioPacket(format=form,timestamp=int(time.time()*1e6),audio=pcm[i:i+960]) for i in range(0,len(pcm),960)),timeout=30+len(pcm)/32000);return
        except grpc.RpcError as e:print('No sound for the microphone:',e.code(),e.details())
# Shows the line where the test stands if it takes too long
faulthandler.dump_traceback_later(420,exit=True)
app='de.sprechzeit.b1.praxis';out=Path('build/screens');out.mkdir(parents=True,exist_ok=True)
def sh(*a,check=True):return subprocess.run(['adb',*a],capture_output=True,text=True,check=check,timeout=240).stdout
def shot(name):(out/(name+'.png')).write_bytes(subprocess.run(['adb','exec-out','screencap','-p'],capture_output=True,check=True,timeout=60).stdout)
def crash():
    log=sh('logcat','-d','-s','AndroidRuntime:E','NemeckijB1:*','*:F')
    print(log[-3000:]);return 'FATAL EXCEPTION' in log
# The emulator's own launcher sometimes hangs and covers the app with its message
sh('shell','settings','put','global','hide_error_dialogs','1')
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
print('WebView',js('navigator.userAgent'))
def ready(name):
    # Waits until the letters and the pictures on the screen are really there, then takes the screenshot
    at=time.time()
    for _ in range(40):
        fonts,all_,bad=js("""document.fonts.ready.then(()=>{const seen=[...document.images].filter(i=>{const r=i.getBoundingClientRect();return r.bottom>0&&r.top<innerHeight&&r.width});
          return [document.fonts.check('800 20px Schild')&&document.fonts.check('500 17px Sofia'),seen.length,seen.filter(i=>!i.complete||!i.naturalWidth).length]})""")
        if fonts and not bad:break
        time.sleep(.5)
    print('Screen',name,'fonts',fonts,'pictures',all_,'missing',bad,'after',round(time.time()-at,1),'s');assert fonts and not bad and (all_ or name=='i-part'),'Pictures or letters are missing: '+name
    time.sleep(4);shot(name)
ready('1-home')
# The first screen has to be painted soon: light letters on the dark ground, not only their place
from PIL import Image
def letters():
    im=Image.open(out/'1-home.png').convert('L');w,h=im.size;im=im.crop((0,int(h*.07),int(w*.75),int(h*.13)));return sum(im.histogram()[190:])/(im.width*im.height)
for k in range(15):
    if letters()>.01:break
    time.sleep(1);shot('1-home')
print('First screen painted: letters',round(letters(),3),'more pictures needed',k);assert letters()>.01,'The first screen stays empty'
for name,code in (('a-themes',"open_('group',{g:'plan'})"),('b-lesson',"home();openTheme('hike')"),('c-experience',"home();open_('xmain')"),('g-model',"home();st.auto=false;open_('model')"),('i-part',"open_('modelPart',{m:1})"),('h-new',"home();openTheme('hospital')"),('e-memory',"home();openTheme('kita');openStep('speech');view.memo=true;render()"),('f-exercises',"home();open_('pairStart');scrollTo(0,420)"),('d-light',"home();st.light=true;home()")):js(code);ready(name)
js("st.light=false;home()")
# Recordings of both voices
for who in ('',"p","x"):
    text,ms=js("""new Promise(done=>{const t='%s'==='x'?model[0][4][0][1]:Object.values(replies.sie).flat()[1][0],at=Date.now(),old=window.spoken;
      window.spoken=(n,ok)=>{window.spoken=old;done([ok?t:'failed',Date.now()-at])};token+=1;Reader.say(clip(sentences(t)[1]||sentences(t)[0],'%s'),false,token)})"""%(who,who))
    print('Plays',who or 'main',text,ms);assert text!='failed' and ms>800
js("window.spoken=spoken;st.auto=false;home();openTheme('kita');openStep('learn')");time.sleep(4);shot('2-lesson')
# The question about the microphone appears; the answer comes from the shell
js("window.said=null;hush();repeatTap(document.querySelector('.me .sounds .ear:last-child'))");time.sleep(3);shot('3-permission')
focus=sh('shell','dumpsys','window');assert 'permissioncontroller' in focus.lower(),'No question about the microphone'
for _ in range(8):
    print(sh('shell','uiautomator','dump','/data/local/tmp/ui.xml',check=False).strip())
    ui=sh('shell','cat','/data/local/tmp/ui.xml',check=False)
    m=re.search(r'permission_allow_foreground_only_button"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',ui)
    late=re.search(r'aerr_wait"[^>]*?bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"',ui)
    if m or late:x1,y1,x2,y2=map(int,(m or late).groups());sh('shell','input','tap',str((x1+x2)//2),str((y1+y2)//2))
    if m:break
    time.sleep(2)
def state():return js("document.querySelector('.mic')?.dataset.state||''"),js("document.querySelector('.micnote')?.textContent||''")
def wait(code,seconds,what):
    for i in range(seconds):
        x=js(code)
        if x:return x
        time.sleep(1)
    shot('stuck');crash();sys.exit(what+' '+str(state()))
def say(selector):
    # Plays the recordings of the sample into the microphone
    ids=js(f"[...document.querySelectorAll('{selector}')].map(x=>clip(x.textContent))");names=''
    assert ids,'Nothing to say: '+selector
    for k in ids:names+=f"file '../local/voice/{k}.ogg'\n"
    Path('build/say.txt').write_text(names)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i','build/say.txt','-ar','16000','-ac','1','-f','s16le','build/say.raw'],check=True)
    speak()
at=time.time();wait("document.querySelector('.mic')?.dataset.state==='on'",90,'The microphone did not start');print('Microphone ready after',round(time.time()-at),'s')
shot('4-recording')
say('.me .lines .s')
text=wait("document.querySelector('.repeat .result')?.textContent",40,'No result')
print('Result:',text);time.sleep(1);shot('5-result')
print('Replay',js("""new Promise(done=>{const old=window.spoken;window.spoken=(n,ok)=>{window.spoken=old;done(ok)};Reader.replay(++token)})"""))
heard=js("[document.querySelectorAll('.same .yes').length,document.querySelectorAll('.same span').length]");print('Words heard',heard)
# A turn of the talk with the phone: the question sounds, the answer is recognised, the partner reacts
js("home();solo('kita');swap({i:1})");time.sleep(2);js("document.querySelector('.p-how').hidden=false")
js("hush();document.querySelector('.talkbtn').click()");wait("document.querySelector('.mic')?.dataset.state==='on'",30,'No microphone in the talk');say('.p-how .lines .s')
wait("view.said?1:0",40,'No reply');time.sleep(2);shot('6-talk');print('The partner heard:',js("view.said.text"),'| reply:',js("view.reply"))
# The exam keeps recording while the next step opens
js("home();startExam();drawTicket('goethe');examNext();examNext()");time.sleep(1);js("document.querySelector('.talkbtn').click()");wait("document.querySelector('.mic')?.dataset.state==='on'",30,'No microphone in the exam')
speak();shot('7-exam');js("examNext()");time.sleep(6);print('Exam heard:',js("JSON.stringify(ex.said[1])"))
js("home()");ready('8-end')
assert not crash(),'Crash'
js("openTheme('kita')")
sh('shell','input','keyevent','4');time.sleep(1);print('After back:',js('view.page'))
sys.exit(0 if heard[0]>=heard[1]*.7>0 else 'The microphone test did not hear the sample')
