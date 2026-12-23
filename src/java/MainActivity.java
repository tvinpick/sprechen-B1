package de.sprechzeit.b1.duo;

import android.Manifest;
import android.app.Activity;
import android.content.pm.PackageManager;
import android.content.res.AssetFileDescriptor;
import android.graphics.Color;
import android.media.*;
import android.os.*;
import android.view.*;
import android.webkit.*;
import android.widget.FrameLayout;
import java.io.*;
import java.util.concurrent.*;
import java.util.zip.*;
import org.json.JSONObject;
import org.vosk.Model;
import org.vosk.Recognizer;

public class MainActivity extends Activity {
    private WebView web;
    private BasicScreen basic;
    private FrameLayout root;
    private volatile boolean dead;
    private boolean foreground;
    private int pending=-1;
    private MediaPlayer player;
    private final ExecutorService decoder=Executors.newSingleThreadExecutor();
    private Model model;
    private volatile Attempt current;
    int gap=0;
    String focusSlot="";
    boolean verifyShort=true,extraTime=true;
    Evidence latestEvidence;
    String quietNote="";
    int extraGap=0;
    void resetCapture(){latestEvidence=null;quietNote="";extraGap=0;}
    boolean longSpeech=false;
    void warm(int id) {
        decoder.execute(()->{
            try{if(model==null)model=loadModel(id);event(id,"warm","");}
            catch(Throwable bad){event(id,"modelError","");}
        });
    }
    void cool(){decoder.execute(()->{if(model!=null)model.close();model=null;});}
    File keepClip(){
        Attempt a=current;if(a==null||!a.done)return null;
        File f=a.file;a.file=null;return f;
    }
    void extraStart(FrameLayout root) {}
    void onSound(int id,String type,String data) {}
    boolean duo(){return false;}

