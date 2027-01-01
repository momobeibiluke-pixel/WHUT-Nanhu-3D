using System.Collections.Generic;
using UnityEngine;

public partial class NanhuWalk {
    // All joint rotations are relative to the imported bind pose, in model axes.
    static readonly string[] Leg = { "足D.R", "足D.L" };
    static readonly string[] Knee = { "ひざD.R", "ひざD.L" };
    static readonly string[] Ankle = { "足首D.R", "足首D.L" };
    static readonly string[] Arm = { "腕D.R", "腕D.L" };
    static readonly string[] Elbow = { "ひじD.R", "ひじD.L" };
    static readonly string[] Wrist = { "手首.R", "手首.L" };
    readonly float[] restAnkle = new float[2];
    readonly string[] panels = new string[24];
    readonly List<Strand> strands = new List<Strand>();
    bool inFlight;
    float landTime, gestureTime, lastHeading, turn, stride, cancel;
    int gesture;

    class Strand {
        public string[] joints;
        public float side, gain;
        public Vector2[] angles, rates;
    }

    void BindMotion() {
        for(int i=0;i<2;i++)
            restAnkle[i] = transform.InverseTransformPoint(bones[Ankle[i]].position).y - model.localPosition.y;
        for(int j=0;j<panels.Length;j++) panels[j]="Q_0_"+j;
        BindGreeting();
        // The FBX includes terminal markers. Only rotate joints with a child.
        foreach(var b in skin.bones) {
            if(b.parent!=bones["頭"] || !b.name.Contains("Hair") || !b.name.Contains("_0_")) continue;
            var names=new List<string>();
            for(int j=0;j<12;j++){
                string key=b.name.Replace("_0_","_"+j+"_");
                string next=b.name.Replace("_0_","_"+(j+1)+"_");
                if(!bones.TryGetValue(next,out var child)||child.parent!=bones[key]) break;
                names.Add(key);
            }
            if(names.Count==0) continue;
            float x=transform.InverseTransformPoint(b.position).x;
            strands.Add(new Strand{joints=names.ToArray(), side=Mathf.Abs(x)<.03f?0:Mathf.Sign(x),
                gain=b.name.EndsWith("Hair_0_2")?1:b.name.Contains("HairC")?.85f:b.name.Contains("HairA")?.44f:.22f,
                angles=new Vector2[names.Count],rates=new Vector2[names.Count]});
        }
    }
    void ResetMotion() {
        inFlight=false;
        gesture=0;
        turn=blend=run=phase=stride=0;
        landTime=1;
        lastHeading=transform.eulerAngles.y;
        foreach(var strand in strands){
            System.Array.Clear(strand.angles,0,strand.angles.Length);
            System.Array.Clear(strand.rates,0,strand.rates.Length);
        }
    }
    void UpdateFlight(float dt) {
        landTime+=dt;
        if(!motor.isGrounded && vertical < -3.2f) inFlight=true;
        if(motor.isGrounded && vertical<=0){
            if(inFlight) landTime=0;
            inFlight=false;
        }
        // Latch through the apex, even when vertical speed passes through zero.
        air=Mathf.MoveTowards(air,inFlight?1:0,dt*(inFlight?10:13));
    }
    void StartGesture(int id) {
        if(inFlight || blend>.1f || gesture!=0) return;
        cancel=1;
        gesture=id;
        gestureTime=0;
    }
    void Pose(float dt) {
        if(!testing){
            if(Input.GetKeyDown(KeyCode.Z)) StartGesture(1);
            if(Input.GetKeyDown(KeyCode.X)) StartGesture(2);
            if(Input.GetKeyDown(KeyCode.C)) StartGesture(3);
        }
        gestureTime+=dt;
        float duration=gesture==1?WaveDuration:1.4f;
        // A raised, forward-facing palm has farther to travel than the
        // resting arms. Start blending immediately, even during take-off.
        if(inFlight||blend>.1f||cancel<1) cancel=Mathf.Max(0,cancel-dt*(gesture==1?4.5f:10));
        if(gestureTime>=duration||cancel<=0) gesture=0;
        float env=cancel*Mathf.SmoothStep(0,1,Mathf.Min(gestureTime,duration-gestureTime)/.32f);
        float wave=gesture==1?Mathf.SmoothStep(0,1,cancel)*WaveWeight(gestureTime):0;
        float bow=gesture==2?env:0, cheer=gesture==3?env:0;
        float heading=transform.eulerAngles.y;
        float rate=Mathf.DeltaAngle(lastHeading,heading)/Mathf.Max(.001f,dt);
        lastHeading=heading;
        turn=Mathf.Lerp(turn,Mathf.Clamp(rate/270,-1,1),1-Mathf.Exp(-10*dt));
        float land=Mathf.Sin(Mathf.PI*Mathf.Clamp01(landTime/.24f));
        float tuck=air*(.28f+.72f*Mathf.Clamp01(1-Mathf.Abs(vertical-.8f)/6.6f));
        float gait=blend*(1-air)*(1-.55f*land);
        float step=Mathf.Sin(phase)*gait;
        float breath=Mathf.Sin(clock*2.35f);
        float lean=(3+4*run)*gait+5*tuck+7*land+bow*24+breath*.8f;
        Rotate("上半身",lean+wave*2,step*4-wave*5,-turn*5+wave*1.6f);
        Rotate("肩D.R",0,0,9*wave);
        Rotate("頭", -lean*.58f+bow*16-5*cheer,-step*3+turn*9,breath*1.35f+wave*(4+1.5f*WaveBeat(gestureTime-.06f)));
        float ankleMin=1;
        for(int i=0;i<2;i++){
            int k=i==0?1:-1;
            float lift=Mathf.Max(0,k*Mathf.Cos(phase))*gait;
            float thigh=-k*step*(19+8*run)-lift*(10+5*run)-land*13;
            float knee=lift*(30+17*run)+Mathf.Max(0,-step*k)*5+land*27;
            thigh+=-air*6-(i==0?23:4)*tuck;
            knee+=air*13+(i==0?27:34)*tuck;
            Rotate(Leg[i],thigh);
            Rotate(Knee[i],knee);
            Rotate(Ankle[i],-thigh-knee+air*8);
            ankleMin=Mathf.Min(ankleMin,transform.InverseTransformPoint(bones[Ankle[i]].position).y-model.localPosition.y-restAnkle[i]);

            // Arms start 35 degrees below horizontal. Keep elbows outside the flared hem.
            float armX=k*step*(23+run*9)-air*(9+k*10)-land*11;
            float spread=-15+air*20+land*7+cheer*(72+5*Mathf.Sin(gestureTime*12));
            // Keep the raised sleeve in front of the side braid. Fold forward at a wall.
            float forward=31*cheer;
            if((air>0 || env>0) && Physics.SphereCast(transform.position+Vector3.up*.82f,.105f,
                transform.right*k,out var wall,.43f,Solid,QueryTriggerInteraction.Ignore))
                forward+=Mathf.Clamp01((.43f-wall.distance)/.25f)*50;
            Rotate(Arm[i],armX,-k*forward,k*spread);
            Rotate(Elbow[i],-12-run*17-12*air,k*2,k*cheer*15);
            Rotate(Wrist[i],0,0,k*cheer*7);
        }
        // Ground from the lower boot, preserving vertical travel from the capsule.
        float sole=Mathf.Clamp(-ankleMin,-.058f,.026f);
        float offset=.006f+Mathf.Lerp(sole,.003f,air)+.0015f*gait*Mathf.Cos(phase*2);
        if(air>0 && Physics.SphereCast(transform.position+Vector3.up*1.28f,.16f,Vector3.up,
            out var overhead,.24f,Solid,QueryTriggerInteraction.Ignore))
            offset-=Mathf.Clamp(.211f-overhead.distance,0,.055f);
        model.localPosition=Vector3.up*offset;
        for(int j=0;j<panels.Length;j++){
            float theta=j*Mathf.PI/12, front=Mathf.Cos(theta), side=-Mathf.Sin(theta);
            float frontLift=Mathf.Max(0,front)*(4*gait+9*tuck+4*land+2*bow);
            float rearLift=Mathf.Max(0,-front)*(7*gait+10*tuck+3*land);
            float flare=frontLift+rearLift+air*2;
            Rotate(panels[j],-front*flare-step*side*3,turn*3,side*flare*.38f);
        }
        HairMotion(dt,land,step,breath);
        if(blink>=0) skin.SetBlendShapeWeight(blink,100*Mathf.Max(bow,Mathf.Clamp01(1-Mathf.Abs(clock%3.65f-3.48f)*12)));
        PoseGreeting(wave);
    }

