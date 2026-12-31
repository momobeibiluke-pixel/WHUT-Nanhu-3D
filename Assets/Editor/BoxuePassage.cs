using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;
using System.IO;
using System.Linq;
public static class BoxuePassage{
 [InitializeOnLoadMethod] static void Init(){EditorApplication.delayCall+=Run;}
 static Quaternion q=Quaternion.Euler(0,13.5f,0);
 static Vector3 origin=q*new Vector3(20.64f,0,343.58f);
 static void Run(){
 var sc=SceneManager.GetActiveScene();
 if(!File.Exists("Modeling/Boxue2/request")||sc.isDirty||!(sc.name=="NanhuBoxue02"||sc.name=="NanhuBoxue01"))return;
 string rev=File.ReadAllText("Modeling/Boxue2/request").Trim();File.Delete("Modeling/Boxue2/request");
 var old=Object.FindObjectsByType<Transform>(FindObjectsSortMode.None).Single(t=>t.name.StartsWith("NH-W240370956 "));
 if(rev=="A")Render("old");
 var prev=GameObject.Find("Boxue refined");
 if(prev)Object.DestroyImmediate(prev);
 if(rev=="B"){
 foreach(var m in old.GetComponentsInChildren<MeshRenderer>())m.enabled=true;
 try{Render("base");}finally{foreach(var m in old.GetComponentsInChildren<MeshRenderer>())m.enabled=false;}
 }
 foreach(var m in old.GetComponentsInChildren<MeshRenderer>())m.enabled=false;
 var t=new GameObject("Boxue refined").transform;t.SetParent(old,false);t.SetPositionAndRotation(origin,q);
 string dir="Assets/Boxue02"+rev;AssetDatabase.CreateFolder("Assets","Boxue02"+rev);
 using(var r=new BinaryReader(File.OpenRead("Modeling/Boxue2/mesh.bin"))){
 while(r.BaseStream.Position<r.BaseStream.Length){
 string Read(int n)=>System.Text.Encoding.ASCII.GetString(r.ReadBytes(n)).TrimEnd('\0');
 var key=Read(16);var hex=Read(8);int n=r.ReadInt32();
 var v=new Vector3[n];for(int i=0;i<n;i++)v[i]=new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle());
 var m=new Mesh{name="Boxue_"+key,indexFormat=UnityEngine.Rendering.IndexFormat.UInt32};m.vertices=v;m.triangles=Enumerable.Range(0,n).ToArray();m.RecalculateNormals();m.RecalculateBounds();
 AssetDatabase.CreateAsset(m,dir+"/"+key+".asset");
 var mat=new Material(Shader.Find("Standard"));ColorUtility.TryParseHtmlString("#"+hex,out var c);mat.color=c;mat.SetFloat("_Glossiness",key=="Pane"?.42f:.08f);AssetDatabase.CreateAsset(mat,dir+"/"+key+".mat");
 var o=new GameObject(key);o.transform.SetParent(t,false);o.AddComponent<MeshFilter>().sharedMesh=m;o.AddComponent<MeshRenderer>().sharedMaterial=mat;
 }}
 var collider=old.GetComponent<MeshCollider>();collider.enabled=false;
 foreach(string key in new[]{"Ivory","Quartz"}){var part=t.Find(key);part.gameObject.AddComponent<MeshCollider>().sharedMesh=part.GetComponent<MeshFilter>().sharedMesh;}
 if(!EditorSceneManager.SaveScene(sc,"Assets/NanhuBoxue02.unity"))throw new System.Exception("save");
 Physics.SyncTransforms();
 int blocked=0;
 for(int x=-5;x<=5;x++)for(int h=1;h<=15;h++)
 foreach(var hit in Physics.RaycastAll(origin+q*new Vector3(x,h,32),q*Vector3.forward,31))
 if(hit.transform.IsChildOf(old))blocked++;
 File.AppendAllText("Modeling/Boxue2/report.txt","165 passage rays, blocked "+blocked+"\n");
 Render(rev);
 var sv=EditorWindow.GetWindow<SceneView>();sv.orthographic=false;sv.LookAtDirect(origin+q*new Vector3(0,13,15),q*Quaternion.Euler(3,0,0),94);sv.Repaint();
 File.AppendAllText("Modeling/Boxue2/report.txt",rev+" "+t.childCount+" "+t.position+" "+t.rotation.eulerAngles+" "+t.lossyScale+"\n");
 }
 static void Render(string rev){
 var cam=Object.Instantiate(GameObject.Find("Campus").GetComponent<Camera>());cam.orthographic=false;cam.ResetProjectionMatrix();cam.backgroundColor=new Color(.59f,.72f,.8f);
 var sun=GameObject.Find("Sun").transform;var original=sun.rotation;var sd=QualitySettings.shadowDistance;QualitySettings.shadowDistance=320;
 try{
 var north=Object.FindObjectsByType<Transform>(FindObjectsSortMode.None).Single(t=>t.name.StartsWith("NH-W240079811 "));
 var nr=north.GetComponentsInChildren<Renderer>().Where(m=>m.enabled).ToArray();
 try{for(int j=0;j<9;j++){
 if(j==8)foreach(var m in nr)m.forceRenderingOff=true;
 var p=new[]{new Vector3(0,3,-133),new Vector3(-63,6,-60),new Vector3(0,2,-8),new Vector3(101,54,-69),new Vector3(0,61,108),new Vector3(25,3,-36),new Vector3(0,2,31),new Vector3(0,2,70),new Vector3(0,2,-8)}[j];
 var target=new[]{new Vector3(0,11,0),new Vector3(-13,10,10),new Vector3(0,13,37),new Vector3(1,9,23),new Vector3(0,7,20),new Vector3(41,14,1),new Vector3(0,6,72),new Vector3(0,8,45),new Vector3(0,13,37)}[j];
 cam.transform.position=origin+q*p;cam.transform.LookAt(origin+q*target);cam.fieldOfView=new float[]{36,49,44,49,62,51,61,61,44}[j];
 sun.rotation=q*Quaternion.Euler(41,j==4?155:27,0);
 cam.ResetProjectionMatrix();var rt=RenderTexture.GetTemporary(1920,1024,24);cam.targetTexture=rt;cam.aspect=1.875f;
 cam.Render();RenderTexture.active=rt;var tex=new Texture2D(1920,1024,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,1920,1024),0,0);tex.Apply();File.WriteAllBytes("Modeling/Boxue2/"+rev+j+".jpg",tex.EncodeToJPG(97));cam.targetTexture=null;RenderTexture.active=null;RenderTexture.ReleaseTemporary(rt);Object.DestroyImmediate(tex);}}finally{foreach(var m in nr)m.forceRenderingOff=false;}
 }finally{sun.rotation=original;QualitySettings.shadowDistance=sd;Object.DestroyImmediate(cam.gameObject);}
 }
}
// B
// C
// D
