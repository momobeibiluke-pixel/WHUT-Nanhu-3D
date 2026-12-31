using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;
using System.IO;
using System.Linq;
public static class South27{
 [InitializeOnLoadMethod] static void Init(){EditorApplication.delayCall+=Run;}
 static void Run(){
 var sc=SceneManager.GetActiveScene();
 if(!File.Exists("Modeling/Library/V27/request")||sc.isDirty||!(sc.name=="NanhuBoxue02"||sc.name=="NanhuBlender27"))return;
 File.Delete("Modeling/Library/V27/request");
 var t=GameObject.Find("Library V4").transform;
 string rev=File.ReadAllText("Modeling/Library/V27/rev").Trim();
 if(rev!="old"){
 var all=t.parent.GetComponentsInChildren<MeshFilter>(true);
  var keys=File.ReadAllLines("Modeling/Library/V27/keys.txt");
 var ids=new[]{15,16,17,21,22,23,24,64,68,69,70,71,72,113,114};
 var objects=ids.ToDictionary(id=>id,id=>all.Single(a=>a.gameObject.activeInHierarchy&&a.GetComponent<MeshRenderer>().enabled&&a.sharedMesh&&a.transform.parent.name==keys[id].Split('|')[1]&&a.name==keys[id].Split('|')[2]));
objects.Add(103,all.Single(a=>a.sharedMesh&&(a.sharedMesh.name=="BL12_103"||(a.sharedMesh.name.StartsWith("BL27")&&a.sharedMesh.name.EndsWith("_103")))&&a.gameObject.activeInHierarchy));
  int count=0;
 using(var r=new BinaryReader(File.OpenRead("Modeling/Library/V27/shell.bin"))){
 while(r.BaseStream.Position<r.BaseStream.Length){
 int id=r.ReadInt32(),n=r.ReadInt32();if(!objects.ContainsKey(id)){r.BaseStream.Seek(n*12,SeekOrigin.Current);continue;}
 var f=objects[id];
 var v=new Vector3[n];for(int j=0;j<n;j++)v[j]=f.transform.InverseTransformPoint(t.TransformPoint(new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle())));
 var m=new Mesh{name="BL27_"+id,indexFormat=UnityEngine.Rendering.IndexFormat.UInt32};m.vertices=v;m.triangles=Enumerable.Range(0,n).ToArray();m.RecalculateNormals();m.RecalculateBounds();

 AssetDatabase.CreateAsset(m,"Assets/BL27"+rev+"_"+id+".asset");f.sharedMesh=m;
 if(new[]{15,17,21,22,24,71,113,114}.Contains(id)){
 var mr=f.GetComponent<MeshRenderer>();var mat=new Material(Shader.Find("Standard"));
 mat.color=id==15?new Color(.285f,.365f,.225f):id==22?new Color(.64f,.605f,.57f):id==21?new Color(.81f,.79f,.755f):id==71?new Color(.235f,.24f,.26f):id>=113?new Color(.64f,.407f,.287f):new Color(.765f,.80f,.765f);
 if(id==24){mat.EnableKeyword("_EMISSION");mat.SetColor("_EmissionColor",new Color(.48f,.41f,.34f));}
 mat.SetFloat("_Glossiness",id==71?.05f:.19f);AssetDatabase.CreateAsset(mat,"Assets/BL27"+rev+"_"+id+".mat");mr.sharedMaterial=mat;}
 count++;}}
 if(count!=objects.Count)throw new System.Exception("mesh count");
 if(!EditorSceneManager.SaveScene(sc,"Assets/NanhuBlender27.unity"))throw new System.Exception("save");
 }
 var cam=Object.Instantiate(GameObject.Find("Campus").GetComponent<Camera>());cam.orthographic=false;cam.ResetProjectionMatrix();
 var sun=GameObject.Find("Sun").transform;var original=sun.rotation;try{  foreach(int j in new[]{0,1,2,3,4,5,6,7,8}){
 var pos=new[]{new Vector3(0,6.85f,-55.4f),new Vector3(0,7.5f,-41),new Vector3(12.3f,8,-38.8f),new Vector3(4,7.6f,-33),new Vector3(0,3,-88),new Vector3(9,10,-42),new Vector3(0,7,-37),new Vector3(-15,5,-54),new Vector3(0,7,-38.6f)}[j];
 var aim=new[]{new Vector3(0,16,-33),new Vector3(0,10,-26.8f),new Vector3(0,13.3f,-33),new Vector3(0,8.3f,-26.8f),new Vector3(0,12,-33),new Vector3(6,18,-35),new Vector3(0,7.8f,-27),new Vector3(-4,6,-41),new Vector3(0,13,-31)}[j];
 sun.rotation=t.rotation*Quaternion.Euler(21,20,0);
 cam.transform.position=t.TransformPoint(pos);cam.transform.LookAt(t.TransformPoint(aim));cam.fieldOfView=new float[]{50,54,70,52,35,56,42,50,91}[j];
 var rt=RenderTexture.GetTemporary(1680,1200,24);cam.targetTexture=rt;cam.aspect=1.4f;
 if(j==0){cam.transform.rotation=t.rotation;cam.fieldOfView=2*Mathf.Atan(9.57f/18.95f)*Mathf.Rad2Deg;var pr=cam.projectionMatrix;pr.m02=.031f;pr.m12=7.98f/9.57f;cam.projectionMatrix=pr;}else cam.ResetProjectionMatrix();
 var signs=t.parent.GetComponentsInChildren<MeshFilter>(true).Where(a=>a.sharedMesh && (a.sharedMesh.name=="BL12_103" || (a.sharedMesh.name.StartsWith("BL27")&&a.sharedMesh.name.EndsWith("_103")) || (a.transform.parent.name=="Approach" && (a.name=="Paving"||a.name=="Shade")))).Select(a=>a.GetComponent<MeshRenderer>()).Where(a=>a.enabled).ToArray();try{if(j<=1)foreach(var sign in signs)sign.enabled=false;cam.Render();}finally{foreach(var sign in signs)sign.enabled=true;}RenderTexture.active=rt;var tex=new Texture2D(1680,1200,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,1680,1200),0,0);tex.Apply();File.WriteAllBytes("Modeling/Library/V27/"+rev+j+".jpg",tex.EncodeToJPG(97));cam.targetTexture=null;RenderTexture.active=null;RenderTexture.ReleaseTemporary(rt);Object.DestroyImmediate(tex);}
 }finally{sun.rotation=original;Object.DestroyImmediate(cam.gameObject);}
 if(rev!="old"){var sv=EditorWindow.GetWindow<SceneView>();sv.orthographic=false;sv.LookAtDirect(t.TransformPoint(new Vector3(0,14,-31)),t.rotation*Quaternion.Euler(-12,0,0),20);sv.Repaint();}
 File.AppendAllText("Modeling/Library/V27/report",rev+" rendered\n");}
}// A
// B
// C
