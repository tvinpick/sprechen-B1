package de.sprechzeit.b1.duo;
import java.util.*;
import java.util.regex.*;

final class Reply {
    static String norm(String input){return input.toLowerCase(Locale.GERMAN).replace('é','e').replaceAll("[^a-zäöüß0-9]+"," ").trim().replace("noch mal","nochmal");}
    static boolean has(String s,String pattern){return Pattern.compile("(?<![a-zäöüß0-9])(?:"+pattern+")(?![a-zäöüß0-9])").matcher(s).find();}
    static String command(String input){
        String s=norm(input).replaceFirst("^max ","");
        if(s.matches("(bitte )?(eine )?(pause|stopp|stop)( bitte)?"))return "pause";
        if(s.matches("(bitte )?(ein wenig |etwas )?(hilfe|ein beispiel|beispiel|hilf mir|helfen sie mir)( bitte)?"))return "help";
        if(s.matches("(bitte )?(weiter|nächste frage|überspringen)( bitte)?"))return "next";
        if(s.matches("(?:bitte )?(?:nochmal|noch einmal|wiederholen|wie bitte|langsamer|etwas langsamer|noch mal langsam|etwas langsamer sprechen|ich habe (?:das |dich |sie )?nicht verstanden)(?: bitte)?")||
            s.matches("(?:(?:kannst|könntest|würdest) du|(?:können|könnten|würden) sie|bitte|sag|sagen sie|wiederhol das|wiederholen sie)(?: (?:bitte|das|noch|einmal|nochmal|die|den|ihre|deine|frage|satz|mir|es|etwas|etwas langsamer|ganz|ein wenig|ein bisschen)){0,7} (?:wiederholen|langsamer|langsamer sprechen|langsamer sagen|nochmal sagen|noch einmal sagen|sagen|nochmal|noch einmal)(?: bitte)?")||
            s.matches("(?:ich )?(?:habe|hab) (?:die frage |es |das )?nicht verstanden"))return "repeat";
        return "";
    }
    static boolean positive(String s) {
        return !has(s,"nicht|kein\\w*|nein|leider|schlecht|unmöglich|verhindert|muss arbeiten|arbeiten muss|muss ich arbeiten|bin ich beschäftigt|ausgeschlossen")&&has(s,"ja|klar|einverstanden|abgemacht|gerne?|okay|ok|prima|sicher|in ordnung|gute idee|passt|klingt gut|geht gut|sehr gut|natürlich|genau");
    }
    static final class Hit{
        int a,b;String id;
        Hit(int a,int b,String i){this.a=a;this.b=b;this.id=i;}
    }
    // Compare each option with the words immediately around it. Negative clauses
    // are never used as proposals, even if they precede a later new proposal.
    static String pick(String t,String... options){
        List<Hit> hit=new ArrayList<>();
        for(int i=0;i<options.length;i+=2){
            Matcher m=Pattern.compile("(?<![a-zäöüß0-9])(?:"+options[i+1]+")(?![a-zäöüß0-9])").matcher(t);
            while(m.find())hit.add(new Hit(m.start(),m.end(),options[i]));
        }
        Collections.sort(hit,(a,b)->Integer.compare(a.a,b.a));
        String best="";int score=-1;
        for(int i=0;i<hit.size();i++){
            Hit h=hit.get(i);
            String before=t.substring(i==0?0:Math.min(h.a,hit.get(i-1).b),h.a).trim();
            String after=t.substring(h.b,i+1<hit.size()?Math.max(h.b,hit.get(i+1).a):t.length()).trim();
            boolean refused=before.matches("(?:.* )?(?:nicht|statt|anstatt|kein[e]?|keinen|ohne|auf keinen fall|keinesfalls|lieber als)(?: (?:am|im|den|mit|der|das|dem|einem|meinem|diesen|an diesem|mehr|dieses|nach|fahre|fahren|gerne?|lieber|an|für|unbedingt|erst|auch|bitte)){0,4}");
            if(i>0&&before.matches(".*(?:kann|können|geht|passt|ich|es|leider) (?:ich |mir )?nicht (?:am|mit dem|mit der|den)"))refused=false;
            // Only the clause attached to this option can veto it. Compare alternatives separately.
            String own=after.split("\\b(?:aber|lieber|stattdessen|sondern|wie wär\\w*|geht es am|vielleicht|also|und am|danach|ich schlage|oder|statt|doch|dafür|ich meine|besser wäre|nur am)\\b",2)[0].trim();
            boolean favorable=has(own,"nicht (?:so |zu )?(?:schlecht|teuer|spät|weit|langsam|früh|viel|lange|schwierig)|nicht nur|kein problem|nicht arbeiten");
            boolean day=h.id.matches("sat|sun|mon|tue|wed|thu|fri|am|pm");
            if(!favorable&&(own.matches("^(?:(?:kann|können|ich|wir|passt|leider|mir|ist|es|habe|geht|hätte|will|möchte|mag|fahren|fahre|kommt|für|mich|auch|gar|eher|wirklich|noch|so|uns|hab|finde|nehme|klappt|an|das|da|dann|bei|infrage|euro|sind|doch|zeitlich) ){0,8}(nicht|keine zeit|keine lust|schlecht|unmöglich|ausgeschlossen|besetzt|kommt nicht infrage)(?: .*|$)")||
               has(own,"muss ich (?:leider )?arbeiten|muss (?:leider )?arbeiten|arbeiten muss|muss ich zur arbeit|bin ich (?:schon )?(?:beschäftigt|verhindert|verabredet)|fällt aus|ist kaputt|habe ich keine zeit|geht leider nicht|kommt nicht in frage")))refused=true;
            if(day&&!favorable&&(has(own,"schon (?:etwas |was )?vor|verabredet|(?:einen|zwei|mehrere|schon) (?:termin|pläne|termine)|ausgebucht|belegt|bin ich (?:leider )?(?:nicht da|weg)|keine zeit|arbeite ich|habe ich (?:schon )?dienst|passt (?:mir )?schlecht|geht bei mir nicht|kann ich auf keinen fall|bin ich bei der arbeit|zeit habe ich nicht|klappt es nicht")||
               before.matches("(?:.* )?(?:keine zeit|arbeite|bin (?:schon )?verabredet|habe (?:schon )?einen termin|ich muss arbeiten) (?:am|für)")))refused=true;
            if(!favorable&&has(own,"zu (?:lang|lange|teuer|viel|früh|spät|weit|langsam|voll|umständlich|schwierig|groß|klein)|viel geld|gefällt mir nicht|mag ich nicht|finde ich schlecht|ist keine (?:option|gute idee)|geht gar nicht|brauchen wir nicht|funktioniert nicht|kommt für mich nicht (?:infrage|in frage)|dauert ewig|fährt (?:heute )?nicht|habe ich nicht|habe ich keine"))refused=true;
            if(!favorable&&before.matches("(?:.* )?(?:zu (?:spät|lange|teuer|langsam)|keine lust|auf keinen fall) (?:wäre |ist |sind |mit |auf |für |am |dem |den |das |die ){0,3}(?:die|dem|der|das|den|am|auf|mit|für|ist|sind|wäre)"))refused=true;
            if(has(before,"statt|anstatt")&&before.matches(".*(?:statt|anstatt)(?: dem| der| mit dem| mit der| am)?"))refused=true;
            if((h.id.equals("big")||h.id.equals("small"))&&before.endsWith("und"))refused=true; // German compound numbers
            if(h.id.equals("train")||h.id.equals("car")||h.id.equals("bus")){
                if(has(own,"gibt es nicht|ist ausgefallen|wird zu teuer|geht das nicht|hat verspätung|ist leider kaputt|möchte ich nicht|will ich nicht|habe ich (?:leider )?nicht"))refused=true;
            }
            if(i+1<hit.size()&&after.matches("und|oder|und am|und auch am")&&has(t.substring(hit.get(i+1).b).split("wie wäre|aber|stattdessen",2)[0],"nicht|keine zeit|arbeiten"))refused=true;
            if(refused)continue;
            int s=has(before,"lieber|besser|stattdessen|wäre es|wäre es mit|schlage|sondern|vielleicht|passt dir|geht es|wie wärs|doch|aber|dafür")?4:1;
            if(has(own,"passt|gut|zeit|kann ich|geht|lieber|besser|super|einverstanden"))s++;
            if(has(before,"nur|ausschließlich|erst|ich meine|nein doch|auf jeden fall|am liebsten"))s+=5;
            if(has(before,"oder|und")&&!h.id.equals(best)&&score>=0&&!has(before,"lieber|sondern|besser|doch|aber")&&(s==score||has(t,"beides|beide tage|egal|beide passen"))){best="";continue;}
            if(s>=score){best=h.id;score=s;}
        }
        return best;
    }
    static String choose(String kind,String text){
        String t=norm(text);if(t.isEmpty())return "";
        switch(kind){
        case "day":
            String r=pick(t,"sat","samstags?|sonnabend","sun","sonntags?","mon","montags?","tue","dienstags?","wed","mittwochs?","thu","donnerstags?","fri","freitags?");
            if(r.isEmpty()&&!has(t,"beide|oder|schon (?:was |etwas )?vor|verabredet|termin|sonnabend|[a-z]+tag[s]?|mittwochs?|sonnabend|anderen|anderer|woche|verschieben|später|morgen")&&positive(t))return "sat";
            return r;
        case "transport":case "planB":
            if(kind.equals("planB")&&has(t,"abholen|hole dich|ich kann dich|ich fahre selbst")&&!has(t,"nicht|keine?"))return "car";
            if(kind.equals("planB")&&!has(t,"bus|auto|wagen")&&has(t,"nicht zu spät|nicht so spät|zehn uhr ist in ordnung|zehn uhr passt|um zehn passt"))return "train";
            return pick(t,"train","zug|züge|bahn|eisenbahn|regionalzug|bahnticket","car","auto|wagen|pkw|ich fahre selbst|ich fahre dich","bus","bus|busse|fernbus");
        case "place":return pick(t,"cafe","cafe|kaffee|bahnhofscafe|bahnhofs kaffee|bahnhofs cafe","station","bahnhof|hauptbahnhof","market","markt|marktplatz","busstop","busbahnhof|bushaltestelle");
        case "spot":return pick(t,"park","park|stadtpark","lake","see|strand|ufer|an den sie|schwimmen");
        case "rain":return pick(t,"later","verschieben|nächste\\w*|anderen tag|anderem tag|später|neuen termin","inside","bei dir|zu dir|drinnen|bei ihnen|zu hause|deine wohnung");
        case "food":return pick(t.split("\\b(?:kannst du|du kannst|wer|könntest du|und du|du bringst)\\b",2)[0],"meal","essen|salat|brot|kuchen|obst|sandwich\\w*|brötchen|gemüse|pizza|snacks","drink","getränke|trinken|wasser|saft|tee|kaffee|limo|cola");
        case "item":return pick(t,"book","buch|bücher|roman|krimi","coupon","gutschein|gutscheine|geschenkgutschein|gut schein");
        case "price":return pick(t,"small","zwanzig|20","big","dreißig|dreissig|30");
        case "buy":
            if(has(t,"zusammen|gemeinsam|wir beide")&&!has(t,"nicht zusammen|nicht gemeinsam"))return "both";
            return !has(t,"nicht|kein\\w*")&&has(t,"ich kaufe|ich mache|mach ich|ich gehe|ich kann|ich besorge|ich hole|übernehme|kümmere")?"mine":"";
        case "opinion":
            if(has(t,"nicht (?:so )?schwierig|kein problem|man braucht (?:hier )?kein auto|braucht man (?:hier )?kein auto"))return "yes";
            if(has(t,"nein|schwierig|unmöglich|nicht gut|leider nicht|schlecht|ohne auto geht es nicht|nicht einfach|braucht man|brauche ich"))return "no";
            return positive(t)||has(t,"einfach|gut|problemlos|geht auch|man kann|ohne probleme|kein problem")?"yes":"";
        case "foot":return pick(t,"walk","fuß|fuss|laufen|spazieren","taxi","taxi|taxis|taxen");
        case "improve":return pick(t,"bus","bus|busse|bussen|linien|nahverkehr","bike","radwege\\w*|fahrrad\\w*|radweg|rad|räder|radfahren");
        case "method":return pick(t,"solo","allein\\w*|selbstständig|selber|für mich|selbst|zu hause","group","gruppe\\w*|kurs|gemeinsam|mit anderen|zusammen");
        case "practice":return pick(t,"friend","freund\\w*|familie|partner\\w*|telefon\\w*|kollege\\w*|eltern|schwester|bruder|nachbar\\w*","audio","aufnahme\\w*|höre|stimme|nehme|podcast\\w*|video\\w*|radio|aufnehmen");
        case "missing":return pick(t,"describe","beschreib\\w*|erklär\\w*|umschreib\\w*|anderen worten|beispiel|anders|synonym\\w*|zeige","ask","frag\\w*|nachfragen|hilf\\w*|wie heißt");
        case "source":
            if(has(t,"nicht viel|weiß ich nicht|weiß wenig|keine ahnung|kaum|wenig|nichts|nicht genau"))return "little";
            return pick(t,"story","erzählt|gespräch\\w*|gesprochen|mutter|großeltern|vater|oma|opa|eltern|geschichten|verwandt\\w*","archive","archiv\\w*|dokument\\w*|unterlagen|papieren|urkunde\\w*|gefunden|gelesen");
        case "date":
            if(has(t,"wo|ort|gelebt|gewohnt|stadt|dorf"))return "place";
            return has(t,"weiß ich nicht|nicht mehr|vergessen|unsicher|nachsehen|vielleicht|ungefähr|etwa|glaube|datum herausfinden")?"uncertain":"";
        case "check":return pick(t,"rel","verwandt\\w*|mutter|vater|familie|oma|opa|eltern|großeltern|bruder|schwester","paper","dokument\\w*|archiv\\w*|unterlagen|urkunde\\w*|papiere\\w*|nachsehen");
        case "when":return pick(t,"am","vormittag\\w*|morgen\\w*|früh\\w*|acht|neun|zehn|elf","pm","nachmittag\\w*|nach mittag|nach dem mittagessen|zwei uhr|drei uhr|vier uhr|abend\\w*");
        case "stuff":
            if(has(t,"khartums|kartongs|cartons|kartons")&&has(t,"mitbringen|habe|mit|brauchen|einige|umzug|kisten|bringe"))t=t.replaceAll("\\b(khartums|kartongs|cartons)\\b","kartons");
            return pick(t,"boxes","karton\\w*|kisten|schachtel\\w*|cartoons|karto[nm]","tools","werkzeug\\w*|hammer|bohrmaschine|werk zeug");
        case "lift":return pick(t,"friends","freund\\w*|nachbar\\w*|leute|hilfe|helfen|helfer\\w*|anrufen|fragen","wait","warten|warte|repariert|funktioniert|später|morgen|anderen tag");
        default:return "";
        }
    }
}
