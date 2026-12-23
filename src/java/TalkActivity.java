package de.sprechzeit.b1.duo;

import android.Manifest;
import android.content.*;
import android.content.pm.PackageManager;
import android.graphics.*;
import android.graphics.drawable.*;
import android.os.*;
import android.view.*;
import android.widget.*;
import java.util.*;
import java.io.*;
import org.json.*;

public final class TalkActivity extends MainActivity {
    final int ink=0xff103e39, dark=0xff103c39, green=0xff006857, muted=0xff496964, text2=0xffb7e5d4,
        white=0xffffffff,paper=0xfff8f8f4, mint=0xffbaf1c8,light=0xffdef2e9, peach=0xffffe8d1,orange=0xfffa8752;
    final int MATCH=-1,WRAP=-2;
    final Handler timer=new Handler(Looper.getMainLooper());
    final HashMap<String,Bitmap> art=new HashMap<>();
    final ArrayList<Answer> log=new ArrayList<>();
    FrameLayout root;LinearLayout body;ScrollView scroll;
    SharedPreferences prefs;
    final HashMap<Integer,Typeface> fonts=new HashMap<>();
    JSONArray topics,steps,turn;JSONObject voices,extra,topic,checks,endings;
    Dialogue memory;
    JSONObject profileQuiz,aliases;
    String mapped="";
    boolean micQuiz(){return topic!=null&&topic.optString("id").equals("micro");}
    JSONArray clarification;
    String lastAttempt="",approved="";
    boolean silent;
    final ArrayDeque<String> closing=new ArrayDeque<>();
    TextView title,heard,said,translation,hint,phase,detail,clock;
    Wave wave;
    int page,session=50,step,topicIdx,tries,silences,secs,firstMs,limit,speed;
    boolean live,translated,aided,slow,permitting,processing,secret,committed;
    String status="",raw="",state="",slot="",lastMessage="";
    Runnable next;
    static final int HOME=0,TOPICS=1,PREFS=2,PLAY=3,PAUSE=4,RESULT=5,STATS=6;
    static final class Answer{
        String words,first="",note="",alt="",what="";JSONArray q;File clip;int sec;boolean helped,skipped;
    }
    boolean duo(){return true;}
    int dp(float x){return Math.round(x*getResources().getDisplayMetrics().density);}
    int day(){Calendar a=Calendar.getInstance();long now=a.getTimeInMillis();return (int)((now+a.getTimeZone().getOffset(now))/86400000);}
    int count(String key){return prefs.getInt(key,0);}
    String duration(int secs){return String.format(Locale.US,"%d:%02d",secs/60,secs%60);}
    void add(LinearLayout to,View v,int w,int h,int gap,float weight){
        LinearLayout.LayoutParams lp=new LinearLayout.LayoutParams(w,h,weight);
        if(to.getOrientation()==1)lp.topMargin=dp(gap);else lp.leftMargin=dp(gap);
        to.addView(v,lp);
    }
    void add(LinearLayout to,View v,int space){add(to,v,MATCH,WRAP,space,0);}
    LinearLayout box(boolean row){
        LinearLayout p=new LinearLayout(this);p.setOrientation(row?0:1);p.setGravity(row?Gravity.CENTER_VERTICAL:Gravity.START);return p;
    }
    void shape(View v,int bg,int radius,int x,int y){
        GradientDrawable g=new GradientDrawable();g.setColor(bg);g.setCornerRadius(dp(radius));
        v.setBackground(g);v.setPadding(dp(x),dp(y),dp(x),dp(y));
    }
    Typeface face(int requested){
        int weight=Math.max(500,Math.min(800,Math.round(requested/50f)*50));
        if(!fonts.containsKey(weight)){
            Typeface face=new Typeface.Builder(getAssets(),"www/manrope.ttf")
                .setFontVariationSettings("'wght' "+weight).setWeight(weight).build();
            fonts.put(weight,face==null?Typeface.create(Typeface.DEFAULT,weight,false):face);
        }
        return fonts.get(weight);
    }
    TextView t(String s,int size,int color,int weight){
        TextView v=new TextView(this);v.setText(s);v.setTextSize(size);v.setTextColor(color);v.setTypeface(face(weight));
        v.setIncludeFontPadding(false);v.setLineSpacing(dp(2),1);v.setLetterSpacing(size>=20?-.022f:-.004f);return v;
    }
    TextView txt(LinearLayout to,String s,int size,int color,int weight,int gap){
        TextView v=t(s,size,color,weight);add(to,v,gap);return v;
    }
    TextView tag(LinearLayout to,String s,int space){TextView v=txt(to,s,11,green,800,space);v.setLetterSpacing(.1f);return v;}
    void click(View b,Runnable cb){
        b.setClickable(true);b.setFocusable(true);
        b.setForeground(new RippleDrawable(android.content.res.ColorStateList.valueOf(0x2362aa91),null,new ColorDrawable(white)));
        b.setOnClickListener(v->{v.performHapticFeedback(HapticFeedbackConstants.VIRTUAL_KEY);cb.run();});
    }
    TextView button(String s,int bg,Runnable action){
        TextView b=t(s,bg==dark||bg==mint?16:14,bg==dark||bg==green?white:ink,800);
        b.setMinHeight(dp(bg==dark||bg==mint?53:46));b.setGravity(Gravity.CENTER);
        shape(b,bg,16,11,9);click(b,action);return b;
    }
    void btn(LinearLayout to,String s,int bg,Runnable action,int gap){add(to,button(s,bg,action),gap);}
    void pair(LinearLayout to,String one,int c1,Runnable a,String two,int c2,Runnable b,int gap){
        LinearLayout r=box(true);add(to,r,gap);
        add(r,button(one,c1,a),0,WRAP,0,1);add(r,button(two,c2,b),0,WRAP,8,1);
    }
    LinearLayout panel(int bg,int gap){
        LinearLayout c=box(false);shape(c,bg,23,17,16);add(body,c,gap);return c;
    }
    ImageView img(String name){
        if(!art.containsKey(name))try(InputStream in=getAssets().open("www/"+name+".png")){art.put(name,BitmapFactory.decodeStream(in));}catch(Exception ignore){}
        ImageView v=new ImageView(this);v.setImageBitmap(art.get(name));v.setScaleType(ImageView.ScaleType.FIT_CENTER);return v;
    }
    void row(LinearLayout to,String a,String b,int bg,Runnable tap,int gap){
        LinearLayout r=box(true);shape(r,bg,19,16,13);LinearLayout copy=box(false);
        add(r,copy,0,WRAP,0,1);txt(copy,a,16,ink,800,0);if(!b.isEmpty())txt(copy,b,13,muted,580,3);
        add(r,t("›",24,green,650),WRAP,WRAP,10,0);add(to,r,gap);click(r,tap);
    }
    void screen(int p){
        page=p;root.removeAllViews();scroll=new ScrollView(this);scroll.setVerticalScrollBarEnabled(false);
        body=box(false);body.setPadding(dp(18),dp(13),dp(18),dp(30));scroll.addView(body);root.addView(scroll);
    }
    void bar(String label,Runnable back){
        LinearLayout r=box(true);add(body,r,0);
        TextView arrow=button("‹",light,back);arrow.setTextSize(25);arrow.setContentDescription("Назад");
        add(r,arrow,dp(46),dp(46),0,0);add(r,t(label,18,ink,800),0,WRAP,12,1);
    }
    void extraStart(FrameLayout f){
        root=f;root.setBackgroundColor(paper);
        prefs=getSharedPreferences("conversations-v2",0);
        try(InputStream in=getAssets().open("www/duo.json")){
            ByteArrayOutputStream data=new ByteArrayOutputStream();byte[] buf=new byte[16384];int n;
            while((n=in.read(buf))>0)data.write(buf,0,n);
            JSONObject db=new JSONObject(data.toString("UTF-8"));
            topics=db.getJSONArray("list");extra=db.getJSONObject("extra");voices=db.getJSONObject("audio");profileQuiz=db.getJSONObject("profile");
            try{aliases=new JSONObject(prefs.getString("aliases","{}"));}catch(Exception bad){aliases=new JSONObject();}
            checks=db.getJSONObject("checks");endings=db.getJSONObject("endings");
            setTopic(prefs.getInt("topic",0));
            home();
        }catch(Exception e){
            android.util.Log.e("Sprechzeit","Topics",e);screen(HOME);
            txt(body,"Не получилось открыть разговоры",21,ink,800,24);btn(body,"Открыть тренировки",dark,this::lessons,24);
        }
    }
    String key(int i){return topics.optJSONObject(i).optString("id");}
    void setTopic(int i){
        topicIdx=Math.max(0,Math.min(topics.length()-1,i));topic=topics.optJSONObject(topicIdx);
        steps=topic.optJSONArray("steps");prefs.edit().putInt("topic",topicIdx).apply();
    }
    int pause(){return prefs.getInt("gap",3);}
    String plural(int n, String one, String few, String many){
        int last=n%10;
        String unit=n%100>=11&&n%100<=14?many:last==1?one:last>=2&&last<=4?few:many;
        return n+" "+unit;
    }
    String answers(int n){return plural(n,"ответ","ответа","ответов");}
    String questions(int n){return plural(n,"вопрос","вопроса","вопросов");}
    String summary(){return plural(count("sessions"),"беседа","беседы","бесед")+"  ·  "+answers(count("answers"));}
    void home(){
        if(micQuiz())setTopic(topicIdx);exitAudio();clean();screen(HOME);
        LinearLayout r=box(true);add(body,r,0);
        add(r,img("logo"),dp(32),dp(32),0,0);add(r,t("Sprechzeit 3",18,ink,800),0,WRAP,8,1);
        add(r,button("Пауза  "+pause()+" с",light,this::settings),WRAP,WRAP,4,0);
        txt(body,"Привет, Александр!",26,ink,800,17);
        int daily=count("day."+day());
        txt(body,daily==0?"Попробуй ответить на 5 вопросов сегодня":daily>=5?"Цель выполнена  ·  "+answers(daily)+" за сегодня":"Сегодня "+daily+" из 5 ответов",14,muted,600,4);
        LinearLayout card=box(false);shape(card,dark,24,0,0);card.setClipToOutline(true);add(body,card,16);
        FrameLayout top=new FrameLayout(this);ImageView hero=img("town");hero.setScaleType(ImageView.ScaleType.CENTER_CROP);top.addView(hero,new FrameLayout.LayoutParams(MATCH,MATCH));
        LinearLayout titleBox=box(false);titleBox.setPadding(dp(15),dp(12),0,0);
        TextView pill=t("БЕЗ РУК",11,ink,800);pill.setLetterSpacing(.08f);shape(pill,0xeafffff5,13,11,5);add(titleBox,pill,WRAP,WRAP,0,0);
        top.addView(titleBox);add(card,top,MATCH,dp(138),0,0);
        LinearLayout base=box(false);base.setPadding(dp(17),dp(14),dp(17),dp(17));add(card,base,0);
        txt(base,topic.optString("group")+"   ·   "+questions(steps.length()),13,text2,700,0);
        txt(base,topic.optString("title"),23,white,800,4);txt(base,topic.optString("task"),14,0xffe6f4eb,550,6);
        btn(base,"Начать разговор    →",mint,this::start,14);
        pair(body,"Все темы  ·  "+topics.length(),light,this::choose,"Случайная тема",peach,()->{pickTopic();home();},10);
        txt(body,topicIdx<7?"Макс запоминает детали":topic.optString("group").equals("Презентация")?"После выступления будет вопрос":"Одна кнопка на весь разговор",17,ink,800,18);
        txt(body,topicIdx<7?"Отвечай вслух. Если Макс сомневается, он переспросит. Скажи «Hilfe» для примера.":"Слушай вопрос и ответь вслух. После паузы беседа продолжится сама.",14,muted,550,5);
        int due=dueIndex();
        if(due>=0)row(body,"Пора повторить",topics.optJSONObject(due).optString("title"),light,()->{setTopic(due);home();},12);
        row(body,"Проверка голоса",aliases.length()==0?"8 слов в два круга · по желанию":"Мои замены   ·   "+aliases.length(),light,this::voiceIntro,12);
        row(body,"Занятия и пробный экзамен","36 тренировок, фразы и презентации",white,this::lessons,14);
        row(body,"Прогресс разговоров",summary(),white,this::stats,8);
        row(body,"Настройки разговора","Распознавание, голос и паузы",white,this::settings,8);
        android.util.Log.i("Sprechzeit","Duo ready: "+topics.length());
    }
    void lessons(){if(micQuiz())setTopic(topicIdx);exitAudio();cool();startActivity(new Intent(this,MainActivity.class));}
    void choose(){
        screen(TOPICS);bar("Выбери тему",this::home);
        txt(body,"В диалогах и после презентаций вопросы могут меняться по твоим словам. В практике порядок задан заранее.",14,muted,600,14);
        String[] groups={"Общий план","После презентации","Жизнь и переезд","Пять шагов","Презентация","Отзыв и вопрос","Если растерялся","Знакомство","О себе"};
        for(String group:groups){
            tag(body,group.toUpperCase(new Locale("ru")),21);
            for(int i=0;i<topics.length();i++){
                final int j=i;JSONObject s=topics.optJSONObject(i);if(!group.equals(s.optString("group")))continue;
                int times=count("done."+key(j));
                row(body,s.optString("title"),(j<7?"Диалог":group.equals("Презентация")?"С вопросом":"Практика")+"  ·  "+questions(s.optJSONArray("steps").length())+(times>0?"  ·  пройдено "+plural(times,"раз","раза","раз"):""),topicIdx==i?light:white,()->{setTopic(j);home();},8);
            }
        }
    }
    void pickTopic(){setTopic((topicIdx+1+new Random().nextInt(topics.length()-1))%topics.length());}
    void option(String key,String label,String expl){
        boolean on=prefs.getBoolean(key,true);
        row(body,label+"   ·   "+(on?"вкл.":"выкл."),expl,on?light:white,()->{
            prefs.edit().putBoolean(key,!on).apply();int pos=scroll.getScrollY();settings();scroll.post(()->{if(page==PREFS)scroll.scrollTo(0,pos);});
        },9);
    }
    void voiceIntro(){
        exitAudio();clean();screen(PREFS);bar("Проверка голоса",this::home);
        LinearLayout c=panel(dark,15);txt(c,"Как тебя слышит телефон",21,white,790,0);
        txt(c,"Макс скажет восемь слов в два круга. Повторяй каждое вслух. Между словами ничего нажимать не нужно.",15,text2,630,10);
        btn(c,"Начать проверку",mint,()->{topic=profileQuiz;steps=topic.optJSONArray("steps");start();},16);
        txt(body,"Мы сверим, как телефон услышал дни недели, транспорт и места. Если он дважды запишет одно и то же похожее слово, ты сможешь добавить замену.",15,ink,570,18);
        txt(body,"Замены действуют только для однословных ответов на подходящие вопросы. Аудио хранится до выхода из проверки. На прогресс она не влияет.",14,muted,570,12);
        if(aliases.length()>0){
            LinearLayout a=panel(white,15);tag(a,"МОИ ЗАМЕНЫ",0);txt(a,mapping(aliases),16,ink,730,10);
            btn(a,"Отключить и удалить замены",peach,()->{aliases=new JSONObject();prefs.edit().remove("aliases").apply();voiceIntro();},14);
        }
    }
    String mapping(JSONObject data){
        ArrayList<String> pairs=new ArrayList<>();
        for(Iterator<String> it=data.keys();it.hasNext();){String k=it.next();pairs.add(k+"  →  "+data.optString(k));}
        return String.join("\n",pairs);
    }
    void quizReview(){
        exitAudio();screen(RESULT);bar("Как я тебя услышал",this::home);
        List<String> target=new ArrayList<>(),heardWords=new ArrayList<>();
        int ok=0,skips=0;
        for(Answer a:log){
            target.add(a.q.optString(0));heardWords.add(a.words);
            if(a.skipped)skips++;else if(Reply.norm(a.q.optString(0)).equals(Reply.norm(a.words)))ok++;
        }
        JSONObject fit=VoiceProfile.train(target,heardWords);
        LinearLayout c=panel(dark,16);
        txt(c,"Совпало   "+ok+" из "+log.size(),22,white,780,1);
        txt(c,"Проверяем распознавание. Это не оценка твоего немецкого."+(skips>0?" Пропущено "+skips+".":""),14,text2,560,7);
        if(fit.length()>0){
            LinearLayout a=panel(light,12);tag(a,"ПОВТОРЯЮЩИЕСЯ ОШИБКИ",0);
            txt(a,mapping(fit),17,ink,720,8);
            txt(a,"Если замены верны, сохрани список. Он заменит предыдущий.",14,muted,550,9);
            btn(a,"Сохранить замены",dark,()->{aliases=fit;prefs.edit().putString("aliases",fit.toString()).apply();home();},12);
        }else txt(body,"Устойчивых замен не нашлось. Если звук обрывается, проверь микрофон и попробуй ещё раз в тихом месте.",14,muted,580,14);
        pair(body,"Ещё раз",light,this::start,"На главную",peach,this::home,14);
        for(Answer a:log){
            LinearLayout line=panel(white,9);txt(line,a.q.optString(0)+"   →   "+(a.skipped?"пропуск":a.words),16,ink,720,0);
            if(!a.note.isEmpty())txt(line,a.note,14,muted,550,6);
            if(a.clip!=null&&a.clip.exists())pair(line,"Мой голос",light,()->play(a.clip.getName(),100),"Пример",light,()->play(voices.optString(a.q.optString(0)),100),10);
        }
        btn(body,"Готово",dark,this::home,16);
    }
    void settings(){
        screen(PREFS);bar("Настройки разговора",this::home);
        LinearLayout p=panel(white,15);
        txt(p,"Пауза после ответа",18,ink,800,0);
        txt(p,"Если тебе нужно время на подбор слов, выбери 5 секунд. На целую презентацию даётся пауза не меньше 7 секунд.",14,muted,550,6);
        LinearLayout choices=box(true);add(p,choices,12);
        for(int s:new int[]{2,3,5}){
            add(choices,button(s+" с",pause()==s?green:light,()->{prefs.edit().putInt("gap",s).apply();settings();}),0,WRAP,s==2?0:6,1);
        }
        row(body,"Проверка голоса","Короткие слова и личные замены",peach,this::voiceIntro,10);
        row(body,"Немецкая речь",prefs.getBoolean("slow",false)?"Замедленная · 0,78×":"Обычная · 1×",white,()->{prefs.edit().putBoolean("slow",!prefs.getBoolean("slow",false)).apply();settings();},10);
        row(body,"Вопросы",prefs.getBoolean("ear",false)?"Только на слух":"С немецким текстом",white,()->{prefs.edit().putBoolean("ear",!prefs.getBoolean("ear",false)).apply();settings();},8);
        option("verify","Проверять ответ","Если короткий ответ неясен, сверить до пяти вариантов. Это может занять чуть больше времени.");
        option("extra","Дать договорить","После «weil», «aber» или другой незаконченной фразы дать ещё 2 секунды.");
        option("recap","Итоги вслух","В конце совместного планирования Макс напомнит детали, которые удалось разобрать.");
        LinearLayout rules=panel(light,14);txt(rules,"Скажи во время своего ответа",17,ink,800,0);
        txt(rules,"Noch einmal, bitte.  ·  Повтори медленнее.\nHilfe, bitte.  ·  Дай пример ответа.\nWeiter.  ·  Пропусти вопрос.\nPause.  ·  Выключи микрофон.",14,ink,650,10);
        txt(rules,"Для продолжения после Pause нажми «Продолжить». Пока микрофон выключен, команды не работают.",13,muted,550,8);
        txt(body,"Тренажёр работает без сети. Слова распознаёт локальная модель Vosk. Ответы выбираются из готовых реплик. Макс понимает знакомые формулировки и может ошибаться. Детали разговора хранятся до выхода из разбора.",14,muted,550,18);
        txt(body,"Аудио и текст доступны для разбора до выхода из беседы. Приложение сохраняет статистику и даты повторения.",14,muted,550,10);
        btn(body,"Готово",dark,this::home,18);
    }
    int dueIndex(){
        int best=-1,earliest=Integer.MAX_VALUE;
        for(int i=0;i<topics.length();i++){
            int d=prefs.getInt("due."+key(i),Integer.MAX_VALUE);
            if(d<=day()&&d<earliest){best=i;earliest=d;}
        }
        return best;
    }
    void stats(){
        screen(STATS);bar("Мои разговоры",this::home);
        LinearLayout c=panel(dark,15);
        txt(c,summary(),20,white,800,0);
        txt(c,"Время речи  "+duration(count("seconds"))+"   ·   Без помощи  "+count("free"),14,text2,620,6);
        txt(body,"Если понадобилась помощь, тема вернётся завтра. Дальше интервалы растут до 3, 7, 14 и 30 дней.",14,muted,580,14);
        if(count("sessions")==0)btn(body,"Начать первый разговор",dark,this::start,18);
        for(int j=0;j<topics.length();j++){
            final int i=j;String k=key(i);int done=count("done."+k);
            if(done==0)continue;
            int left=count("due."+k)-day();
            row(body,topics.optJSONObject(i).optString("title"),"Пройдено  ·  "+done+"    "+(left<=0?"Пора повторить":"Повтор через "+plural(left,"день","дня","дней")),left<=0?light:white,()->{setTopic(i);home();},10);
        }
        txt(body,"Здесь учитываются беседы без рук. У пошаговых занятий свой прогресс.",13,muted,570,15);
    }
    void clean(){for(Answer a:log)if(a.clip!=null)a.clip.delete();log.clear();memory=null;closing.clear();lastAttempt="";approved="";clarification=null;resetCapture();heard=null;hint=null;title=null;translation=null;}
    void awake(boolean set){if(set)getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);else getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);}
    void exitAudio(){live=false;session++;next=null;timer.removeCallbacksAndMessages(null);discard();awake(false);}
    void start(){
        if(checkSelfPermission(Manifest.permission.RECORD_AUDIO)!=PackageManager.PERMISSION_GRANTED){
            permitting=true;requestPermissions(new String[]{Manifest.permission.RECORD_AUDIO},107);return;
        }
        exitAudio();clean();step=0;committed=false;silent=false;
        memory=new Dialogue(topic.optString("id"));closing.clear();
        verifyShort=prefs.getBoolean("verify",true);extraTime=prefs.getBoolean("extra",true);
        speed=prefs.getBoolean("slow",false)?78:100;secret=!micQuiz()&&prefs.getBoolean("ear",false);
        pickQuestion("");open();
    }
    @Override public void onRequestPermissionsResult(int code,String[] p,int[] result){
        if(code!=107){super.onRequestPermissionsResult(code,p,result);return;}
        permitting=false;
        if(result.length>0&&result[0]==PackageManager.PERMISSION_GRANTED){startWhenVisible=true;if(active){startWhenVisible=false;start();}}
        else {
            screen(PREFS);bar("Микрофон выключен",this::home);
            txt(body,"Для разговора без рук нужен микрофон. Распознавание идёт на телефоне. Без доступа можно открыть пошаговые упражнения и написать ответ.",16,ink,580,20);
            btn(body,"Проверить разрешения",dark,()->startActivity(new Intent(android.provider.Settings.ACTION_APPLICATION_DETAILS_SETTINGS,android.net.Uri.parse("package:"+getPackageName()))),18);
            btn(body,"Попробовать ещё раз",light,this::start,10);btn(body,"Открыть занятия",peach,this::lessons,10);
        }
    }
    boolean startWhenVisible,active;
    @Override protected void onResume(){super.onResume();active=true;if(startWhenVisible){startWhenVisible=false;start();}}
    @Override protected void onPause(){active=false;super.onPause();}
    @Override protected void onDestroy(){exitAudio();clean();super.onDestroy();}
    @Override public void onBackPressed(){
        if(page==PLAY){pauseNow("Беседа на паузе");return;}
        if(page==HOME){finish();return;}
        home();
    }
    void pickQuestion(String previous){
        JSONObject stepInfo=steps.optJSONObject(step);
        slot=stepInfo.optString("slot");JSONObject variants=stepInfo.optJSONObject("variants");
        turn=variants.optJSONArray(previous);if(turn==null)turn=variants.optJSONArray("base");
        longSpeech=slot.equals("long");gap=longSpeech?7000:micQuiz()?2000:pause()*1000;
        clarification=null;lastAttempt="";approved="";tries=0;silences=0;translated=false;aided=false;raw="";secs=0;lastMessage="";
    }
    void open(){
        session++;live=true;awake(true);render();
        setStatus("Готовлю немецкую речь…","В первый раз нужно распаковать словарь.",false);
        state="load";warm(session);
    }
    void setStatus(String a,String b,boolean recording){
        phase.setText(a);detail.setText(b);phase.setTextColor(recording?mint:white);
        wave.listening=recording;wave.level=0;wave.invalidate();
    }
    String question(int i){return (clarification==null?turn:clarification).optString(i);}
    void facts(){
        if(memory==null||memory.brief().isEmpty())return;
        LinearLayout c=panel(light,11);
        txt(c,topic.optBoolean("formal")?"Что я услышал":"Макс запомнил",12,green,750,0);
        txt(c,memory.brief(),15,ink,740,4);
    }
    void render(){
        screen(PLAY);
        LinearLayout r=box(true);add(body,r,0);
        TextView back=button("‹",light,()->pauseNow("Беседа на паузе"));back.setTextSize(25);back.setContentDescription("Прервать разговор");
        add(r,back,dp(45),dp(45),0,0);
        add(r,t(topic.optString("title"),17,ink,800),0,WRAP,10,1);
        add(r,t((step+1)+" / "+steps.length(),14,green,800),WRAP,WRAP,6,0);
        LinearLayout bars=box(true);add(body,bars,14);
        for(int i=0;i<steps.length();i++){
            View segment=new View(this);shape(segment,i<step?green:i==step?0xff67ba94:0xffe0e9e3,5,0,0);add(bars,segment,0,dp(5),i==0?0:4,1);
        }
        LinearLayout bubble=panel(white,15);
        LinearLayout who=box(true);add(bubble,who,0);
        boolean formal=topic.optBoolean("formal");
        add(who,img(formal?"tester":"max"),dp(41),dp(41),0,0);
        add(who,t(formal?"Собеседник":"Макс",16,ink,800),0,WRAP,9,1);
        add(who,button("Перевод",light,this::toggleTranslation),WRAP,WRAP,4,0);
        title=txt(bubble,secret&&!silent&&!translated?"Слушай вопрос…":question(0),20,ink,720,12);
        translation=txt(bubble,question(1),15,muted,580,10);translation.setVisibility(translated?View.VISIBLE:View.GONE);
        if(longSpeech)txt(bubble,"Ориентир — 3 минуты.\nТема → личный опыт → твоя страна → плюсы, минусы и мнение → вывод и благодарность.",13,muted,620,10);
        if(!secret)facts();
        LinearLayout deck=panel(dark,12);
        LinearLayout s=box(true);add(deck,s,0);phase=t("",18,white,780);
        add(s,phase,0,WRAP,0,1);clock=t("0:00",14,text2,680);add(s,clock,WRAP,WRAP,6,0);
        wave=new Wave();add(deck,wave,MATCH,dp(46),6,0);
        detail=txt(deck,"",14,text2,570,4);
        heard=txt(body,"",14,muted,600,10);heard.setVisibility(View.GONE);
        hint=txt(body,"",15,ink,650,10);shape(hint,peach,17,14,12);hint.setVisibility(View.GONE);
        pair(body,"Повторить",light,()->repeat(false),"Подсказка",peach,this::help,12);
        pair(body,"Пауза",white,()->pauseNow("Беседа на паузе"),"Пропустить",white,()->{if(live)advance("",true);},8);
        txt(body,"Можно вслух   ·   Noch einmal   ·   Hilfe   ·   Weiter",12,muted,620,11);
        if(micQuiz())txt(body,"Повтори только услышанное слово. Затем подожди 2 секунды. Команда «Weiter» пропустит его.",14,ink,610,12);
        else if(step==0)txt(body,"Скажи «Hilfe» для примера. Ответ записывается только после вопроса. Вопросы и ответы останутся до выхода из беседы.",13,muted,510,9);
    }
    void toggleTranslation(){
        translated=!translated;
        translation.setVisibility(translated?View.VISIBLE:View.GONE);
        if(secret&&!silent){title.setText(translated?question(0):"Слушай вопрос…");}
        if(translated)aided=true;
    }
    void say(String german,int pace,Runnable then){
        if(!active||!live)return;
        if(silent){int token=session;timer.postDelayed(()->{if(live&&session==token&&active)then.run();},250);return;}
        state="speaking";next=then;
        play(voices.optString(german),pace);
    }
    void listen(){
        if(!live||!active)return;
        clock.setText("0:00");state="opening";setStatus("Твой ход","Включаю микрофон…",false);
        secs=0;raw="";mapped="";resetCapture();focusSlot=slot;recordBasic(++session);
    }
    void ask(boolean slower){
        if(!live||!active)return;
        setStatus(topic.optBoolean("formal")?"Слушай вопрос":"Говорит Макс","После вопроса микрофон включится сам.",false);
        if(silent){title.setText(question(0));listen();return;}
        say(question(0),slower||clarification!=null?78:speed,this::listen);
    }
    void resetSound(){
        timer.removeCallbacksAndMessages(null);next=null;session++;discard();awake(true);
    }
    void repeat(boolean free){
        if(!live||!active||state.equals("load")||state.equals("ending"))return;
        resetSound();if(!free)aided=true;ask(true);
    }
    void help(){
        if(!live||!active||state.equals("load")||state.equals("ending"))return;
        resetSound();aided=true;
        hint.setText(turn.optString(2)+"\n\n"+turn.optString(3)+"\n\n"+turn.optString(4));hint.setVisibility(View.VISIBLE);
        setStatus("Пример ответа","Затем попробуй ответить своими словами.",false);
        say(extra.optString("example"),100,()->say(turn.optString(2),78,this::listen));
    }
    void pauseNow(String why){
        if(state.equals("ending")&&page==PLAY){finishReview();return;}
        exitAudio();screen(PAUSE);bar("Пауза",this::home);
        LinearLayout c=panel(white,18);tag(c,"МИКРОФОН ВЫКЛЮЧЕН",0);
        txt(c,why,21,ink,800,10);txt(c,topic.optString("title")+"  ·  Вопрос "+(step+1)+" из "+steps.length(),14,muted,620,7);
        txt(c,"При продолжении вопрос прозвучит ещё раз.",14,muted,570,8);
        btn(body,"Продолжить",dark,this::open,18);
        btn(body,"Завершить и вернуться",light,this::home,10);
        if(why.contains("звук"))btn(body,"Читать вопросы и отвечать вслух",peach,()->{silent=true;secret=false;open();},9);
        if(why.contains("микрофон"))btn(body,"Проверить доступ",white,()->startActivity(new Intent(android.provider.Settings.ACTION_APPLICATION_DETAILS_SETTINGS,android.net.Uri.parse("package:"+getPackageName()))),9);
    }
    void onSound(int id,String type,String data){
        if(type.equals("paused")){
            if(page==PLAY&&live&&!permitting){
                if(state.equals("ending"))finishReview();
                else pauseNow("Ты вышел из приложения");
            }
            return;
        }
        if(!live||!active||page!=PLAY||(id!=0&&id!=session))return;
        switch(type){
        case "unzip":detail.setText("Распаковываю словарь   ·   "+data+" из 96 МБ");return;
        case "startModel":detail.setText("Словарь готов. Запускаю распознавание…");return;
        case "warm":ask(false);return;
        case "verify":setStatus("Проверяю фразу","Сравниваю варианты на телефоне.",false);return;
        case "modelError":pauseNow("Не удалось открыть словарь. Проверь свободное место.");return;
        case "played":
            if(next!=null){Runnable r=next;next=null;int hold=session;
                timer.postDelayed(()->{if(live&&session==hold&&active)r.run();},90);}
            return;
        case "recording":
            state="record";setStatus("Говори по-немецки","Я жду твой ответ. Пауза после фразы — "+gap/1000+" с.",true);return;
        case "volume":wave.level=(float)Math.min(1,Math.sqrt(Double.parseDouble(data)/9200));wave.invalidate();return;
        case "clock":
            String[] v=data.split(",");int wait=gap+(v.length>3?Integer.parseInt(v[3]):0);int elapsed=Integer.parseInt(v[0]),q=Integer.parseInt(v[1]),a=Integer.parseInt(v[2]);
            secs=a/1000;clock.setText(duration(secs));
            if(a>0&&q>=450){
                detail.setText((wait>gap?"Жду продолжения   ·   ":"Можно продолжать   ·   ")+String.format(Locale.GERMAN,"%.1f",Math.max(0,wait-q)/1000f)+" с");
                wave.fraction=Math.min(1,q/(float)wait);
            }else{
                wave.fraction=0;
                if(a>0)detail.setText("Слушаю. Чтобы закончить, сделай паузу.");
                else if(elapsed>8000)detail.setText("Скажи «Hilfe», чтобы услышать пример.");
            }
            return;
        case "partial":showWords(data);return;
        case "stopped":
            state="decode";wave.fraction=0;setStatus("Секунду…","Разбираю ответ на телефоне.",false);awake(true);return;
        case "text":receive(data);return;
        case "offline":pauseNow("Не удалось запустить распознавание. Попробуй ещё раз.");return;
        case "soundError":if(state.equals("ending"))finishReview();else pauseNow("Не удалось проиграть звук.");return;
        case "denied":case "error":pauseNow("Не удалось включить микрофон. Проверь разрешение.");return;
        }
    }
    void showWords(String words){
        String s=words.length()>146?"…"+words.substring(words.length()-146):words;
        heard.setText("Слышу   ·   "+s);heard.setVisibility(View.VISIBLE);
    }
    void receive(String words){
        words=words.trim();
        if(words.isEmpty()){
            if(++silences>=2){pauseNow(quietNote.isEmpty()?"Я не расслышал ответ. Давай попробуем ещё раз.":quietNote);return;}
            setStatus("Повторю помедленнее",quietNote.isEmpty()?"Вопрос остаётся тем же.":quietNote,false);
            resetSound();say(extra.optString("repeat"),speed,()->ask(true));return;
        }
        silences=0;showWords(words);
        String cmd=Reply.command(words);
        if((topic.optString("id").equals("learn")&&step==3)||(topic.optString("id").equals("more_help")&&words.split(" ").length>3))if(cmd.equals("repeat"))cmd="";
        switch(cmd){
            case "pause":pauseNow("Пауза по твоей просьбе");return;
            case "repeat":repeat(false);return;
            case "next":advance("",true);return;
            case "help":help();return;
        }
        String fixed=VoiceProfile.apply(aliases,slot,words);
        if(!fixed.equals(words)){mapped=words;words=fixed;}
        String conflict=latestEvidence==null||!mapped.isEmpty()?"":latestEvidence.conflict;
        String decision=memory.select(slot,words,clarification!=null);
        if(tries==0){
            String key=memory.prompt(slot,words,decision,conflict);
            if(!key.isEmpty()&&checks.has(key)){
                tries++;lastAttempt=words;clarification=checks.optJSONArray(key);
                resetSound();
                title.setText(secret&&!translated?"Послушай уточнение":question(0));
                translation.setText(question(1));
                hint.setVisibility(View.GONE);
                setStatus("Уточняю","Ответь ещё раз, можно коротко.",false);
                say(question(0),78,this::listen);return;
            }
        }
        approved=conflict.isEmpty()?decision:"";
        advance(words,false);
    }
    void advance(String words,boolean skip){
        if(!live||state.equals("ending")||state.equals("load"))return;
        String decision=skip?"":memory.accept(slot,words,approved);
        Answer a=new Answer();a.words=words;a.q=turn;a.helped=aided;a.skipped=skip;
        if(!skip){
            a.clip=keepClip();a.sec=Math.max(1,secs);a.first=lastAttempt;a.note=quietNote;
            if(clarification!=null)a.what=question(0);
            if(!mapped.isEmpty()){a.alt=mapped;a.note="Применена твоя замена из проверки голоса.";}
            else if(latestEvidence!=null&&!latestEvidence.candidate.isEmpty())a.alt=latestEvidence.original;
        }else if(slot.equals("planB")||slot.equals("transport"))memory.facts.remove("transport");
        log.add(a);resetSound();
        if(step+1>=steps.length()){
            if(micQuiz()){quizReview();return;}
            if(silent){finishReview();return;}
            closing.clear();
            if(prefs.getBoolean("recap",true)&&!topic.optBoolean("formal")){
                for(String id:memory.recap())if(endings.has(id))closing.add(endings.optString(id));
            }
            boolean spoken=!closing.isEmpty();
            closing.add(extra.optString(topic.optBoolean("formal")?"finish":"close"));
            setStatus(spoken?"Итоги вслух":"Беседа завершена",spoken?memory.brief():"Сейчас откроется разбор.",false);
            closeNext();return;
        }
        step++;pickQuestion(decision);render();ask(false);
    }
    void closeNext(){
        if(closing.isEmpty()){finishReview();return;}
        say(closing.removeFirst(),speed,this::closeNext);state="ending";
    }
    void finishReview(){
        exitAudio();screen(RESULT);
        int answered=0,free=0,total=0;
        for(Answer a:log)if(!a.skipped){answered++;total+=a.sec;if(!a.helped)free++;}
        String k=key(topicIdx);int level=count("level."+k);
        level=free==steps.length()?Math.min(5,level+1):0;int delay=new int[]{1,1,3,7,14,30}[level];
        if(!committed&&answered>0){
            String dayKey="day."+day();
            prefs.edit().putInt(dayKey,count(dayKey)+answered).putInt("sessions",count("sessions")+1)
                .putInt("free",count("free")+free).putInt("seconds",count("seconds")+total).putInt("answers",count("answers")+answered)
                .putInt("done."+k,count("done."+k)+1).putInt("level."+k,level).putInt("due."+k,day()+delay).apply();
            committed=true;
        }
        bar("Разбор беседы",this::home);facts();
        LinearLayout c=panel(dark,14);
        txt(c,answered>0?"Готово, Александр!":"Попробуй ещё раз",23,white,800,0);
        txt(c,"Ответы   "+answered+" / "+steps.length()+"     ·     Речь   "+duration(total),16,mint,760,10);
        txt(c,"Без подсказок   "+free+(answered==0?"":delay==1?"     ·     Повтор завтра":"     ·     Повтор через "+plural(delay,"день","дня","дней")),14,text2,570,6);
        pair(body,"Ещё раз",light,this::start,"Другая тема",peach,()->{clean();choose();},10);
        txt(body,"Сравни запись с примером. Телефон может ослышаться. Баллы за произношение здесь не выставляются.",14,muted,580,15);
        for(int i=0;i<log.size();i++){
            Answer a=log.get(i);LinearLayout card=panel(white,12);
            tag(card,"ВОПРОС  "+(i+1)+(a.skipped?"   ·   ПРОПУЩЕН":a.helped?"   ·   С ПОМОЩЬЮ":""),0);
            txt(card,a.q.optString(0),16,ink,740,6);
            txt(card,a.q.optString(1),14,muted,550,4);
            if(!a.skipped){
                if(!a.first.isEmpty()){
                    txt(card,"Сначала я услышал",13,muted,690,12);txt(card,a.first,14,muted,580,3);
                    txt(card,a.what,14,ink,700,7);
                }
                if(!a.alt.isEmpty())txt(card,"Первый вариант записи   ·   "+a.alt,13,muted,550,9);
                if(!a.note.isEmpty())txt(card,a.note,14,green,650,8);
                txt(card,a.alt.isEmpty()?"Твой ответ":"Вариант по контексту",13,green,760,12);txt(card,a.words,16,ink,620,3);
            }
            String coach=coach(a.words);
            if(coach.length()>0){TextView tip=txt(card,coach,14,ink,620,8);shape(tip,peach,13,12,10);}
            if(a.clip!=null&&a.clip.exists())pair(card,"Мой голос",light,()->play(a.clip.getName(),100),"Пример  ▶",light,()->play(voices.optString(a.q.optString(2)),100),12);
            else btn(card,"Послушать пример",light,()->play(voices.optString(a.q.optString(2)),100),12);
            txt(card,"Один из вариантов",13,green,800,11);
            txt(card,a.q.optString(2),16,ink,700,5);txt(card,a.q.optString(3),14,muted,560,5);
            TextView tip=txt(card,a.q.optString(4),14,ink,600,10);shape(tip,light,14,12,10);
        }
        txt(body,"При выходе из разбора записи и текст удалятся.",13,muted,550,14);
        btn(body,"На главную",dark,this::home,13);
    }
    String coach(String words){
        String s=Reply.norm(words);
        java.util.regex.Matcher m=java.util.regex.Pattern.compile("weil ich (muss|kann|möchte) (arbeiten|fahren|lernen|helfen|bleiben|kommen|gehen)").matcher(s);
        if(m.find())return "Проверь порядок слов. После weil глагол "+m.group(1)+" уходит в конец. Попробуй «weil ich "+m.group(2)+" "+m.group(1)+"».";
        m=java.util.regex.Pattern.compile("\\b(dann|danach|zuerst|heute|morgen|am samstag|am sonntag) ich (habe|bin|kann|fahre|gehe|muss|möchte)").matcher(s);
        if(m.find())return "Проверь себя. Если сначала назвал время, поставь "+m.group(2)+" перед ich. Например, «Dann "+m.group(2)+" ich …».";
        if(s.length()>0&&s.split(" ").length<3)return "Попробуй добавить одну причину. Начни с «Ich finde das gut, weil …» или объясни, что не подходит.";
        return "";
    }
    final class Wave extends View {
        Paint brush=new Paint(Paint.ANTI_ALIAS_FLAG);float level,fraction;boolean listening;
        Wave(){super(TalkActivity.this);}
        protected void onDraw(Canvas c){
            float w=getWidth(),h=getHeight(),time=SystemClock.uptimeMillis()*.005f;
            brush.setStrokeCap(Paint.Cap.ROUND);brush.setStrokeWidth(dp(3));
            brush.setColor(listening?mint:0xfffbc380);
            for(int i=0;i<37;i++){
                double envelope=.35+.65*Math.sin(i*Math.PI/36);
                double jitter=Math.abs(Math.sin(.6*i+time)*Math.cos(i*.32-time*.51));
                double activity=listening?(level*.86+.04):state.equals("speaking")?.69:.09;
                float a=(float)(h*(.025+envelope*activity*(.07+.35*jitter)));
                float x=(i+.5f)*w/37;c.drawLine(x,h*.47f-a,x,h*.47f+a,brush);
            }
            if(fraction>0){brush.setColor(orange);brush.setStrokeWidth(dp(2));c.drawLine(1,h-3,w*fraction,h-3,brush);}
            if(live)postInvalidateDelayed(68);
        }
    }
}
