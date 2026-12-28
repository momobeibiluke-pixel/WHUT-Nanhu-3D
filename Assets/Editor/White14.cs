using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;
using System.IO;
using System.Linq;
public static class White14{
 [InitializeOnLoadMethod] static void Init(){EditorApplication.delayCall+=Run;}
 static void Run(){
 var sc=SceneManager.GetActiveScene();
 if(!File.Exists("V14/request")||sc.isDirty||!sc.path.StartsWith("Assets/NanhuBlender1")||!(sc.name=="NanhuBlender13"||sc.name=="NanhuBlender14"))return;
 File.Delete("V14/request");
 var t=GameObject.Find("Library V4").transform;
 var f=t.parent.GetComponentsInChildren<MeshFilter>().Single(a=>a.sharedMesh&&a.sharedMesh.name=="BL13_102"||a.sharedMesh&&a.sharedMesh.name=="BL14_102");
 using(var r=new BinaryReader(File.OpenRead("V14/shell.bin"))){
 while(true){
 int id=r.ReadInt32(),n=r.ReadInt32();if(id!=102){r.BaseStream.Seek(n*12,SeekOrigin.Current);continue;}
 var v=new Vector3[n];for(int j=0;j<n;j++)v[j]=f.transform.InverseTransformPoint(t.TransformPoint(new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle())));
 var m=new Mesh{name="BL14_102",indexFormat=UnityEngine.Rendering.IndexFormat.UInt32};m.vertices=v;m.triangles=Enumerable.Range(0,n).ToArray();m.RecalculateNormals();m.RecalculateBounds();
 if((m.bounds.size-f.sharedMesh.bounds.size).magnitude>.2f)throw new System.Exception("extent");
 AssetDatabase.CreateAsset(m,"Assets/BL14_102.asset");f.sharedMesh=m;break;}}
 EditorSceneManager.SaveScene(sc,"Assets/NanhuBlender14.unity");
 var cam=Object.Instantiate(GameObject.Find("Campus").GetComponent<Camera>());cam.orthographic=false;cam.ResetProjectionMatrix();
 var sun=GameObject.Find("Sun").transform;var original=sun.rotation;try{foreach(int j in Enumerable.Range(0,8)){
 sun.rotation=t.rotation*Quaternion.Euler(35,24-45*j,0);
 var target=new Vector3(0,35.4f,0);
 var dir=Quaternion.Euler(0,-45*j,0)*Vector3.back;
 cam.orthographic=j%2==0;cam.orthographicSize=26;
 cam.transform.position=t.TransformPoint(target+dir*134+Vector3.up*(j%2==0?0:13));cam.transform.LookAt(t.TransformPoint(target));cam.fieldOfView=35;
 var rt=RenderTexture.GetTemporary(1800,1000,24);cam.targetTexture=rt;cam.aspect=1.8f;cam.Render();RenderTexture.active=rt;var tex=new Texture2D(1800,1000,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,1800,1000),0,0);tex.Apply();File.WriteAllBytes("V14/view"+j+".jpg",tex.EncodeToJPG(97));cam.targetTexture=null;RenderTexture.active=null;RenderTexture.ReleaseTemporary(rt);}
 }finally{sun.rotation=original;Object.DestroyImmediate(cam.gameObject);}
 var sv=EditorWindow.GetWindow<SceneView>();sv.orthographic=false;sv.LookAtDirect(t.TransformPoint(new Vector3(0,34,0)),t.rotation*Quaternion.Euler(10,38,0),59);sv.Focus();sv.Repaint();Debug.Log("WHITE14 OK");}
}
 



