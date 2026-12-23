import os,subprocess,json,runpy,hashlib
from pathlib import Path
from vosk import Model,KaldiRecognizer,SetLogLevel
SetLogLevel(-1)
D=Path('src/www/voice')
alltext=runpy.run_path('src/lessons.py')['scenes']
def path(t): return D/(hashlib.sha256(t.encode()).hexdigest()[:14]+'.mp3')
model=Model('local/vosk-model-small-de-0.15')
for title,index,kind in [('trip',0,'ex'),('first',0,'q'),('archive',2,'ex'),('pgerman',0,'ex')]:
 x=next(s for s in alltext if s['id']==title)['cards'][index][kind]
 au=subprocess.check_output(['ffmpeg','-loglevel','error','-i',str(path(x)),'-ar','16000','-ac','1','-f','s16le','-'])
 rec=KaldiRecognizer(model,16000)
 log=[]
 for i in range(0,len(au),3200):
  if rec.AcceptWaveform(au[i:i+3200]):log.append(json.loads(rec.Result())['text'])
 log.append(json.loads(rec.FinalResult())['text'])
 print(title,'len',len(au)/32000,'Recognized:',' '.join(log)[:200],flush=True)
files=json.loads(Path('src/www/data.js').read_text().split('const voices=')[1].split(';\nconst sos')[0])
for t,k in files.items():
 assert path(t).is_file()
 assert path(t).stat().st_size>1000
print("checked audio",len(files))
