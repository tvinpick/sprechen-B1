package de.sprechzeit.b1.duo;
final class VoiceGate {
    final int pause;
    int elapsed,quiet,speech,first=-1,pre,burst;
    boolean heard;
    int highMs,peak,clipped,samples;
    static int extra(String partial){
        if(partial==null||partial.isEmpty())return 0;
        return partial.matches("(?s).*(?:^| )(?:und|aber|weil|oder|denn|sondern|obwohl|dass|wenn|deshalb|dann|zuerst|mit|zum|zur|zum beispiel|ich möchte|wie wäre es|ich denke|ich würde|am|also|äh|ähm)$")?2000:0;
    }
    String warning(){
        if(samples>3000&&clipped>samples/80)return "Звук перегружен. Попробуй немного отодвинуть телефон.";
        if(elapsed>3700&&peak<360)return "Звук очень тихий. Поднеси телефон ближе.";
        if(elapsed>4500&&highMs>elapsed*0.94&&quiet<90)return "Если рядом работает телевизор, убавь его громкость.";
        return "";
    }
    double floor=65;
    VoiceGate(int pause){this.pause=pause;}
    // Track RMS over 20 ms frames, ignoring DC and isolated clicks.
    boolean push(byte[] pcm,int n) {
        for(int start=0;start+32<=n;start+=640){
            int end=Math.min(start+640,n),k=(end-start)/2;
            double sum=0,sq=0;
            for(int i=start;i+1<end;i+=2){int x=(pcm[i+1]<<8)|(pcm[i]&255);sum+=x;sq+=x*(double)x;samples++;int a=Math.abs(x);if(a>peak)peak=a;if(a>32400)clipped++;}
            double energy=Math.sqrt(Math.max(0,sq/k-(sum/k)*(sum/k)));
            tick(energy,k/16);
        }
        return heard&&quiet>=pause;
    }
    void tick(double level,int ms) {
        elapsed+=ms;if(level>520)highMs+=ms;
        double threshold=Math.max(100,Math.min(1900,floor*(heard?2.15:2.9)));
        if(level<threshold&&!heard)floor+=.04*(level-floor);
        if(level>threshold && elapsed>65){
            burst+=ms;pre+=ms;
            if(!heard&&pre>=140){heard=true;first=elapsed-pre;speech=pre;}
            else if(heard)speech+=ms;
            if(burst>=60)quiet=0;
        }else{
            burst=0;pre=Math.max(0,pre-ms/2);
            if(heard)quiet+=ms;
        }
    }
    void wordEvidence(){if(!heard){heard=true;first=Math.max(0,elapsed-520);quiet=0;}}
    int length(){return heard?Math.max(1,elapsed-first-quiet):0;}
}
