"""Finds recordings of single words that are hard to understand: two recognisers write them down. GitHub Actions only.
Needs: pip install sherpa-onnx numpy, ffmpeg, the voice branch in local/voice, the models in local/asr"""
from pathlib import Path
import json,re,subprocess
import numpy as np,sherpa_onnx as so
A=Path('local/asr');texts=json.loads(Path('build/speech.json').read_text())
def flat(s):return re.sub('[^a-zäöüß]','',s.lower())
def distance(a,b):
    row=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        old,row[0]=row[0],i
        for j,y in enumerate(b,1):old,row[j]=row[j],min(row[j]+1,row[j-1]+1,old+(x!=y))
    return row[-1]
def one(d,p):return str(sorted((A/d).glob(p))[0])
k='sherpa-onnx-streaming-zipformer-de-kroko-2025-08-06';d='sherpa-onnx-nemo-fast-conformer-transducer-en-de-es-fr-14288-int8'
on=so.OnlineRecognizer.from_transducer(tokens=one(k,'tokens.txt'),encoder=one(k,'encoder*'),decoder=one(k,'decoder*'),joiner=one(k,'joiner*'),num_threads=4,decoding_method='modified_beam_search')
off=so.OfflineRecognizer.from_transducer(tokens=one(d,'tokens.txt'),encoder=one(d,'encoder*'),decoder=one(d,'decoder*'),joiner=one(d,'joiner*'),num_threads=4,model_type='nemo_transducer')
def hear(x):
    s=on.create_stream();s.accept_waveform(16000,np.concatenate([np.zeros(4000,np.float32),x,np.zeros(16000,np.float32)]));s.input_finished()
    while on.is_ready(s):on.decode_stream(s)
    t=off.create_stream();t.accept_waveform(16000,np.concatenate([np.zeros(4000,np.float32),x,np.zeros(8000,np.float32)]));off.decode_stream(t)
    return on.get_result(s),t.result.text
bad=[];n=0
for key,text in texts.items():
    if len(text.split())>4 and len(text)>22:continue
    f=Path('local/voice')/(key+'.ogg')
    if not f.exists():continue
    n+=1;x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',str(f),'-ar','16000','-ac','1','-f','s16le','-'],capture_output=True,check=True).stdout,np.int16).astype(np.float32)/32768
    got=hear(x);e=min(distance(flat(text),flat(g))/max(1,len(flat(text))) for g in got)
    if e>.2:bad.append((e,text,*got,len(x)/16000))
print('Short recordings',n,'unclear',len(bad))
for b in sorted(bad,reverse=True):print(f'{b[0]:.2f} {b[4]:.1f}s | {b[1]} | {b[2]} | {b[3]}')
