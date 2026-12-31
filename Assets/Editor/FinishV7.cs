using UnityEngine;
using UnityEditor;
using UnityEngine.SceneManagement;
using UnityEditor.SceneManagement;
using System.IO;
using System.Collections.Generic;
using System.Text;
public static class FinishV7{
 const string path="Assets/NanhuLibraryV7.unity";
 static Vector3 center=new Vector3(44.43f,0,92.47f);
 static Quaternion axis=Quaternion.Euler(0,13.5f,0);

 [InitializeOnLoadMethod]static void Init(){EditorApplication.delayCall+=()=>{if(!EditorApplication.isPlaying&&!File.Exists(path))Build();};}
 [MenuItem("Nanhu/Finish/Create")]
 static void Build(){
 var old=SceneManager.GetActiveScene();
 if((old.path!="Assets/NanhuFinish.unity"&&old.path!="Assets/NanhuLibraryDetail.unity")||old.isDirty||File.Exists(path))return;
 if(!AssetDatabase.CopyAsset("Assets/NanhuLibraryDetail.unity",path))return;
 var sc=EditorSceneManager.OpenScene(path);
 var root=GameObject.Find("Reported").transform.GetChild(0);
 var orig=root.Find("Library V4");
 foreach(var k in new[]{"South fins","East bronze screen","West bronze screen"})orig.Find(k).gameObject.SetActive(false);
 var anchor=new GameObject("Envelope V7").transform;anchor.SetParent(root);anchor.position=center;anchor.rotation=axis;
 var mats=new Dictionary<string,Material>();var groups=new Dictionary<string,Transform>();
 if(!AssetDatabase.IsValidFolder("Assets/Campus/Facades"))AssetDatabase.CreateFolder("Assets/Campus","Facades");
 var colors=new Dictionary<string,string>{{"Glass","405776"},{"Frame","29363D"},{"Green","405934"},{"Olive","779155"},{"White","E2E1DA"},{"Reveal","BCB9B3"},{"Clay","A36341"},{"Oxide","563527"},{"Russet","81472E"},{"Amber","BF8656"}};
 foreach(var kv in colors){
 var m=new Material(Shader.Find("Standard"));ColorUtility.TryParseHtmlString("#"+kv.Value,out var color);m.color=color;m.SetFloat("_Glossiness",kv.Key=="Glass"?.57f:.19f);
 if(kv.Key=="Amber"||kv.Key=="Clay"||kv.Key=="Russet"){m.EnableKeyword("_EMISSION");m.SetColor("_EmissionColor",color*.44f);}
 AssetDatabase.CreateAsset(m,"Assets/Campus/Facades/"+kv.Key+".mat");mats[kv.Key]=m;}
  int n=0,tris=0;
 using(var r=new BinaryReader(File.OpenRead("Assets/Data/Finish.bytes"))){
 while(r.BaseStream.Position<r.BaseStream.Length){
 int size=r.ReadInt32(),len=r.ReadInt32();string[] keys=Encoding.UTF8.GetString(r.ReadBytes(size)).Split('/');
 string g=keys[0],mat=keys[1];if(!groups.ContainsKey(g)){groups[g]=new GameObject(g).transform;groups[g].SetParent(anchor,false);}
 var go=new GameObject(mat);go.transform.SetParent(groups[g],false);
 var v=new Vector3[len/3];var ids=new int[v.Length];tris+=len/9;
 for(int i=0;i<v.Length;i++){v[i]=new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle());ids[i]=i;}
 var me=new Mesh{name=g+"-"+mat};me.vertices=v;me.triangles=ids;me.RecalculateNormals();me.RecalculateBounds();
 AssetDatabase.CreateAsset(me,"Assets/Campus/Facades/"+(n++)+"-"+me.name+".asset");
 go.AddComponent<MeshFilter>().sharedMesh=me;go.AddComponent<MeshRenderer>().sharedMaterial=mats[mat];}}