    void HairMotion(float dt,float land,float step,float breath) {
        float speed=Mathf.Clamp01(velocity.magnitude/5.55f);
        float accel=Mathf.Clamp((speed-stride)/Mathf.Max(dt,.001f),-5,5);
        stride=speed;
        int steps=Mathf.Max(1,Mathf.CeilToInt(dt*120));
        float h=dt/steps;
        foreach(var s in strands){
            float trail=10*speed+accel*1.5f+air*Mathf.Clamp(vertical,-6,6)*1.6f-7*land;
            var drive=new Vector2(trail+1.3f*breath+step*3, -turn*14+step*4+s.side*(speed*4+air*5+breath));
            // Bounded damped springs, with motion transmitted from root to tip.
            int n=s.joints.Length;
            drive=Vector2.ClampMagnitude(drive,22)*(s.gain/n);
            for(int sub=0;sub<steps;sub++){
                for(int j=0;j<n;j++){
                    var target=j==0?drive:Vector2.Lerp(s.angles[j-1],drive,.26f);
                    float omega=29-j*1.55f;
                    s.rates[j]+=((target-s.angles[j])*omega*omega-1.42f*omega*s.rates[j])*h;
                    s.angles[j]=Vector2.ClampMagnitude(s.angles[j]+s.rates[j]*h,24*s.gain/n);
                }
            }
            for(int j=0;j<n;j++) Rotate(s.joints[j],s.angles[j].x,0,s.angles[j].y);
        }
    }
}
