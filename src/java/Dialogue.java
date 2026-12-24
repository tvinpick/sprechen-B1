package de.sprechzeit.b1.duo;

import java.util.*;
import java.util.regex.*;

/** Per-session facts. No microphone text, dates or opinions leave this object. */
final class Dialogue {
    static final String[] DAY={"mon","tue","wed","thu","fri","sat","sun"};
    static final String[] NAMES={"Montag","Dienstag","Mittwoch","Donnerstag","Freitag","Samstag","Sonntag"};
    private final String topic;
    final LinkedHashMap<String,String> facts=new LinkedHashMap<>();
    private boolean offered;
    private String pair="";
    Dialogue(String id){topic=id;}
    String get(String key){String v=facts.get(key);return v==null?"":v;}
    void save(String k,String v){if(v!=null&&!v.isEmpty())facts.put(k,v);}
    static boolean has(String t,String p){return Reply.has(t,p);}
    static String pairOf(String one,String two){
        int a=Arrays.asList(DAY).indexOf(one),b=Arrays.asList(DAY).indexOf(two);
        return (a<0||b<0||a==b)?"":DAY[Math.min(a,b)]+"_"+DAY[Math.max(a,b)];
    }
    static String days(String t){
        String first="";
        for(int i=0;i<DAY.length;i++) if(has(t,NAMES[i].toLowerCase(Locale.GERMAN)+"s?")){
            if(!first.isEmpty())return pairOf(first,DAY[i]);
            first=DAY[i];
        }
        return "";
    }
    static boolean negative(String text){
        return has(text,"nein|nicht|kein\\w*|leider|schlecht|schwierig|unmöglich|verabredet|termin|schon (?:etwas |was )?vor|zu (?:teuer|spät|weit|langsam|lange|viel|früh)|muss (?:ich )?(?:leider )?arbeiten|arbeite ich|fällt aus|besetzt|verhindert|statt|ohne|auf keinen fall");
    }
    static final String[] NUM={"null","ein","zwei","drei","vier","fünf","sechs","sieben","acht","neun","zehn","elf","zwölf","dreizehn","vierzehn","fünfzehn","sechzehn","siebzehn","achtzehn","neunzehn","zwanzig","einundzwanzig","zweiundzwanzig","dreiundzwanzig"};
    static int number(String s){
        if(s==null)return -1;
        if(s.matches("[0-9]{1,2}"))return Integer.parseInt(s);
        if(s.equals("eins"))return 1;
        for(int n=0;n<NUM.length;n++)if(NUM[n].equals(s))return n;
        switch(s){
        case "dreißig":case "dreissig":return 30;
        case "vierzig":return 40;
        case "fünfzig":return 50;
        case "sechzig":return 60;
        case "siebzig":return 70;
        case "achtzig":return 80;
        case "neunzig":return 90;
        case "hundert":case "einhundert":return 100;
        }
        int cut=s.indexOf("und");
        if(cut>0){int a=number(s.substring(0,cut)),b=number(s.substring(cut+3));
            if(a>0&&a<10&&b>=20&&b<=90&&b%10==0)return a+b;}
        return -1;
    }
    static String amount(String t){
        Matcher m=Pattern.compile("([a-zäöüß0-9]+) euro\\b").matcher(t);String price="";
        while(m.find()){
            int n=number(m.group(1));String tail=t.substring(m.end()).split("\\b(?:aber|lieber|sondern|wie wäre|dafür|stattdessen)\\b",2)[0];
            if(n>0&&!negative(tail.trim())&&!t.substring(0,m.start()).trim().matches(".*\\b(?:nicht|statt|keine|keinesfalls)"))price=""+n;
        }return price;
    }
    static String time(String text){
        String t=Reply.norm(text.replaceAll("(\\d{1,2})[:.](\\d\\d)","$1 uhr $2"));
        String[] parts=t.split(" ");String result="";
        for(int i=0;i<parts.length;i++){
            int h=number(parts[i]),m=0;
            if(h<0||h>23)continue;
            String prev=i==0?"":parts[i-1],prev2=i<2?"":parts[i-2];
            String next=i+1<parts.length?parts[i+1]:"";
            int end=i;
            if(prev.equals("halb")){h=(h+23)%24;m=30;}
            else if(prev2.equals("viertel")&&prev.matches("vor|nach")){
                if(prev.equals("vor")){h=(h+23)%24;m=45;}else m=15;
            }else if(next.equals("uhr")){
                end=i+1;
                if(i+2<parts.length){
                    int minute=number(parts[i+2]);if(minute>0&&minute<60){m=minute;end++;}
                }
            }else if(!prev.matches("um|ab|gegen")||next.matches("euro|minuten|tage|personen"))continue;
            if(prev.equals("ab")||prev.equals("gegen")||prev2.equals("ab")||prev2.equals("gegen"))continue;
            if(prev.equals("nicht")||prev2.equals("nicht"))continue;
            String tail=String.join(" ",Arrays.copyOfRange(parts,end+1,parts.length)).split("\\b(?:aber|lieber|sondern|stattdessen|wie wäre)\\b",2)[0].trim();
            if(has(tail,"zu spät|zu früh|nicht|keine zeit|schlecht"))continue;
            if(h>0&&h<12&&has(t,"nachmittags|am nachmittag|abends|am abend"))h+=12;
            result=String.format(Locale.ROOT,"%02d:%02d",h,m);
        }
        return result;
    }
    String related(String text){
        String t=Reply.norm(text);
        switch(topic){
        case "more_pgerman":
            if(has(t,"mit (?:meiner |meinem |meinen )?(?:frau|mann|partner\\w*|familie|freund\\w*|schwester|bruder)|zusammen|gemeinsam|gruppe|lernp[aä]rtner"))return "pair";
            if(has(t,"app|apps|handy|smartphone|telefon|online|internet"))return "app";
            if(has(t,"abend|morgens|zeit|täglich|minute\\w*|jeden tag"))return "time";break;
        case "more_ptraffic":
            if(has(t,"fahrrad\\w*|rad|radfahren|radweg\\w*"))return "bike";
            if(has(t,"bus\\w*|bahn|nahverkehr|straßenbahn|öffentlichen verkehr|zug"))return "bus";break;
        case "more_pnet":
            if(has(t,"zurück\\w*|retour\\w*|problem\\w*|kaputt|paket\\w*|beschädigt|lieferung"))return "return";
            if(has(t,"preis\\w*|geld|teuer|günstig\\w*|billig\\w*|spar\\w*|kosten"))return "money";break;
        case "more_poffice":
            if(has(t,"familie|eltern|kind\\w*|frau|mann|sohn|tochter"))return "family";
            if(has(t,"kolleg\\w*|team|kontakt|besprechung\\w*|meeting\\w*|telefon\\w*"))return "team";break;
        case "more_psports":
            if(has(t,"freund\\w*|gruppe|verein|mannschaft|gemeinsam|zusammen"))return "friends";
            if(has(t,"gesund\\w*|motivation|müde|anstrengend|energie"))return "health";break;
        }return "";
    }
    String select(String kind,String words,boolean follow){
        String t=Reply.norm(words);if(t.isEmpty())return "";
        if(kind.equals("long"))return related(t);
        String pick=Reply.choose(kind,t);
        if(kind.equals("day")){
            if(follow&&!pair.isEmpty()){
                if(has(t,"erste\\w*|erstgenannte\\w*"))return pair.split("_")[0];
                if(has(t,"zweite\\w*|letzte\\w*"))return pair.split("_")[1];
            }
            if(follow&&pick.equals("sat")&&!has(t,"samstags?|sonnabend"))return "";
            if(!days(t).isEmpty()&&has(t,"beides|beide tage|beide passen|mir egal")&&!negative(t))return "";
        }
        if(kind.equals("transport")&&pick.isEmpty()&&offered&&!follow&&Reply.positive(t)&&!has(t,"lieber|andere\\w*"))return get("transport");
        if(kind.equals("planB")&&pick.isEmpty()){
            if(get("transport").equals("bus")&&Reply.positive(t))return "train";
            if(get("transport").equals("train")&&t.matches("(nein )?(das ist )?nicht zu spät|nein (das )?passt|um zehn (geht es|geht|passt)( mir)?"))return "train";
        }
        if(kind.equals("place")&&pick.isEmpty()&&get("transport").equals("bus")&&get("time").isEmpty()&&Reply.positive(t))return "busstop";
        if(kind.equals("price")&&pick.isEmpty()&&!amount(t).isEmpty())return "amount";
        return pick;
    }
    String prompt(String slot,String text,String choice,String conflict){
        pair="";
        String t=Reply.norm(text);
        if(!conflict.isEmpty()){pair=conflict.contains("_")?conflict:"";return conflict;}
        if(!choice.isEmpty())return "";
        if(slot.equals("day")){
            String two=days(t);
            if(!two.isEmpty()&&!negative(t)){pair=two;return two;}
            return negative(t)?"busy":"day";
        }
        if(slot.equals("transport")||slot.equals("planB"))return negative(t)?"route":"transport";
        if(slot.equals("price"))return negative(t)?"over":"price";
        if(slot.equals("place")&&!time(t).isEmpty()&&get("transport").equals("car"))return "";
        if(slot.matches("item|place|stuff|food|spot|when|buy"))return slot;
        if(negative(t)&&slot.matches("rain|lift|method|foot|practice|source|improve"))return topic.matches("learn|town|family")?"formal":"other";
        return "";
    }
    String accept(String slot,String text,String key){
        String t=Reply.norm(text);pair="";
        if(topic.equals("trip")){
            boolean namesDay=has(t,"montag|dienstag|mittwoch|donnerstag|freitag|samstag|sonnabend|sonntag");
            if(namesDay&&!slot.equals("day")){
                String change=Reply.choose("day",t);
                if(!change.isEmpty())save("day",change);
                else if(negative(t)&&has(t,"nicht mehr|fällt aus|kann ich nicht|geht nicht"))facts.remove("day");
            }
            String clock=time(text);
            if(slot.equals("day")){
                if(!key.isEmpty()){
                    save("time",clock);
                    if(has(t,"ab|gegen")){
                        String est=time(t.replaceAll("\\b(?:ab|gegen)\\b","um"));
                        if(!est.isEmpty())save("time",(has(t,"ab")?"ab ":"gegen ")+est);
                    }
                }
                save("day",key);
                String route=Reply.choose("transport",t);
                if(!route.isEmpty()&&!key.isEmpty()){
                    save("transport",route);offered=true;return "had_"+route;
                }
            }else if(slot.equals("transport")||slot.equals("planB")){
                if(key.isEmpty())facts.remove("transport");else save("transport",key);
                offered=false;
                if(!get("time").isEmpty())return slot.equals("transport")?"late":"timed";
            }else if(slot.equals("place")){
                save("place",key);
                if(clock.isEmpty()&&Reply.positive(t)&&get("time").isEmpty()&&key.equals("busstop")&&get("transport").equals("bus"))save("time","07:45");
            }else if(slot.equals("-")&&has(t,"lieber|doch|statt|nein|ich meine")){
                save("place",Reply.choose("place",t));save("transport",Reply.choose("transport",t));
            }
            if(slot.matches("place|-"))save("time",clock);
        }else if(slot.equals("price")){
            if(key.equals("amount"))save("amount",amount(t));else save(slot,key);
        }else if(slot.matches("item|buy|spot|rain|food|when|stuff|lift|source|check|method|practice|opinion|foot|improve")){
            save(slot,key);if(key.equals("later")||key.equals("inside"))facts.remove("spot");
        }
        return key;
    }
    String brief(){
        ArrayList<String> l=new ArrayList<>();
        for(Map.Entry<String,String> f:facts.entrySet()){
            String k=f.getKey(),v=f.getValue();
            if(k.equals("day")){int id=Arrays.asList(DAY).indexOf(v);if(id>=0)l.add(NAMES[id]);continue;}
            if(k.equals("time")){l.add(v);continue;}
            if(k.equals("amount")){l.add(v+" €");continue;}
            String[] hints={"train=Zug","car=Auto","bus=Bus","station=Bahnhof","market=Markt","cafe=Café","busstop=Busbahnhof",
                "book=Buch","coupon=Gutschein","small=20 €","big=30 €","both=zusammen","mine=du kaufst","park=Park","lake=See",
                "later=verschieben","inside=bei Max","meal=Essen","drink=Getränke","am=vormittags","pm=nachmittags","boxes=Kartons",
                "tools=Werkzeug","friends=Freunde","wait=warten","story=Gespräche","archive=Unterlagen","rel=Verwandte","paper=Dokumente",
                "solo=allein","group=Gruppe","audio=Aufnahmen","friend=Gespräche","walk=zu Fuß","taxi=Taxi","bike=Radwege"};
            for(String h:hints)if(h.startsWith(v+"=")){l.add(h.substring(v.length()+1));break;}
        }return String.join("  ·  ",l);
    }
    List<String> recap(){
        List<String> out=new ArrayList<>();
        for(String k:new String[]{"day","transport","time","place","rain","food","item","price","buy","when","stuff"})
            if(!get(k).isEmpty())out.add(k+"."+get(k));
        return out;
    }
}
