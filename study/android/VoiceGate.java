package de.sprechzeit.b1.praxis;

/** Notices when the speaker has finished: compares the loudness of 20 ms frames with the noise of the room. */
final class VoiceGate {
    private final int pause;
    private double floor=65;
    private int voiced,burst;
    int elapsed,quiet;
    boolean heard;
    VoiceGate(int pause){this.pause=pause;}
    /** True when speech was followed by a pause of the given length. */
    boolean push(byte[] pcm,int n){
        for(int start=0;start+32<=n;start+=640){
            int end=Math.min(start+640,n),k=(end-start)/2;
            double sum=0,squares=0;
            for(int i=start;i+1<end;i+=2){int x=(pcm[i+1]<<8)|(pcm[i]&255);sum+=x;squares+=x*(double)x;}
            tick(Math.sqrt(Math.max(0,squares/k-(sum/k)*(sum/k))),k/16);
        }
        return heard&&quiet>=pause;
    }
    void tick(double level,int ms){
        elapsed+=ms;
        double threshold=Math.max(100,Math.min(1900,floor*(heard?2.15:2.9)));
        if(level<threshold&&!heard)floor+=.04*(level-floor);
        if(level>threshold&&elapsed>65){
            burst+=ms;voiced+=ms;
            if(!heard&&voiced>=140)heard=true;
            // One click is not speech
            if(burst>=60)quiet=0;
        }else{
            burst=0;voiced=Math.max(0,voiced-ms/2);
            if(heard)quiet+=ms;
        }
    }
    /** The recogniser found a word although the voice is quiet. */
    void word(){if(!heard){heard=true;quiet=0;}}
}
