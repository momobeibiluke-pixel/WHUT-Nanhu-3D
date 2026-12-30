using UnityEngine;

// Each pair opens towards the outside, as drawn in the library 2F plan (032).
// The transform origin is the actual pivot pin. Geometry and colliders are children.
[DisallowMultipleComponent]
public sealed class NanhuHingedDoors : MonoBehaviour
{
    public Transform[] leaves = new Transform[12];
    public Camera orbit;
    public const float MaxAngle = 85f;
    readonly float[] progress = new float[6];
    readonly float[] linger = new float[6];
    readonly bool[] requested = new bool[6];

    public float Fraction(int pair) => Mathf.SmoothStep(0f, 1f, progress[pair]);
    public float MaxFraction {
        get { float m=0; for (int j=0;j<6;j++) m=Mathf.Max(m,Fraction(j)); return m; }
    }
    public static float Sign(int n) => (n<6 ? 1f : -1f) * ((n&1)==0 ? 1f : -1f);
    public void SetPair(int pair, bool open) => requested[pair]=open;

    // The orbit scene has no player. Click either panel in a pair to operate it.
    void Update()
    {
        if (!orbit) return;
        if (Input.GetMouseButtonDown(0) &&
            Physics.Raycast(orbit.ScreenPointToRay(Input.mousePosition),out RaycastHit hit,600f,1<<28,QueryTriggerInteraction.Ignore))
        {
            for (int n=0;n<leaves.Length;n++)
                if (hit.transform.IsChildOf(leaves[n]))
                {
                    requested[n/2]=!requested[n/2];
                    break;
                }
        }
        Move(Vector3.zero, 0, Mathf.Min(Time.deltaTime,.055f), false);
    }

    // Check the next swing arc, not just the doorway. Leave room for the capsule
    // and both handles even if the player stops or steps back into the sweep.
    bool Clear(int n, Vector3 point, float next)
    {
        Vector3 p=point-leaves[n].localPosition;
        if (p.x*p.x+p.z*p.z>1.46f*1.46f || p.y< -1.7f || p.y>3.06f) return true;
        Vector3 v=Quaternion.Euler(0,-next*Sign(n)*MaxAngle,0)*p;
        float x=(n%2==0?v.x:-v.x);
        // Endpoints of the two leaves have slightly different offsets at outer jambs.
        float span=Mathf.Abs((n/2%3-1)*2f-leaves[n].localPosition.x)-.006f;
        float d=x-Mathf.Clamp(x,-.017f,span);
        float grip=x-(span-.096f);
        float off=Mathf.Abs(v.z)-.094f;
        return d*d+v.z*v.z>.308f*.308f && grip*grip+off*off>.294f*.294f;
    }

    // The walker supplies the same time step as CharacterController.Move.
    public void Approach(Vector3 hallPosition, float pace, float dt)
    {
        Move(hallPosition,pace,dt,true);
    }
    void Move(Vector3 p, float pace, float dt, bool walking)
    {
        bool moved=false;
        for (int i=0;i<6;i++)
        {
            int left=2*i;
            bool open=requested[i];
            if (walking)
            {
                float side=Mathf.Abs(p.x-((i%3-1)*2f));
                float dist=Mathf.Abs(p.z-leaves[left].localPosition.z);
                float reach=Mathf.Clamp(1.4f+.48f*pace,2.35f,4.95f);
                bool level=p.y>=5.05f && p.y<8.92f;
                bool near=level && side<1.075f && dist<reach;
                bool inside=level && side<1.39f && dist<1.48f;
                if (near || (inside && progress[i]>0)) linger[i]=.8f;
                else linger[i]=Mathf.Max(0,linger[i]-dt);
                open |= linger[i]>0;
            }
            float step=Mathf.MoveTowards(progress[i],open?1:0,dt/(open ? .43f : .91f));
            if (step==progress[i]) continue;
            float next=Mathf.SmoothStep(0,1,step);
            if (walking && (!Clear(left,p,next)||!Clear(left+1,p,next))) continue;
            progress[i]=step;
            for(int n=left;n<=left+1;n++)
                leaves[n].localRotation=Quaternion.Euler(0,Sign(n)*MaxAngle*next,0);
            moved=true;
        }
        if (moved) Physics.SyncTransforms();
    }
}
