package de.sprechzeit.b1.duo;
import java.util.*;
import java.nio.file.*;
public class Check {
    static int fails,n;
    static void same(String expected,String got,String input){n++;if(!expected.equals(got)){fails++;System.out.println("Expected ["+expected+"] got ["+got+"] "+input);}}
    public static void main(String[] args)throws Exception{
        for(String s:new String[]{"mon|Samstag und Sonntag kann ich nicht. Wie wäre es mit Montag?", "mon|Am Montag habe ich Zeit. Am Sonntag kann ich nicht.","sun|Nicht am Samstag sondern am Sonntag.","mon|Am Sonntag habe ich keine Zeit, aber am Montag geht es.","|Ich kann leider am Sonntag nicht.","|Sonntag passt mir nicht.", "sun|Sonntag wäre super.","|Nein, ich kann nicht.","mon|Montag statt Sonntag","|Auf keinen Fall am Samstag","sat|Ja, gern.","|Am Samstag muss ich leider arbeiten.","sun|Am Samstag muss ich arbeiten. Wie wäre es mit Sonntag?","|Ich kann nicht am Sonntag.","|Am Samstag und Sonntag geht es leider nicht.","mon|Am Samstag kann ich nicht, am Montag schon","mon|Montag lieber als Sonntag","tue|Vielleicht am Dienstag?", "thu|Donnerstag passt mir gut","fri|Freitag","wed|Was meinst du zu Mittwoch?"}){
            String[] p=s.split("\\|",-1);same(p[0],Reply.choose("day",p[1]),s);
        }
        for(int p:new int[]{2000,3000,5000,7000}){
            VoiceGate g=new VoiceGate(p);
            for(int i=0;i<800;i++)g.tick(i==200?900:54,20);
            if(g.heard)throw new Error("Initial silence/click");
            for(int i=0;i<20;i++)g.tick(700,20);
            for(int i=0;i<p/20-2;i++)g.tick(40,20);
            if(g.quiet>=p)throw new Error("Early");
            for(int i=0;i<30;i++)g.tick(800,20);
            if(!g.heard||g.quiet!=0)throw new Error("No reset");
            for(int i=0;i<p/20;i++)g.tick(40,20);
            if(g.quiet!=p)throw new Error("No stop");
        }
        System.out.println("All silence windows passed");
        int spoken=0,passed=0;
        for(String line:Files.readAllLines(Paths.get("build/recognition.txt"))){
            String[] x=line.split("\\|",-1);
            VoiceGate g=new VoiceGate(3000);
            byte[] pcm=Files.readAllBytes(Paths.get("build/inputs/"+x[0]+".pcm"));
            boolean finished=false;
            for(int off=0;off<pcm.length;off+=3200){
                byte[] sample=Arrays.copyOfRange(pcm,off,Math.min(pcm.length,off+3200));
                if(g.push(sample,sample.length)){finished=true;break;}
            }
            if(!finished||g.length()<=0)throw new Error("No stop #"+x[0]);
            spoken++;
            for(int i=3;i<5;i++){
                String actual=x[1].equals("cmd")?Reply.command(x[i]):Reply.choose(x[1],x[i]);
                if(i==4&&actual.equals(x[2]))passed++;
                same(x[2],actual,x[i]);
            }
        }
        System.out.println("Audio + response choices "+passed+"/"+spoken);
        System.out.println("All checks "+(n-fails)+"/"+n);
        if(fails!=0||spoken<28)System.exit(1);
    }
}
