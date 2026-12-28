using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;
using System.IO;
using System.Linq;
public static class White16{
 [InitializeOnLoadMethod] static void Init(){EditorApplication.delayCall+=Run;}
 static void Run(){
 var sc=SceneManager.GetActiveScene();
 if(!File.Exists("V16/request")||sc.isDirty||!sc.path.StartsWith("Assets/NanhuBlender1")||!(sc.name=="NanhuBlender15"||sc.name=="NanhuBlender16"))return;
 File.Delete("V16/request");
 var t=GameObject.Find("Library V4").transform;
 var all=t.parent.GetComponentsInChildren<MeshFilter>(true);
 var old=all.Single(a=>a.sharedMesh&&a.sharedMesh.name=="BL12_66");
 old.GetComponent<MeshRenderer>().enabled=false;
 using(var r=new BinaryReader(File.OpenRead("V16/shell.bin"))){
 while(true){
 int id=r.ReadInt32(),n=r.ReadInt32();if(id!=102){r.BaseStream.Seek(n*12,SeekOrigin.Current);continue;}
 var f=all.Single(a=>a.sharedMesh&&(a.sharedMesh.name=="BL16_"+id||a.sharedMesh.name==(id==77?"BL12_77":"BL15_102")));
 var v=new Vector3[n];for(int j=0;j<n;j++)v[j]=f.transform.InverseTransformPoint(t.TransformPoint(new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle())));
 var m=new Mesh{name="BL16_"+id,indexFormat=UnityEngine.Rendering.IndexFormat.UInt32};m.vertices=v;m.triangles=Enumerable.Range(0,n).ToArray();m.RecalculateNormals();m.RecalculateBounds();
 if(id==102 && (m.bounds.size-f.sharedMesh.bounds.size).magnitude>.2f)throw new System.Exception("extent");
 AssetDatabase.CreateAsset(m,"Assets/BL16_"+id+".asset");f.sharedMesh=m;if(id==102)break;}}
 EditorSceneManager.SaveScene(sc,"Assets/NanhuBlender16.unity");
 var cam=Object.Instantiate(GameObject.Find("Campus").GetComponent<Camera>());cam.orthographic=false;cam.ResetProjectionMatrix();
 var sun=GameObject.Find("Sun").transform;var original=sun.rotation;try{foreach(int j in Enumerable.Range(0,11)){
 sun.rotation=t.rotation*Quaternion.Euler(35,24-45*j,0);
 var target=new Vector3(0,35.4f,0);
 var dir=Quaternion.Euler(0,-45*j,0)*Vector3.back;
 cam.orthographic=j%2==0;cam.orthographicSize=26;
 cam.transform.position=t.TransformPoint(target+dir*134+Vector3.up*(j%2==0?0:13));cam.transform.LookAt(t.TransformPoint(target));cam.fieldOfView=35;
 if(j>=8){sun.rotation=t.rotation*Quaternion.Euler(35,24,0);cam.orthographic=false;cam.transform.position=t.TransformPoint(new Vector3(j==8?0:28,16,-79));cam.transform.LookAt(t.TransformPoint(new Vector3(0,16,-35)));cam.fieldOfView=31;}
 var rt=RenderTexture.GetTemporary(1800,1000,24);cam.targetTexture=rt;cam.aspect=1.8f;
 if(j==10){
 cam.transform.position=t.TransformPoint(new Vector3(0,6,-102.215f));cam.transform.rotation=t.rotation;cam.fieldOfView=2*Mathf.Atan(25f/66f)*Mathf.Rad2Deg;
 var pr=cam.projectionMatrix;pr.m12=29.4f/25;cam.projectionMatrix=pr;
 sun.rotation=t.rotation*Quaternion.Euler(50,10,0);}
 cam.Render();RenderTexture.active=rt;var tex=new Texture2D(1800,1000,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,1800,1000),0,0);tex.Apply();File.WriteAllBytes("V16/view"+j+".jpg",tex.EncodeToJPG(97));cam.targetTexture=null;RenderTexture.active=null;RenderTexture.ReleaseTemporary(rt);}
 }finally{sun.rotation=original;Object.DestroyImmediate(cam.gameObject);}
 var sv=EditorWindow.GetWindow<SceneView>();sv.orthographic=false;sv.LookAtDirect(t.TransformPoint(new Vector3(0,35,-30)),t.rotation*Quaternion.Euler(-5,4,0),47);sv.Focus();sv.Repaint();Debug.Log("WHITE16 OK");}
}
 




 


