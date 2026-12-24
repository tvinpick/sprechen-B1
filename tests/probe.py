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
def hear(file):
    pcm=subprocess.run(['ffmpeg','-loglevel','error','-i',str(file),'-ar','16000','-ac','1','-f','s16le','-'],capture_output=True,check=True).stdout
    x=np.concatenate([np.zeros(4800,np.float32),np.frombuffer(pcm,np.int16).astype(np.float32)/32768,np.zeros(12800,np.float32)])
    s=on.create_stream()
    for i in range(0,len(x),1600):
        s.accept_waveform(16000,x[i:i+1600])
        while on.is_ready(s):on.decode_stream(s)
    s.input_finished()
    while on.is_ready(s):on.decode_stream(s)
    return on.get_result(s)
def wrong(item):
    n,(who,scale,line)=item;f=Path(f'/tmp/w{n}.ogg');key='x' if who else 'y';voice.her={'x'}
    voice.make((key,line.split('|')[1]),voice.Config(length_scale=scale,noise_scale=.46,noise_w_scale=.32,volume=.9),f)
    return line,who,scale,hear(f)
def good(k):return k,hear(voice.out/(k+'.ogg'))
if __name__=='__main__':
    lines=Path('tests/wrong.txt').read_text().strip().split('\n')
    with cf.ProcessPoolExecutor(os.cpu_count(),initializer=warm) as pool:
        a=list(pool.map(wrong,enumerate((w,s,l) for l in lines for w in (0,1) for s in (1.0,1.3)),chunksize=4))
        b=list(pool.map(good,list(voice.texts),chunksize=20))
    Path('probe.json').write_text(json.dumps(dict(wrong=a,good=b),ensure_ascii=False))
    print(len(a),len(b));[print(x) for x in a[:20]]
