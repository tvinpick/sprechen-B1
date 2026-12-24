package de.sprechzeit.b1.praxis;

import android.content.Context;
import android.media.*;
import android.util.Log;
import java.io.*;
import java.util.concurrent.*;
import com.k2fsa.sherpa.onnx.*;

/** Records one answer at a time and writes down the words on the phone itself. Keeps only the last recording. */
final class Mic {
    /** on, volume (0-100), partial, work (ms), then exactly one of text, sound (no recogniser) or error. */
    interface Out{void tell(int token,String type,String data);}
    private static final String TAG="NemeckijB1";
    private static final int RATE=16000;
    /** Silence after a recording in tenths of a second, checked by tests/ending.py. */
    private static final int TAIL=20;
    private final Context context;
    private final Out out;
    private final ExecutorService decoder=Executors.newSingleThreadExecutor();
    private OnlineRecognizer model; // used on the decoder thread only
    private Take current;
    private volatile File last;

    Mic(Context context,Out out){
        this.context=context;this.out=out;
        File[] old=context.getCacheDir().listFiles((d,n)->n.startsWith("take")&&n.endsWith(".wav"));
        if(old!=null)for(File f:old)f.delete();
    }
    void start(int token,int pause,int seconds){
        forget();
        current=new Take(token,pause,Math.max(5,Math.min(seconds,600)));
        new Thread(current,"mic").start();
    }
    void enough(){if(current!=null)current.stop=true;}
    /** Drops a running recording. One that has already ended is still written down. */
    void forget(){if(current!=null&&!current.stop)current.cancelled=true;current=null;}
    File last(){return last;}
    void rest(){decoder.execute(()->{if(model!=null)model.release();model=null;});}
    void close(){forget();rest();decoder.shutdown();if(last!=null)last.delete();}

    /** Opens the German model from the assets, that takes a second or two. */
    private OnlineRecognizer open(){
        OnlineTransducerModelConfig net=new OnlineTransducerModelConfig();
        net.setEncoder("asr/encoder.onnx");net.setDecoder("asr/decoder.onnx");net.setJoiner("asr/joiner.onnx");
        OnlineModelConfig m=new OnlineModelConfig();
        m.setTransducer(net);m.setTokens("asr/tokens.txt");m.setNumThreads(2);m.setModelType("zipformer2");
        // A pause ends a part of the text; a part may be as long as the speaker likes
        EndpointConfig end=new EndpointConfig();
        end.setRule3(new EndpointRule(false,0,600));
        OnlineRecognizerConfig c=new OnlineRecognizerConfig();
        c.setModelConfig(m);c.setEndpointConfig(end);c.setDecodingMethod("modified_beam_search");
        return new OnlineRecognizer(context.getAssets(),c);
    }

    private final class Take implements Runnable {
        private final int token,pause,seconds;
        private final StringBuilder text=new StringBuilder();
        private OnlineStream rec;
        private String shown="";
        volatile boolean stop,cancelled;
        private volatile boolean word;
        Take(int token,int pause,int seconds){this.token=token;this.pause=pause;this.seconds=seconds;}

        private void tell(String type,String data){if(!cancelled)out.tell(token,type,data);}
        private void prepare(){
            if(cancelled)return;
            try{
                if(model==null)model=open();
                rec=model.createStream("");
            }catch(Exception|LinkageError e){Log.w(TAG,"No recogniser",e);rec=null;}
        }
        /** Decodes what has arrived. Returns the text of the part that is still open. */
        private String decode(){
            while(model.isReady(rec))model.decode(rec);
            String part=model.getResult(rec).getText().trim();
            if(!model.isEndpoint(rec))return part;
            keep(part);model.reset(rec);
            return "";
        }
        private void keep(String part){if(!part.isEmpty())text.append(text.length()>0?" ":"").append(part);}
        private void accept(byte[] pcm,int n){
            if(rec==null||cancelled)return;
            float[] x=new float[n/2];
            for(int i=0;i<x.length;i++)x[i]=(short)((pcm[2*i+1]<<8)|(pcm[2*i]&255))/32768f;
            try{
                rec.acceptWaveform(x,RATE);
                String now=(text+" "+decode()).trim();
                if(!now.isEmpty()&&!now.equals(shown)){shown=now;word=true;tell("partial",now);}
            }catch(RuntimeException e){Log.w(TAG,"Recogniser stopped",e);release();}
        }
        private void finish(boolean recorded){
            boolean ready=rec!=null;
            // Silence at the end brings out the last words. With 0.8 seconds 43 of 100 sentences lost their end, with 2 none
            if(ready&&!cancelled)try{rec.acceptWaveform(new float[RATE/10*TAIL],RATE);rec.inputFinished();keep(decode());}catch(RuntimeException e){ready=false;}
            release();
            if(!recorded)tell("error","");
            else tell(ready?"text":"sound",text.toString());
        }
        private void release(){if(rec!=null){rec.release();rec=null;}}

