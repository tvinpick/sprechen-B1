package de.sprechzeit.b1.duo;
import java.util.*;
import org.json.*;

/** Optional, user-approved aliases for single words in their own question category. */
final class VoiceProfile {
    private static String category(String word){
        if(word.matches("montag|sonntag|samstag"))return "day";
        if(word.matches("zug|auto|bus"))return "transport";
        if(word.matches("bahnhof|markt"))return "place";
        return "";
    }
    static String word(String t){return Reply.norm(t).replace(" ","");}
    static boolean known(String input){
        return !Reply.command(input).isEmpty()||Dialogue.negative(input)||Reply.positive(input)||
            !Reply.choose("day",input).isEmpty()||!Reply.choose("place",input).isEmpty()||!Reply.choose("transport",input).isEmpty();
    }
    static int distance(String a,String b){
        int[] prev=new int[b.length()+1];
        for(int j=0;j<=b.length();j++)prev[j]=j;
        for(int i=1;i<=a.length();i++){
            int[] next=new int[b.length()+1];next[0]=i;
            for(int j=1;j<=b.length();j++)next[j]=Math.min(Math.min(prev[j]+1,next[j-1]+1),prev[j-1]+(a.charAt(i-1)==b.charAt(j-1)?0:1));
            prev=next;
        }return prev[b.length()];
    }
    static boolean eligible(String target,String raw){
        return !category(target).isEmpty()&&!raw.equals(target)&&raw.matches("[a-zäöüß]{3,15}")&&!known(raw)&&
            !raw.matches("bitte|danke|oder|aber|immer|morgen|heute|gestern|leider|schon|sehr|gut|jetzt|erst|wie|nur|auf|um|aus|und|auch|ist|ich|wir|der|das|die|dem|den|mit|zum|dort|hier|mal")&&
            distance(target,raw)<=(target.length()<=4?1:2);
    }
    static JSONObject train(List<String> gold,List<String> observed){
        JSONObject result=new JSONObject();if(gold.size()!=observed.size()||gold.size()%2!=0)return result;
        int n=gold.size()/2;
        for(int i=0;i<n;i++){
            String target=Reply.norm(gold.get(i)),raw=Reply.norm(observed.get(i));
            if(!eligible(target,raw)||!Reply.norm(observed.get(i+n)).equals(raw)||!Reply.norm(gold.get(i+n)).equals(target))continue;
            int votes=0;for(String x:observed)if(Reply.norm(x).equals(raw))votes++;
            if(votes!=2)continue;
            try{result.put(raw,target);}catch(JSONException ignore){}
        }return result;
    }
    static String apply(JSONObject map,String kind,String raw){
        if(map==null||raw.isEmpty()||raw.contains(" "))return raw;
        String t=Reply.norm(raw),target=map.optString(t);
        if(!eligible(target,t))return raw;
        if(kind.equals("planB"))kind="transport";
        return kind.equals(category(target))?target:raw;
    }
}
