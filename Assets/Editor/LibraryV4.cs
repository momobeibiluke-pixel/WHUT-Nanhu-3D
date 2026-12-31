using UnityEngine;
using UnityEditor;
using UnityEngine.SceneManagement;
using UnityEditor.SceneManagement;
using System.IO;
using System.Collections.Generic;
using System.Text;
public static class LibraryV4{
 const string path="Assets/NanhuLibrary.unity";
 static Vector3 center=new Vector3(44.43f,0,92.47f);
 static Quaternion axis=Quaternion.Euler(0,13.5f,0);
 static Dictionary<string,string> palette=new Dictionary<string,string>{
 {"Stone","C1C4C1"},{"Core","657681"},{"Glass","40596C"},{"Frame","253641"},{"Wood","824B37"},{"Ivory","ECEBE6"},{"Shade","222F36"},{"Cap","BD8460"},{"Copper","A26546"},{"Sky","89B1B7"},{"Lawn","6A885C"},{"Leaves","467058"},{"Sage","729161"},{"Paving","DEDBD1"}};
 [InitializeOnLoadMethod]static void Init(){EditorApplication.delayCall+=()=>{if(!File.Exists(path)&&!EditorApplication.isPlaying)Build();};}
 [MenuItem("Nanhu/Library/Build")]
 static void Build(){
 var old=SceneManager.GetActiveScene();
 if(old.path!="Assets/NanhuCampus.unity"||old.isDirty||File.Exists(path))return;
 if(!AssetDatabase.CopyAsset(old.path,path))return;
 var sc=EditorSceneManager.OpenScene(path);
 var root=GameObject.Find("Reported").transform.GetChild(0);
 foreach(Transform t in root)t.gameObject.SetActive(t.name=="Terraces");
 var anchor=new GameObject("Library V4").transform;anchor.SetParent(root);anchor.position=center;anchor.rotation=axis;
 var mats=new Dictionary<string,Material>();var groups=new Dictionary<string,Transform>();
 if(!AssetDatabase.IsValidFolder("Assets/Library/Structure"))AssetDatabase.CreateFolder("Assets/Library","Structure");
 foreach(var pair in palette){
 var m=new Material(Shader.Find("Standard"));ColorUtility.TryParseHtmlString("#"+pair.Value,out var c);m.color=c;
 m.SetFloat("_Glossiness",pair.Key=="Glass"?.4f:.1f);
 AssetDatabase.CreateAsset(m,"Assets/Library/Structure/"+pair.Key+".mat");mats[pair.Key]=m;}
 int n=0,tris=0;
 using(var r=new BinaryReader(File.OpenRead("Assets/Data/Library.bytes"))){
 while(r.BaseStream.Position<r.BaseStream.Length){
 int size=r.ReadInt32(),len=r.ReadInt32();string[] keys=Encoding.UTF8.GetString(r.ReadBytes(size)).Split('/');
 string g=keys[0],mat=keys[1];if(!groups.ContainsKey(g)){groups[g]=new GameObject(g).transform;groups[g].SetParent(anchor,false);}
 var go=new GameObject(mat);go.transform.SetParent(groups[g],false);
 var v=new Vector3[len/3];var ids=new int[v.Length];tris+=len/9;
 for(int i=0;i<v.Length;i++){v[i]=new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle());ids[i]=i;}
 var me=new Mesh{name=g+"-"+mat};me.vertices=v;me.triangles=ids;me.RecalculateNormals();me.RecalculateBounds();
 AssetDatabase.CreateAsset(me,"Assets/Library/Structure/"+(n++)+"-"+me.name+".asset");
 go.AddComponent<MeshFilter>().sharedMesh=me;go.AddComponent<MeshRenderer>().sharedMaterial=mats[mat];}}
 var cam=GameObject.Find("Campus").GetComponent<Camera>();cam.fieldOfView=39;
 Set(cam,0,0,25,10,7,146);
 var sun=GameObject.Find("Sun").transform;sun.rotation=Quaternion.Euler(42,-27,0);
 EditorSceneManager.MarkSceneDirty(sc);EditorSceneManager.SaveScene(sc);AssetDatabase.SaveAssets();
 Debug.Log("V4 Library saved meshes="+n+" tris="+tris+" groups="+groups.Count);
 South();EditorApplication.delayCall+=Views;
 }
 static void Set(Camera cam,float x,float z,float y,float yaw,float pitch,float distance){
 var q=axis*Quaternion.Euler(pitch,yaw,0);cam.transform.SetPositionAndRotation(center+axis*new Vector3(x,y,z)-q*Vector3.forward*distance,q);}
 static void Look(float yaw,float pitch=10,float size=69,float h=26){
 if(SceneView.lastActiveSceneView)SceneView.lastActiveSceneView.LookAt(center+Vector3.up*h,axis*Quaternion.Euler(pitch,yaw,0),size,false,true);}
 [MenuItem("Nanhu/Library/01 South")]static void South(){Look(12);}
 [MenuItem("Nanhu/Library/02 North")]static void North(){Look(180);}
 [MenuItem("Nanhu/Library/03 East")]static void East(){Look(-90);}
 [MenuItem("Nanhu/Library/04 West")]static void West(){Look(90);}
 [MenuItem("Nanhu/Library/05 Court")]static void Court(){Look(25,64,44,43);}
 
 [InitializeOnLoadMethod]static void CheckDepth(){EditorApplication.delayCall+=()=>{if(File.Exists("LabelCheck.once")&&SceneManager.GetActiveScene().path==path){File.Move("LabelCheck.once","LabelCheck.done");Views();}};}
 [MenuItem("Nanhu/Library/Render")] static void Views(){
 if(SceneManager.GetActiveScene().path!=path)return;
 var cam=GameObject.Find("Campus").GetComponent<Camera>();var pos=cam.transform.position;var rot=cam.transform.rotation;var bg=cam.backgroundColor;
 var sun=GameObject.Find("Sun").transform;var sr=sun.rotation;float sd=QualitySettings.shadowDistance;var res=QualitySettings.shadowResolution;
 try{cam.backgroundColor=new Color(.64f,.75f,.84f);QualitySettings.shadowDistance=230;QualitySettings.shadowResolution=ShadowResolution.VeryHigh;
 void Shot(string name,float x,float z,float y,float yaw,float pitch,float d,float sy){
 sun.rotation=Quaternion.Euler(43,sy+13.5f,0);Set(cam,x,z,y,yaw,pitch,d);Draw(cam,"V4"+name);}
 Shot("South",0,0,25,0,4,145,-30);
 Shot("North",0,0,25,180,5,145,149);
 Shot("East",0,0,26,-90,5,140,-118);
 Shot("West",0,0,26,90,6,140,54);
 Shot("Corner",0,0,25,-38,14,175,-19);
 Shot("Entry",0,-34,14,0,0,43,-24);
 Shot("Roof",0,0,37,27,60,155,-38);
 Shot("Court",0,0,43,12,67,61,14);
 Debug.Log("V4 library views ready");
 }finally{cam.backgroundColor=bg;cam.transform.SetPositionAndRotation(pos,rot);sun.rotation=sr;QualitySettings.shadowDistance=sd;QualitySettings.shadowResolution=res;}
 }
 static void Draw(Camera c,string name){
 foreach(var label in GameObject.Find("Library V4").GetComponentsInChildren<GateLetters>())label.Bind();var rt=RenderTexture.GetTemporary(2800,2200,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,4);var prev=RenderTexture.active;
 try{c.targetTexture=rt;c.Render();RenderTexture.active=rt;var t=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);t.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);t.Apply();File.WriteAllBytes(name+".png",t.EncodeToPNG());Object.DestroyImmediate(t);}
 finally{c.targetTexture=null;RenderTexture.active=prev;RenderTexture.ReleaseTemporary(rt);}
 }
}


