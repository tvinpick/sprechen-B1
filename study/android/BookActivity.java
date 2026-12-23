package de.sprechzeit.b1.praxis;

import android.Manifest;
import android.app.Activity;
import android.content.*;
import android.content.pm.*;
import android.content.res.AssetFileDescriptor;
import android.graphics.Color;
import android.media.*;
import android.os.*;
import android.view.*;
import android.webkit.*;
import android.widget.*;
import java.io.File;
import org.json.JSONObject;

/** Shows the page, plays recorded German sentences from assets/voice and lets the page use the microphone. */
public final class BookActivity extends Activity {
    private WebView web;
    private FrameLayout root;
    private SharedPreferences book;
    private boolean dark, gone, retried;
    private MediaPlayer player;
    private Mic mic;
    private int[] wish; // a recording that waits for the permission

    @Override public void onCreate(Bundle saved){
        super.onCreate(saved);
        book=getSharedPreferences("reader", MODE_PRIVATE);
        root=new FrameLayout(this);
        if(Build.VERSION.SDK_INT>=35){
            root.setOnApplyWindowInsetsListener((v,insets)->{
                android.graphics.Insets a=insets.getInsets(WindowInsets.Type.systemBars()|WindowInsets.Type.displayCutout()|WindowInsets.Type.ime());
                v.setPadding(a.left,a.top,a.right,a.bottom);
                return WindowInsets.CONSUMED;
            });
        }
        setContentView(root);
        setVolumeControlStream(AudioManager.STREAM_MUSIC);
        mic=new Mic(this,(token,type,data)->runOnUiThread(()->heard(token,type,data)));
        if((getApplicationInfo().flags&ApplicationInfo.FLAG_DEBUGGABLE)!=0)WebView.setWebContentsDebuggingEnabled(true);
        paint(book.getBoolean("night",false));
        startReader();
    }
    private void paint(boolean night){
        dark=night;
        int color=night?0xff101e1d:0xfff6f6f0;
        root.setBackgroundColor(color);
        if(web!=null)web.setBackgroundColor(color);
        Window win=getWindow();
        win.setStatusBarColor(color);
        win.setNavigationBarColor(night?0xff172926:Color.WHITE);
        win.getDecorView().setSystemUiVisibility(night?0:View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR|View.SYSTEM_UI_FLAG_LIGHT_NAVIGATION_BAR);
    }
    private void help(){
        release();
        TextView v=new TextView(this);
        v.setText("Учебник не открылся. Обнови Android System WebView или Chrome и открой приложение снова.\n\nТексты также можно читать в браузере из файла B1-Themen.html.");
        v.setTextColor(dark?Color.WHITE:0xff0f4640);
        v.setTextSize(18);v.setGravity(Gravity.CENTER);
        int p=(int)(24*getResources().getDisplayMetrics().density);v.setPadding(p,p,p,p);
        root.addView(v);
    }
    private void startReader(){
        if(gone)return;
        try{
            web=new WebView(this);
            web.setBackgroundColor(dark?0xff101e1d:0xfff6f6f0);
            WebSettings w=web.getSettings();
            w.setJavaScriptEnabled(true);
            w.setDomStorageEnabled(true);
            w.setBlockNetworkLoads(true);
            w.setAllowContentAccess(false);
            w.setAllowFileAccess(false);
            w.setAllowFileAccessFromFileURLs(false);
            w.setAllowUniversalAccessFromFileURLs(false);
            w.setTextZoom(100);
            w.setMediaPlaybackRequiresUserGesture(true);
            web.addJavascriptInterface(new Client(),"Reader");
            web.setWebViewClient(new WebViewClient(){
                @Override public boolean shouldOverrideUrlLoading(WebView v,WebResourceRequest req){return true;}
                @Override public boolean onRenderProcessGone(WebView view,RenderProcessGoneDetail d){
                    if(view==web){
                        release();
                        if(!gone){
                            if(retried)help();
                            else{retried=true;root.post(()->startReader());}
                        }
                    }
                    return true;
                }
                @Override public void onPageFinished(WebView v,String url){
                    v.evaluateJavascript("typeof window.readerBack==='function' && document.querySelectorAll('button').length>0",r->{
                        if(!gone&&web==v&&!"true".equals(r))help();
                    });
                }
            });
            root.addView(web,FrameLayout.LayoutParams.MATCH_PARENT,FrameLayout.LayoutParams.MATCH_PARENT);
            web.loadUrl("file:///android_asset/reader.html");
        }catch(RuntimeException problem){help();}
    }
    private void release(){
        if(web!=null){WebView v=web;web=null;root.removeView(v);v.destroy();}
    }
    @Override public void onBackPressed(){
        if(web==null){finish();return;}
        web.evaluateJavascript("typeof window.readerBack==='function' && window.readerBack()",r->{if(!gone&&!"true".equals(r))finish();});
    }
    private void quiet(){
        if(player!=null){MediaPlayer p=player;player=null;p.release();}
    }
    private void report(int token,boolean ok){
        quiet();
        if(web!=null)web.evaluateJavascript("spoken("+token+","+ok+")",null);
    }
    private interface Source{void set(MediaPlayer p) throws java.io.IOException;}
    private void play(Source source,boolean slow,int token){
        quiet();
        if(gone)return;
        MediaPlayer p=player=new MediaPlayer();
        p.setAudioAttributes(new AudioAttributes.Builder().setUsage(AudioAttributes.USAGE_MEDIA).setContentType(AudioAttributes.CONTENT_TYPE_SPEECH).build());
        p.setOnCompletionListener(x->{if(x==player)report(token,true);});
        p.setOnErrorListener((x,what,extra)->{if(x==player)report(token,false);return true;});
        p.setOnPreparedListener(x->{
            if(x!=player)return;
            if(slow)try{x.setPlaybackParams(new PlaybackParams().setSpeed(.72f).setPitch(1f));}catch(RuntimeException keepNormalSpeed){}
            x.start();
            getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        });
        try{source.set(p);p.prepareAsync();}
        catch(java.io.IOException|RuntimeException missing){report(token,false);}
    }
    private void clip(MediaPlayer p,String id) throws java.io.IOException{
        try(AssetFileDescriptor f=getAssets().openFd("voice/"+id+".ogg")){p.setDataSource(f.getFileDescriptor(),f.getStartOffset(),f.getLength());}
    }
    private void heard(int token,String type,String data){
        if(gone)return;
        if(type.equals("on"))getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        else if(!type.matches("volume|partial|load"))getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        if(web!=null)web.evaluateJavascript("heard("+token+",'"+type+"',"+JSONObject.quote(data)+")",null);
    }
    private void listen(int token,int pause,int seconds){
        quiet();
        if(gone)return;
        if(checkSelfPermission(Manifest.permission.RECORD_AUDIO)==PackageManager.PERMISSION_GRANTED)mic.start(token,pause,seconds);
        else{wish=new int[]{token,pause,seconds};requestPermissions(new String[]{Manifest.permission.RECORD_AUDIO},1);}
    }
    @Override public void onRequestPermissionsResult(int code,String[] names,int[] results){
        int[] w=wish;wish=null;
        if(w==null)return;
        if(results.length>0&&results[0]==PackageManager.PERMISSION_GRANTED)mic.start(w[0],w[1],w[2]);
        else heard(w[0],"denied","");
    }
    @Override protected void onPause(){
        super.onPause();
        if(wish!=null)return; // the question about the microphone is on top
        mic.forget();
        getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        if(web!=null)web.evaluateJavascript("hush()",null);
        quiet();
    }
    @Override public void onTrimMemory(int level){super.onTrimMemory(level);if(level>=TRIM_MEMORY_BACKGROUND)mic.rest();}
    @Override protected void onDestroy(){gone=true;quiet();mic.close();release();super.onDestroy();}
    public final class Client {
        @JavascriptInterface public String read(){return book.getString("state","{}");}
        @JavascriptInterface public void persist(String value){
            if(value!=null)book.edit().putString("state",value).apply();
        }
        @JavascriptInterface public void theme(boolean night){
            runOnUiThread(()->{if(!gone&&night!=dark){paint(night);book.edit().putBoolean("night",night).apply();}});
        }
        @JavascriptInterface public void say(String clip,boolean slow,int token){
            if(clip!=null&&clip.matches("[0-9a-f]{8}"))runOnUiThread(()->play(p->clip(p,clip),slow,token));
        }
        @JavascriptInterface public void hush(){runOnUiThread(()->{quiet();getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);});}
        /** Records until enough(), a pause of the given milliseconds (0: never) or the time limit. */
        @JavascriptInterface public void listen(int token,int pause,int seconds){runOnUiThread(()->BookActivity.this.listen(token,pause,seconds));}
        @JavascriptInterface public void enough(){runOnUiThread(()->mic.enough());}
        @JavascriptInterface public void forget(){runOnUiThread(()->{mic.forget();getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);});}
        @JavascriptInterface public void replay(int token){
            runOnUiThread(()->{File f=mic.last();if(f==null)report(token,false);else play(p->p.setDataSource(f.getPath()),false,token);});
        }
    }
}
