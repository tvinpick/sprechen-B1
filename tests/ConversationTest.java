package de.sprechzeit.b1.duo;
import java.io.*;
import java.util.*;
import java.nio.file.*;
import java.util.zip.*;
import org.vosk.*;
import org.json.*;
public final class ConversationTest {
 static String part(String json){return new JSONObject(json).optString("text","").trim();}
 static String message(Model model,int n)throws Exception{
    byte[] all=Files.readAllBytes(Paths.get("build/inputs/"+n+".pcm"));
    StringBuilder words=new StringBuilder();VoiceGate g=new VoiceGate(3000);boolean end=false;
    try(Recognizer rec=new Recognizer(model,16000f)){
       for(int i=0;i<all.length;i+=3200){
          byte[] a=Arrays.copyOfRange(all,i,Math.min(all.length,i+3200));
          end=g.push(a,a.length);
          if(rec.acceptWaveForm(a,a.length))words.append(part(rec.getResult())).append(" ");
          else if(i%12800==0&&!new JSONObject(rec.getPartialResult()).optString("partial","").isEmpty())g.wordEvidence();
          if(end)break;
       }
       words.append(part(rec.getFinalResult()));
    }
    if(!end)throw new Error("Missing end "+n);
    return words.toString().trim();
 }
 public static void main(String[] args)throws Exception{
   LibVosk.setLogLevel(LogLevel.WARNINGS);
   try(ZipFile apk=new ZipFile("final/B1-Themen-Plus.apk"); Model m=new Model("local/vosk-model-small-de-0.15")){
     JSONObject db=new JSONObject(new String(apk.getInputStream(apk.getEntry("assets/www/duo.json")).readAllBytes(),"UTF-8"));
     JSONArray stories=db.getJSONArray("list");JSONObject audio=db.getJSONObject("audio");
     for(String k:audio.keySet())if(apk.getEntry("assets/www/voice/"+audio.getString(k)+".mp3")==null)throw new Error(k);
     System.out.println("Audio index "+audio.length()+" files. "+stories.length()+" topics.");
     for(int i=0;i<stories.length();i++){
        JSONArray q=stories.getJSONObject(i).getJSONArray("steps");
        for(int t=0;t<q.length();t++){
            JSONObject variants=q.getJSONObject(t).getJSONObject("variants");variants.getJSONArray("base");
            for(String v:variants.keySet()){
                JSONArray turn=variants.getJSONArray(v);
                if(turn.length()!=5)throw new Error("Bad fields");
                audio.getString(turn.getString(0));audio.getString(turn.getString(2));
            }
        }
     }
     String[] text=new String[28];int passed=0;
     for(String line:Files.readAllLines(Paths.get("build/recognition.txt"))){
       String[] fields=line.split("\\|",-1);int id=Integer.parseInt(fields[0]);
       text[id]=message(m,id);
       String result=fields[1].equals("cmd")?Reply.command(text[id]):Reply.choose(fields[1],text[id]);
       if(fields[2].equals(result))passed++;else System.out.println("Unexpected "+id+" "+text[id]+" => "+result);
     }
     System.out.println("Vosk Java integration "+passed+"/28");
     JSONObject trip=stories.getJSONObject(0);JSONArray steps=trip.getJSONArray("steps");
     int i=0;
     String variant="base";
     for(int id:new int[]{0,5,6,7,8}){
       JSONObject step=steps.getJSONObject(i++);
       String q=step.getJSONObject("variants").getJSONArray(variant).getString(0);
       variant=Reply.choose(step.getString("slot"),text[id]);
       System.out.println(i+" "+q+" => "+text[id]+" => "+variant);
     }
     if(i!=steps.length()||passed<28)throw new Error("retake");
   }
 }
}
