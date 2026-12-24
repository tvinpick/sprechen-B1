from pathlib import Path
import numpy as np,subprocess,hashlib,runpy,json,os,sys,concurrent.futures as cf
here=Path(__file__).parent
out=here/'www'/'voice'
out.mkdir(parents=True,exist_ok=True)
data=runpy.run_path(str(here/'lessons.py'))
allsc=data['scenes']
voices={}
def add(s):
    if s: voices[s]=hashlib.sha256(s.encode('utf8')).hexdigest()[:14]
for sc in allsc:
    for c in sc['cards']:
        for k in ['q','ex']:add(c[k])
        if 'simple' in c:add(c['simple'][0])
        for row in c.get('branch',[]):
            for v in row[1::2]:add(v)
for pair in data.get('sos',[]):add(pair[0])
(here/'www'/'data.js').write_text('const scenes='+json.dumps(allsc,ensure_ascii=False)+';\nconst voices='+json.dumps(voices,ensure_ascii=False)+';\nconst sos='+json.dumps(data.get('sos',[]),ensure_ascii=False)+';\n')
print(len(allsc),sum(len(s['cards']) for s in allsc),'turns',len(voices),'distinct recordings',flush=True)
from duo import compile_duo
compile_duo(allsc,add,voices)
def warm():
    global voice,config
    import onnxruntime as rt
    from piper_tts import PiperVoice,SynthesisConfig
    o=rt.SessionOptions()
    o.intra_op_num_threads=2;o.inter_op_num_threads=1
    rt.SessionOptions=lambda:o
    voice=PiperVoice.load('local/de.onnx')
    config=SynthesisConfig(length_scale=1.09,noise_scale=0.46,noise_w_scale=0.32,volume=0.89)
def make(t):
    target=out/(voices[t]+'.mp3')
    if target.exists() and target.stat().st_size>1000:return
    samples=bytearray(1500)
    for ch in voice.synthesize(t,config):
        samples.extend(ch.audio_int16_bytes)
        samples.extend(b'\x00'*9400)
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','s16le','-ar','22050','-ac','1','-i','-','-ac','1','-b:a','56k','-c:a','libmp3lame','-threads','1',str(target)],input=bytes(samples),check=True)
    return t
if __name__=='__main__' and 'noaudio' not in sys.argv:
    with cf.ProcessPoolExecutor(3,initializer=warm) as pool:
        for i,s in enumerate(pool.map(make,voices)):
            if s: print(i,s,flush=True)

