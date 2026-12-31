using UnityEditor;
using UnityEngine;
using UnityEditor.SceneManagement;
using UnityEngine.SceneManagement;
using System.IO;
using System.Collections.Generic;
public static class Study {
 const string dest="Assets/NanhuStudy.unity";
 [InitializeOnLoadMethod] static void Init(){EditorApplication.delayCall+=()=>{if(!File.Exists(dest)&&!EditorApplication.isPlaying)Create();};}
 [MenuItem("Nanhu/Create study")]
 static void Create(){
 var old=SceneManager.GetActiveScene();
 if(old.path!="Assets/Scenes/NanhuWhite.unity"||old.isDirty||File.Exists(dest))return;
 if(!AssetDatabase.CopyAsset(old.path,dest))return;
 var sc=EditorSceneManager.OpenScene(dest);
 foreach(string name in new[]{"Podium","Roads lines","Paths lines"})GameObject.Find(name).SetActive(false);
 var root=GameObject.Find("Reported").transform.GetChild(0).gameObject;
 root.name="NH-R20963987 南湖图书馆 设计剖面复核";
 root.transform.position=Vector3.zero;
 root.GetComponent<MeshRenderer>().enabled=false;root.GetComponent<MeshCollider>().enabled=false;
 AssetDatabase.CreateFolder("Assets/Campus","Study");
 var mats=new Dictionary<string,Material>();var groups=new Dictionary<string,GameObject>();
 foreach(var r in JsonUtility.FromJson<MassImport.Data>(File.ReadAllText("Assets/Data/StudyData.json")).rows){
 string k=r.group;
 bool site=k=="Paths"||k=="Roads"||k=="DEM";
 if(!groups.ContainsKey(k)){
 var parent=new GameObject(k);
 if(!site)parent.transform.SetParent(root.transform);
 groups[k]=parent;
 string hex=k switch {"Glazing"=>"30475B","Lobby"=>"6D8392","Terraces"=>"CDD4C5","Roads"=>"566476","Paths"=>"F1EADC","DEM"=>"93BDA9","Cores"=>"ACB7C1",_=>"FEFEFB"};
 ColorUtility.TryParseHtmlString("#"+hex,out var c);
 var m=new Material(Shader.Find("Standard"));m.color=c;m.SetFloat("_Glossiness",.05f);
 AssetDatabase.CreateAsset(m,"Assets/Campus/Study/"+k+".mat");mats[k]=m;}
 var go=new GameObject(r.label);go.transform.SetParent(groups[k].transform);
 go.transform.position=new Vector3(r.x,k=="Paths"||k=="Roads"?-.08f:0,r.z);
 var vs=new Vector3[r.v.Length/3];var idx=new int[vs.Length];
 for(int i=0;i<vs.Length;i++){vs[i]=new Vector3(r.v[3*i],r.v[3*i+1],r.v[3*i+2]);idx[i]=i;}
 var mesh=new Mesh{name=r.key};mesh.vertices=vs;mesh.triangles=idx;mesh.RecalculateNormals();mesh.RecalculateBounds();
 AssetDatabase.CreateAsset(mesh,"Assets/Campus/Study/"+r.key+".asset");
 go.AddComponent<MeshFilter>().sharedMesh=mesh;go.AddComponent<MeshRenderer>().sharedMaterial=mats[k];
 if(!site&&k!="Glazing"&&k!="Fins")go.AddComponent<MeshCollider>().sharedMesh=mesh;
 }
 groups["DEM"].SetActive(false);
 var cam=GameObject.Find("Campus").GetComponent<Camera>();cam.orthographic=false;cam.fieldOfView=45;cam.nearClipPlane=.5f;
 cam.gameObject.AddComponent<NanhuOrbit>();
 var q=Quaternion.Euler(23,14,0);var center=new Vector3(44,18,92);
 cam.transform.SetPositionAndRotation(center-q*Vector3.forward*185,q);
 GameObject.Find("Sun").transform.rotation=Quaternion.Euler(38,-38,0);
 EditorSceneManager.MarkSceneDirty(sc);EditorSceneManager.SaveScene(sc);AssetDatabase.SaveAssets();
 if(SceneView.lastActiveSceneView)SceneView.lastActiveSceneView.LookAt(center,q,100,false,true);
 Debug.Log("Study saved");
 Render();
 }
 [MenuItem("Nanhu/Study views")]
 static void Render(){
 var cam=GameObject.Find("Campus").GetComponent<Camera>();
 var sd=QualitySettings.shadowDistance;var pos=cam.transform.position;var rot=cam.transform.rotation;
 try{QualitySettings.shadowDistance=500;Draw(cam,"LibraryV2");
 QualitySettings.shadowDistance=3000;cam.orthographic=true;cam.orthographicSize=690;var q=Quaternion.Euler(50,-16,0);cam.transform.SetPositionAndRotation(q*Vector3.back*1750,q);Draw(cam,"CampusV2");}
 finally{cam.transform.SetPositionAndRotation(pos,rot);cam.orthographic=false;cam.orthographicSize=675;QualitySettings.shadowDistance=sd;}
 }
 static void Draw(Camera c,string name){
 var rt=RenderTexture.GetTemporary(2800,2200,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,4);var prev=RenderTexture.active;
 try{c.targetTexture=rt;c.Render();RenderTexture.active=rt;var t=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);t.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);t.Apply();File.WriteAllBytes(name+".png",t.EncodeToPNG());Object.DestroyImmediate(t);}
 finally{c.targetTexture=null;RenderTexture.active=prev;RenderTexture.ReleaseTemporary(rt);}
 }
}
