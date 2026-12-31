using UnityEngine.SceneManagement;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using System.IO;
using System.Linq;
public static class V11{
 const string src="Assets/Scenes/NanhuDistrict.unity";
 public static void Export(){
 EditorSceneManager.OpenScene(src);
 var t=GameObject.Find("Library V4").transform;
 int i=0;
 using(var w=new BinaryWriter(File.Create("V11/base.bin")))
 foreach(var f in t.parent.GetComponentsInChildren<MeshFilter>()){
 var m=f.sharedMesh;var r=f.GetComponent<MeshRenderer>();if(!r||!r.enabled||!m||!r.sharedMaterial)continue;
 var c=r.sharedMaterial.color;
 w.Write(i+++"|"+f.transform.parent.name+"|"+f.name+"|"+r.sharedMaterial.name);
 w.Write(c.r);w.Write(c.g);w.Write(c.b);
 var v=m.vertices;var ids=m.triangles;w.Write(ids.Length);
 foreach(var id in ids){var a=t.InverseTransformPoint(f.transform.TransformPoint(v[id]));w.Write(a.x);w.Write(a.z);w.Write(a.y);}
 }
 Debug.Log("V11_OK "+i);}
 public static void Install(){
 var sc=EditorSceneManager.OpenScene(src);
 var t=GameObject.Find("Library V4").transform;
 var list=t.parent.GetComponentsInChildren<MeshFilter>().Where(f=>f.sharedMesh&&f.GetComponent<MeshRenderer>()&&f.GetComponent<MeshRenderer>().enabled&&f.GetComponent<MeshRenderer>().sharedMaterial).ToArray();
 if(list.Length!=117)throw new System.Exception("source changed");
 if(!AssetDatabase.IsValidFolder("Assets/Blender11"))AssetDatabase.CreateFolder("Assets","Blender11");
 int count=0;
 using(var r=new BinaryReader(File.OpenRead("V11/shell.bin")))
 while(r.BaseStream.Position<r.BaseStream.Length){
 int id=r.ReadInt32(),n=r.ReadInt32();var f=list[id];var old=f.sharedMesh.bounds;
 var v=new Vector3[n];for(int j=0;j<n;j++)v[j]=f.transform.InverseTransformPoint(t.TransformPoint(new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle())));
 var m=new Mesh{name="BL11_"+id,indexFormat=UnityEngine.Rendering.IndexFormat.UInt32};m.vertices=v;m.triangles=Enumerable.Range(0,n).ToArray();m.RecalculateNormals();m.RecalculateBounds();
 if(id==5||id==10)old.size=new Vector3(old.size.x,old.size.y,65f);var delta=(m.bounds.center-old.center).magnitude+(m.bounds.size-old.size).magnitude;
 Debug.Log("Range9 "+id+" "+delta);
 if(!(delta<.35f) && !new int[]{65,14,15,112,113,67,114,105,106,107,109,110,111}.Contains(id))throw new System.Exception("bounds "+id);
 AssetDatabase.CreateAsset(m,"Assets/Blender11/"+m.name+".asset");f.sharedMesh=m;count++;
 }
 if(count!=23)throw new System.Exception("count "+count);
 AssetDatabase.SaveAssets();
 if(!EditorSceneManager.SaveScene(sc,"Assets/NanhuBlender11.unity"))throw new System.Exception("save");
 EditorSceneManager.OpenScene("Assets/NanhuBlender11.unity");
 Debug.Log("V11_OK imported "+GameObject.Find("Library V4").transform.parent.GetComponentsInChildren<MeshFilter>().Count(x=>x.sharedMesh&&x.sharedMesh.name.StartsWith("BL11_")));
 Preview(); }
 [InitializeOnLoadMethod] static void Refresh11(){EditorApplication.delayCall+=()=>{if(File.Exists("V11/request") && SceneManager.GetActiveScene().name=="NanhuBlender11" && !SceneManager.GetActiveScene().isDirty){File.Move("V11/request","V11/done");Preview();}};}
 public static void Preview(){
 var t=GameObject.Find("Library V4").transform;
 foreach(var r in t.parent.GetComponentsInChildren<MeshRenderer>()){
 if(!r.transform.parent.name.EndsWith("openwork"))continue;
 var m=r.sharedMaterial;if(m.name=="Oxide")continue;
 var path="Assets/Blender11/"+m.name+".mat";
 if(!File.Exists(path)){var a=new Material(m);a.EnableKeyword("_EMISSION");a.SetColor("_EmissionColor",a.color*.85f);AssetDatabase.CreateAsset(a,path);}
 r.sharedMaterial=AssetDatabase.LoadAssetAtPath<Material>(path);}
 EditorSceneManager.SaveScene(SceneManager.GetActiveScene());
 var cam=GameObject.Find("Campus").GetComponent<Camera>();cam.orthographic=false;cam.ResetProjectionMatrix();cam.enabled=true;cam.nearClipPlane=.15f;
 foreach(int sign in new[]{63,70,72,64}){
 var pos=sign==63?new Vector3(0,6,-115):sign==70?new Vector3(0,8,-57):sign==72?new Vector3(141,39,17):new Vector3(-88,7,-117);
 var target=sign==63?new Vector3(0,12,-35):sign==70?new Vector3(0,15,-35):sign==72?new Vector3(42,40,17):new Vector3(0,32,0);
 cam.transform.position=t.TransformPoint(pos);cam.transform.LookAt(t.TransformPoint(target));cam.fieldOfView=sign==63?24:sign==70?53:sign==72?25:46;
 var rt=RenderTexture.GetTemporary(1500,sign==63?630:1000,24);cam.targetTexture=rt;cam.aspect=1500f/rt.height;cam.Render();RenderTexture.active=rt;var tex=new Texture2D(1500,rt.height,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,1500,rt.height),0,0);tex.Apply();File.WriteAllBytes("V11/view"+sign+".jpg",tex.EncodeToJPG(96));cam.targetTexture=null;RenderTexture.active=null;RenderTexture.ReleaseTemporary(rt);}
 cam.ResetAspect();
 Show();}
 [MenuItem("Nanhu/V11 Library")]
 public static void Show(){
 var t=GameObject.Find("Library V4").transform;
 var sv=EditorWindow.GetWindow<SceneView>();sv.in2DMode=false;sv.orthographic=false;sv.LookAtDirect(t.TransformPoint(new Vector3(0,27,0)),t.rotation*Quaternion.Euler(9,25,0),55);sv.Focus();sv.Repaint();}
}



