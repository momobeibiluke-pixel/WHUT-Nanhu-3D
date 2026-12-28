using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;
using System.IO;
using System.Linq;
public static class Bronze19{
 [InitializeOnLoadMethod] static void Init(){EditorApplication.delayCall+=Run;}
 static void Run(){
 var sc=SceneManager.GetActiveScene();
 if(!File.Exists("V19/request")||sc.isDirty||!sc.path.StartsWith("Assets/NanhuBlender1")||!(sc.name=="NanhuBlender18"||sc.name=="NanhuBlender19"))return;
 File.Delete("V19/request");
 var t=GameObject.Find("Library V4").transform;
 var all=t.parent.GetComponentsInChildren<MeshFilter>(true);
 var oldWhite=all.Single(a=>a.sharedMesh&&a.sharedMesh.name=="BL16_102").sharedMesh;
 var keys=File.ReadAllLines("V19/keys.txt");
 var ids=new[]{65,67,112,113,114};
 var objects=ids.ToDictionary(id=>id,id=>all.Single(a=>a.gameObject.activeInHierarchy&&a.sharedMesh&&a.transform.parent.name==keys[id].Split('|')[1]&&a.name==keys[id].Split('|')[2]));
 int count=0;
 using(var r=new BinaryReader(File.OpenRead("V19/shell.bin"))){
 while(r.BaseStream.Position<r.BaseStream.Length){
 int id=r.ReadInt32(),n=r.ReadInt32();if(!objects.ContainsKey(id)){r.BaseStream.Seek(n*12,SeekOrigin.Current);continue;}
 var f=objects[id];
 var v=new Vector3[n];for(int j=0;j<n;j++)v[j]=f.transform.InverseTransformPoint(t.TransformPoint(new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle())));
 var m=new Mesh{name="BL19_"+id,indexFormat=UnityEngine.Rendering.IndexFormat.UInt32};m.vertices=v;m.triangles=Enumerable.Range(0,n).ToArray();m.RecalculateNormals();m.RecalculateBounds();
 var path="Assets/BL19Final_"+id+".asset";var existing=AssetDatabase.LoadAssetAtPath<Mesh>(path);if(existing){EditorUtility.CopySerialized(m,existing);EditorUtility.SetDirty(existing);AssetDatabase.SaveAssetIfDirty(existing);f.sharedMesh=existing;}else{AssetDatabase.CreateAsset(m,path);f.sharedMesh=m;}
 count++;}}
 if(count!=ids.Length)throw new System.Exception("count");
 if(!EditorSceneManager.SaveScene(sc,"Assets/NanhuBlender19.unity"))throw new System.Exception("V19 save failed");
 var cam=Object.Instantiate(GameObject.Find("Campus").GetComponent<Camera>());cam.orthographic=false;cam.ResetProjectionMatrix();
 var sun=GameObject.Find("Sun").transform;var original=sun.rotation;try{  foreach(int j in new[]{0,1,2,3}){
 var pos=new[]{new Vector3(0,7.6f,-55.4f),new Vector3(10,8,-46),new Vector3(0,8,-36),new Vector3(-6,12,-43)}[j];
 var aim=new[]{new Vector3(0,16,-33),new Vector3(0,16,-32),new Vector3(0,19,-31),new Vector3(0,18,-33)}[j];
 sun.rotation=t.rotation*Quaternion.Euler(21,20,0);
 cam.transform.position=t.TransformPoint(pos);cam.transform.LookAt(t.TransformPoint(aim));cam.fieldOfView=new float[]{50,65,74,58}[j];
 var rt=RenderTexture.GetTemporary(1680,1200,24);cam.targetTexture=rt;cam.aspect=1.4f;
 if(j==0){cam.transform.rotation=t.rotation;cam.fieldOfView=2*Mathf.Atan(9.87f/18.95f)*Mathf.Rad2Deg;var pr=cam.projectionMatrix;pr.m12=7.78f/9.87f;cam.projectionMatrix=pr;}else cam.ResetProjectionMatrix();
 var signs=all.Where(a=>a.sharedMesh && (a.sharedMesh.name=="BL12_103" || (a.transform.parent.name=="Approach" && a.name=="Paving"))).Select(a=>a.GetComponent<MeshRenderer>()).Where(a=>a.enabled).ToArray();try{if(j==0)foreach(var sign in signs)sign.enabled=false;cam.Render();}finally{foreach(var sign in signs)sign.enabled=true;}RenderTexture.active=rt;var tex=new Texture2D(1680,1200,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,1680,1200),0,0);tex.Apply();File.WriteAllBytes("V19/view"+j+".jpg",tex.EncodeToJPG(97));cam.targetTexture=null;RenderTexture.active=null;RenderTexture.ReleaseTemporary(rt);}
 }finally{sun.rotation=original;Object.DestroyImmediate(cam.gameObject);}
 var sv=EditorWindow.GetWindow<SceneView>();sv.orthographic=false;sv.LookAtDirect(t.TransformPoint(new Vector3(0,15.5f,-35)),t.rotation*Quaternion.Euler(-24,-20,0),14);sv.Focus();sv.Repaint();Debug.Log("BRONZE19 OK");}
}
 




 









// V19: independent soffit axes.

