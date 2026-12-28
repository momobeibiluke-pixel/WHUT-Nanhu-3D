using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;
using System.IO;
using System.Linq;
public static class Bronze26{
 [InitializeOnLoadMethod] static void Init(){EditorApplication.delayCall+=Run;}
 static void Run(){
 var sc=SceneManager.GetActiveScene();
 if(!File.Exists("V26/request")||sc.isDirty||!sc.path.StartsWith("Assets/NanhuBlender")||!(sc.name=="NanhuBlender25"||sc.name=="NanhuBlender26"))return;
 File.Delete("V26/request");
 var t=GameObject.Find("Library V4").transform;
 bool apply=File.Exists("V26/apply");
 if(apply){
 File.Delete("V26/apply");
 var all=t.parent.GetComponentsInChildren<MeshFilter>(true).Where(a=>a.sharedMesh && a.gameObject.activeInHierarchy && a.GetComponent<MeshRenderer>() && a.GetComponent<MeshRenderer>().enabled).ToArray();
 var keys=File.ReadAllLines("V26/keys.txt");
 var ids=new[]{3,4,6,7,18,19,20,26,64,65,102,104,105,106,107};
 var objects=new System.Collections.Generic.Dictionary<int,MeshFilter>();
 foreach(var id in ids){
 var match=id==102?all.Where(a=>a.sharedMesh.name=="BL16_102"||(a.sharedMesh.name.StartsWith("BL2")&&a.sharedMesh.name.EndsWith("_102"))).ToArray():all.Where(a=>a.transform.parent.name==keys[id].Split('|')[1] && a.name==keys[id].Split('|')[2]).ToArray();
 if(match.Length!=1){File.AppendAllText("V26/report.txt","missing "+id+" "+match.Length+"\n");continue;}
 objects.Add(id,match[0]);}
 if(objects.Count!=ids.Length)return;
 string rev=File.ReadAllText("V26/rev").Trim();
 int count=0;
 using(var r=new BinaryReader(File.OpenRead("V26/shell.bin"))){
 while(r.BaseStream.Position<r.BaseStream.Length){
 int id=r.ReadInt32(),n=r.ReadInt32();if(!objects.ContainsKey(id)){r.BaseStream.Seek(n*12,SeekOrigin.Current);continue;}
 var f=objects[id];
 var v=new Vector3[n];for(int j=0;j<n;j++)v[j]=f.transform.InverseTransformPoint(t.TransformPoint(new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle())));
 var m=new Mesh{name="BL26_"+id,indexFormat=UnityEngine.Rendering.IndexFormat.UInt32};m.vertices=v;m.triangles=Enumerable.Range(0,n).ToArray();m.RecalculateNormals();m.RecalculateBounds();
 if(id==102&&(m.bounds.size-f.sharedMesh.bounds.size).magnitude>.1f)throw new System.Exception("envelope size");
 AssetDatabase.CreateAsset(m,"Assets/BL26"+rev+"_"+id+".asset");f.sharedMesh=m;
 if(id>=104&&id<=107){
 var r0=f.GetComponent<MeshRenderer>();var mat=new Material(r0.sharedMaterial);
 mat.color=id==105?new Color(.47f,.282f,.191f):new Color(.247f,.145f,.116f);
 mat.SetFloat("_Glossiness",.21f);
 AssetDatabase.CreateAsset(mat,"Assets/BL26"+rev+"_"+id+".mat");r0.sharedMaterial=mat;
 }
 count++;}}
 if(count!=ids.Length)throw new System.Exception("mesh count");
 if(!EditorSceneManager.SaveScene(sc,"Assets/NanhuBlender26.unity"))throw new System.Exception("save");
 File.AppendAllText("V26/report.txt",rev+" saved "+count+"\n");
 }
 var cam=Object.Instantiate(GameObject.Find("Campus").GetComponent<Camera>());cam.orthographic=false;cam.ResetProjectionMatrix();
 var sun=GameObject.Find("Sun").transform;var original=sun.rotation;try{  foreach(int j in new[]{1,2,3,24,25,26,27,28,29}){
 float a=-45*j;
 var target=new Vector3(0,29,0);
 var dir=Quaternion.Euler(0,a,0)*Vector3.back;
 cam.orthographic=j%2==0;cam.orthographicSize=35;
 cam.transform.position=t.TransformPoint(target+dir*160+Vector3.up*(j%2==0?0:2));cam.transform.LookAt(t.TransformPoint(target));cam.fieldOfView=36;
 if(j==29){a=-90;cam.orthographic=true;cam.farClipPlane=128;cam.transform.position=t.TransformPoint(target+Vector3.right*160);cam.transform.LookAt(t.TransformPoint(target));}
 if(j>=24&&j<=28){
 var eye=new[]{new Vector3(104,9,22),new Vector3(85,7,0),new Vector3(68,35,-10),new Vector3(69,12,19),new Vector3(58,16,-31)}[j-24];
 var look=new[]{new Vector3(42,30,0),new Vector3(42,7,0),new Vector3(42,42,-1),new Vector3(42,17,8),new Vector3(47,4,-19)}[j-24];
 cam.orthographic=false;cam.transform.position=t.TransformPoint(eye);cam.transform.LookAt(t.TransformPoint(look));cam.fieldOfView=new float[]{55,36,62,58,56}[j-24];a=-90;}
 sun.rotation=t.rotation*Quaternion.Euler(38,a+33,0);
 cam.ResetProjectionMatrix();
 var rt=RenderTexture.GetTemporary(1680,1050,24);cam.targetTexture=rt;cam.aspect=1.6f;
 cam.Render();RenderTexture.active=rt;var tex=new Texture2D(1680,1050,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,1680,1050),0,0);tex.Apply();File.WriteAllBytes((apply?"V26/view":"V26/before")+j+".jpg",tex.EncodeToJPG(97));cam.targetTexture=null;RenderTexture.active=null;RenderTexture.ReleaseTemporary(rt);}
 }finally{sun.rotation=original;Object.DestroyImmediate(cam.gameObject);}
 if(apply){var sv=EditorWindow.GetWindow<SceneView>();sv.orthographic=false;sv.LookAtDirect(t.TransformPoint(new Vector3(40,29,0)),t.rotation*Quaternion.Euler(-14,-109,0),43);sv.Repaint();}
 SceneView.RepaintAll();Debug.Log("BRONZE26 OK");}
}
