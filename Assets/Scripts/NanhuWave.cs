using UnityEngine;

public partial class NanhuWalk {
    const float WaveDuration=1.88f;
    static readonly string[] Knuckles={"人指１.R","中指１.R","薬指１.R","小指１.R","親指０.R"};
    static readonly float[] Fan={9,2,-4,-12,10};
    Quaternion palmToWrist;
    int smileEyes,smileMouth;
    bool greetingActive;

    void BindGreeting(){
        // Build the outward palm frame from the right-hand landmarks. The FBX
        // uses different local axes for its wrist and forearm.
        var wrist=bones[Wrist[0]];
        Vector3 up=bones["中指先.R"].position-wrist.position;
        Vector3 across=bones[Knuckles[0]].position-bones[Knuckles[3]].position;
        var palm=Quaternion.LookRotation(Vector3.Cross(up,across),up);
        palmToWrist=Quaternion.Inverse(palm)*wrist.rotation;
        smileEyes=skin.sharedMesh.GetBlendShapeIndex("笑い");
        smileMouth=skin.sharedMesh.GetBlendShapeIndex("ワ");
    }
    static float WaveWeight(float t){
        return Mathf.SmoothStep(0,1,Mathf.Min(t/.39f,(WaveDuration-t)/.38f));
    }
    // Timing from the single-hand reference. Leave the second sweep slightly
    // shorter and let the last one settle before dropping the elbow.
    static float WaveBeat(float t){
        if(t<.41f) return Mathf.SmoothStep(0,1,(t-.18f)/.23f);
        if(t<.70f) return Mathf.SmoothStep(1,-1,(t-.41f)/.29f);
        if(t<.95f) return Mathf.SmoothStep(-1,.91f,(t-.70f)/.25f);
        if(t<1.24f)return Mathf.SmoothStep(.91f,-.98f,(t-.95f)/.29f);
        if(t<1.53f)return Mathf.SmoothStep(-.98f,.78f,(t-1.24f)/.29f);
        return Mathf.SmoothStep(.78f,0,(t-1.53f)/.20f);
    }
    void AimSegment(Transform joint,Transform end,Vector3 direction,float weight){
        var delta=Quaternion.FromToRotation(end.position-joint.position,model.rotation*direction);
        joint.rotation=Quaternion.Slerp(Quaternion.identity,delta,weight)*joint.rotation;
    }
    void PoseGreeting(float weight){
        if(weight<=0&&!greetingActive)return;
        greetingActive=weight>0;
        for(int j=0;j<Knuckles.Length;j++) bones[Knuckles[j]].localRotation=bind[Knuckles[j]];
        float eyeOpen=blink<0?1:1-skin.GetBlendShapeWeight(blink)/100;
        if(smileEyes>=0)skin.SetBlendShapeWeight(smileEyes,weight*20*eyeOpen);
        if(smileMouth>=0)skin.SetBlendShapeWeight(smileMouth,weight*34);
        if(!greetingActive)return;
        float t=gestureTime;
        float sweep=WaveBeat(t+.035f);
        float palmTilt=WaveBeat(t);
        var arm=bones[Arm[0]];
        var elbow=bones[Elbow[0]];
        var wrist=bones[Wrist[0]];
        var relaxed=wrist.rotation;
        float tuck=0;
        if(Physics.SphereCast(arm.position,.075f,transform.right,out var hit,.39f,Solid,QueryTriggerInteraction.Ignore))
            tuck=Mathf.Clamp01((.39f-hit.distance)/.27f);
        var upper=new Vector3(.99f-.90f*tuck,.11f+.036f*sweep,.095f+.88f*tuck);
        var lower=new Vector3(.56f+.17f*sweep-.77f*tuck,.94f,.25f+.05f*palmTilt);
        AimSegment(arm,elbow,upper,weight);
        float bend=Mathf.SmoothStep(0,1,Mathf.Min((t-.035f)/.365f,(WaveDuration-t)/.35f));
        AimSegment(elbow,wrist,lower,Mathf.SmoothStep(0,1,cancel)*bend);
        float roll=-19-13*palmTilt;
        var face=Quaternion.Euler(-6,-10+7*sweep,roll);
        var target=model.rotation*face*palmToWrist;
        // Interpolate from the original locomotion pose to avoid rotating
        // twice as the elbow unfolds at the end of the greeting.
        wrist.rotation=Quaternion.Slerp(relaxed,target,weight);
        // Open the hand and spread the fingers about the palm normal.
        var axis=model.rotation*face*Vector3.forward;
        for(int j=0;j<Knuckles.Length;j++){
            var b=bones[Knuckles[j]];
            b.rotation=Quaternion.AngleAxis(Fan[j]*weight,axis)*b.rotation;
        }
    }
}
