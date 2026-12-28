using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;
using System.IO;
using System.Linq;
public static class Bronze17{
 [InitializeOnLoadMethod] static void Init(){EditorApplication.delayCall+=Run;}
 static void Run(){
 var sc=SceneManager.GetActiveScene();
 if(!File.Exists("V17/request")||sc.isDirty||!sc.path.StartsWith("Assets/NanhuBlender1")||!(sc.name=="NanhuBlender16"||sc.name=="NanhuBlender17"))return;
 File.Delete("V17/request");
 var t=GameObject.Find("Library V4").transform;
 var all=t.parent.GetComponentsInChildren<MeshFilter>(true);
 var oldWhite=all.Single(a=>a.sharedMesh&&a.sharedMesh.name=="BL16_102").sharedMesh;
 var colors=new System.Collections.Generic.Dictionary<int,string>{{65,"774637"},{67,"3C211C"},{78,"C1885D"},{104,"5A301F"},{105,"995D3C"},{106,"5C3527"},{107,"6E3D29"},{108,"5A301F"},{109,"995D3C"},{110,"5C3527"},{111,"6E3D29"},{112,"744435"},{113,"BE8157"},{114,"C58557"}};
 int count=0;
 using(var r=new BinaryReader(File.OpenRead("V17/shell.bin"))){
 while(r.BaseStream.Position<r.BaseStream.Length){
 int id=r.ReadInt32(),n=r.ReadInt32();if(!colors.ContainsKey(id)){r.BaseStream.Seek(n*12,SeekOrigin.Current);continue;}
 var f=all.Single(a=>a.sharedMesh&&(a.sharedMesh.name=="BL17_"+id||a.sharedMesh.name=="BL12_"+id||(id==78&&a.gameObject.activeInHierarchy&&a.transform.parent.name=="North portal"&&a.name=="Cap")));
 var v=new Vector3[n];for(int j=0;j<n;j++)v[j]=f.transform.InverseTransformPoint(t.TransformPoint(new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle())));
 var m=new Mesh{name="BL17_"+id,indexFormat=UnityEngine.Rendering.IndexFormat.UInt32};m.vertices=v;m.triangles=Enumerable.Range(0,n).ToArray();m.RecalculateNormals();m.RecalculateBounds();
 AssetDatabase.CreateAsset(m,"Assets/BL17_"+id+".asset");f.sharedMesh=m;
 var mat=new Material(Shader.Find("Standard"));ColorUtility.TryParseHtmlString("#"+colors[id],out var c);mat.color=c;mat.SetFloat("_Metallic",.24f);mat.SetFloat("_Glossiness",.28f);
 AssetDatabase.CreateAsset(mat,"Assets/BL17_"+id+".mat");f.GetComponent<MeshRenderer>().sharedMaterial=mat;count++;}}
 if(count!=14||!all.Any(a=>a.sharedMesh==oldWhite))throw new System.Exception("mesh check "+count);
 EditorSceneManager.SaveScene(sc,"Assets/NanhuBlender17.unity");
 var cam=Object.Instantiate(GameObject.Find("Campus").GetComponent<Camera>());cam.orthographic=false;cam.ResetProjectionMatrix();
 var sun=GameObject.Find("Sun").transform;var original=sun.rotation;try{ foreach(int j in new[]{0,1,2,3,4,5}){
 var pos=new[]{new Vector3(0,7,-61),new Vector3(4,18,-43),new Vector3(92,37,0),new Vector3(-92,37,0),new Vector3(68,40,-25),new Vector3(0,12,63)}[j];
 var aim=new[]{new Vector3(0,15.5f,-35),new Vector3(1,21.55f,-36),new Vector3(42,38,0),new Vector3(-42,38,0),new Vector3(42,39,0),new Vector3(0,15,35)}[j];
 sun.rotation=t.rotation*Quaternion.Euler(27,new float[]{12,-15,-75,75,-55,175}[j],0);
 cam.transform.position=t.TransformPoint(pos);cam.transform.LookAt(t.TransformPoint(aim));cam.fieldOfView=new float[]{45,24,40,40,40,40}[j];
 var rt=RenderTexture.GetTemporary(1800,1000,24);cam.targetTexture=rt;cam.aspect=1.8f;
 cam.Render();RenderTexture.active=rt;var tex=new Texture2D(1800,1000,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,1800,1000),0,0);tex.Apply();File.WriteAllBytes("V17/view"+j+".jpg",tex.EncodeToJPG(97));cam.targetTexture=null;RenderTexture.active=null;RenderTexture.ReleaseTemporary(rt);}
 }finally{sun.rotation=original;Object.DestroyImmediate(cam.gameObject);}
 var sv=EditorWindow.GetWindow<SceneView>();sv.orthographic=false;sv.LookAtDirect(t.TransformPoint(new Vector3(0,15.5f,-35)),t.rotation*Quaternion.Euler(-11,6,0),16);sv.Focus();sv.Repaint();Debug.Log("BRONZE17 OK");}
}
 




 






