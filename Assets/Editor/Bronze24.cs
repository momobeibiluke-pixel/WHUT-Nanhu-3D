using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;
using System.IO;
using System.Linq;
public static class Bronze24{
 [InitializeOnLoadMethod] static void Init(){EditorApplication.delayCall+=Run;}
 static void Run(){
 var sc=SceneManager.GetActiveScene();
 if(!File.Exists("V24/request")||sc.isDirty||!sc.path.StartsWith("Assets/NanhuBlender")||!(sc.name=="NanhuBlender23"||sc.name=="NanhuBlender24"))return;
 File.Delete("V24/request");
 var t=GameObject.Find("Library V4").transform;
 bool apply=File.Exists("V24/apply");
 if(apply){
 File.Delete("V24/apply");
 var all=t.parent.GetComponentsInChildren<MeshFilter>(true).Where(a=>a.sharedMesh && a.gameObject.activeInHierarchy && a.GetComponent<MeshRenderer>() && a.GetComponent<MeshRenderer>().enabled).ToArray();
 var keys=File.ReadAllLines("V24/keys.txt");
 var ids=new[]{0,1,3,4,8,9,19,20,27,63,64,74,75,76,78,79,80,81,82,83,89,90,93,96,99,100,101,102,104,105,106,107,108,109,110,111};
 if(sc.name=="NanhuBlender24" && File.ReadAllText("V24/rev").Trim()=="D")ids=new[]{3,4,8,9};
 var objects=new System.Collections.Generic.Dictionary<int,MeshFilter>();
 foreach(var id in ids){
 var match=id==102?all.Where(a=>a.sharedMesh.name=="BL16_102"||(a.sharedMesh.name.StartsWith("BL24")&&a.sharedMesh.name.EndsWith("_102"))).ToArray():all.Where(a=>a.transform.parent.name==keys[id].Split('|')[1] && a.name==keys[id].Split('|')[2]).ToArray();
 if(match.Length!=1){File.AppendAllText("V24/report.txt","missing "+id+" "+match.Length+"\n");continue;}
 objects.Add(id,match[0]);}
 if(objects.Count!=ids.Length)return;
 string rev=File.ReadAllText("V24/rev").Trim();
 int count=0;
 using(var r=new BinaryReader(File.OpenRead("V24/shell.bin"))){
 while(r.BaseStream.Position<r.BaseStream.Length){
 int id=r.ReadInt32(),n=r.ReadInt32();if(!objects.ContainsKey(id)){r.BaseStream.Seek(n*12,SeekOrigin.Current);continue;}
 var f=objects[id];
 var v=new Vector3[n];for(int j=0;j<n;j++)v[j]=f.transform.InverseTransformPoint(t.TransformPoint(new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle())));
 var m=new Mesh{name="BL24_"+id,indexFormat=UnityEngine.Rendering.IndexFormat.UInt32};m.vertices=v;m.triangles=Enumerable.Range(0,n).ToArray();m.RecalculateNormals();m.RecalculateBounds();
 if(id==102&&(m.bounds.size-f.sharedMesh.bounds.size).magnitude>.1f)throw new System.Exception("envelope size");
 AssetDatabase.CreateAsset(m,"Assets/BL24"+rev+"_"+id+".asset");f.sharedMesh=m;
 var mr=f.GetComponent<MeshRenderer>();
 if(id==74||id==80){mr.sharedMaterial=objects[63].GetComponent<MeshRenderer>().sharedMaterial;mr.shadowCastingMode=UnityEngine.Rendering.ShadowCastingMode.Off;}
 if(id==76||id==90||id==99||id==93||id==78){
 var mat=new Material(Shader.Find("Standard"));
 mat.color=id==76?new Color(.51f,.39f,.21f):id==90?new Color(.39f,.4f,.4f):id==89?new Color(.80f,.86f,.83f):id==99?new Color(.34f,.215f,.155f):id==78?new Color(.25f,.17f,.12f):new Color(.87f,.86f,.83f);
 mat.SetFloat("_Glossiness",.21f);
 if(id==89){mat.EnableKeyword("_EMISSION");mat.SetColor("_EmissionColor",new Color(.39f,.42f,.39f));}
 AssetDatabase.CreateAsset(mat,"Assets/BL24"+rev+"_"+id+".mat");mr.sharedMaterial=mat;
 }
 count++;}}
 if(count!=ids.Length)throw new System.Exception("mesh count");
 var sharedPath="Assets/Nanhu24SharedGlass.mat";
 var glass=AssetDatabase.LoadAssetAtPath<Material>(sharedPath);
 if(!glass){glass=new Material(AssetDatabase.LoadAssetAtPath<Material>("Assets/EntryGlass23_63.mat"));AssetDatabase.CreateAsset(glass,sharedPath);}
 var glassIds=new[]{0,3,8,31,37,42,48,53,63,69,74,80,89,91,100};
 foreach(var id in glassIds){
 var parts=keys[id].Split('|');
 var filters=all.Where(a=>a.transform.parent.name==parts[1]&&a.name==parts[2]).ToArray();
 if(filters.Length!=1)throw new System.Exception("glass "+id+" count "+filters.Length);
 var renderer=filters[0].GetComponent<MeshRenderer>();
 renderer.sharedMaterial=glass;renderer.shadowCastingMode=UnityEngine.Rendering.ShadowCastingMode.Off;
 }
 File.AppendAllText("V24/report.txt","Glass shared on "+all.Count(a=>a.GetComponent<MeshRenderer>().sharedMaterial==glass)+" meshes\n");
 if(!EditorSceneManager.SaveScene(sc,"Assets/NanhuBlender24.unity"))throw new System.Exception("save");
 File.AppendAllText("V24/report.txt",rev+" saved "+count+"\n");
 }
 var cam=Object.Instantiate(GameObject.Find("Campus").GetComponent<Camera>());cam.orthographic=false;cam.ResetProjectionMatrix();
 var sun=GameObject.Find("Sun").transform;var original=sun.rotation;try{  foreach(int j in Enumerable.Range(0,23)){
 float a=-45*j;
 var target=new Vector3(0,29,0);
 var dir=Quaternion.Euler(0,a,0)*Vector3.back;
 cam.orthographic=j%2==0;cam.orthographicSize=35;
 cam.transform.position=t.TransformPoint(target+dir*160+Vector3.up*(j%2==0?0:2));cam.transform.LookAt(t.TransformPoint(target));cam.fieldOfView=36;
 if(j>=8&&j<11){
 cam.orthographic=false;
 var eye=new[]{new Vector3(61,119,-80),new Vector3(-20,32,0),new Vector3(0,9,90)}[j-8];
 var look=new[]{new Vector3(0,39,0),new Vector3(23,37,0),new Vector3(0,12,33)}[j-8];
 cam.transform.position=t.TransformPoint(eye);cam.transform.LookAt(t.TransformPoint(look));cam.fieldOfView=new float[]{52,68,34}[j-8];a=j==10?180:0;}
 if(j>=11){
 float sx=(j%4==0||j%4==3)?1:-1,sy=j%4<2?-1:1;
 Vector3 corner=j<=14?new Vector3(38.5f*sx,8.6f,32.68f*sy):new Vector3(40.9f*sx,39.8f,34.6f*sy);
 Vector3 off=j<=14?new Vector3(7*sx,-.2f,6*sy):new Vector3(11*sx,2,13*sy);
 cam.orthographic=false;cam.transform.position=t.TransformPoint(corner+off);cam.transform.LookAt(t.TransformPoint(corner));cam.fieldOfView=j<=14?39:49;a=sy>0?180:0;}
 if(j>=19){
 var c=new[]{new Vector3(40,40.19f,-34),new Vector3(-40,30.6f,-34),new Vector3(40,49.8f,34),new Vector3(-40,45,34)}[j-19];
 cam.transform.position=t.TransformPoint(c+new Vector3(Mathf.Sign(c.x)*7,1.07f,Mathf.Sign(c.z)*8));cam.transform.LookAt(t.TransformPoint(c));cam.fieldOfView=32;a=c.z>0?180:0;}
 sun.rotation=t.rotation*Quaternion.Euler(38,a+33,0);
 cam.ResetProjectionMatrix();
 var rt=RenderTexture.GetTemporary(1680,1050,24);cam.targetTexture=rt;cam.aspect=1.6f;
 cam.Render();RenderTexture.active=rt;var tex=new Texture2D(1680,1050,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,1680,1050),0,0);tex.Apply();File.WriteAllBytes((apply?"V24/view":"V24/before")+j+".jpg",tex.EncodeToJPG(97));cam.targetTexture=null;RenderTexture.active=null;RenderTexture.ReleaseTemporary(rt);}
 }finally{sun.rotation=original;Object.DestroyImmediate(cam.gameObject);}
 var sv=EditorWindow.GetWindow<SceneView>();sv.orthographic=false;sv.LookAtDirect(t.TransformPoint(new Vector3(0,28,0)),t.rotation*Quaternion.Euler(10,34,0),57);sv.Focus();sv.Repaint();Debug.Log("BRONZE24 OK");}
}
 




 









// V24: independent soffit axes.




