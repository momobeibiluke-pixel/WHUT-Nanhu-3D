using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;
using System.IO;
using System.Linq;
public static class Bronze18{
 [InitializeOnLoadMethod] static void Init(){EditorApplication.delayCall+=Run;}
 static void Run(){
 var sc=SceneManager.GetActiveScene();
 if(!File.Exists("V18/request")||sc.isDirty||!sc.path.StartsWith("Assets/NanhuBlender1")||!(sc.name=="NanhuBlender17"||sc.name=="NanhuBlender18"))return;
 File.Delete("V18/request");
 var t=GameObject.Find("Library V4").transform;
 var all=t.parent.GetComponentsInChildren<MeshFilter>(true);
 var oldWhite=all.Single(a=>a.sharedMesh&&a.sharedMesh.name=="BL16_102").sharedMesh;
 var keys=File.ReadAllLines("V18/keys.txt");
 var ids=new[]{27,28,58,60,61,62,63,64,65,67,68,69,70,71,72,73,112,113,114};
 var objects=ids.ToDictionary(id=>id,id=>all.Single(a=>a.gameObject.activeInHierarchy&&a.sharedMesh&&a.transform.parent.name==keys[id].Split('|')[1]&&a.name==keys[id].Split('|')[2]));
 int count=0;
 using(var r=new BinaryReader(File.OpenRead("V18/shell.bin"))){
 while(r.BaseStream.Position<r.BaseStream.Length){
 int id=r.ReadInt32(),n=r.ReadInt32();if(!objects.ContainsKey(id)){r.BaseStream.Seek(n*12,SeekOrigin.Current);continue;}
 var f=objects[id];
 var v=new Vector3[n];for(int j=0;j<n;j++)v[j]=f.transform.InverseTransformPoint(t.TransformPoint(new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle())));
 var m=new Mesh{name="BL18_"+id,indexFormat=UnityEngine.Rendering.IndexFormat.UInt32};m.vertices=v;m.triangles=Enumerable.Range(0,n).ToArray();m.RecalculateNormals();m.RecalculateBounds();
 AssetDatabase.CreateAsset(m,"Assets/BL18_"+id+".asset");f.sharedMesh=m;
 if(id==65||id==112){var brown=new Material(Shader.Find("Standard"));brown.color=new Color(.425f,.265f,.19f);brown.SetFloat("_Glossiness",.22f);brown.EnableKeyword("_EMISSION");brown.SetColor("_EmissionColor",brown.color*.29f);AssetDatabase.CreateAsset(brown,"Assets/BL18_"+id+".mat");f.GetComponent<MeshRenderer>().sharedMaterial=brown;}
 if(id==63||id==69){var mat=new Material(Shader.Find("Standard"));mat.color=new Color(.37f,.43f,.46f);mat.EnableKeyword("_EMISSION");mat.SetColor("_EmissionColor",new Color(.46f,.448f,.415f));AssetDatabase.CreateAsset(mat,"Assets/BL18_"+id+".mat");f.GetComponent<MeshRenderer>().sharedMaterial=mat;}
 count++;}}
 if(count!=ids.Length)throw new System.Exception("count");
 EditorSceneManager.SaveScene(sc,"Assets/NanhuBlender18.unity");
 var cam=Object.Instantiate(GameObject.Find("Campus").GetComponent<Camera>());cam.orthographic=false;cam.ResetProjectionMatrix();
 var sun=GameObject.Find("Sun").transform;var original=sun.rotation;try{  foreach(int j in new[]{0,1,2,3}){
 var pos=new[]{new Vector3(0,7.6f,-57.5f),new Vector3(10,8,-46),new Vector3(0,8,-36),new Vector3(-6,12,-43)}[j];
 var aim=new[]{new Vector3(0,16,-33),new Vector3(0,16,-32),new Vector3(0,19,-31),new Vector3(0,18,-33)}[j];
 sun.rotation=t.rotation*Quaternion.Euler(21,20,0);
 cam.transform.position=t.TransformPoint(pos);cam.transform.LookAt(t.TransformPoint(aim));cam.fieldOfView=new float[]{50,65,74,58}[j];
 var rt=RenderTexture.GetTemporary(1680,1200,24);cam.targetTexture=rt;cam.aspect=1.4f;
 if(j==0){cam.transform.rotation=t.rotation;cam.fieldOfView=2*Mathf.Atan(10.3f/21.05f)*Mathf.Rad2Deg;var pr=cam.projectionMatrix;pr.m12=8f/10.3f;cam.projectionMatrix=pr;}else cam.ResetProjectionMatrix();
 var signs=all.Where(a=>a.sharedMesh && (a.sharedMesh.name=="BL12_103" || (a.transform.parent.name=="Approach" && a.name=="Paving"))).Select(a=>a.GetComponent<MeshRenderer>()).Where(a=>a.enabled).ToArray();try{if(j==0)foreach(var sign in signs)sign.enabled=false;cam.Render();}finally{foreach(var sign in signs)sign.enabled=true;}RenderTexture.active=rt;var tex=new Texture2D(1680,1200,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,1680,1200),0,0);tex.Apply();File.WriteAllBytes("V18/view"+j+".jpg",tex.EncodeToJPG(97));cam.targetTexture=null;RenderTexture.active=null;RenderTexture.ReleaseTemporary(rt);}
 }finally{sun.rotation=original;Object.DestroyImmediate(cam.gameObject);}
 var sv=EditorWindow.GetWindow<SceneView>();sv.orthographic=false;sv.LookAtDirect(t.TransformPoint(new Vector3(0,15.5f,-35)),t.rotation*Quaternion.Euler(-24,-20,0),14);sv.Focus();sv.Repaint();Debug.Log("BRONZE18 OK");}
}
 




 








