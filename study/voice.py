"""Records every sentence of build/speech.json as local/voice/<id>.ogg.

  python3 study/voice.py         record what is missing, remove what is no longer used
  python3 study/voice.py check   fail if a recording is missing or looks broken
Needs: pip install piper-tts, ffmpeg, local/de.onnx (Thorsten) and local/partner.onnx (Kerstin) with their .json files
"""
from pathlib import Path
import concurrent.futures as cf,json,subprocess,sys
texts=json.loads(Path('build/speech.json').read_text())
out=Path('local/voice')
her=set(json.loads(Path('build/partner.json').read_text()))
# The examiner is the main voice, spoken lower
his=set(json.loads(Path('build/examiner.json').read_text()));LOW=.87
SETTINGS='opus 20k, thorsten medium, kerstin low'
SOUND={'circa':'zirka'} # words that Piper reads wrongly
def warm():
    global voices,config,Config
    import onnxruntime as rt
    from piper import PiperVoice,SynthesisConfig as Config
    real=rt.SessionOptions
    def single():
        o=real();o.intra_op_num_threads=1;o.inter_op_num_threads=1
        return o
    rt.SessionOptions=single
    voices=[PiperVoice.load('local/'+n+'.onnx') for n in ('de','partner')]
    config=Config(length_scale=1.09,noise_scale=.46,noise_w_scale=.32,volume=.9)
def make(item,how=None,target=None):
    key,text=item;voice=voices[key in her];rate=voice.config.sample_rate;text=SOUND.get(text,text)
    if text[-1] not in '.!?“':text+='.'
    pcm=bytearray(rate//10*2)
    for part in voice.synthesize(text,how or config):pcm+=part.audio_int16_bytes
    pcm+=bytes(rate//5*2)
    target=target or out/(key+'.ogg');temp=target.with_suffix('.part')
    subprocess.run(['ffmpeg','-loglevel','error','-y','-f','s16le','-ar',str(rate),'-ac','1','-i','-',*(['-af',f'asetrate={rate*LOW:.0f},aresample={rate},atempo={1/LOW:.4f}'] if key in his else []),'-c:a','libopus','-b:a','20k','-application','voip','-threads','1','-f','ogg',str(temp)],input=bytes(pcm),check=True)
    temp.rename(target)
def check():
    bad=[t for k,t in texts.items() if not (f:=out/(k+'.ogg')).exists() or f.stat().st_size<700+14*len(t)]
    print('Recordings',len(texts),'bad',len(bad),bad[:10])
    if bad or not (out/'settings').exists() or (out/'settings').read_text()!=SETTINGS or 'check' in sys.argv and not (out/'clear').exists():sys.exit(1)
if __name__=='__main__':
    if 'check' not in sys.argv:
        out.mkdir(parents=True,exist_ok=True)
        # Recordings made with other settings are made again
        mark=out/'settings';same=mark.exists() and mark.read_text()==SETTINGS
        for f in out.glob('*') if not same else ():f.unlink()
        mark.write_text(SETTINGS)
        for f in out.glob('*'):
            if f.name not in ('settings','clear') and (f.suffix!='.ogg' or f.stem not in texts):f.unlink()
        todo=[x for x in texts.items() if not (out/(x[0]+'.ogg')).exists()]
        print('To record',len(todo),flush=True)
        Path('build/new.json').write_text(json.dumps([k for k,_ in todo])) # tests/listen.py checks these
        if todo:
            with cf.ProcessPoolExecutor(initializer=warm) as pool:
                for i,_ in enumerate(pool.map(make,todo,chunksize=4)):
                    if i%200==0:print(i,flush=True)
    check()
