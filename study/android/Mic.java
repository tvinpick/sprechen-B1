package de.sprechzeit.b1.praxis;

import android.content.Context;
import android.media.*;
import android.util.Log;
import java.io.*;
import java.util.concurrent.*;
import java.util.zip.*;
import org.json.*;
import org.vosk.Model;
import org.vosk.Recognizer;

/** Records one answer at a time and writes down the words on the phone itself. Keeps only the last recording. */
final class Mic {
    /** load, on, volume (0-100), partial, work (ms), then exactly one of text, sound (no recogniser) or error. */
    interface Out{void tell(int token,String type,String data);}
    private static final String TAG="NemeckijB1",MODEL="vosk-model-small-de-0.15/";
    private static final int RATE=16000;
    private final Context context;
    private final Out out;
    private final ExecutorService decoder=Executors.newSingleThreadExecutor();
    private Model model; // used on the decoder thread only
    private Take current;
    private volatile File last;
    private final File root,stamp;

    Mic(Context context,Out out){
        this.context=context;this.out=out;
        root=new File(context.getNoBackupFilesDir(),"de015");stamp=new File(root,"complete");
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
    void rest(){decoder.execute(()->{if(model!=null)model.close();model=null;});}
    void close(){forget();rest();decoder.shutdown();if(last!=null)last.delete();}

    /** Unpacks the model once, that takes several seconds. */
    private Model open(int token) throws IOException{
        if(!stamp.exists()){
            out.tell(token,"load","");
            try(ZipInputStream zip=new ZipInputStream(new BufferedInputStream(context.getAssets().open("model.zip")))){
                byte[] buf=new byte[65536];
                for(ZipEntry e;(e=zip.getNextEntry())!=null;){
                    if(e.isDirectory()||!e.getName().startsWith(MODEL))continue;
                    File f=new File(root,e.getName().substring(MODEL.length()));
                    if(!f.getCanonicalPath().startsWith(root.getCanonicalPath()+File.separator))throw new IOException("path");
                    f.getParentFile().mkdirs();
                    try(OutputStream o=new FileOutputStream(f)){for(int n;(n=zip.read(buf))>0;)o.write(buf,0,n);}
                }
            }
            if(!stamp.createNewFile())throw new IOException("stamp");
        }
        return new Model(root.getAbsolutePath());
    }

    private final class Take implements Runnable {
        private final int token,pause,seconds;
        private final StringBuilder text=new StringBuilder();
        private Recognizer rec;
        private int parts;
        private String shown="";
        volatile boolean stop,cancelled;
        private volatile boolean word;
        Take(int token,int pause,int seconds){this.token=token;this.pause=pause;this.seconds=seconds;}

        private void tell(String type,String data){if(!cancelled)out.tell(token,type,data);}
        private void prepare(){
            if(cancelled)return;
            try{
                if(model==null)model=open(token);
                rec=new Recognizer(model,RATE);
            }catch(Exception|LinkageError e){Log.w(TAG,"No recogniser",e);rec=null;}
        }
        private void add(String json) throws JSONException{
            String s=new JSONObject(json).optString("text").trim();
            if(!s.isEmpty())text.append(text.length()>0?" ":"").append(s);
        }
        private void accept(byte[] pcm,int n){
            if(rec==null||cancelled)return;
            try{
                boolean end=rec.acceptWaveForm(pcm,n);
                if(end)add(rec.getResult());
                if(!end&&++parts%4!=0)return;
                String now=(text+" "+(end?"":new JSONObject(rec.getPartialResult()).optString("partial"))).trim();
                if(!now.isEmpty()&&!now.equals(shown)){shown=now;word=true;tell("partial",now);}
            }catch(JSONException|RuntimeException e){Log.w(TAG,"Recogniser stopped",e);release();}
        }
        private void finish(boolean recorded){
            boolean ready=rec!=null;
            if(ready&&!cancelled)try{add(rec.getFinalResult());}catch(JSONException|RuntimeException e){ready=false;}
            release();
            if(!recorded)tell("error","");
            else tell(ready?"text":"sound",text.toString());
        }
        private void release(){if(rec!=null){rec.close();rec=null;}}

        @Override public void run(){
            AudioRecord mic=null;
            boolean ok=false;
            int total=0;
            File file=null;
            try{
                Future<?> ready=decoder.submit(this::prepare);
                // Later the first words are recorded while the model is still opening
                if(!stamp.exists())ready.get();
                if(cancelled)return;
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
                    while(!stop&&!cancelled&&total<seconds*2*RATE){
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
            }catch(IOException|RuntimeException|InterruptedException|ExecutionException e){Log.w(TAG,"No sound",e);}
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
