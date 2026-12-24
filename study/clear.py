"""Makes short recordings clear. Two speech recognisers write down every short phrase; what both misunderstand
is recorded again in several ways and the clearest version stays. local/voice/clear lists the phrases checked so far.
Run after study/voice.py. Needs: pip install sherpa-onnx numpy, ffmpeg, the models in local/clear"""
from pathlib import Path
import concurrent.futures as cf,json,os,re,subprocess,sys
sys.path.insert(0,'study')
import voice
M=Path('local/clear');mark=voice.out/'clear'
def flat(s):return re.sub('[^a-zäöüß]','',s.lower().replace('café','kaffee').replace('circa','zirka'))
def distance(a,b):
    row=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        old,row[0]=row[0],i
        for j,y in enumerate(b,1):old,row[j]=row[j],min(row[j]+1,row[j-1]+1,old+(x!=y))
    return row[-1]
def warm():
    global on,off,np
    import numpy as np,sherpa_onnx as so
    voice.warm()
    def net(d):return {'tokens':str(M/d/'tokens.txt'),**{k:str(next((M/d).glob(k+'*.onnx'))) for k in ('encoder','decoder','joiner')},'num_threads':1}
    on=so.OnlineRecognizer.from_transducer(**net('online'),decoding_method='modified_beam_search')
    off=so.OfflineRecognizer.from_transducer(**net('offline'),model_type='nemo_transducer')
def errors(file,text):
    pcm=subprocess.run(['ffmpeg','-loglevel','error','-i',str(file),'-ar','16000','-ac','1','-f','s16le','-'],capture_output=True,check=True).stdout
    x=np.concatenate([np.zeros(4000,np.float32),np.frombuffer(pcm,np.int16).astype(np.float32)/32768,np.zeros(16000,np.float32)])
    s=on.create_stream();s.accept_waveform(16000,x);s.input_finished()
    while on.is_ready(s):on.decode_stream(s)
    t=off.create_stream();t.accept_waveform(16000,x);off.decode_stream(t)
    got=[on.get_result(s),t.result.text];a=flat(text)
    return sorted(distance(a,flat(g))/max(1,len(a)) for g in got),got
def clear(item):
    key,text=item;file=voice.out/(key+'.ogg');best=first,heard=errors(file,text)
    if first[0]<=.2:return None
    keep=None
    for n,(scale,noise,width) in enumerate([(s,z,w) for w in (.32,.7) for z in (.46,.2,.667) for s in (1.2,1.35,1.05,1.5)]):
        f=file.with_name(f'{key}-{n}.try');voice.make(item,voice.Config(length_scale=scale,noise_scale=noise,noise_w_scale=width,volume=.9),f)
        now=errors(f,text)
        if (now[0][0],sum(now[0]))<(best[0][0],sum(best[0])):
            if keep:keep.unlink()
            best,keep=now,f
        else:f.unlink()
        if best[0][1]<=.1:break
    if keep:keep.rename(file)
    return text,first,best[0],best[1]
if __name__=='__main__':
    known=set(json.loads(mark.read_text())) if mark.exists() else set()
    short={k:t for k,t in voice.texts.items() if (len(t.split())<5 or len(t)<23) and re.search('[A-Za-z]',t)}
    todo=[x for x in short.items() if x[0] not in known];print('Short phrases to check',len(todo),flush=True)
    with cf.ProcessPoolExecutor(os.cpu_count(),initializer=warm) as pool:rows=[x for x in pool.map(clear,todo,chunksize=8) if x]
    left=[x for x in rows if x[2][0]>.2]
    print('Unclear',len(rows),'still unclear',len(left))
    for x in rows:print(f'{x[1][0]:.2f} -> {x[2][0]:.2f} | {x[0]} | {x[3][0]} | {x[3][1]}')
    mark.write_text(json.dumps(sorted(short)))
