"""The recogniser has to write down the last word even if the recording stops right after it.
Cuts the silence off the recordings, adds as much as Mic.java adds and counts the sentences without their end.
Needs: pip install sherpa-onnx numpy, ffmpeg, the model in local/clear/online (see .github/workflows/build.yml)"""
from pathlib import Path
import concurrent.futures as cf,json,os,re,subprocess,sys
tail=int(re.search(r'TAIL=(\d+)',Path('study/android/Mic.java').read_text())[1])/10
def warm():
    global net,np
    import numpy as np,sherpa_onnx as so
    M=Path('local/clear/online')
    net=so.OnlineRecognizer.from_transducer(num_threads=1,decoding_method='modified_beam_search',**{k:str(next(M.rglob(k+'*'))) for k in ('tokens','encoder','decoder','joiner')})
def flat(s):return re.sub('[^a-zäöü]','',s.lower().replace('ß','ss'))
def lost(item):
    key,text=item
    x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'local/voice/{key}.ogg','-ar','16000','-ac','1','-f','s16le','-'],capture_output=True,check=True).stdout,np.int16).astype(np.float32)/32768
    loud=np.nonzero(np.abs(x)>.02)[0];x=x[:loud[-1]+1600] if len(loud) else x
    s=net.create_stream();s.accept_waveform(16000,np.concatenate([np.zeros(4800,np.float32),x]))
    while net.is_ready(s):net.decode_stream(s)
    s.accept_waveform(16000,np.zeros(int(16000*tail),np.float32));s.input_finished()
    while net.is_ready(s):net.decode_stream(s)
    a,b=flat(text),flat(net.get_result(s));return (text,net.get_result(s)) if len(b)<len(a)-2 and a.startswith(b) else None
if __name__=='__main__':
    some=list(json.loads(Path('build/speech.json').read_text()).items())[::25]
    with cf.ProcessPoolExecutor(os.cpu_count(),initializer=warm) as pool:bad=[x for x in pool.map(lost,some,chunksize=8) if x]
    print('Silence',tail,'s: sentences',len(some),'without their end',len(bad),bad[:8])
    if len(bad)>len(some)*.02:sys.exit('The last words get lost')
