using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using System.IO;
using System.Linq;
public static class V10{
 const string src="Assets/NanhuDistrict.unity";
 public static void Export(){
 EditorSceneManager.OpenScene(src);
 var t=GameObject.Find("Library V4").transform;
 int i=0;
 using(var w=new BinaryWriter(File.Create("V10/base.bin")))
 foreach(var f in t.parent.GetComponentsInChildren<MeshFilter>()){
 var m=f.sharedMesh;var r=f.GetComponent<MeshRenderer>();if(!r||!r.enabled||!m||!r.sharedMaterial)continue;
 var c=r.sharedMaterial.color;
 w.Write(i+++"|"+f.transform.parent.name+"|"+f.name+"|"+r.sharedMaterial.name);
 w.Write(c.r);w.Write(c.g);w.Write(c.b);
 var v=m.vertices;var ids=m.triangles;w.Write(ids.Length);
 foreach(var id in ids){var a=t.InverseTransformPoint(f.transform.TransformPoint(v[id]));w.Write(a.x);w.Write(a.z);w.Write(a.y);}
 }
 Debug.Log("V10_OK "+i);}
 public static void Install(){
 var sc=EditorSceneManager.OpenScene(src);
 var t=GameObject.Find("Library V4").transform;
 var list=t.parent.GetComponentsInChildren<MeshFilter>().Where(f=>f.sharedMesh&&f.GetComponent<MeshRenderer>()&&f.GetComponent<MeshRenderer>().enabled&&f.GetComponent<MeshRenderer>().sharedMaterial).ToArray();
 if(list.Length!=117)throw new System.Exception("source changed");
 if(!AssetDatabase.IsValidFolder("Assets/Blender10"))AssetDatabase.CreateFolder("Assets","Blender10");
 int count=0;
 using(var r=new BinaryReader(File.OpenRead("V10/shell.bin")))
 while(r.BaseStream.Position<r.BaseStream.Length){
 int id=r.ReadInt32(),n=r.ReadInt32();var f=list[id];var old=f.sharedMesh.bounds;
 var v=new Vector3[n];for(int j=0;j<n;j++)v[j]=f.transform.InverseTransformPoint(t.TransformPoint(new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle())));
 var m=new Mesh{name="BL10_"+id,indexFormat=UnityEngine.Rendering.IndexFormat.UInt32};m.vertices=v;m.triangles=Enumerable.Range(0,n).ToArray();m.RecalculateNormals();m.RecalculateBounds();
 if(id==5||id==10)old.size=new Vector3(old.size.x,old.size.y,65f);var delta=(m.bounds.center-old.center).magnitude+(m.bounds.size-old.size).magnitude;
 Debug.Log("Range9 "+id+" "+delta);
 if(!(delta<.35f))throw new System.Exception("bounds "+id);
 AssetDatabase.CreateAsset(m,"Assets/Blender10/"+m.name+".asset");f.sharedMesh=m;count++;
 }
 if(count!=16)throw new System.Exception("count "+count);
 AssetDatabase.SaveAssets();
 if(!EditorSceneManager.SaveScene(sc,"Assets/NanhuBlender10.unity"))throw new System.Exception("save");
 EditorSceneManager.OpenScene("Assets/NanhuBlender10.unity");
 Debug.Log("V10_OK imported "+GameObject.Find("Library V4").transform.parent.GetComponentsInChildren<MeshFilter>().Count(x=>x.sharedMesh&&x.sharedMesh.name.StartsWith("BL10_")));
 t=GameObject.Find("Library V4").transform; var cam=GameObject.Find("Campus").GetComponent<Camera>();cam.orthographic=false;cam.ResetProjectionMatrix();cam.enabled=true;cam.nearClipPlane=.15f;
 foreach(int sign in new[]{1,-1,0,2}){
 cam.transform.position=t.TransformPoint(sign==0?new Vector3(0,30,-146):sign==2?new Vector3(148,31,0):new Vector3(77*sign,67,-104*sign));cam.transform.LookAt(t.TransformPoint(new Vector3(0,28,0)));cam.fieldOfView=48;
 var rt=RenderTexture.GetTemporary(1440,1000,24);cam.targetTexture=rt;cam.Render();RenderTexture.active=rt;var tex=new Texture2D(1440,1000,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,1440,1000),0,0);tex.Apply();File.WriteAllBytes("V10/view"+sign+".jpg",tex.EncodeToJPG(94));cam.targetTexture=null;RenderTexture.active=null;RenderTexture.ReleaseTemporary(rt);}
 }
}




