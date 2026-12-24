package de.sprechzeit.b1.duo;

import java.io.*;
import java.util.*;
import org.vosk.*;
import org.json.*;

/** One ordinary pass. A short ambiguous reply may be decoded once more with N-best. */
final class Evidence {
    final String kind;
    int count,low;
    boolean weakSlot,weakNegation,checked;
    String conflict="",original="",candidate="";
    Evidence(String k){kind=k;}
    static boolean sensitive(String kind){return kind.matches("day|transport|planB|place|price|item|stuff|food|spot|when|method|source|improve|practice|check|foot|rain|buy|lift|missing");}
    static boolean neg(String w){return w.matches("kein\\w*|nein|nicht|nie|statt|ohne|leider|teuer|verabredet|vor|zu");}
    void observe(JSONObject data){
        JSONArray a=data.optJSONArray("result");if(a==null||!sensitive(kind))return;
        for(int i=0;i<a.length();i++){
            JSONObject row=a.optJSONObject(i);if(row==null)continue;
            String word=row.optString("word");double confidence=row.optDouble("conf",1.0);count++;
            if(confidence<.63)low++;
            if(confidence<.70&&neg(word))weakNegation=true;
            if(confidence<.73&&!Reply.choose(kind,word).isEmpty())weakSlot=true;
        }
    }
    boolean shouldCheck(String first){
        if(!sensitive(kind)||first.isEmpty()||!Reply.command(first).isEmpty()||first.split(" ").length>17)return false;
        return weakNegation||weakSlot||low>0||Reply.choose(kind,first).isEmpty();
    }
    static String tags(String t){
        StringBuilder r=new StringBuilder();for(String w:Reply.norm(t).split(" "))if(neg(w))r.append(w).append(" ");return r.toString();
    }
    static boolean oneTerm(String a,String b){
        String[] x=Reply.norm(a).split(" "),y=Reply.norm(b).split(" ");if(x.length!=y.length)return false;
        int n=0;for(int i=0;i<x.length;i++)if(!x[i].equals(y[i]))n++;return n==1;
    }
    String resolve(String first,List<String> options){
        original=first;checked=true;
        String primary=Reply.choose(kind,first);
        String chosen=primary,best=first;
        for(String alt:options){
            if(alt.equals(first)||alt.isEmpty()||!Reply.command(alt).isEmpty())continue;
            if(!tags(first).equals(tags(alt))){
                if(weakNegation||weakSlot||low>0)conflict=clarify();
                continue;
            }
            if(!oneTerm(first,alt))continue;
            String other=Reply.choose(kind,alt);if(other.isEmpty())continue;
            if(!chosen.isEmpty()&&!chosen.equals(other)){
                if(kind.equals("day"))conflict=Dialogue.pairOf(chosen,other);
                if(conflict.isEmpty())conflict=clarify();
                continue;
            }
            if(primary.isEmpty()&&chosen.isEmpty()&&!Dialogue.negative(first)&&low>0){
                chosen=other;best=alt;
            }
        }
        if(weakNegation&&conflict.isEmpty())conflict=clarify();
        if(!conflict.isEmpty())return first;
        if(!first.equals(best))candidate=best;
        return best;
    }
    String clarify(){return kind.equals("planB")?"transport":kind.matches("day|price|transport|place|stuff|item|when|food|buy|spot")?kind:kind.matches("source|practice|method|check|missing|improve|foot")?"formal":"other";}
    interface Stop{boolean cancelled();}
    String second(Model model,File file,String first,Stop stop){
        original=first;
        if(file==null||!file.isFile()||file.length()<1000||file.length()>32000L*9+44||!shouldCheck(first)||stop.cancelled())return first;
        try(Recognizer rec=new Recognizer(model,16000f);RandomAccessFile in=new RandomAccessFile(file,"r")){
            rec.setMaxAlternatives(5);
            in.seek(44);
            byte[] buf=new byte[8192];int n;
            // Keep the entire utterance together, including short internal pauses.
            while((n=in.read(buf))>0){if(stop.cancelled())return first;rec.acceptWaveForm(buf,n);}
            if(stop.cancelled())return first;
            JSONArray a=new JSONObject(rec.getFinalResult()).optJSONArray("alternatives");
            ArrayList<String> alts=new ArrayList<>();
            if(a!=null)for(int i=0;i<Math.min(5,a.length());i++){
                JSONObject opt=a.optJSONObject(i);if(opt!=null)alts.add(opt.optString("text","").trim());
            }
            return resolve(first,alts);
        }catch(Exception|LinkageError failure){return first;}
    }
}
