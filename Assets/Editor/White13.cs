using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;
using System.IO;
using System.Linq;
public static class White13{
 [InitializeOnLoadMethod] static void Init(){EditorApplication.delayCall+=Run;}
 static void Run(){
 var sc=SceneManager.GetActiveScene();
 if(!File.Exists("V13/request")||sc.isDirty||!sc.path.StartsWith("Assets/NanhuBlender1")||!(sc.name=="NanhuBlender12"||sc.name=="NanhuBlender13"))return;
 File.Delete("V13/request");
 var t=GameObject.Find("Library V4").transform;
 var f=t.parent.GetComponentsInChildren<MeshFilter>().Single(a=>a.sharedMesh&&a.sharedMesh.name=="BL12_102"||a.sharedMesh&&a.sharedMesh.name=="BL13_102");
 using(var r=new BinaryReader(File.OpenRead("V13/shell.bin"))){
 while(true){
 int id=r.ReadInt32(),n=r.ReadInt32();if(id!=102){r.BaseStream.Seek(n*12,SeekOrigin.Current);continue;}
 var v=new Vector3[n];for(int j=0;j<n;j++)v[j]=f.transform.InverseTransformPoint(t.TransformPoint(new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle())));
 var m=new Mesh{name="BL13_102",indexFormat=UnityEngine.Rendering.IndexFormat.UInt32};m.vertices=v;m.triangles=Enumerable.Range(0,n).ToArray();m.RecalculateNormals();m.RecalculateBounds();
 if((m.bounds.size-f.sharedMesh.bounds.size).magnitude>.2f)throw new System.Exception("extent");
 AssetDatabase.CreateAsset(m,"Assets/BL13_102.asset");f.sharedMesh=m;break;}}
 EditorSceneManager.SaveScene(sc,"Assets/NanhuBlender13.unity");
 var cam=Object.Instantiate(GameObject.Find("Campus").GetComponent<Camera>());cam.orthographic=false;cam.ResetProjectionMatrix();
 foreach(int j in new[]{0,1,2}){
 var target=j==0?new Vector3(0,35,-36):new Vector3(11,29,-36);
 cam.transform.position=t.TransformPoint(target+(j==0?new Vector3(0,-20,-158):j==1?new Vector3(0,1,-32):new Vector3(18,6,-31)));cam.transform.LookAt(t.TransformPoint(target));cam.fieldOfView=j==0?20:29;
 var rt=RenderTexture.GetTemporary(1800,1000,24);cam.targetTexture=rt;cam.aspect=1.8f;cam.Render();RenderTexture.active=rt;var tex=new Texture2D(1800,1000,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,1800,1000),0,0);tex.Apply();File.WriteAllBytes("V13/view"+j+".jpg",tex.EncodeToJPG(97));cam.targetTexture=null;RenderTexture.active=null;RenderTexture.ReleaseTemporary(rt);}
 Object.DestroyImmediate(cam.gameObject);
 var sv=EditorWindow.GetWindow<SceneView>();sv.orthographic=false;sv.LookAtDirect(t.TransformPoint(new Vector3(10,29,-36)),t.rotation*Quaternion.Euler(9,-20,0),16);sv.Focus();sv.Repaint();Debug.Log("WHITE13 OK");}
}
 
