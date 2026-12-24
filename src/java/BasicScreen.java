package de.sprechzeit.b1.duo;

import android.content.*;
import android.graphics.*;
import android.graphics.drawable.GradientDrawable;
import android.view.*;
import android.widget.*;
import java.util.*;
import java.io.*;
import org.json.*;

final class BasicScreen {
    private final MainActivity host;
    private final FrameLayout root;
    private final SharedPreferences prefs;
    private final int ink=0xff143d3b,green=0xff006857,muted=0xff466861,mint=0xffd2f3dd,sand=0xffffe8cd;
    private final float scale;
    private final Typeface type;
    private JSONArray scenes, sos;
    private JSONObject voices,s,c;
    private LinearLayout box;
    private ScrollView scroll;
    private int page,step,session=5000;
    private boolean busy,hadHelp;
    private Button mic;
    private TextView status;
    private EditText answer;
    private int dp(int d){return Math.round(d*scale);}
    BasicScreen(MainActivity h,FrameLayout frame){
        host=h;root=frame;scale=host.getResources().getDisplayMetrics().density;
        prefs=host.getSharedPreferences("basicStudy",0);
        type=Typeface.createFromAsset(host.getAssets(),"www/manrope.ttf");
        try(InputStream in=host.getAssets().open("www/data.js")){
            ByteArrayOutputStream out=new ByteArrayOutputStream();
            byte[] buf=new byte[16384];int n;while((n=in.read(buf))>0)out.write(buf,0,n);
            String data=out.toString("UTF-8");
            scenes=new JSONArray(data.substring(data.indexOf('=' )+1,data.indexOf(";\nconst voices=")));
            voices=new JSONObject(data.substring(data.indexOf("const voices=")+13,data.indexOf(";\nconst sos=")));
            sos=new JSONArray(data.substring(data.indexOf("const sos=")+10,data.lastIndexOf(';')));
            android.util.Log.i("Sprechzeit","Basic screen ready, exercises "+scenes.length());
            home();
        }catch(Exception e){android.util.Log.w("Sprechzeit","Basic screen",e);begin(0);text("Не удалось открыть задания",22,ink,true);button("Повторить запуск",ink,()->host.basicMode(false));}
    }
    void back(){if(page==0)host.finish();else home();}
    void begin(int screen){
        host.discard();session++;busy=false;mic=null;answer=null;status=null;
        page=screen;root.removeAllViews();
        scroll=new ScrollView(host);
        box=new LinearLayout(host);box.setOrientation(LinearLayout.VERTICAL);
        box.setPadding(dp(18),dp(14),dp(18),dp(30));scroll.addView(box);root.addView(scroll);
        if(screen>0)button("‹    На главную",mint,this::home);
    }
    void add(View k,int gap){
        LinearLayout.LayoutParams lp=new LinearLayout.LayoutParams(-1,-2);lp.topMargin=dp(gap);box.addView(k,lp);
    }
    void style(View v,int bg){
        GradientDrawable g=new GradientDrawable();g.setColor(bg);g.setCornerRadius(dp(17));v.setBackground(g);v.setPadding(dp(15),dp(12),dp(15),dp(12));
    }
    TextView text(String t,int size,int color,boolean bold){
        TextView v=new TextView(host);v.setText(t);v.setTextSize(size);v.setTextColor(color);v.setTypeface(type,bold?1:0);v.setLineSpacing(0,1.08f);add(v,9);return v;
    }
    Button button(String t,int bg,Runnable f){
        Button b=new Button(host);b.setAllCaps(false);b.setStateListAnimator(null);
        b.setText(t);b.setTextSize(15);b.setMinHeight(dp(50));b.setTypeface(type,1);b.setTextColor(bg==ink||bg==green?Color.WHITE:ink);b.setGravity(Gravity.CENTER);style(b,bg);
        b.setOnClickListener(v->{v.performHapticFeedback(HapticFeedbackConstants.VIRTUAL_KEY);f.run();});add(b,10);return b;
    }
    JSONObject find(String id){
        for(int j=0;j<scenes.length();j++)if(id.equals(scenes.optJSONObject(j).optString("id")))return scenes.optJSONObject(j);
        return scenes.optJSONObject(0);
    }
    int today(){
        Calendar a=Calendar.getInstance();return (int)((a.getTimeInMillis()+a.getTimeZone().getOffset(a.getTimeInMillis()))/86400000L);
    }
    String key(){return s.optString("id")+"."+step;}
    void home(){
        begin(0);
        text("Sprechzeit  B1",25,ink,true);
        text("Простой режим   ·   "+prefs.getInt("n",0)+" ответов",14,muted,false);
        text("Моя первая презентация",23,ink,true);
        text("Как лучше учить немецкий? Попробуй сказать по одной мысли на каждом из пяти шагов.",15,muted,false);
        button("Начать по шагам   ›",ink,()->lesson(find("first"),0));
        button("Всё выступление и вопрос",mint,()->lesson(find("pgerman"),0));
        text("Беседа о переезде",19,ink,true);
        for(String id:new String[]{"family","archive","moveDE"})button(find(id).optString("title"),Color.WHITE,()->lesson(find(id),0));
        button("Если растерялся",sand,this::phrases);
        text("К повторению",19,ink,true);
        int n=0;
        for(int j=0;j<scenes.length();j++){
            JSONObject sc=scenes.optJSONObject(j);
            for(int i=0;i<sc.optJSONArray("cards").length();i++){
                final int index=i;
                if(prefs.getInt(sc.optString("id")+"."+i,999999)<=today()){
                    n++;button(sc.optString("title")+"  ·  "+(index+1),mint,()->lesson(sc,index));
                }
            }
        }
        if(n==0)text("Здесь появятся ответы, которые пора повторить.",14,muted,false);
        button("Все тренировки   ·   "+scenes.length(),ink,this::library);
        text("Этот режим работает без WebView. Прогресс хранится отдельно. Для пробника с таймером открой полный режим.",13,muted,false);
        button("Открыть полный режим",mint,()->host.basicMode(false));
    }
    void library(){
        begin(1);text("Тренировки",25,ink,true);
        String[] groups={"guide","plan","talk","feedback","life","rescue","self","meet","photo","discuss"};
        String[] names={"По шагам","План вместе","Презентация","Отзыв и вопрос","Переезд","Неожиданности","О себе","Знакомство","Фото и опыт","Мнения"};
        for(int i=0;i<groups.length;i++){
            text(names[i],18,ink,true);
            for(int j=0;j<scenes.length();j++){
                JSONObject a=scenes.optJSONObject(j);
                if(groups[i].equals(a.optString("kind")))button(a.optString("title"),Color.WHITE,()->lesson(a,0));
            }
        }
    }
    void phrases(){
        begin(2);text("Если растерялся",23,ink,true);
        for(int i=0;i<sos.length();i++){
            JSONArray row=sos.optJSONArray(i);
            text(row.optString(1),15,green,true);button(row.optString(0),Color.WHITE,()->play(row.optString(0),100));text(row.optString(2),14,muted,false);
        }
    }
    void play(String q,int speed){if(!busy)host.play(voices.optString(q),speed);}
    void lesson(JSONObject a,int i){
        begin(3);s=a;step=i;hadHelp=false;
        JSONArray list=s.optJSONArray("cards");c=list.optJSONObject(i);
        text(s.optString("title")+"   ·   "+(i+1)+"/"+list.length(),20,ink,true);
        text(s.optString("goal"),14,muted,false);
        if(i==0 && "discuss talk self".contains(s.optString("kind")))text(s.optString("de"),15,green,true);
        if(i==0&&s.has("pic")){
            try(InputStream in=host.getAssets().open("www/photos/"+s.optString("pic")+".jpg")){
                ImageView img=new ImageView(host);img.setAdjustViewBounds(true);img.setMaxHeight(dp(250));img.setImageBitmap(BitmapFactory.decodeStream(in));add(img,9);
            }catch(IOException ignored){}
        }
        String q=c.optString("q");
        style(text(q,20,ink,true),Color.WHITE);
        button("Слушать    ▶",mint,()->play(q,100));
        button("Медленно    ·    0,78×",mint,()->play(q,78));
        mic=button("Ответить голосом",ink,()->{
            if(busy){host.stopBasic();return;}
            busy=true;mic.setText("Подключаю микрофон…");status.setText("Запись только на телефоне");
            answer.setText("");host.recordBasic(++session);
        });
        status=text("Говори своими словами. Можно также вписать свой ответ.",13,muted,false);
        answer=new EditText(host);answer.setHint("Твой ответ");answer.setTextColor(ink);answer.setMinLines(2);answer.setTextSize(16);answer.setBackgroundColor(Color.WHITE);answer.setPadding(dp(10),dp(5),dp(10),dp(5));add(answer,8);
        Button own=button("Прослушать запись",mint,()->{if(!busy)host.play("own",100);});own.setVisibility(View.GONE);own.setTag("replay");
        LinearLayout body=box;
        TextView tr=text(c.optString("ru"),15,muted,false);tr.setVisibility(View.GONE);
        Button translate=button("Перевод вопроса",Color.WHITE,()->{hadHelp=true;tr.setVisibility(View.VISIBLE);});translate.setOnLongClickListener(v->false);
        final int[] hint={0};
        Button help=button("Подсказка",sand,()->{});
        help.setOnClickListener(v->{
            if(busy||box!=body)return;
            hadHelp=true;
            switch(hint[0]++){
             case 0:style(text(c.optString("idea"),15,ink,false),sand);help.setText("Как начать?");break;
             case 1:text(c.optString("lead"),17,ink,true);help.setText("Показать пример");break;
             default:review();return;
            }
            scroll.post(()->scroll.fullScroll(View.FOCUS_DOWN));
        });
        button("Сравнить с примером",ink,()->{if(!busy)review();});
        play(q,100);
    }
    void review(){
        String user=answer.getText().toString().trim();
        boolean aided=hadHelp;
        begin(4);
        text("Проверь себя",22,ink,true);
        if(!user.isEmpty()){text("Твой ответ",14,green,true);text(user,16,ink,false);}
        text(c.optString("idea"),15,muted,false);text("Пример ответа",14,green,true);
        style(text(c.optString("ex"),17,ink,true),Color.WHITE);
        button("Слушать пример    ▶",mint,()->play(c.optString("ex"),100));
        text(c.optString("tr"),15,muted,false);style(text(c.optString("why"),15,ink,false),mint);
        button("Ещё одна попытка",Color.WHITE,()->lesson(s,step));
        button("Повторить сегодня",sand,()->mark(0));
        button(aided?"Дальше · повторить завтра":"Получилось · дальше",ink,()->mark(aided?1:2));
    }
    void mark(int grade){
        int n=grade<2?0:Math.min(5,prefs.getInt(key()+"_level",0)+1);
        int days=grade==0?0:new int[]{1,1,3,7,14,30}[n];
        prefs.edit().putInt(key()+"_level",n).putInt(key(),today()+days).putInt("n",prefs.getInt("n",0)+1).apply();
        if(step+1<s.optJSONArray("cards").length())lesson(s,step+1);
        else if("first".equals(s.optString("id")))lesson(find("pgerman"),0);else home();
    }
    void onVoice(int id,String type,String data){
        if(page!=3||id!=session||mic==null)return;
        switch(type){
            case "recording":mic.setText("Завершить ответ");status.setText("Идёт запись…");break;
            case "stopped":busy=false;mic.setText("Записать заново");status.setText("Распознаю…");box.findViewWithTag("replay").setVisibility(View.VISIBLE);break;
            case "text":case "offline":if(answer.length()==0)answer.setText(data);status.setText("Проверь запись. Если телефон ослышался, исправь текст.");break;
            case "error":case "denied":busy=false;mic.setText("Ответить голосом");status.setText("Проверь доступ к микрофону или введи ответ текстом.");break;
        }
    }
}