    @Override public void onCreate(Bundle b) {
        super.onCreate(b);
        File[] tmp=getCacheDir().listFiles(); if(tmp!=null)for(File f:tmp)if(f.getName().startsWith("clip")&&f.getName().endsWith(".wav"))f.delete();
        int color=Color.rgb(248,248,244);
        Window win=getWindow();
        win.setStatusBarColor(color);
        win.setNavigationBarColor(Color.WHITE);
        win.getDecorView().setSystemUiVisibility(View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR|View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR);
        root=new FrameLayout(this);
        root.setBackgroundColor(color);
        if(Build.VERSION.SDK_INT>=35){
            root.setOnApplyWindowInsetsListener((v,i)->{
                android.graphics.Insets a=i.getInsets(WindowInsets.Type.systemBars()|WindowInsets.Type.displayCutout()|WindowInsets.Type.ime());
                v.setPadding(a.left,a.top,a.right,a.bottom);
                return WindowInsets.CONSUMED;
            });
        }
        setContentView(root);
        if(duo()){extraStart(root);return;}
        if(getPreferences(0).getBoolean("basic",false)) { basic=new BasicScreen(this,root); return; }
        try{ web=new WebView(this); }catch(Throwable e){basic=new BasicScreen(this,root);return;}
        if(Build.SUPPORTED_ABIS[0].startsWith("x86"))web.setLayerType(View.LAYER_TYPE_SOFTWARE,null);
        web.setBackgroundColor(color);
        WebSettings w=web.getSettings();
        w.setJavaScriptEnabled(true);
        w.setDomStorageEnabled(true);
        w.setAllowContentAccess(false);
        w.setAllowFileAccess(false);
        w.setAllowFileAccessFromFileURLs(false);
        w.setAllowUniversalAccessFromFileURLs(false);
        w.setBlockNetworkLoads(true);
        w.setTextZoom(100);
        web.setWebViewClient(new WebViewClient(){
            @Override public boolean onRenderProcessGone(WebView view, RenderProcessGoneDetail detail){
                discard();root.removeView(view);web=null;view.destroy();
                if(!dead){getPreferences(0).edit().putBoolean("basic",true).apply();basic=new BasicScreen(MainActivity.this,root);}
                return true;
            }
            @Override public void onPageFinished(WebView v,String url){
                v.evaluateJavascript("document.querySelectorAll('button').length",n->{
                    android.util.Log.i("Sprechzeit","UI loaded, buttons "+n);
                    if("0".equals(n)&&!dead&&web==v){root.removeView(v);web=null;v.destroy();basic=new BasicScreen(MainActivity.this,root);}
                });
            }
            @Override public boolean shouldOverrideUrlLoading(WebView wv,WebResourceRequest r){return true;}
            @Override public WebResourceResponse shouldInterceptRequest(WebView v,WebResourceRequest r){
                String u=r.getUrl().toString();
                if(u.startsWith("file:///android_asset/www/")) return null;
                return new WebResourceResponse("text/plain","utf-8",new ByteArrayInputStream(new byte[0]));
            }
        });
        web.addJavascriptInterface(new VoiceBridge(),"Voice");
        root.addView(web,new FrameLayout.LayoutParams(-1,-1));
        web.loadUrl("file:///android_asset/www/index.html");
    }
    void event(int id,String type,String data){
        if(dead)return;
        runOnUiThread(()->{
            if(!dead && duo()){onSound(id,type,data);return;}
            if(!dead && basic!=null){basic.onVoice(id,type,data);return;}
            if(!dead&&web!=null)web.evaluateJavascript("window.voiceEvent&&window.voiceEvent("+id+","+JSONObject.quote(type)+","+JSONObject.quote(data)+")",null);
        });
    }
    @Override protected void onResume(){
        super.onResume();foreground=true;
        if(pending>=0 && checkSelfPermission(Manifest.permission.RECORD_AUDIO)==PackageManager.PERMISSION_GRANTED)start(pending);
    }
    @Override protected void onPause(){
        foreground=false;
        stopAudio();
        Attempt a=current;if(a!=null)a.stop=true;
        event(0,"paused","");
        super.onPause();
    }
    @Override protected void onDestroy(){
        dead=true;
        discard();
        decoder.execute(()->{if(model!=null)model.close();model=null;});
        decoder.shutdown();
        if(web!=null){web.removeJavascriptInterface("Voice");web.destroy();}
        super.onDestroy();
    }
    @Override public void onBackPressed(){
        if(basic!=null){ basic.back(); return; }
        if(web==null){ finish(); return; }
        web.evaluateJavascript("typeof backInApp==='function'?backInApp():false",v->{if(!"true".equals(v))finish();});
    }
    void stopAudio(){
        if(player!=null){player.release();player=null;}
    }
    void play(String key,int speed){
        if(!foreground)return;
        stopAudio();
        if(current!=null && !current.done)return;
        try{
            MediaPlayer m=new MediaPlayer();
            player=m;
            if(duo()&&key.startsWith("clip")&&key.endsWith(".wav")&&key.indexOf('/')<0){
                m.setDataSource(new File(getCacheDir(),key).getAbsolutePath());
            }else if(key.equals("own")){
                Attempt a=current;
                if(a==null || a.file==null || !a.file.exists()) throw new IOException("gone");
                m.setDataSource(a.file.getAbsolutePath());
            }else{
                if(!key.matches("[a-f0-9]{14}"))throw new IOException("key");
                try(AssetFileDescriptor fd=getAssets().openFd("www/voice/"+key+".mp3")){
                    m.setDataSource(fd.getFileDescriptor(),fd.getStartOffset(),fd.getLength());
                }
            }
            m.setOnCompletionListener(mp->{if(player==mp){stopAudio();event(0,"played","");}});
            m.setOnErrorListener((mp,e,c)->{if(player==mp){stopAudio();event(0,"soundError","");}return true;});
            m.setOnPreparedListener(mp->{
                if(player!=mp)return;
                if(speed==78)try{mp.setPlaybackParams(new PlaybackParams().setSpeed(.78f).setPitch(1f));}catch(Exception ignore){}
                try{mp.start();}catch(Exception e){stopAudio();event(0,"soundError","");}
            });
            m.prepareAsync();
        }catch(Exception e){stopAudio();event(0,"soundError","");}
    }
    void discard(){
        pending=-1;
        stopAudio();
        Attempt old=current;
        current=null;
        if(old!=null){
            old.stop=true;old.cancelled=true;
            if(old.file!=null)old.file.delete();
            if(!decoder.isShutdown())decoder.execute(old::release);
        }
        getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
    }
    void start(int id){
        if(!foreground){pending=id;return;}
        discard();
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        Attempt a=new Attempt(id);current=a;
        decoder.execute(a::init);
        new Thread(a::record,"Sprechzeit-Mic").start();
    }
    @Override public void onRequestPermissionsResult(int code,String[] p,int[] result){
        super.onRequestPermissionsResult(code,p,result);
        if(code==88 && pending>=0){
            int id=pending;
            if(result.length==0 || result[0]!=PackageManager.PERMISSION_GRANTED){
                pending=-1;event(id,"denied","");
            }else if(foreground)start(id);
        }
    }
    void recordBasic(int id){new VoiceBridge().begin(id);}
    void stopBasic(){new VoiceBridge().stop();}
    void basicMode(boolean value){
        discard();getPreferences(0).edit().putBoolean("basic",value).apply();recreate();
    }
    final class VoiceBridge {
        @JavascriptInterface public String actualDay(String answer){return Reply.choose("day",answer);}
        @JavascriptInterface public String actualTransport(String answer){return Reply.choose("transport",answer);}

