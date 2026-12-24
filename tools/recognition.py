"""Compares speech recognisers on German spoken with an accent (Common Voice 17, CC0). Runs in GitHub Actions only.
Needs: pip install vosk sherpa-onnx numpy, ffmpeg, the models in local/asr"""
from pathlib import Path
import csv,io,json,random,re,subprocess,sys,tarfile,time,urllib.request,collections
import numpy as np
A=Path('local/asr');HF='https://huggingface.co/datasets/fsicoli/common_voice_17_0/resolve/main/'
def get(url,to):
    if not to.exists():subprocess.run(['curl','-fsSL','--retry','3','-o',str(to),url],check=True)
    return to
def words(s):return re.findall(r'[a-zäöüß]+',s.lower())
def distance(a,b):
    row=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        old,row[0]=row[0],i
        for j,y in enumerate(b,1):old,row[j]=row[j],min(row[j]+1,row[j-1]+1,old+(x!=y))
    return row[-1]
def clips():
    rows=list(csv.DictReader(open(get(HF+'transcript/de/test.tsv',A/'test.tsv')),delimiter='\t',quoting=csv.QUOTE_NONE))
    print(len(rows),collections.Counter(r.get('accents') for r in rows).most_common(60))
    east=[r for r in rows if re.search('russ|slaw|slav|osteuro|poln|ukrain|kasach|tschech|bulgar|balt|turk|türk',(r.get('accents') or '').lower())]
    other=[r for r in rows if r not in east and re.search('akzent|accent|nicht|ausl|fran|ital|span|engl|arab|ungar|niederl',(r.get('accents') or '').lower())]
    plain=[r for r in rows if not r.get('accents')]
    random.seed(1);random.shuffle(plain);random.shuffle(east);random.shuffle(other)
    sets={'east':east[:300],'other':other[:200],'plain':plain[:200]}
    print({k:len(v) for k,v in sets.items()})
    want={Path(r['path']).name for v in sets.values() for r in v};found={}
    files=json.load(urllib.request.urlopen('https://huggingface.co/api/datasets/fsicoli/common_voice_17_0/tree/main/audio/de/test'))
    print([(f['path'],f['size']) for f in files])
    for f in files:
        with tarfile.open(get(HF+f['path'],A/Path(f['path']).name)) as t:
            for m in t:
                n=Path(m.name).name
                if n in want:found[n]=t.extractfile(m).read()
    out=[]
    for k,v in sets.items():
        for r in v:
            n=Path(r['path']).name
            if n not in found:continue
            pcm=subprocess.run(['ffmpeg','-loglevel','error','-i','-','-ar','16000','-ac','1','-f','s16le','-'],input=found[n],capture_output=True,check=True).stdout
            x=np.frombuffer(pcm,np.int16).astype(np.float32)/32768
            out.append((k,r['sentence'],np.concatenate([x,np.zeros(8000,np.float32)])))
    return out
def noisy(x,snr,rng):
    n=np.cumsum(rng.standard_normal(len(x)));n-=np.convolve(n,np.ones(400)/400,'same');n=n+rng.standard_normal(len(x))*n.std()*.5
    p=np.sqrt(np.mean(x**2)+1e-9);return (x+n*p/np.sqrt(np.mean(n**2))*10**(-snr/20)).astype(np.float32)
