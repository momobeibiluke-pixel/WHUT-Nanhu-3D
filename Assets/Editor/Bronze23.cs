using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;
using System.IO;
using System.Linq;
public static class Bronze23{
 [InitializeOnLoadMethod] static void Init(){EditorApplication.delayCall+=Run;}
 static void Run(){
 var sc=SceneManager.GetActiveScene();
 if(!File.Exists("Modeling/Library/V23/request")||sc.isDirty||!sc.path.StartsWith("Assets/NanhuBlender")||!(sc.name=="NanhuBlender22"||sc.name=="NanhuBlender23"))return;
 File.Delete("Modeling/Library/V23/request");
 var t=GameObject.Find("Library V4").transform;
 if(sc.name=="NanhuBlender22"){
 var all=t.parent.GetComponentsInChildren<MeshFilter>(true);
 var oldWhite=all.Single(a=>a.sharedMesh&&a.sharedMesh.name=="BL16_102").sharedMesh;
 var keys=File.ReadAllLines("Modeling/Library/V23/keys.txt");
 var ids=new[]{63,64,68,69,70,71,72,112};
 var objects=ids.ToDictionary(id=>id,id=>all.Single(a=>a.gameObject.activeInHierarchy&&a.sharedMesh&&a.transform.parent.name==keys[id].Split('|')[1]&&a.name==keys[id].Split('|')[2]));
 foreach(var line in File.ReadAllLines("Modeling/Library/V23/parts.tsv")){
 var cols=line.Split((char)9);if(int.Parse(cols[0])<251||int.Parse(cols[0])>252)continue;var label=cols[1];var child=t.Find(label);
 if(!child){child=new GameObject(label).transform;child.SetParent(t,false);
 child.gameObject.AddComponent<MeshRenderer>().sharedMaterial=objects[int.Parse(cols[2])].GetComponent<MeshRenderer>().sharedMaterial;
 child.gameObject.AddComponent<MeshFilter>();}
 var ci=System.Globalization.CultureInfo.InvariantCulture;
 child.localPosition=new Vector3(float.Parse(cols[3],ci),float.Parse(cols[4],ci),float.Parse(cols[5],ci));
 objects.Add(int.Parse(cols[0]),child.GetComponent<MeshFilter>());
 }
 int count=0;
 using(var r=new BinaryReader(File.OpenRead("Modeling/Library/V23/shell.bin"))){
 while(r.BaseStream.Position<r.BaseStream.Length){
 int id=r.ReadInt32(),n=r.ReadInt32();if(!objects.ContainsKey(id)){r.BaseStream.Seek(n*12,SeekOrigin.Current);continue;}
 var f=objects[id];
 var v=new Vector3[n];for(int j=0;j<n;j++)v[j]=f.transform.InverseTransformPoint(t.TransformPoint(new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle())));
 var m=new Mesh{name="BL23_"+id,indexFormat=UnityEngine.Rendering.IndexFormat.UInt32};m.vertices=v;m.triangles=Enumerable.Range(0,n).ToArray();m.RecalculateNormals();m.RecalculateBounds();
 var path="Assets/BL23Entry_"+id+".asset";var existing=AssetDatabase.LoadAssetAtPath<Mesh>(path);if(existing){EditorUtility.CopySerialized(m,existing);EditorUtility.SetDirty(existing);AssetDatabase.SaveAssetIfDirty(existing);f.sharedMesh=existing;}else{AssetDatabase.CreateAsset(m,path);f.sharedMesh=m;}
 if(id!=112 && id<200){
 var mat=new Material(Shader.Find("Standard"));
 var mr=f.GetComponent<MeshRenderer>();
 mat.color=new Color(.27f,.26f,.245f);
 mat.SetFloat("_Glossiness",.46f);
 if(id==63||id==69){
 mat.SetFloat("_Mode",3);
 mat.SetOverrideTag("RenderType","Transparent");
 mat.SetInt("_SrcBlend",1);mat.SetInt("_DstBlend",10);mat.SetInt("_ZWrite",0);
 mat.EnableKeyword("_ALPHAPREMULTIPLY_ON");mat.renderQueue=3000;
 mat.color=new Color(.85f,.86f,.83f,id==63?.16f:.09f);
 mat.SetFloat("_Glossiness",.84f);
 mat.SetFloat("_SpecularHighlights",0);mat.EnableKeyword("_SPECULARHIGHLIGHTS_OFF");
 mr.shadowCastingMode=UnityEngine.Rendering.ShadowCastingMode.Off;
 }else if(id==70){mat.color=new Color(.67f,.54f,.35f);mat.SetFloat("_Metallic",.65f);}
 else if(id==72){mat.color=Color.white;mat.EnableKeyword("_EMISSION");mat.SetColor("_EmissionColor",new Color(3.8f,3.65f,3.35f));mr.shadowCastingMode=UnityEngine.Rendering.ShadowCastingMode.Off;}
 AssetDatabase.CreateAsset(mat,"Assets/EntryGlass23_"+id+".mat");mr.sharedMaterial=mat;
 }
 count++;}}
 if(count!=objects.Count)throw new System.Exception("count");
 }
 for(int floor=0;floor<2;floor++)for(int k=-1;k<=1;k++){
 var label="Lobby lighting 23 "+floor+" "+k;
 var child=t.Find(label);
 if(!child){child=new GameObject(label).transform;child.SetParent(t,false);child.gameObject.AddComponent<Light>();}
 child.localPosition=new Vector3(k*8,9.1f+floor*4.9f,-22.3f);
 var light=child.GetComponent<Light>();light.type=LightType.Point;
 light.range=9f*t.lossyScale.x;light.color=floor==0?new Color(1,.82f,.62f):new Color(1,.94f,.84f);
 light.renderMode=LightRenderMode.ForcePixel;light.intensity=floor==0?1.4f:1.12f;light.shadows=LightShadows.None;
 }
 if(!EditorSceneManager.SaveScene(sc,"Assets/NanhuBlender23.unity"))throw new System.Exception("V23 save failed");
 var cam=Object.Instantiate(GameObject.Find("Campus").GetComponent<Camera>());cam.orthographic=false;cam.ResetProjectionMatrix();
 var sun=GameObject.Find("Sun").transform;var original=sun.rotation;try{  foreach(int j in new[]{0,1,2,3}){
 var pos=new[]{new Vector3(0,6.85f,-55.4f),new Vector3(0,7.5f,-41),new Vector3(12.3f,8,-38.8f),new Vector3(4,7.6f,-33)}[j];
 var aim=new[]{new Vector3(0,16,-33),new Vector3(0,10,-26.8f),new Vector3(0,13.3f,-33),new Vector3(0,8.3f,-26.8f)}[j];
 sun.rotation=t.rotation*Quaternion.Euler(21,20,0);
 cam.transform.position=t.TransformPoint(pos);cam.transform.LookAt(t.TransformPoint(aim));cam.fieldOfView=new float[]{50,54,70,52}[j];
 var rt=RenderTexture.GetTemporary(1680,1200,24);cam.targetTexture=rt;cam.aspect=1.4f;
 if(j==0){cam.transform.rotation=t.rotation;cam.fieldOfView=2*Mathf.Atan(9.57f/18.95f)*Mathf.Rad2Deg;var pr=cam.projectionMatrix;pr.m02=.031f;pr.m12=7.98f/9.57f;cam.projectionMatrix=pr;}else cam.ResetProjectionMatrix();
 var signs=t.parent.GetComponentsInChildren<MeshFilter>(true).Where(a=>a.sharedMesh && (a.sharedMesh.name=="BL12_103" || (a.transform.parent.name=="Approach" && a.name=="Paving"))).Select(a=>a.GetComponent<MeshRenderer>()).Where(a=>a.enabled).ToArray();try{if(j<=1)foreach(var sign in signs)sign.enabled=false;cam.Render();}finally{foreach(var sign in signs)sign.enabled=true;}RenderTexture.active=rt;var tex=new Texture2D(1680,1200,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,1680,1200),0,0);tex.Apply();File.WriteAllBytes("Modeling/Library/V23/view"+j+".jpg",tex.EncodeToJPG(97));cam.targetTexture=null;RenderTexture.active=null;RenderTexture.ReleaseTemporary(rt);}
 }finally{sun.rotation=original;Object.DestroyImmediate(cam.gameObject);}
 var sv=EditorWindow.GetWindow<SceneView>();sv.orthographic=false;sv.LookAtDirect(t.TransformPoint(new Vector3(0,10,-28)),t.rotation*Quaternion.Euler(-10,-10,0),9);sv.Focus();sv.Repaint();Debug.Log("BRONZE23 OK");}
}
 




 









// V23: independent soffit axes.