        @JavascriptInterface public void simpleMode(){runOnUiThread(()->basicMode(true));}
        @JavascriptInterface public void begin(int id){
            runOnUiThread(()->{
                if(dead||!foreground){event(id,"error","");return;}
                discard();
                if(checkSelfPermission(Manifest.permission.RECORD_AUDIO)!=PackageManager.PERMISSION_GRANTED){
                    pending=id;requestPermissions(new String[]{Manifest.permission.RECORD_AUDIO},88);
                }else start(id);
            });
        }
        @JavascriptInterface public void stop(){runOnUiThread(()->{if(current!=null)current.stop=true;});}
        @JavascriptInterface public void listen(String key,int speed){runOnUiThread(()->play(key,speed));}
        @JavascriptInterface public void hush(){runOnUiThread(()->stopAudio());}
        @JavascriptInterface public void clear(){runOnUiThread(()->discard());}
    }
    Model loadModel() throws IOException{return loadModel(-1);}
    Model loadModel(int id) throws IOException{
        File root=new File(getNoBackupFilesDir(),"de015");
        File stamp=new File(root,"complete");
        if(!stamp.exists()){
            root.mkdirs();
            try(ZipInputStream zip=new ZipInputStream(new BufferedInputStream(getAssets().open("model.zip")))){
                long total=0;int lastMb=0;
                ZipEntry entry;
                byte[] buf=new byte[65536];
                while((entry=zip.getNextEntry())!=null){
                    if(entry.isDirectory())continue;
                    String path=entry.getName();
                    if(!path.startsWith("vosk-model-small-de-0.15/"))continue;
                    File dst=new File(root,path.substring(path.indexOf('/')+1));
                    if(!dst.getCanonicalPath().startsWith(root.getCanonicalPath()+File.separator))throw new IOException("path");
                    dst.getParentFile().mkdirs();
                    try(OutputStream out=new BufferedOutputStream(new FileOutputStream(dst))){
                        int sz;while((sz=zip.read(buf))>0){
                            out.write(buf,0,sz);total+=sz;
                            int mb=(int)(total/1000000);
                            if(id>0&&mb!=lastMb){lastMb=mb;event(id,"unzip",String.valueOf(mb));}
                        }
                    }
                }
            }
            stamp.createNewFile();
        }
        if(id>0)event(id,"startModel","");
        return new Model(root.getAbsolutePath());
    }
    final class Attempt {
        final int id;
        volatile boolean stop,cancelled,done;
        volatile File file;
        Recognizer rec;
        final boolean auto=duo();
        final VoiceGate gate=new VoiceGate(gap);
        final int maxMillis=longSpeech?242000:105000;
        final Evidence evidence=new Evidence(focusSlot);
        final boolean verify=auto&&verifyShort,adapt=auto&&extraTime&&!longSpeech;
        volatile int grace;
        int scans;String last="";
        volatile boolean recognized;
        volatile long wordAt;