        @Override public void run(){
            AudioRecord mic=null;
            boolean ok=false;
            int total=0;
            File file=null;
            try{
                // The first words are recorded while the model is still opening
                decoder.execute(this::prepare);
                int min=AudioRecord.getMinBufferSize(RATE,AudioFormat.CHANNEL_IN_MONO,AudioFormat.ENCODING_PCM_16BIT);
                if(min<0)throw new IOException("format");
                mic=new AudioRecord(MediaRecorder.AudioSource.VOICE_RECOGNITION,RATE,AudioFormat.CHANNEL_IN_MONO,AudioFormat.ENCODING_PCM_16BIT,Math.max(min*2,2*RATE));
                if(mic.getState()!=AudioRecord.STATE_INITIALIZED)throw new IOException("init");
                file=File.createTempFile("take",".wav",context.getCacheDir());
                try(RandomAccessFile f=new RandomAccessFile(file,"rw")){
                    f.setLength(44);f.seek(44);
                    mic.startRecording();
                    if(mic.getRecordingState()!=AudioRecord.RECORDSTATE_RECORDING)throw new IOException("busy");
                    tell("on","");
                    VoiceGate gate=new VoiceGate(pause);
                    // The learner often taps while the last sound is still in the air, so three more tenths of a second are kept
                    int after=0;
                    while((!stop||after++<3)&&!cancelled&&total<seconds*2*RATE){
                        byte[] pcm=new byte[3200];
                        int n=mic.read(pcm,0,pcm.length);
                        if(n<=0)throw new IOException("read");
                        f.write(pcm,0,n);total+=n;
                        int peak=0;
                        for(int i=1;i<n;i+=2)peak=Math.max(peak,Math.abs((pcm[i]<<8)|(pcm[i-1]&255)));
                        tell("volume",String.valueOf(Math.min(100,(int)(Math.sqrt(peak/32768.)*115))));
                        boolean end=gate.push(pcm,n);
                        if(word)gate.word();
                        // Nobody speaks, or the speaker has finished
                        if(pause>0&&(end||!gate.heard&&gate.elapsed>=15000))stop=true;
                        decoder.execute(()->accept(pcm,n));
                    }
                    stop=true;
                    f.seek(0);
                    f.writeBytes("RIFF");f.writeInt(Integer.reverseBytes(total+36));f.writeBytes("WAVEfmt ");
                    f.writeInt(Integer.reverseBytes(16));f.writeShort(256);f.writeShort(256);
                    f.writeInt(Integer.reverseBytes(RATE));f.writeInt(Integer.reverseBytes(2*RATE));f.writeShort(512);f.writeShort(4096);
                    f.writeBytes("data");f.writeInt(Integer.reverseBytes(total));
                    ok=total>RATE/2;
                }
            }catch(IOException|RuntimeException e){Log.w(TAG,"No sound",e);}
            finally{if(mic!=null)mic.release();}
            if(ok&&!cancelled){
                File before=last;last=file;
                if(before!=null)before.delete();
                tell("work",String.valueOf(total/32));
            }else if(file!=null)file.delete();
            boolean recorded=ok;
            try{decoder.execute(()->finish(recorded));}catch(RejectedExecutionException closed){Log.i(TAG,"Closed");}
        }
    }
}