def engines():
    import vosk,sherpa_onnx as so
    vosk.SetLogLevel(-1);vm=vosk.Model(model_name='vosk-model-small-de-0.15')
    def v(x):
        r=vosk.KaldiRecognizer(vm,16000);b=(np.clip(x,-1,1)*32767).astype(np.int16).tobytes();o=[]
        for i in range(0,len(b),6400):
            if r.AcceptWaveform(b[i:i+6400]):o.append(json.loads(r.Result())['text'])
        o.append(json.loads(r.FinalResult())['text']);return ' '.join(o)
    yield 'vosk small',v
    def one(d,*p):
        for q in p:
            f=sorted((A/d).glob(q))
            if f:return str(f[0])
        raise SystemExit(f'{d} {p} {[x.name for x in (A/d).iterdir()]}')
    k='sherpa-onnx-streaming-zipformer-de-kroko-2025-08-06'
    print([(f.name,f.stat().st_size) for f in (A/k).iterdir()])
    for how in('greedy_search','modified_beam_search'):
        on=so.OnlineRecognizer.from_transducer(tokens=one(k,'tokens.txt'),encoder=one(k,'encoder*.onnx'),decoder=one(k,'decoder*.onnx'),joiner=one(k,'joiner*.onnx'),num_threads=1,decoding_method=how)
        def z(x,on=on):
            s=on.create_stream();s.accept_waveform(16000,x);s.accept_waveform(16000,np.zeros(8000,np.float32));s.input_finished()
            while on.is_ready(s):on.decode_stream(s)
            return on.get_result(s)
        yield 'kroko '+how,z
    for d in('sherpa-onnx-nemo-fast-conformer-ctc-en-de-es-fr-14288-int8','sherpa-onnx-nemo-fast-conformer-ctc-be-de-en-es-fr-hr-it-pl-ru-uk-20k-int8'):
        print([(f.name,f.stat().st_size) for f in (A/d).iterdir()])
        off=so.OfflineRecognizer.from_nemo_ctc(model=one(d,'*.onnx'),tokens=one(d,'tokens.txt'),num_threads=1)
        def f(x,off=off):
            s=off.create_stream();s.accept_waveform(16000,x);off.decode_stream(s);return s.result.text
        yield d[len('sherpa-onnx-nemo-fast-conformer-'):],f
    d='sherpa-onnx-nemo-fast-conformer-transducer-en-de-es-fr-14288-int8'
    off=so.OfflineRecognizer.from_transducer(tokens=one(d,'tokens.txt'),encoder=one(d,'encoder*.onnx'),decoder=one(d,'decoder*.onnx'),joiner=one(d,'joiner*.onnx'),num_threads=1,model_type='nemo_transducer')
    def g(x):
        s=off.create_stream();s.accept_waveform(16000,x);off.decode_stream(s);return s.result.text
    yield 'transducer-en-de',g
def level(x,gain):return np.round(x*gain*32767).clip(-32768,32767).astype(np.float32)/32768
def louder(x):
    # The same as in Mic.java: the gain follows the loudest speech so far
    out=x.copy();peak=0.
    for i in range(0,len(x),1600):
        peak=max(peak*.995,float(np.abs(x[i:i+1600]).max(initial=0)));out[i:i+1600]*=min(12,max(1,.35/max(peak,1e-4)))
    return out.clip(-1,1)
if __name__=='__main__':
    data=clips();rng=np.random.default_rng(3);shown=collections.defaultdict(list)
    noise=[(k,t,noisy(x,12,rng)) for k,t,x in data]
    tests={'':data,' noise':noise}
    if 'levels' in sys.argv:tests={f' {n} x{g}'+(' louder' if up else ''):[(k,t,(louder if up else lambda x:x)(level(x/max(.01,np.abs(x).max())*.5,g))) for k,t,x in rows] for n,rows in (('clean',data),('noise',noise)) for g in (1,.1,.03) for up in (False,True)}
    for name,hear in engines():
        if 'levels' in sys.argv and name!='kroko modified_beam_search':continue
        for label,rows in tests.items():
            e=collections.Counter();n=collections.Counter();start=time.time();sec=0
            for i,(k,t,x) in enumerate(rows):
                got=hear(x);a,b=words(t),words(got);e[k]+=distance(a,b);n[k]+=len(a);sec+=len(x)/16000
                if not label and k=='east':shown[t].append((name,got))
            print('WER',name+label,'|',' | '.join([f'{k} {100*e[k]/n[k]:.1f}%' for k in n]+[f'all {100*sum(e.values())/sum(n.values()):.1f}%',f'speed {(time.time()-start)/sec:.3f}']),flush=True)
    for t,v in shown.items():
        print('\n#',t)
        for a,b in v:print('   ',a[:22].ljust(23),b)
