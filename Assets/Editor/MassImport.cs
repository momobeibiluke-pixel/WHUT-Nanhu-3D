using UnityEngine;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine.SceneManagement;
using System.Collections.Generic;
using System.IO;
public static class MassImport {
 [System.Serializable] public class Row {public string key,label,group;public float x,z;public float[] v;}
 [System.Serializable] public class Data {public Row[] rows;}
 const string dest="Assets/Scenes/NanhuWhite.unity";
 [InitializeOnLoadMethod] static void Check(){EditorApplication.delayCall+=()=>{if(!File.Exists(dest)&&File.Exists("Assets/Data/MassData.json")&&!EditorApplication.isPlaying)Build();};}
 [MenuItem("Nanhu/Create white model")]
 public static void Build(){
 if(File.Exists(dest))return;
 var scene=EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Additive);
 SceneManager.SetActiveScene(scene);
 var data=JsonUtility.FromJson<Data>(File.ReadAllText("Assets/Data/MassData.json"));
 var groups=new Dictionary<string,Transform>();
 Transform Group(string g){if(!groups.ContainsKey(g))groups[g]=new GameObject(g).transform;return groups[g];}
 if(!AssetDatabase.IsValidFolder("Assets/Campus/White"))AssetDatabase.CreateFolder("Assets/Campus","White");
 var mats=new Dictionary<string,Material>();
 Material Mat(string k,string hex){
 if(!mats.ContainsKey(k)){
 string path="Assets/Campus/White/"+k+".mat";
 var m=AssetDatabase.LoadAssetAtPath<Material>(path);
 if(!m){m=new Material(Shader.Find("Standard"));AssetDatabase.CreateAsset(m,path);}
 ColorUtility.TryParseHtmlString("#"+hex,out var col);m.color=col;m.SetFloat("_Glossiness",0);EditorUtility.SetDirty(m);mats[k]=m;}
 return mats[k];}
 AssetDatabase.StartAssetEditing();
 try{
 foreach(var r in data.rows){
 string k=r.group;
 string hex=k switch {"Boundary"=>"ABB8BB","Water"=>"5491AA","Green"=>"86A89A","Sports"=>"A4BAB4","Plazas"=>"D5D9D7","Pending"=>"EAA453","Podium"=>"EAA453",_=>"FAFAF7"};
 float y=k switch {"Boundary"=>-.6f,"Green"=>-.5f,"Sports"=>-.4f,"Water"=>-.3f,"Plazas"=>-.2f,_=>0};
 var go=new GameObject(r.label);go.transform.SetParent(Group(k));go.transform.position=new Vector3(r.x,y,r.z);
 var vs=new Vector3[r.v.Length/3];var idx=new int[vs.Length];
 for(int i=0;i<vs.Length;i++){vs[i]=new Vector3(r.v[3*i],r.v[3*i+1],r.v[3*i+2]);idx[i]=i;}
 var mesh=new Mesh{name=r.key};mesh.vertices=vs;mesh.triangles=idx;mesh.RecalculateNormals();mesh.RecalculateBounds();
 AssetDatabase.CreateAsset(mesh,"Assets/Campus/White/"+r.key+".asset");
 go.AddComponent<MeshFilter>().sharedMesh=mesh;go.AddComponent<MeshRenderer>().sharedMaterial=Mat(k,hex);
 if(k=="Reported"||k=="Estimated")go.AddComponent<MeshCollider>().sharedMesh=mesh;
 }
 }finally{AssetDatabase.StopAssetEditing();}
 foreach(var r in JsonUtility.FromJson<SurveyCheck.Data>(File.ReadAllText("Assets/Data/Survey.json")).rows){
 if(r.layer!="Roads"&&r.layer!="Paths"&&r.layer!="Boundary")continue;
 var go=new GameObject(r.label);go.transform.SetParent(Group(r.layer+" lines"));var line=go.AddComponent<LineRenderer>();
 line.sharedMaterial=Mat(r.layer+"Stroke",r.layer=="Roads"?"647785":"F1EDE1");line.alignment=LineAlignment.TransformZ;
 go.transform.rotation=Quaternion.Euler(90,0,0);line.widthMultiplier=r.layer=="Roads"?3:1.4f;line.positionCount=r.xy.Length/2;
 for(int j=0;j<line.positionCount;j++)line.SetPosition(j,new Vector3(r.xy[2*j],-.1f,r.xy[2*j+1]));
 }
 var sun=new GameObject("Sun").AddComponent<Light>();sun.type=LightType.Directional;sun.intensity=1.1f;sun.shadows=LightShadows.Soft;sun.transform.rotation=Quaternion.Euler(40,-35,0);
 RenderSettings.ambientMode=UnityEngine.Rendering.AmbientMode.Flat;RenderSettings.ambientLight=new Color(.68f,.72f,.8f);
 var cam=new GameObject("Campus").AddComponent<Camera>();cam.orthographic=true;cam.orthographicSize=755;cam.farClipPlane=4000;cam.transform.rotation=Quaternion.Euler(50,-16,0);cam.transform.position=-cam.transform.forward*1750;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.16f,.22f,.27f);
 AssetDatabase.SaveAssets();
 if(!EditorSceneManager.SaveScene(scene,dest))throw new System.Exception("Save failed");
 Debug.Log("NANHU SAVED "+groups["Estimated"].childCount+" estimated, "+groups["Pending"].childCount+" pending");
 var old=SceneManager.GetSceneByPath("Assets/Scenes/NanhuSurvey.unity");if(old.IsValid()&&!old.isDirty)EditorSceneManager.CloseScene(old,true);
 if(SceneView.lastActiveSceneView)SceneView.lastActiveSceneView.LookAt(Vector3.zero,cam.transform.rotation,825,true,true);
 var rt=RenderTexture.GetTemporary(2200,2000,24);var prev=RenderTexture.active;float sd=QualitySettings.shadowDistance;
 try{QualitySettings.shadowDistance=3000;cam.targetTexture=rt;cam.Render();RenderTexture.active=rt;var tex=new Texture2D(2200,2000,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,2200,2000),0,0);tex.Apply();File.WriteAllBytes("White.png",tex.EncodeToPNG());Object.DestroyImmediate(tex);}
 finally{QualitySettings.shadowDistance=sd;cam.targetTexture=null;RenderTexture.active=prev;RenderTexture.ReleaseTemporary(rt);}
 }
}
