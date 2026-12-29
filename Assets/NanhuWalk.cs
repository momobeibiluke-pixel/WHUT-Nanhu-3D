using UnityEngine;
using System.Collections.Generic;
using System.IO;
public class NanhuWalk:MonoBehaviour {
 public Transform hall,model;
 public Camera eye;
 public SkinnedMeshRenderer skin;
 public Light sun;
 public Light[] lamps;
 public CharacterController motor;
 public Transform shade;
 public Transform[] sliding;
 public Vector3[] stops;
 public float[] headings;
 const int Solid=1<<28;
 float yaw,pitch=11,zoom=3.35f,vertical,phase,blend,run,clock,door;
 Vector3 velocity;Quaternion daySun;
 bool night,first,help=true,testing;
 string path; int testFrame;
 Font font;GUIStyle label;
 Dictionary<string,Transform> bones=new Dictionary<string,Transform>();
 Dictionary<string,Quaternion> bind=new Dictionary<string,Quaternion>();
 int blink;
 bool released,walking;
 float dash,cooldown,buffer,grace,air,distance=3.35f,height;
 Vector3 burstDir;
 void Capture(bool locked){
  released=!locked;Cursor.visible=released;
  Cursor.lockState=locked?CursorLockMode.Locked:CursorLockMode.None;
 }
 void OnApplicationFocus(bool focused){if(!focused&&!testing)Capture(false);}
 void Awake(){
  foreach(var b in skin.bones){bones[b.name]=b;bind[b.name]=b.localRotation;}
  blink=skin.sharedMesh.GetBlendShapeIndex("まばたき");
  daySun=sun.transform.rotation;
  QualitySettings.shadows=ShadowQuality.All;QualitySettings.shadowDistance=52;QualitySettings.shadowResolution=ShadowResolution.High;QualitySettings.pixelLightCount=6;
  Application.targetFrameRate=90;
  font=Font.CreateDynamicFontFromOSFont(new[]{"Microsoft YaHei UI","Microsoft YaHei","SimHei"},24);
  var args=System.Environment.GetCommandLineArgs();testing=System.Array.IndexOf(args,"-walktest")>=0;
  path=Application.persistentDataPath;
  if(testing){path=Path.GetFullPath(Path.Combine(Application.dataPath,"../FreeChecks"));Directory.CreateDirectory(path);File.WriteAllText(path+"/test.txt","start\n");}

  // Extend the approach collision surface to the visible plaza.
  var approach=new GameObject("South approach collision");
  approach.transform.SetParent(hall,false);approach.layer=28;
  var paving=approach.AddComponent<BoxCollider>();
  paving.center=new Vector3(0,-.09f,-60f);paving.size=new Vector3(22,.18f,16.17f);
  foreach(var f in hall.parent.GetComponentsInChildren<MeshFilter>()){
   if(!f.sharedMesh||!f.sharedMesh.name.StartsWith("NH32_"))continue;
   string group=f.transform.parent.name;
   if(group=="South doors"||group.StartsWith("Slide ")){
    var c=f.GetComponent<MeshCollider>();if(c)c.sharedMesh=f.sharedMesh;
   }
  }
  LightMode(false);JumpTo(0);if(!testing)Capture(true);
 }
 public void GardenStop(int side){
  motor.enabled=false;transform.position=hall.TransformPoint(side*56.98f,-.035f,side*16.3f);motor.enabled=true;
  yaw=hall.eulerAngles.y+(side<0?0:180);pitch=6;vertical=0;velocity=Vector3.zero;
  transform.rotation=Quaternion.Euler(0,yaw,0);height=transform.position.y;distance=zoom;dash=cooldown=buffer=grace=air=0;
 }
 void JumpTo(int i){
  motor.enabled=false;transform.position=hall.TransformPoint(stops[i]);motor.enabled=true;
  yaw=hall.eulerAngles.y+headings[i];pitch=11;zoom=3.35f;vertical=0;velocity=Vector3.zero;
  transform.rotation=Quaternion.Euler(0,yaw,0);height=transform.position.y;distance=zoom;dash=cooldown=buffer=grace=air=0;
 }
 void LightMode(bool evening){
  night=evening;sun.transform.rotation=evening?hall.rotation*Quaternion.Euler(14,-36,0):daySun;
  sun.intensity=evening?.43f:.88f;sun.color=evening?new Color(1,.66f,.43f):new Color(1,.94f,.84f);
  RenderSettings.ambientMode=UnityEngine.Rendering.AmbientMode.Trilight;
  RenderSettings.ambientSkyColor=evening?new Color(.32f,.35f,.49f):new Color(.64f,.72f,.82f);
  RenderSettings.ambientEquatorColor=evening?new Color(.27f,.245f,.32f):new Color(.51f,.49f,.48f);
  RenderSettings.ambientGroundColor=evening?new Color(.17f,.13f,.16f):new Color(.34f,.30f,.29f);
  eye.backgroundColor=evening?new Color(.36f,.39f,.55f):new Color(.62f,.79f,.95f);
  foreach(var l in lamps)l.intensity=evening?1.05f:.28f;
 }
 void Update(){
  float dt=Mathf.Min(Time.deltaTime,.055f);clock+=dt;
  if(!testing){
   if(Input.GetKeyDown(KeyCode.Escape)){
    if(released&&!Application.isEditor){Application.Quit();return;}
    Capture(false);
   }
   if(released){
    if(Application.isFocused&&Input.GetMouseButtonDown(0))Capture(true);
    else return;
   }
   if(Input.GetKeyDown(KeyCode.LeftControl)||Input.GetKeyDown(KeyCode.RightControl))walking=!walking;
  }
  if(Input.GetKeyDown(KeyCode.H))help=!help;
  if(Input.GetKeyDown(KeyCode.F)){first=!first;skin.shadowCastingMode=first?UnityEngine.Rendering.ShadowCastingMode.ShadowsOnly:UnityEngine.Rendering.ShadowCastingMode.On;}
  if(Input.GetKeyDown(KeyCode.L)&&!eye.GetComponent<NanhuVisual29>())LightMode(!night);
  if(Input.GetKeyDown(KeyCode.F6))GardenStop(-1);
  if(Input.GetKeyDown(KeyCode.F7))GardenStop(1);
  if(Input.GetKeyDown(KeyCode.R))JumpTo(0);
  for(int i=0;i<stops.Length;i++)if(Input.GetKeyDown((KeyCode)((int)KeyCode.Alpha1+i)))JumpTo(i);
  if(!testing){
   yaw+=Input.GetAxisRaw("Mouse X")*2.05f;pitch=Mathf.Clamp(pitch-Input.GetAxisRaw("Mouse Y")*1.78f,-57,66);
  }
  yaw+=(Input.GetKey(KeyCode.E)?1:Input.GetKey(KeyCode.Q)?-1:0)*dt*105;
  zoom=Mathf.Clamp(zoom-Input.mouseScrollDelta.y*.37f,1.65f,6);
  Vector3 move=Vector3.ClampMagnitude(new Vector3(Input.GetAxisRaw("Horizontal"),0,Input.GetAxisRaw("Vertical")),1);
  bool fast=Input.GetMouseButton(1)||Input.GetKey(KeyCode.LeftShift)||Input.GetKey(KeyCode.RightShift);
  if(testing){dt=1/60f;Test(ref move,ref fast);}
  Vector3 local=hall.InverseTransformPoint(transform.position);
  bool onGardenPath=Mathf.Abs(Mathf.Abs(local.x)-56.98f)<1.13f&&Mathf.Abs(local.z+.68f)<17.79f;
  if(local.y<-.4||local.y>63||(Mathf.Abs(local.x)>44&&!onGardenPath)||local.z < -67.6f||(local.z>37 && (local.z>47 || Mathf.Abs(local.x)<22.5f || Mathf.Abs(local.x)>31.5f) && (local.z>45.2f || Mathf.Abs(local.x)>22.5f || local.y<5.9f)))JumpTo(0);
  float opening=Mathf.Abs(local.x)<3.4f&&Mathf.Abs(local.z+26.82f)<2.45f&&local.y<8 ? 1:0;
  door=Mathf.MoveTowards(door,opening,3.4f*dt);
  for(int j=0;j<sliding.Length;j++)sliding[j].localPosition=Vector3.right*(j==0?-1:1)*door*1.96f;
  Vector3 heading=Quaternion.Euler(0,yaw,0)*move;
  bool ground=motor.isGrounded;
  grace=ground?.105f:Mathf.Max(0,grace-dt);
  buffer=Mathf.Max(0,buffer-dt);
  if(testing?testFrame==95:Input.GetKeyDown(KeyCode.Space))buffer=.14f;
  if(ground&&vertical<0)vertical=-2.2f;
  if(buffer>0&&grace>0){vertical=6.35f;buffer=grace=0;}
  cooldown=Mathf.Max(0,cooldown-dt);dash=Mathf.Max(0,dash-dt);
  bool burst=testing?testFrame==158:Input.GetMouseButtonDown(1)||Input.GetKeyDown(KeyCode.LeftShift)||Input.GetKeyDown(KeyCode.RightShift);
  if(burst&&ground&&cooldown<=0){
   dash=.18f;cooldown=.52f;burstDir=heading.sqrMagnitude>.01f?heading.normalized:transform.forward;
  }
  float pace=fast?5.55f:walking?1.52f:3.24f;
  var target=dash>0?burstDir*7.75f:heading*pace;
  velocity=Vector3.MoveTowards(velocity,target,dt*(dash>0?65:ground?31:12));
  if(velocity.sqrMagnitude>.005f)transform.rotation=Quaternion.Slerp(transform.rotation,Quaternion.LookRotation(velocity),1-Mathf.Exp(-18*dt));
  vertical=Mathf.Max(-19,vertical-20*dt);
  var last=transform.position;
  var flags=motor.Move((velocity+Vector3.up*vertical)*dt);
  if((flags&CollisionFlags.Above)!=0)vertical=Mathf.Min(0,vertical);
  air=Mathf.MoveTowards(air,!motor.isGrounded&&Mathf.Abs(vertical)>2.6f?1:0,dt*9);
  if(testing&&(testFrame==92||testFrame==112||testFrame==151||testFrame==162))
   Debug.Log("FREEWALK "+testFrame+" y="+transform.position.y+" ground="+motor.isGrounded+" pace="+velocity.magnitude+" dash="+dash);
  var delta=transform.position-last;delta.y=0;
  float speed=delta.magnitude/Mathf.Max(dt,.0001f);
  run=Mathf.MoveTowards(run,Mathf.Clamp01((speed-1.8f)/1.4f),dt*6);
  blend=Mathf.MoveTowards(blend,Mathf.Clamp01(speed/.85f),dt*7);
  phase+=delta.magnitude*(5.65f-1.42f*run)*Mathf.Min(1,4.05f/Mathf.Max(speed,.01f));
  Pose();
 }
 void Rotate(string n,float x,float y=0,float z=0){
  if(!bones.TryGetValue(n,out var b))return;
  b.localRotation=bind[n];
  var q=model.rotation;
  b.rotation=q*Quaternion.Euler(x,y,z)*Quaternion.Inverse(q)*b.rotation;
 }
 void OnControllerColliderHit(ControllerColliderHit hit){
  if(testing&&testFrame%30==0&&Mathf.Abs(hit.normal.y)<.35f)File.AppendAllText(path+"/test.txt",hit.transform.parent.name+" / "+hit.collider.name+" "+hall.InverseTransformPoint(hit.point)+"\n");
 }
 void Pose(){
  float step=Mathf.Sin(phase)*blend*(1-air);
  float bob=(1-Mathf.Cos(2*phase))*.013f*blend;
  model.localPosition=Vector3.up*(.008f+bob);
  Rotate("上半身",2*blend+6*run+Mathf.Sin(clock*2)*.8f,step*5);
  Rotate("頭",-1.3f*blend-4*run,-3*step,Mathf.Sin(clock*1.6f)*1.3f);
  for(int i=0;i<2;i++){
   int k=i==0?1:-1;string side=i==0?".R":".L";
   float lift=Mathf.Max(0,k*Mathf.Cos(phase))*blend;
   float thigh=-step*k*(28+run*12)-lift*(11+run*13);
   float knee=lift*(37+run*29)+Mathf.Max(0,-step*k)*9;
   thigh=Mathf.Lerp(thigh,k>0?-44:12,air);knee=Mathf.Lerp(knee,k>0?60:38,air);
   foreach(var s in new[]{side,"D"+side}){
    Rotate("足"+s,thigh);Rotate("ひざ"+s,knee);Rotate("足首"+s,-.83f*(thigh+knee));
    Rotate("腕"+s,step*k*(19+run*10),0,-k*(32-run*4+air*28));Rotate("ひじ"+s,-9-32*run);
   }
  }
  if(blink>=0)skin.SetBlendShapeWeight(blink,100*Mathf.Clamp01(1-Mathf.Abs(clock%3.65f-3.48f)*12));
 }
 void LateUpdate(){
  if(shade){
   bool ground=Physics.Raycast(transform.position+Vector3.up*.22f,Vector3.down,out var floor,.56f,Solid);
   shade.gameObject.SetActive(ground);
   if(ground)shade.position=floor.point+Vector3.up*.009f;
  }
  float dt=Mathf.Min(Time.deltaTime,.055f);
  height=Mathf.Lerp(height,transform.position.y,1-Mathf.Exp(-dt*(motor.isGrounded?16:10)));
  Vector3 pivot=transform.position+Vector3.up*(first?1.65f:1.19f+Mathf.Clamp(height-transform.position.y,-.32f,.32f));
  var rotation=Quaternion.Euler(pitch,yaw,0);var dir=rotation*Vector3.back;
  float d=first?0:zoom;
  if(d>0&&Physics.SphereCast(pivot,.14f,dir,out var hit,d,Solid,QueryTriggerInteraction.Ignore))d=Mathf.Max(.05f,hit.distance-.07f);
  distance=d<distance?d:Mathf.Lerp(distance,d,1-Mathf.Exp(-dt*10));
  d=distance;
  eye.transform.SetPositionAndRotation(pivot+dir*d,rotation);
  skin.shadowCastingMode=first||d<.58f?UnityEngine.Rendering.ShadowCastingMode.ShadowsOnly:UnityEngine.Rendering.ShadowCastingMode.On;
 }
 void OnGUI(){
  if(!help&&!released)return;
  if(label==null)label=new GUIStyle(GUI.skin.label){font=font,fontSize=16,alignment=TextAnchor.MiddleLeft};
  GUI.matrix=Matrix4x4.Scale(Vector3.one*Mathf.Clamp(Screen.width/1350f,.65f,1.65f));
  GUI.color=new Color(.035f,.07f,.115f,.8f);GUI.DrawTexture(new Rect(20,20,540,104),Texture2D.whiteTexture);
  GUI.color=new Color(.99f,.86f,.65f);GUI.Label(new Rect(36,25,504,26),"南湖图书馆   /   "+(eye.TryGetComponent<NanhuVisual29>(out var visual)?visual.Label:(night?"暮色":"日光"))+"      1 门厅   2 中庭   3 阅览区   4 南门   5 书架",label);
  GUI.color=Color.white;GUI.Label(new Rect(36,56,504,26),"WASD 移动   鼠标环视   Shift / 右键冲刺   空格跳跃   Ctrl 切换步速",label);
  GUI.Label(new Rect(36,84,518,26),released?"左键继续    再按 Esc 退出":(walking?"步行":"跑步")+"   F 视角   滚轮缩放   F6/F7 步道   L 天气   H 隐藏   Esc 鼠标",label);
 }
 void Test(ref Vector3 move,ref bool fast){
  int f=++testFrame;move=Vector3.zero;fast=false;
  if(f==16){yaw+=180;zoom=2.45f;}
  if(f==28)JumpTo(0);
  if(f>=30&&f<260){move=Vector3.forward;fast=f>155;}
  if(f==275){JumpTo(1);LightMode(true);}
  if(f==300){JumpTo(2);LightMode(false);}
  if(f==325)JumpTo(3);
  if(f>340&&f<640)move=Vector3.forward;
  if(f==12||f==22||f==96||f==259||f==289||f==314||f==338||f==468||f==520||f==632||f==662){
   File.AppendAllText(path+"/test.txt",f+" "+hall.InverseTransformPoint(transform.position)+" grounded "+motor.isGrounded+" door "+door+"\n");
   var rt=RenderTexture.GetTemporary(1152,648,24);
   eye.targetTexture=rt;eye.Render();RenderTexture.active=rt;
   var img=new Texture2D(1152,648,TextureFormat.RGB24,false);img.ReadPixels(new Rect(0,0,1152,648),0,0);img.Apply();
   File.WriteAllBytes(Path.Combine(path,"shot"+f+".jpg"),img.EncodeToJPG(95));Destroy(img);
   eye.targetTexture=null;RenderTexture.active=null;RenderTexture.ReleaseTemporary(rt);
  }
  if(f==644)JumpTo(4);
  if(f>680)Application.Quit();
 }
}
