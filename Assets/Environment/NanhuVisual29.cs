using UnityEngine;
using UnityEngine.Rendering;
using UnityEngine.SceneManagement;
using System.Collections.Generic;

// Attach only to the two reviewed cameras. All replacements are scene-local.
[DefaultExecutionOrder(250)]
public sealed partial class NanhuVisual29:MonoBehaviour{
 [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
 static void Register(){SceneManager.sceneLoaded-=Loaded;SceneManager.sceneLoaded+=Loaded;}
 static void Loaded(Scene s,LoadSceneMode mode){
  Camera c=null;
  if(s.name=="NanhuMain")c=GameObject.Find("Campus")?.GetComponent<Camera>();
  if(s.name=="NanhuWalk")c=FindFirstObjectByType<NanhuWalk>()?.eye;
  if(c&&!c.GetComponent<NanhuVisual29>())c.gameObject.AddComponent<NanhuVisual29>();
 }
 public int Weather{get;private set;}
 public string Label=>Weather==0?"晴天":Weather==1?"黄昏":"雨夜";
 Camera cam,mirror;
 Transform lib;
 Light sun;
 Material grade,sky;
 ReflectionProbe probe,westProbe,eastProbe;
 ReflectionProbe SideProbe(float x){
  var r=Child("Side court reflection",new Vector3(x,9,-3)).AddComponent<ReflectionProbe>();
  r.size=Vector3.one;r.resolution=256;r.mode=ReflectionProbeMode.Realtime;
  r.refreshMode=ReflectionProbeRefreshMode.ViaScripting;r.timeSlicingMode=ReflectionProbeTimeSlicingMode.NoTimeSlicing;
  r.farClipPlane=250;r.nearClipPlane=.4f;return r;
 }
 void LateUpdate(){
  if(westProbe&&westProbe.texture&&eastProbe.texture){
   Shader.SetGlobalTexture("_WestCourt",westProbe.texture);
   Shader.SetGlobalTexture("_EastCourt",eastProbe.texture);
   Shader.SetGlobalFloat("_SideBound",1);
  }
 }
 RenderTexture water;
 NanhuWalk walk;
 readonly List<Material> owned=new List<Material>();
 readonly List<Light> bulbs=new List<Light>();
 readonly List<Mesh> meshes=new List<Mesh>();
 readonly Dictionary<string,Material> finishes=new Dictionary<string,Material>();
 static Texture Tex(string n)=>Resources.Load<Texture>("NH29/"+n);
 Material Make(string key){
  var m=new Material(Resources.Load<Shader>("NH29/"+key));owned.Add(m);return m;
 }
 Material Finish(string hex,int kind=0){
  var key=kind+hex;
  if(finishes.TryGetValue(key,out var m))return m;
  m=Make("Fabric");ColorUtility.TryParseHtmlString("#"+hex,out Color c);m.color=c;m.SetFloat("_Kind",kind);
  string file=kind==1?"granite_tile_04":"grey_plaster_02";
  m.SetTexture("_Grain",Tex(file+"_diff_1k"));m.SetTexture("_NormalTex",Tex(file+"_nor_gl_1k"));m.SetTexture("_Rough",Tex(file+"_rough_1k"));
  finishes.Add(key,m);return m;
 }
 Material Glass(int zone){
  var key="glass"+zone;
  if(finishes.TryGetValue(key,out var m))return m;
  m=Make("Glazing");m.SetFloat("_Portal",zone==1?1:0);m.SetFloat("_Door",zone==2?1:0);
  m.SetFloat("_ScreenType",zone>=3?zone-2:0);m.renderQueue=zone>=3?3010-zone:3000+zone;finishes.Add(key,m);return m;
 }
 void Start(){
  cam=GetComponent<Camera>();lib=GameObject.Find("Library V4").transform;
  walk=FindFirstObjectByType<NanhuWalk>();sun=GameObject.Find("Sun").GetComponent<Light>();
  cam.depthTextureMode|=DepthTextureMode.Depth;cam.allowMSAA=true;cam.clearFlags=CameraClearFlags.Skybox;
  grade=Make("Finish");grade.SetTexture("_Pavers",Tex("granite_tile_04_diff_1k"));sky=Make("Sky");sky.SetTexture("_Clouds",Tex("kloofendal_48d_partly_cloudy_puresky_1k"));
  RenderSettings.skybox=sky;
  Shader.SetGlobalMatrix("_NHLocal",lib.worldToLocalMatrix);
  foreach(var r in lib.parent.GetComponentsInChildren<MeshRenderer>()){
   if(!r.enabled||!r.sharedMaterial)continue;
   string g=r.transform.parent.name,k=r.sharedMaterial.name;
   if(g=="09 Patterned baffles"){
    if(r.name=="Fabric")r.sharedMaterial=Glass(3);
    else if(r.name=="Mint")r.sharedMaterial=Finish("a1b7ad",5);
   }
   if(g=="6F Skylight"&&r.name=="Diffuser")r.sharedMaterial=Glass(4);
   if(g=="07 Shelves and ceiling lights"){
    if(r.name=="Frame")r.sharedMaterial=Finish("444846",2);
    if(r.name=="Oak")r.sharedMaterial=Finish("b38b61",4);
    if(r.name=="Stone")r.sharedMaterial=Finish("657570",5);
    if(r.name=="Light"){var m=r.material;m.EnableKeyword("_EMISSION");m.SetColor("_EmissionColor",new Color(1.5f,1.38f,1.22f));}
   }
   if((g=="Terrace beds"||g=="Entry stair")&&r.name=="Lawn")r.sharedMaterial=SiteSurface("grass_ground",1);
   if(g=="04 Core stairs"&&r.name=="Ivory")r.sharedMaterial=Finish("e1ded3");
   if(g=="Upper open court"||g=="01 Terrace ring"||g=="02 Slabs and galleries"||g=="North portal"||g=="East returns"||g=="West returns"||g=="South relief"||g=="North fins"){
    if(r.name=="Frame")r.sharedMaterial=Finish("45494b",2);
    if(r.name=="Ivory")r.sharedMaterial=Finish("e6e5df");
    if(r.name=="Wood")r.sharedMaterial=Finish("745343",4);
    if(r.name=="Stone")r.sharedMaterial=Finish("b9b5aa",1);
    if(r.name=="Paving")r.sharedMaterial=Finish("c3bfb7",1);
    if(r.name=="Lawn")r.sharedMaterial=Finish("647448",6);
    if(g=="Upper open court"&&r.name=="Glass")r.sharedMaterial=Glass(0);
   }
   if(k=="Nanhu24SharedGlass"){
    if(g=="South portal")r.sharedMaterial=Glass(1);
    else if(g=="South doors"||g=="North doors"||g.StartsWith("Hinge "))r.sharedMaterial=Glass(2);
    else if(g=="South relief"||g=="North fins"||g=="East returns"||g=="West returns"||g=="North portal")r.sharedMaterial=Glass(0);
   }
   if(g.StartsWith("Hinge ")){
    if(r.name=="Clear")r.sharedMaterial=Glass(2);
    else if(r.name=="Frame")r.sharedMaterial=Finish("464745",2);
    else if(r.name=="Brass")r.sharedMaterial=Finish("bd9968",2);
   }
   if(g=="North doors"&&r.name=="Frame")r.sharedMaterial=Finish("464745",2);
   if(g=="North doors"&&r.name=="Brass")r.sharedMaterial=Finish("bd9968",2);
   if(r.name=="Continuous white envelope")r.sharedMaterial=Finish("ebeae5");
   if(k=="V28_Steel"||k=="V28_Edge"||k=="V28_Lamp"||k=="BL18_112"){
    var ms=r.sharedMaterials;ms[0]=Finish(k=="V28_Edge"?"995e45":"80503e",4);r.sharedMaterials=ms;
   }
   if(k=="V28_Rim")r.sharedMaterials=new[]{Finish("dad6cf",2),Finish("b6b3ac",2)};
   if(k=="V28_Plinth"||k=="V28_Base")r.sharedMaterial=Finish(k=="V28_Plinth"?"c9c5bc":"817e78",1);
   if(k=="V28_Local13"||g=="Approach"&&r.name=="Stone"||g=="Entry stair"&&r.name=="Stone")r.sharedMaterial=Finish("b5ada2",1);
   var mf=r.GetComponent<MeshFilter>();
   string mesh=mf&&mf.sharedMesh?mf.sharedMesh.name:"";
   if(mesh=="NH32_65"||mesh=="NH32_113"||g=="South portal"&&r.name=="Cap")r.sharedMaterial=Finish(mesh=="NH32_113"?"ab7053":"82503d",4);
   if(mesh=="NH32_64"||mesh=="NH32_30"||mesh.StartsWith("NH32_68"))r.sharedMaterial=Finish("464745",2);
   if(mesh.StartsWith("NH32_70"))r.sharedMaterial=Finish("bd9968",2);
   if(mesh=="NH32_71")r.sharedMaterial=Finish("585756",2);
   if(g=="Approach"&&r.name=="Shade")r.sharedMaterial=Finish("afa99c",1);
   if(mesh=="NH32_73"&&g!="Approach")r.sharedMaterial=Finish("55585a",5);
   if(mesh=="NH32_13")r.sharedMaterial=Finish("b8b5af",1);
   if(g=="02 Slabs and galleries"&&r.name=="Brass")r.sharedMaterial=Finish("99978e",2);
   if(k=="BL27C_24")r.sharedMaterial=Finish("ddcaae",3);
  }
  if(walk){QualitySettings.shadowDistance=102;QualitySettings.shadowCascades=4;QualitySettings.shadowResolution=ShadowResolution.VeryHigh;}
  var apron=Garden();Plant();
  // Locally surface the white site boundary below GIS lawns and paths.
  var path=Child("Library perimeter paving",new Vector3(0,-.555f,-10));
  path.AddComponent<MeshFilter>().sharedMesh=apron.GetComponent<MeshFilter>().sharedMesh;
  path.transform.localScale=new Vector3(183,.034f,159);
  path.AddComponent<MeshRenderer>().sharedMaterial=Finish("a49e93",1);
  var verge=Child("Street verge",new Vector3(0,-.584f,-9));
  verge.AddComponent<MeshFilter>().sharedMesh=apron.GetComponent<MeshFilter>().sharedMesh;
  verge.transform.localScale=new Vector3(226,.018f,193);
  verge.AddComponent<MeshRenderer>().sharedMaterial=Finish("839062",6);
  // Follow source plaza polygons; keep the gaps around landscape islands.
  foreach(var mf in FindObjectsByType<MeshFilter>(FindObjectsSortMode.None)){
   if(!mf.transform.parent||mf.transform.parent.name!="Plazas"||!mf.sharedMesh||!mf.sharedMesh.isReadable)continue;
   var v=mf.sharedMesh.vertices;var idx=mf.sharedMesh.triangles;
   var map=lib.worldToLocalMatrix*mf.transform.localToWorldMatrix;
   var pts=new List<Vector3>();var faces=new List<int>();
   for(int j=0;j<idx.Length;j+=3){
    var a=map.MultiplyPoint3x4(v[idx[j]]);var b=map.MultiplyPoint3x4(v[idx[j+1]]);var c=map.MultiplyPoint3x4(v[idx[j+2]]);
    var center=(a+b+c)/3;
    if(Mathf.Abs(center.x)>83||center.z<48||center.z>150)continue;
    foreach(var pt in new[]{a,b,c}){faces.Add(pts.Count);pts.Add(pt+Vector3.up*.018f);}
   }
   if(pts.Count==0)continue;
   var north=Child("North plaza finish",Vector3.zero);
   var paving=new Mesh{name="North plaza surface"};paving.SetVertices(pts);paving.SetTriangles(faces,0);paving.RecalculateNormals();meshes.Add(paving);
   north.AddComponent<MeshFilter>().sharedMesh=paving;
   north.AddComponent<MeshRenderer>().sharedMaterial=Finish("aba79e",1);
  }
  foreach(var lawn in FindObjectsByType<MeshRenderer>(FindObjectsSortMode.None)){
   if(!lawn.transform.parent)continue;
   var group=lawn.transform.parent.name;
   if(group=="Roads")lawn.sharedMaterial=SiteSurface("asphalt_04",0);
   if(group=="Paths"&&Mathf.Abs(lib.InverseTransformPoint(lawn.bounds.center).x)<10)lawn.sharedMaterial=SiteSurface("pavement_03",2);
   if(group=="Boundary")lawn.sharedMaterial=Finish("8a906e",6);
   if(group.StartsWith("NH-W")&&(lawn.name=="Sand"||lawn.name=="Chalk"||lawn.name=="Stone")&&lawn.bounds.size.y>8)
    lawn.sharedMaterial=Finish(lawn.name=="Chalk"?"cecac0":lawn.name=="Sand"?"b4a28d":"a9a8a0");
   if(group=="Estimated")lawn.sharedMaterial=Finish("bcb7ab",7);
   if(group=="Green"&&lawn.name=="Green4")lawn.sharedMaterial=SiteSurface("grass_ground",1);
   if(group!="Green")continue;
   var q=lib.InverseTransformPoint(lawn.bounds.center);
   if(Mathf.Abs(q.x)<75&&Mathf.Abs(q.z)<63)lawn.sharedMaterial=SiteSurface("grass_ground",1);
  }
  for(int i=-1;i<=1;i++){
   var l=Child("Lobby spill",new Vector3(i*6,9.35f,-25.2f)).AddComponent<Light>();
   l.range=11;l.color=new Color(1,.73f,.45f);bulbs.Add(l);
  }
  probe=Child("South court reflection",new Vector3(0,9,-44)).AddComponent<ReflectionProbe>();
  probe.size=new Vector3(115,92,112);probe.resolution=512;probe.mode=ReflectionProbeMode.Realtime;
  probe.refreshMode=ReflectionProbeRefreshMode.ViaScripting;probe.timeSlicingMode=ReflectionProbeTimeSlicingMode.NoTimeSlicing;
  probe.farClipPlane=350;probe.boxProjection=true;
  water=new RenderTexture(640,360,16,RenderTextureFormat.ARGB32){useMipMap=true,autoGenerateMips=true};water.Create();
  mirror=Child("Rain reflection",Vector3.zero).AddComponent<Camera>();mirror.enabled=false;
  westProbe=SideProbe(-43);eastProbe=SideProbe(43);SetWeather(0);
 }
 GameObject Child(string name,Vector3 p){
  var o=new GameObject(name);o.transform.SetParent(lib,false);o.transform.localPosition=p;return o;
 }
 public void SetWeather(int index){
  Weather=index%3;bool rain=Weather==2,day=Weather==0;
  Shader.SetGlobalFloat("_NHNight",day?0:rain?1:.65f);Shader.SetGlobalFloat("_NHWet",rain?1:0);
  sun.transform.rotation=lib.rotation*Quaternion.Euler(day?36:rain?43:12,day?31:rain?-20:61,0);
  sun.color=day?new Color(1,.947f,.86f):rain?new Color(.49f,.64f,.91f):new Color(1,.58f,.31f);
  sun.intensity=day?.81f:rain?.2f:.78f;sun.shadows=LightShadows.Soft;sun.shadowBias=.028f;sun.shadowNormalBias=.145f;sun.shadowStrength=rain?.35f:.85f;
  RenderSettings.ambientMode=AmbientMode.Trilight;
  RenderSettings.ambientSkyColor=day?new Color(.65f,.72f,.82f):rain?new Color(.214f,.287f,.39f):new Color(.51f,.48f,.59f);
  RenderSettings.ambientEquatorColor=day?new Color(.506f,.518f,.536f):rain?new Color(.137f,.18f,.26f):new Color(.4f,.31f,.32f);
  RenderSettings.ambientGroundColor=day?new Color(.38f,.355f,.33f):rain?new Color(.055f,.08f,.12f):new Color(.23f,.164f,.14f);
  RenderSettings.fog=true;RenderSettings.fogMode=FogMode.ExponentialSquared;
  RenderSettings.fogColor=day?new Color(.81f,.858f,.915f):rain?new Color(.14f,.219f,.318f):new Color(.94f,.55f,.34f);
  RenderSettings.fogDensity=day?.00265f:rain?.0047f:.0023f;
  foreach(var l in bulbs)l.intensity=day?.23f:1.5f;
  if(walk)foreach(var l in walk.lamps)l.intensity=day?.26f:1.06f;
  Shader.SetGlobalFloat("_NHReflect",0);probe.RenderProbe();Shader.SetGlobalFloat("_SideBound",0);westProbe.RenderProbe();eastProbe.RenderProbe();
 }
 void Update(){if(Input.GetKeyDown(KeyCode.L))SetWeather(Weather+1);}
 void OnPreCull(){
  if(!lib)return;
  Vector3 p=lib.InverseTransformPoint(transform.position);
  Shader.SetGlobalMatrix("_NHInverse",(GL.GetGPUProjectionMatrix(cam.projectionMatrix,false)*cam.worldToCameraMatrix).inverse);
  Shader.SetGlobalFloat("_NHOutside",Mathf.Abs(p.x)<38&&p.z> -36.5f&&p.z<33&&p.y<54?0:1);
  Shader.SetGlobalFloat("_NHReflect",0);
  if(Weather!=2||p.z> -48||p.y<.2f||p.y>50)return;
  mirror.CopyFrom(cam);mirror.enabled=false;mirror.targetTexture=water;mirror.depthTextureMode=DepthTextureMode.None;
  mirror.useOcclusionCulling=false;mirror.farClipPlane=220;mirror.cullingMask&=~(1<<2);
  Vector3 eye=transform.position;eye.y=-eye.y;
  mirror.transform.position=eye;mirror.transform.rotation=transform.rotation;
  mirror.worldToCameraMatrix=cam.worldToCameraMatrix*Matrix4x4.Scale(new Vector3(1,-1,1));
  var m=mirror.worldToCameraMatrix;Vector3 n=m.MultiplyVector(Vector3.up).normalized;
  var plane=new Vector4(n.x,n.y,n.z,-Vector3.Dot(n,m.MultiplyPoint(new Vector3(0,.035f,0))));
  mirror.ResetProjectionMatrix();mirror.projectionMatrix=mirror.CalculateObliqueMatrix(plane);mirror.cullingMatrix=mirror.projectionMatrix*mirror.worldToCameraMatrix;
  bool old=GL.invertCulling;
  try{GL.invertCulling=!old;mirror.Render();}finally{GL.invertCulling=old;}
  Shader.SetGlobalTexture("_NHMirror",water);Shader.SetGlobalFloat("_NHReflect",1);
 }
 void OnRenderImage(RenderTexture source,RenderTexture dest){
  if(!grade){Graphics.Blit(source,dest);return;}
  if(Weather==0){Graphics.Blit(source,dest,grade,1);return;}
  Vector4 center=Vector4.zero;
  if(walk&&walk.skin.enabled&&walk.skin.shadowCastingMode!=ShadowCastingMode.ShadowsOnly){
   center=walk.transform.position+Vector3.up*.82f;
   center.w=1;
  }
  grade.SetVector("_WalkCenter",center);
  var glow=RenderTexture.GetTemporary(Mathf.Max(1,source.width/6),Mathf.Max(1,source.height/6),0);
  Graphics.Blit(source,glow,grade,0);grade.SetTexture("_Halo",glow);Graphics.Blit(source,dest,grade,1);RenderTexture.ReleaseTemporary(glow);
 }
 void OnDestroy(){Shader.SetGlobalFloat("_SideBound",0);foreach(var m in owned)Destroy(m);foreach(var mesh in meshes)Destroy(mesh);if(water){water.Release();Destroy(water);}}
 GameObject Garden(){
  var o=GameObject.CreatePrimitive(PrimitiveType.Cube);o.GetComponent<Collider>().enabled=false;Destroy(o.GetComponent<Collider>());o.name="Granite apron";o.transform.SetParent(lib,false);o.transform.localPosition=new Vector3(0,-.255f,-59.9f);o.transform.localScale=new Vector3(87,.5f,16.1f);o.layer=2;
  o.GetComponent<Renderer>().sharedMaterial=Finish("a49e95",1);return o;
 }
}
