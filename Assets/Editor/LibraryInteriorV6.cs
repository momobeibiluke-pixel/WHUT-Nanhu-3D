using UnityEngine;
using UnityEditor;
using UnityEngine.SceneManagement;
using UnityEditor.SceneManagement;
using System.IO;
using System.Collections.Generic;
using System.Text;
public static class LibraryInteriorV6{
 const string path="Assets/NanhuLibraryDetail.unity";
 static Vector3 center=new Vector3(44.43f,0,92.47f);
 static Quaternion axis=Quaternion.Euler(0,13.5f,0);
 static Dictionary<string,string> palette=new Dictionary<string,string>{
 {"Stone","C1C4C1"},{"Core","657681"},{"Glass","40596C"},{"Frame","253641"},{"Wood","824B37"},{"Ivory","ECEBE6"},{"Shade","222F36"},{"Cap","BD8460"},{"Copper","A26546"},{"Sky","89B1B7"},{"Lawn","6A885C"},{"Leaves","467058"},{"Sage","729161"},{"Paving","DEDBD1"}};
 [InitializeOnLoadMethod]static void Init(){EditorApplication.delayCall+=()=>{if(!Directory.Exists("Assets/Library/Detail")&&!EditorApplication.isPlaying)Build();};}
 [MenuItem("Nanhu/Interior/Build")]
 static void Build(){
 var old=SceneManager.GetActiveScene();
 if(old.path!=path||Directory.Exists("Assets/Library/Detail"))return;
 var sc=old;
  var root=GameObject.Find("Reported").transform.GetChild(0);
 root.Find("Terraces").gameObject.SetActive(false);
 var orig=root.Find("Library V4");
 orig.Find("Structure").gameObject.SetActive(false);orig.Find("Court").gameObject.SetActive(false);
 root.Find("Atrium V5").gameObject.SetActive(false);
 orig.Find("South portal").gameObject.SetActive(false);orig.Find("North portal").gameObject.SetActive(false);
 palette["Light"]="FFF1D2";palette["Mint"]="D6F6DC";palette["Mat"]="354550";palette["Clear"]="9CC4CD";palette["Brass"]="BC945F";
 palette["Diffuser"]="BAE1E1";palette["Fabric"]="73C18B";palette["Oak"]="BF9268";
 var anchor=root.Find("Interior V6");if(!anchor)anchor=new GameObject("Interior V6").transform;anchor.SetParent(root);anchor.position=center;anchor.rotation=axis;
 var mats=new Dictionary<string,Material>();var groups=new Dictionary<string,Transform>();
 if(!AssetDatabase.IsValidFolder("Assets/Library/Detail"))AssetDatabase.CreateFolder("Assets/Library","Detail");
 foreach(var pair in palette){
 var m=new Material(Shader.Find("Standard"));ColorUtility.TryParseHtmlString("#"+pair.Value,out var c);m.color=c;
 m.SetFloat("_Glossiness",pair.Key=="Glass"?.4f:.1f);
 if(pair.Key=="Light"||pair.Key=="Mint"){m.EnableKeyword("_EMISSION");m.SetColor("_EmissionColor",c*(pair.Key=="Light"?1.2f:.36f));} if(pair.Key=="Clear"||pair.Key=="Fabric"||pair.Key=="Diffuser"){
 m.SetColor("_EmissionColor",c*(pair.Key=="Fabric"?.23f:pair.Key=="Clear"?.035f:.7f));m.EnableKeyword("_EMISSION");
 m.SetFloat("_Mode",2);c.a=pair.Key=="Fabric"?.45f:pair.Key=="Clear"?.21f:.86f;m.color=c;
 m.SetInt("_SrcBlend",5);m.SetInt("_DstBlend",10);m.SetInt("_ZWrite",0);m.EnableKeyword("_ALPHABLEND_ON");m.renderQueue=3000;}
 AssetDatabase.CreateAsset(m,"Assets/Library/Detail/"+pair.Key+".mat");mats[pair.Key]=m;}
 int n=0,tris=0;
 using(var r=new BinaryReader(File.OpenRead("Assets/Data/Interior.bytes"))){
 while(r.BaseStream.Position<r.BaseStream.Length){
 int size=r.ReadInt32(),len=r.ReadInt32();string[] keys=Encoding.UTF8.GetString(r.ReadBytes(size)).Split('/');
 string g=keys[0],mat=keys[1];if(!groups.ContainsKey(g)){groups[g]=new GameObject(g).transform;groups[g].SetParent(anchor,false);}
 var go=new GameObject(mat);go.transform.SetParent(groups[g],false);
 var v=new Vector3[len/3];var ids=new int[v.Length];tris+=len/9;
 for(int i=0;i<v.Length;i++){v[i]=new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle());ids[i]=i;}
 var me=new Mesh{name=g+"-"+mat};me.vertices=v;me.triangles=ids;me.RecalculateNormals();me.RecalculateBounds();
 AssetDatabase.CreateAsset(me,"Assets/Library/Detail/"+(n++)+"-"+me.name+".asset");
 go.AddComponent<MeshFilter>().sharedMesh=me;go.AddComponent<MeshRenderer>().sharedMaterial=mats[mat];}}

var fill=anchor.gameObject.AddComponent<Light>();fill.type=LightType.Point;fill.range=49;fill.intensity=.11f;fill.color=new Color(1,.94f,.81f);
 var lamp=new GameObject("Hall fill");lamp.transform.SetParent(anchor,false);lamp.transform.localPosition=new Vector3(0,15,0);
 var l=lamp.AddComponent<Light>();l.type=LightType.Point;l.range=38;l.intensity=.36f;l.color=new Color(1,.93f,.82f);
 EditorSceneManager.MarkSceneDirty(sc);EditorSceneManager.SaveScene(sc);AssetDatabase.SaveAssets();
 Debug.Log("Interior saved "+tris);EditorApplication.delayCall+=Views;
 }
 [MenuItem("Nanhu/Interior/Render section")]
 static void Views(){
 if(SceneManager.GetActiveScene().path!=path)return;
 var temp=new GameObject("Section inspector");var c=temp.AddComponent<Camera>();c.enabled=false;
 c.clearFlags=CameraClearFlags.SolidColor;c.backgroundColor=new Color(.11f,.16f,.21f);
 var amb=RenderSettings.ambientLight;var sd=QualitySettings.shadowDistance;
 try{
 QualitySettings.shadowDistance=230;
 var qr=axis*Quaternion.Euler(0,90,0);
 c.orthographic=true;c.orthographicSize=37;
 c.transform.SetPositionAndRotation(center+Vector3.up*30-qr*Vector3.forward*115,qr);
 c.nearClipPlane=115;c.farClipPlane=155;RenderSettings.ambientLight=new Color(.52f,.54f,.57f);

 Draw(c,"V6Section");
 c.orthographic=false;c.nearClipPlane=.06f;c.farClipPlane=500;
 void Shot(string title,float x,float y,float z,float yaw,float pitch,float fov){
 c.fieldOfView=fov;c.transform.SetPositionAndRotation(center+axis*new Vector3(x,y,z),axis*Quaternion.Euler(pitch,yaw,0));Draw(c,"V6"+title);}
 Shot("Hall",-16,8,-10,57,-10,77);
 Shot("Stair",7,9,-3,125,-5,80);
 Shot("Spiral",-32,8,1,129,-9,72);
 Shot("Gallery",0,8,-17,0,-4,67);
 Shot("Door",3,7.6f,-36.9f,-14,-5,62);
 Shot("Desk",-8,6.5f,-9,38,8,69);Shot("Upper",0,64,-6,0,80,74);
 RenderSettings.ambientLight=amb;c.backgroundColor=new Color(.63f,.76f,.86f);
 Shot("Front",0,9,-70,0,-8,45);
 Shot("Whole",84,50,-131,-32,10,42);
 Debug.Log("Interior views finished");
 }finally{RenderSettings.ambientLight=amb;QualitySettings.shadowDistance=sd;Object.DestroyImmediate(temp);}
 }
 static void Look(float x,float y,float z,float yaw,float pitch){
 var q=axis*Quaternion.Euler(pitch,yaw,0);SceneView.lastActiveSceneView?.LookAt(center+axis*new Vector3(x,y,z)+q*Vector3.forward*10,q,5,false,true);}
 [MenuItem("Nanhu/Interior/01 Doors")]static void Doors(){Look(3,7.6f,-36.9f,-14,-5);}
 [MenuItem("Nanhu/Interior/02 Stairs")]static void Stairs(){Look(7,9,-3,125,-5);}
 [MenuItem("Nanhu/Interior/03 Spiral")]static void Spiral(){Look(-32,8,1,129,-9);}
 [MenuItem("Nanhu/Interior/04 Hall")]static void Hall(){Look(-16,8,-10,57,-10);}
 static void Draw(Camera c,string name){
 foreach(var label in GameObject.Find("Library V4").GetComponentsInChildren<GateLetters>())label.Bind();var rt=RenderTexture.GetTemporary(2800,2200,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,4);var prev=RenderTexture.active;
 try{c.targetTexture=rt;c.Render();RenderTexture.active=rt;var t=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);t.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);t.Apply();File.WriteAllBytes(name+".png",t.EncodeToPNG());Object.DestroyImmediate(t);}
 finally{c.targetTexture=null;RenderTexture.active=prev;RenderTexture.ReleaseTemporary(rt);}
 }
}


