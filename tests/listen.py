"""Lets a speech recogniser write down every recording and compares it with the text.
Finds broken or mixed-up files. Needs: pip install vosk, ffmpeg."""
from pathlib import Path
import concurrent.futures as cf,json,re,subprocess,sys
texts=json.loads(Path('build/speech.json').read_text())
# Recordings checked in earlier runs do not change, so only the new ones are played
if Path('build/new.json').exists() and 'all' not in sys.argv:texts={k:texts[k] for k in json.loads(Path('build/new.json').read_text())}
def words(s):return re.findall(r'[a-zäöüß]+',s.lower())
def distance(a,b):
    row=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        old,row[0]=row[0],i
        for j,y in enumerate(b,1):old,row[j]=row[j],min(row[j]+1,row[j-1]+1,old+(x!=y))
    return row[-1]
def warm():
    global model
    from vosk import Model,SetLogLevel
    SetLogLevel(-1);model=Model(model_name='vosk-model-small-de-0.15')
def hear(item):
    from vosk import KaldiRecognizer
    key,text=item
    pcm=subprocess.run(['ffmpeg','-loglevel','error','-i',f'local/voice/{key}.ogg','-ar','16000','-ac','1','-f','s16le','-'],capture_output=True,check=True).stdout+bytes(16000)
    r=KaldiRecognizer(model,16000);out=[]
    for i in range(0,len(pcm),8000):
        if r.AcceptWaveform(pcm[i:i+8000]):out.append(json.loads(r.Result())['text'])
    out.append(json.loads(r.FinalResult())['text'])
    got=' '.join(out).strip()
    a=''.join(words(text));b=''.join(words(got))
    return distance(a,b)/max(1,len(a)),len(pcm)/32000,text,got
if __name__=='__main__':
    warm()
    with cf.ProcessPoolExecutor(initializer=warm) as pool:rows=list(pool.map(hear,texts.items(),chunksize=20))
    mean=sum(x[0] for x in rows)/max(1,len(rows))
    her=set(json.loads(Path('build/partner.json').read_text()))
    for name,mine in (('main',False),('partner',True)):
        part=[x for x,k in zip(rows,texts) if (k in her)==mine];print(name,len(part),f'letter error {sum(x[0] for x in part)/max(1,len(part)):.3f}')
    print(f'{len(rows)} recordings, {sum(x[1] for x in rows)/60:.0f} minutes, letter error {mean:.3f}, silent {sum(not x[3] for x in rows)}')
    for x in sorted(rows,reverse=True)[:40]:print(f'{x[0]:.2f} {x[1]:.1f}s | {x[2]} | {x[3]}')
    if mean>.15:sys.exit('Recordings do not match the texts')
