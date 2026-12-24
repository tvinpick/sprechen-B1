import concurrent.futures as cf,json,os,subprocess,sys
from pathlib import Path
sys.path.insert(0,'study')
import voice
M=Path('local/clear/online')
def warm():
    global on,np
    import numpy as np,sherpa_onnx as so
    voice.warm()
    on=so.OnlineRecognizer.from_transducer(num_threads=1,decoding_method='modified_beam_search',model_type='zipformer2',**{k:str(next(M.rglob(k+'*'))) for k in ('tokens','encoder','decoder','joiner')})
def hear(file,tail=.8,lead=0):
    pcm=subprocess.run(['ffmpeg','-loglevel','error','-i',str(file),'-ar','16000','-ac','1','-f','s16le','-'],capture_output=True,check=True).stdout
    x=np.frombuffer(pcm,np.int16).astype(np.float32)/32768
    # The learner taps right after the last sound: silence at the end of the file is cut away
    loud=np.nonzero(np.abs(x)>.02)[0];x=x[:loud[-1]+1600] if len(loud) else x
    x=np.concatenate([np.zeros(4800,np.float32),x])
    s=on.create_stream()
    for i in range(0,len(x),1600):
        s.accept_waveform(16000,x[i:i+1600])
        while on.is_ready(s):on.decode_stream(s)
    s.accept_waveform(16000,np.zeros(int(16000*tail),np.float32));s.input_finished()
    while on.is_ready(s):on.decode_stream(s)
    return on.get_result(s)
TAILS=(.8,1.2,1.6,2,2.5,3)
def good(k):return k,[hear(voice.out/(k+'.ogg'),t) for t in TAILS]
if __name__=='__main__':
    keys=list(voice.texts)[::9]
    with cf.ProcessPoolExecutor(os.cpu_count(),initializer=warm) as pool:b=list(pool.map(good,keys,chunksize=10))
    Path('probe.json').write_text(json.dumps(dict(tails=TAILS,good=[(k,voice.texts[k],g) for k,g in b]),ensure_ascii=False))
    print(len(b))