 var inside=root.Find("Interior V6");
 var swaps=new Dictionary<string,Material>();
 foreach(var r in inside.GetComponentsInChildren<MeshRenderer>()){
 var oldmat=r.sharedMaterial;if(!oldmat)continue;var k=oldmat.name;
 if(!swaps.ContainsKey(k)){
 var m=new Material(oldmat);
 if(k=="Fabric"||k=="Mint"||k=="Paving"||k=="Oak"||k=="Ivory"||k=="Glass"||k=="Wood"){
 m.EnableKeyword("_EMISSION");
 var f=k=="Mint"?.7f:k=="Fabric"?.45f:k=="Glass"?.055f:k=="Wood"?.08f:.22f;
 m.SetColor("_EmissionColor",m.color*f);}
 if(k=="Fabric"){m.color=new Color(.39f,.79f,.57f,.32f);}
 if(k=="Glass"){m.SetFloat("_Glossiness",.65f);}
 if(k=="Clear"){m.color=new Color(.62f,.82f,.87f,.14f);}
 swaps.Add(k,m);AssetDatabase.CreateAsset(m,"Assets/Campus/Facades/Inside-"+k+".mat");}
 r.sharedMaterial=swaps[k];}
 foreach(var lamp in inside.GetComponentsInChildren<Light>())lamp.intensity=lamp.gameObject.name=="Hall fill"?.16f:.04f;
 void Fill(float x,float y,float z,float range,float power){
 var g=new GameObject("Soft interior fill");g.transform.SetParent(anchor,false);g.transform.localPosition=new Vector3(x,y,z);
 var l=g.AddComponent<Light>();l.type=LightType.Point;l.range=range;l.intensity=power;l.color=new Color(1,.945f,.85f);l.renderMode=LightRenderMode.ForcePixel;}
 Fill(-10,13,-6,28,.68f);Fill(10,14,6,28,.68f);Fill(0,10,-27,19,.84f);Fill(0,9,27,16,.8f);Fill(-18,15,9,22,.6f);Fill(19,13,-9,24,.62f);
 var sun=GameObject.Find("Sun").GetComponent<Light>();sun.transform.rotation=Quaternion.Euler(41,-12,0);sun.intensity=.87f;sun.shadowStrength=.68f;sun.shadowBias=.025f;sun.shadowNormalBias=.2f;
 RenderSettings.ambientLight=new Color(.44f,.47f,.52f);
 EditorSceneManager.MarkSceneDirty(sc);EditorSceneManager.SaveScene(sc);AssetDatabase.SaveAssets();
 Debug.Log("Finish saved "+tris);EditorApplication.delayCall+=Render;
 }
 [MenuItem("Nanhu/Finish/Compare")]
 static void Render(){
 var go=new GameObject("Review only"){hideFlags=HideFlags.HideAndDontSave};var c=go.AddComponent<Camera>();c.enabled=false;
 var axis=Quaternion.Euler(0,13.5f,0);var center=new Vector3(44.43f,0,92.47f);
 var sd=QualitySettings.shadowDistance;var prev=RenderTexture.active;
 try{QualitySettings.shadowDistance=280;c.clearFlags=CameraClearFlags.SolidColor;c.backgroundColor=new Color(.5f,.68f,.82f);
 foreach(var l in GameObject.Find("Library V4").GetComponentsInChildren<GateLetters>())l.Bind();
 void Shot(int n,float x,float y,float z,float yaw,float pitch,float width,float cy,int h){
 c.transform.SetPositionAndRotation(center+axis*new Vector3(x,y,z),axis*Quaternion.Euler(pitch,yaw,0));
 var rt=RenderTexture.GetTemporary(1700,h,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,4);
 try{c.targetTexture=rt;float w=width*.5f,d=h*w/1700f;
 c.projectionMatrix=Matrix4x4.Frustum(-w,w,cy-d,cy+d,1,450);if(n==70)c.projectionMatrix=Matrix4x4.Frustum(-w*7.6f,w*7.6f,(cy-d)*7.6f,(cy+d)*7.6f,7.6f,450);
 c.Render();RenderTexture.active=rt;var t=new Texture2D(1700,h,TextureFormat.RGB24,false);t.ReadPixels(new Rect(0,0,1700,h),0,0);t.Apply();File.WriteAllBytes("After"+n+".png",t.EncodeToPNG());Object.DestroyImmediate(t);}
 finally{c.targetTexture=null;RenderTexture.active=prev;RenderTexture.ReleaseTemporary(rt);}}
 Shot(62,0,3,-150,0,0,.91f,.26f,1202);
 Shot(63,0,5,-85,0,0,1.23f,.12f,717);
 Shot(66,121,4,0,-90,0,1.48f,.335f,1202);
 Shot(72,104,15,6,-90,0,1.04f,.39f,1185);
 Shot(70,0,7.6f,-44.5f,0,0,3.58f,.90f,1211);
 Shot(77,-18,10,-11,55,0,1.65f,.22f,1702);
 Shot(64,-102,6,-134,37,0,1.12f,.22f,1133);
 Debug.Log("Final 7 rendered");}finally{QualitySettings.shadowDistance=sd;Object.DestroyImmediate(go);}}
}