        StringBuilder text=new StringBuilder();
        Attempt(int i){id=i;}
        void init(){
            if(cancelled)return;
            try{
                if(model==null)model=loadModel();
                if(!cancelled){rec=new Recognizer(model,16000f);if(verify&&Evidence.sensitive(evidence.kind))rec.setWords(true);}
            }catch(Throwable failure){android.util.Log.w("Sprechzeit","Recognizer unavailable",failure);}
        }
        void release(){if(rec!=null){rec.close();rec=null;}}
        void append(String json) throws Exception{
            JSONObject data=new JSONObject(json);if(verify)evidence.observe(data);String segment=data.optString("text","").trim();
            if(segment.length()>0){if(text.length()>0)text.append(" ");text.append(segment);}
        }
        void accept(byte[] bytes,int n){
            if(rec==null||cancelled)return;
            try{
                boolean sentence=rec.acceptWaveForm(bytes,n);
                if(sentence)append(rec.getResult());
                if(auto&&(sentence||++scans%4==0)){
                    String part=sentence?"":new JSONObject(rec.getPartialResult()).optString("partial","");
                    String words=(text.toString()+" "+part).trim();
                    if(!last.equals(words)&&!words.isEmpty()){
                        if(words.length()>0)recognized=true;
                        last=words;wordAt=SystemClock.elapsedRealtime();if(adapt)grace=VoiceGate.extra(words);
                        event(id,"partial",words);
                    }
                }
            }
            catch(Throwable err){release();}
        }
        void report(){
            if(cancelled){release();return;}
            boolean available=rec!=null;
            try{if(available)append(rec.getFinalResult());}catch(Throwable err){available=false;}
            release();
            String first=text.toString();
            if(!cancelled&&available&&verify&&evidence.shouldCheck(first)){
                event(id,"verify","");
                first=evidence.second(model,file,first,()->cancelled||dead);
            }
            final String result=first;
            final boolean ok=available;
            if(!cancelled)runOnUiThread(()->{
                if(!dead&&!cancelled&&current==this){
                    latestEvidence=evidence;quietNote=gate.warning();
                    event(id,ok?"text":"offline",result);
                }
            });
        }
        void record(){
            AudioRecord mic=null;
            long total=0;
            boolean ok=false;
            try{
                int min=AudioRecord.getMinBufferSize(16000,AudioFormat.CHANNEL_IN_MONO,AudioFormat.ENCODING_PCM_16BIT);
                if(min<0)throw new IOException("unsupported");
                mic=new AudioRecord(MediaRecorder.AudioSource.VOICE_RECOGNITION,16000,AudioFormat.CHANNEL_IN_MONO,AudioFormat.ENCODING_PCM_16BIT,Math.max(min*2,32000));
                if(mic.getState()!=AudioRecord.STATE_INITIALIZED)throw new IOException("init");
                file=File.createTempFile("clip",".wav",getCacheDir());
                try(RandomAccessFile out=new RandomAccessFile(file,"rw")){
                    out.setLength(44);out.seek(44);
                    if(cancelled||stop)return;
                    mic.startRecording();
                    if(mic.getRecordingState()!=AudioRecord.RECORDSTATE_RECORDING)throw new IOException("mic");
                    event(id,"recording","");
                    while(!stop && total<240L*32000){
                        byte[] bytes=new byte[3200];
                        int n=mic.read(bytes,0,bytes.length);
                        if(n<=0)throw new IOException("read");
                        out.write(bytes,0,n);total+=n;
                        int peak=0;
                        for(int i=1;i<n;i+=2)peak=Math.max(peak,Math.abs((bytes[i]<<8)|(bytes[i-1]&255)));
                        event(id,"volume",String.valueOf(peak));
                        if(auto){
                            boolean endpoint=gate.push(bytes,n)&&gate.quiet>=gate.pause+grace;
                            if(recognized)gate.wordEvidence();
                            event(id,"clock",gate.elapsed+","+gate.quiet+","+gate.length()+","+grace);
                            if(endpoint||(!recognized&&gate.elapsed>=24000)||gate.elapsed>=maxMillis||
                                (recognized&&SystemClock.elapsedRealtime()-wordAt>gate.pause+grace+3800&&gate.elapsed>=gate.pause+grace+4000&&gate.quiet>=600))stop=true;
                        }
                        if(!dead)decoder.execute(()->accept(bytes,n));
                    }
                    if(auto&&gate.heard&&!cancelled&&total>8000){
                        long skip=Math.max(0,gate.first-420)*32L;
                        long limit=total-Math.max(0,gate.quiet-450)*32L;
                        if(limit-skip>5600){
                            long read=44+skip,write=44;
                            byte[] buf=new byte[32768];
                            while(read<limit+44){
                                out.seek(read);int size=out.read(buf,0,(int)Math.min(limit+44-read,buf.length));
                                if(size<1)break;
                                out.seek(write);out.write(buf,0,size);read+=size;write+=size;
                            }
                            total=write-44;out.setLength(write);
                        }
                    }
                    out.seek(0);
                    out.writeBytes("RIFF");out.writeInt(Integer.reverseBytes((int)total+36));out.writeBytes("WAVEfmt ");
                    out.writeInt(Integer.reverseBytes(16));out.writeShort(256);out.writeShort(256);
                    out.writeInt(Integer.reverseBytes(16000));out.writeInt(Integer.reverseBytes(32000));out.writeShort(512);out.writeShort(4096);
                    out.writeBytes("data");out.writeInt(Integer.reverseBytes((int)total));
                    ok=total>3200;
                }
            }catch(Exception e){android.util.Log.w("Sprechzeit","Audio unavailable",e);}
            finally{
                if(mic!=null){try{mic.stop();}catch(Exception ignore){}mic.release();}
                done=true;
                if((cancelled||!ok)&&file!=null)file.delete();
                if(!cancelled && !dead){
                    runOnUiThread(()->{if(current==this)getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);});
                    if(ok){
                        event(id,"stopped",String.valueOf(total/32));
                        try{decoder.execute(this::report);}catch(RejectedExecutionException ignore){}
                    }else{
                        event(id,"error","");
                        try{decoder.execute(this::release);}catch(RejectedExecutionException ignore){}
                    }
                }
            }
        }
    }
}
