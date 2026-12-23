package de.sprechzeit.b1.praxis;

import android.app.Activity;
import android.content.*;
import android.graphics.Color;
import android.os.*;
import android.view.*;
import android.webkit.*;
import android.widget.*;

/** Local reader. Only the edition with audio can open the separate conversation activity. */
public final class BookActivity extends Activity {
    private WebView web;
    private FrameLayout root;
    private SharedPreferences book;
    private boolean dark, gone, retried;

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
    @Override protected void onDestroy(){gone=true;release();super.onDestroy();}
    public final class Client {
        @JavascriptInterface public boolean full(){return BuildMode.PLUS;}
        @JavascriptInterface public String read(){return book.getString("state","{}");}
        @JavascriptInterface public void persist(String value){
            if(value!=null)book.edit().putString("state",value).apply();
        }
        @JavascriptInterface public void extras(){
            if(BuildMode.PLUS)runOnUiThread(()->{
                if(!gone)startActivity(new Intent().setClassName(BookActivity.this,"de.sprechzeit.b1.duo.TalkActivity"));
            });
        }
        @JavascriptInterface public void theme(boolean night){
            runOnUiThread(()->{if(!gone&&night!=dark){paint(night);book.edit().putBoolean("night",night).apply();}});
        }
        @JavascriptInterface public void copy(String text){
            if(text==null||text.isEmpty())return;
            runOnUiThread(()->{
                if(gone)return;
                try{
                    ClipboardManager cb=(ClipboardManager)getSystemService(CLIPBOARD_SERVICE);
                    cb.setPrimaryClip(ClipData.newPlainText("B1",text));
                }catch(RuntimeException ex){Toast.makeText(BookActivity.this,"Выдели текст и скопируй вручную",Toast.LENGTH_SHORT).show();}
            });
        }
    }
}
