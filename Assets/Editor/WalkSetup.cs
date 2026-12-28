using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;
using System.IO;
using System.Linq;
using System.Collections.Generic;
public static class WalkSetup {
 const string scene="Assets/NanhuWalk.unity";
 const string folder="Assets/WalkData/";
 [InitializeOnLoadMethod] static void Init(){EditorApplication.delayCall+=Run;}
 static void Run(){
  if(!File.Exists("Walk/request")||EditorApplication.isPlaying)return;
  var s=SceneManager.GetActiveScene();if(s.isDirty||!(s.name=="NanhuBlender27"||s.path==scene))return;
  var cmd=File.ReadAllText("Walk/request").Trim();File.Delete("Walk/request");
  try{
   if(cmd=="setup"){
    if(s.path!=scene){if(File.Exists(scene))throw new System.Exception("existing scene");EditorSceneManager.SaveScene(s,scene,true);s=EditorSceneManager.OpenScene(scene);}
    if(!AssetDatabase.IsValidFolder("Assets/WalkData"))AssetDatabase.CreateFolder("Assets","WalkData");
    Setup();EditorSceneManager.MarkSceneDirty(s);EditorSceneManager.SaveScene(s);AssetDatabase.SaveAssets();
   }
   if(cmd=="build"){
    var w=Object.FindFirstObjectByType<NanhuWalk>();
    foreach(var f in w.hall.parent.GetComponentsInChildren<MeshCollider>()){
     var renderer=f.GetComponent<MeshRenderer>();
     if(renderer&&!renderer.enabled&&f.transform.parent.name=="South doors")Object.DestroyImmediate(f);
    }
    if(!w.shade){
     w.shade=GameObject.CreatePrimitive(PrimitiveType.Quad).transform;
     w.shade.name="Contact shadow";Object.DestroyImmediate(w.shade.GetComponent<Collider>());
     var mr=w.shade.GetComponent<MeshRenderer>();mr.shadowCastingMode=UnityEngine.Rendering.ShadowCastingMode.Off;
     var mat=new Material(Shader.Find("Nanhu/Footfall"));AssetDatabase.CreateAsset(mat,folder+"Footfall.mat");mr.sharedMaterial=mat;
     w.shade.localScale=new Vector3(1.04f,.74f,1);w.shade.rotation=Quaternion.Euler(90,0,0);
    }
    w.stops=new[]{new Vector3(0,6.09f,-21.5f),new Vector3(-11,6.06f,-16.6f),new Vector3(0,1.57f,-9.7f),new Vector3(0,6.09f,-32),new Vector3(-10.5f,6.06f,-23.3f)};
    w.headings=new[]{0f,52f,10f,0f,0f};
    EditorSceneManager.MarkSceneDirty(s);EditorSceneManager.SaveScene(s);
   }
   if(cmd=="build"||cmd=="setup")EditorApplication.delayCall+=Build;
  }catch(System.Exception e){File.AppendAllText("Walk/status",e.ToString());Debug.LogException(e);}
 }
 static void Build(){
  File.AppendAllText("Walk/status","Building\n");
  var r=BuildPipeline.BuildPlayer(new[]{scene},"WalkPlayer/NanhuWalk.exe",BuildTarget.StandaloneWindows64,BuildOptions.None);
  File.AppendAllText("Walk/status",r.summary.result+" "+r.summary.totalErrors+"\n");
 }
 static void Setup(){
  var t=GameObject.Find("Library V4").transform;
  var cam=GameObject.Find("Campus").GetComponent<Camera>();
  var orbit=cam.GetComponent<NanhuOrbit>();if(orbit)orbit.enabled=false;
  cam.orthographic=false;cam.ResetProjectionMatrix();cam.nearClipPlane=.045f;cam.farClipPlane=280;cam.fieldOfView=54;cam.clearFlags=CameraClearFlags.SolidColor;cam.allowHDR=true;cam.cullingMask=-1;
  var hero=new GameObject("Taffy · Library Walk");var w=hero.AddComponent<NanhuWalk>();
  w.hall=t;w.eye=cam;w.sun=GameObject.Find("Sun").GetComponent<Light>();
  w.sun.transform.rotation=t.rotation*Quaternion.Euler(42,28,0);w.sun.shadows=LightShadows.Soft;w.sun.shadowStrength=.7f;w.sun.shadowBias=.026f;w.sun.shadowNormalBias=.23f;
  var lamps=new List<Light>();
  foreach(var p in new[]{new Vector3(0,9,-21),new Vector3(-10,10,-12),new Vector3(10,10,-12),new Vector3(0,12,0),new Vector3(-13,9,11),new Vector3(13,9,11),new Vector3(0,15,-18),new Vector3(0,20,-18)}){
   var l=new GameObject("Warm gallery").AddComponent<Light>();l.transform.SetParent(t,false);l.transform.localPosition=p;l.type=LightType.Point;l.range=12;l.color=new Color(1,.76f,.55f);l.intensity=.6f;lamps.Add(l);
  }
  w.lamps=lamps.ToArray();
  var model=Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Taffy_2.0/Taffy_2.0.fbx"),hero.transform);
  model.transform.localScale=Vector3.one*1.14f;model.transform.localRotation=Quaternion.identity;
  w.skin=model.GetComponentInChildren<SkinnedMeshRenderer>();w.model=model.transform;w.skin.updateWhenOffscreen=true;
  foreach(var a in model.GetComponentsInChildren<Animator>())a.enabled=false;
  int n=0;
  w.skin.sharedMaterials=w.skin.sharedMaterials.Select(src=>{
   var m=new Material(Shader.Find("Nanhu/TaffySilk"));m.mainTexture=src.mainTexture;m.SetFloat("_Cutoff",.38f);
   AssetDatabase.CreateAsset(m,folder+"silk"+(n++)+".mat");return m;}).ToArray();
  w.sliding=new Transform[2];
  for(int j=0;j<2;j++){var a=new GameObject("Slide "+j).transform;a.SetParent(t,false);w.sliding[j]=a;}
  int count=0;
  foreach(var f in t.parent.GetComponentsInChildren<MeshFilter>()){
   var r=f.GetComponent<MeshRenderer>();if(!r||!r.enabled||!f.sharedMesh)continue;
   var g=f.transform.parent.name;
   if(g=="South doors"&&(f.name=="Clear"||f.name=="Brass"||f.name=="Frame"))Split(f,w);if(!r.enabled)continue;
   if(f.name=="Light"||g=="East openwork"||g=="West openwork"||g=="Bracket returns"||g=="Terrace planting"||g=="Slide 0"||g=="Slide 1"||f.name=="Lawn"||g=="07 Shelves and ceiling lights"&&f.name=="Shade")continue;
   if(g=="Library V4"&&!f.name.StartsWith("Ground post"))continue;
   f.gameObject.layer=28;
   var col=f.gameObject.AddComponent<MeshCollider>();col.sharedMesh=f.sharedMesh;count++;
  }
  Physics.SyncTransforms();
  w.stops=new[]{new Vector3(0,6.09f,-21.5f),new Vector3(-12,6.09f,-12),new Vector3(-9,6.09f,-22),new Vector3(0,6.09f,-32)};
  w.headings=new[]{0f,52f,11f,0f};
  using(var log=new StreamWriter("Walk/map")){
   log.WriteLine("colliders "+count);
   for(int z=26;z>=-34;z--){
    string line="";
    for(int x=-36;x<=36;x++){
     Vector3 p=t.TransformPoint(new Vector3(x,6,z));
     bool floor=Physics.Raycast(p+Vector3.up*.2f,Vector3.down,.36f,1<<28);
     bool block=Physics.CheckCapsule(p+Vector3.up*.32f,p+Vector3.up*1.39f,.24f,1<<28);
     line+=block?"#":floor?".":" ";
    }
    log.WriteLine(z.ToString().PadLeft(3)+"|"+line+"|");
   }
  }
  hero.transform.SetPositionAndRotation(t.TransformPoint(w.stops[0]),t.rotation);
  w.motor=hero.AddComponent<CharacterController>();w.motor.height=1.62f;w.motor.radius=.238f;w.motor.center=Vector3.up*.81f;w.motor.skinWidth=.025f;w.motor.minMoveDistance=0;w.motor.stepOffset=.285f;w.motor.slopeLimit=47;
  cam.transform.SetPositionAndRotation(t.TransformPoint(new Vector3(0,7.8f,-24.8f)),t.rotation*Quaternion.Euler(11,0,0));
  var sv=SceneView.lastActiveSceneView;if(sv)sv.LookAtDirect(hero.transform.position+Vector3.up,cam.transform.rotation,3);
 }
 static void Split(MeshFilter f,NanhuWalk w){
  var mesh=f.sharedMesh;var idx=mesh.triangles;var pos=mesh.vertices.Select(v=>w.hall.InverseTransformPoint(f.transform.TransformPoint(v))).ToArray();
  var groups=new[]{new List<Vector3>(),new List<Vector3>(),new List<Vector3>()};
  for(int i=0;i<idx.Length;i+=3){
   var a=pos[idx[i]];var b=pos[idx[i+1]];var c=pos[idx[i+2]];var u=(a+b+c)/3;
   int j=Mathf.Abs(u.x)<2.99f&&u.y<9.003f&&u.z< -26.5f?(u.x<-.02f?0:1):2;
   foreach(var v in new[]{a,b,c})groups[j].Add(j==2?f.transform.InverseTransformPoint(w.hall.TransformPoint(v)):v);
  }
  for(int j=0;j<3;j++){
   var v=groups[j];if(v.Count==0){if(j==2)f.GetComponent<Renderer>().enabled=false;continue;}
   var m=new Mesh();m.SetVertices(v);m.triangles=Enumerable.Range(0,v.Count).ToArray();m.RecalculateNormals();m.RecalculateBounds();AssetDatabase.CreateAsset(m,folder+f.name+j+".asset");
   if(j==2){f.sharedMesh=m;continue;}
   var part=new GameObject(f.name);part.transform.SetParent(w.sliding[j],false);part.AddComponent<MeshFilter>().sharedMesh=m;part.AddComponent<MeshRenderer>().sharedMaterial=f.GetComponent<Renderer>().sharedMaterial;
   part.layer=28;part.AddComponent<MeshCollider>().sharedMesh=m;
  }
 }
}
// rebuild walk
// rebuild walk
