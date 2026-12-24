"""Linux audit of recordings, speech inputs and reply selection. No network."""
from pathlib import Path
import subprocess,json,os,runpy
from vosk import Model, KaldiRecognizer, SetLogLevel
SetLogLevel(-1)
model=Model('local/vosk-model-small-de-0.15')
d=json.loads(Path('src/www/duo.json').read_text())
dest=Path("build/inputs");dest.mkdir(parents=True,exist_ok=True)
tests=[
 ('day','mon','Am Sonntag kann ich nicht. Wie wäre es mit Montag?'),
 ('day','mon','Samstag und Sonntag kann ich nicht. Wie wäre es mit Montag?'),
 ('day','mon','Am Montag habe ich Zeit. Am Sonntag kann ich nicht.'),
 ('day','sun','Am Samstag kann ich nicht. Am Sonntag habe ich Zeit.'),
 ('day','','Am Sonntag habe ich keine Zeit.'),
 ('transport','train','Ich möchte nicht mit dem Auto fahren. Lieber mit dem Zug.'),
 ('planB','bus','Das ist mir zu spät. Gibt es einen früheren Bus?'),
 ('place','busstop','Also um sieben Uhr fünfundvierzig am Busbahnhof. Bis dann!'),
 ('-','','Ich bringe Wasser und etwas zu essen mit.'),
 ('cmd','repeat','Könnten Sie das bitte noch einmal wiederholen?'),
 ('cmd','help','Hilfe bitte.'),('cmd','repeat','Bitte etwas langsamer.'),
 ('cmd','next','Weiter bitte.'), ('cmd','pause','Pause.'),
 ('method','solo','Ich lerne lieber allein, weil ich mir die Zeit selbst einteilen kann.'),
 ('missing','describe','Ich beschreibe den Gegenstand.'),
 ('practice','audio','Ich nehme meine Stimme auf und höre mir die Aufnahme an.'),
 ('spot','lake','Ich möchte lieber an den See. Da können wir auch schwimmen.'),
 ('item','book','Ein Buch wäre schön, denn Lena liest gern.'),
 ('buy','mine','Ich kaufe das Geschenk heute. Schreibst du die Karte?'),
 ('lift','friends','Wir könnten zwei Freunde um Hilfe bitten.'),
 ('source','archive','Ich habe Informationen in alten Dokumenten gefunden.'),
 ('check','rel','Ich würde zuerst meine Verwandten fragen.'),
 ('food','meal','Ich mache einen Salat. Kannst du die Getränke mitbringen?'),
 ('opinion','no','Nein, ohne Auto ist es schwierig. Die Wege sind sehr lang.'),
 ('improve','bike','Ich würde mehr Radwege bauen. Dann kann man sicher Rad fahren.'),
 ('when','pm','Ich kann erst am Nachmittag kommen. Reicht das noch?'),
 ('stuff','boxes','Ich habe noch einige Kartons. Die kann ich mitbringen.')]
import onnxruntime as rt
from piper_tts import PiperVoice,SynthesisConfig
o=rt.SessionOptions()
o.intra_op_num_threads=2;o.inter_op_num_threads=1
rt.SessionOptions=lambda:o
speaker=PiperVoice.load("local/de.onnx")
import random
for idx,(key,expect,q) in enumerate(tests):
 f=dest/(str(idx)+'.pcm')
 if not f.exists():
  raw=b''.join(ch.audio_int16_bytes+b'\x00'*7300 for ch in speaker.synthesize(q,SynthesisConfig(length_scale=1.09,noise_scale=.46,noise_w_scale=.32,volume=.89)))
  au=subprocess.check_output(['ffmpeg','-loglevel','error','-f','s16le','-ar','22050','-ac','1','-i','-','-ar','16000','-ac','1','-f','s16le','-'],input=raw)
  f.write_bytes(b'\x00'*9600+au+b'\x00'*105600)
 data=f.read_bytes()
 r=KaldiRecognizer(model,16000)
 texts=[]
 for i in range(0,len(data),3200):
  if r.AcceptWaveform(data[i:i+3200]):texts.append(json.loads(r.Result())['text'])
 texts.append(json.loads(r.FinalResult())['text'])
 print(idx,key,expect,q,' '.join(texts).strip(),sep='|',flush=True)
