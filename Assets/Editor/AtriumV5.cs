using UnityEngine;
using UnityEditor;
using UnityEngine.SceneManagement;
using UnityEditor.SceneManagement;
using System.IO;
using System.Collections.Generic;
using System.Text;
public static class AtriumV5{
 const string path="Assets/NanhuAtrium.unity";
 static Vector3 center=new Vector3(44.43f,0,92.47f);
 static Quaternion axis=Quaternion.Euler(0,13.5f,0);
 static Dictionary<string,string> palette=new Dictionary<string,string>{
 {"Stone","C1C4C1"},{"Core","657681"},{"Glass","40596C"},{"Frame","253641"},{"Wood","824B37"},{"Ivory","ECEBE6"},{"Shade","222F36"},{"Cap","BD8460"},{"Copper","A26546"},{"Sky","89B1B7"},{"Lawn","6A885C"},{"Leaves","467058"},{"Sage","729161"},{"Paving","DEDBD1"}};
 [InitializeOnLoadMethod]static void Init(){EditorApplication.delayCall+=()=>{if(!File.Exists(path)&&!EditorApplication.isPlaying)Build();};}
 [MenuItem("Nanhu/Atrium/Build")]
 static void Build(){
 var old=SceneManager.GetActiveScene();
 if(old.path!="Assets/NanhuLibrary.unity"||old.isDirty||File.Exists(path))return;
 if(!AssetDatabase.CopyAsset(old.path,path))return;
 var sc=EditorSceneManager.OpenScene(path);
 var root=GameObject.Find("Reported").transform.GetChild(0);
 root.Find("Terraces").gameObject.SetActive(false);
 var orig=root.Find("Library V4");
 orig.Find("Structure").gameObject.SetActive(false);orig.Find("Court").gameObject.SetActive(false);
 palette["Diffuser"]="BAE1E1";palette["Fabric"]="73C18B";palette["Oak"]="BF9268";
 var anchor=new GameObject("Atrium V5").transform;anchor.SetParent(root);anchor.position=center;anchor.rotation=axis;
 var mats=new Dictionary<string,Material>();var groups=new Dictionary<string,Transform>();
 if(!AssetDatabase.IsValidFolder("Assets/Library/Atrium"))AssetDatabase.CreateFolder("Assets/Library","Atrium");
 foreach(var pair in palette){
 var m=new Material(Shader.Find("Standard"));ColorUtility.TryParseHtmlString("#"+pair.Value,out var c);m.color=c;
 m.SetFloat("_Glossiness",pair.Key=="Glass"?.4f:.1f);
 if(pair.Key=="Fabric"||pair.Key=="Diffuser"){
 m.SetColor("_EmissionColor",c*(pair.Key=="Fabric"?.23f:.7f));m.EnableKeyword("_EMISSION");
 m.SetFloat("_Mode",2);c.a=pair.Key=="Fabric"?.46f:.86f;m.color=c;
 m.SetInt("_SrcBlend",5);m.SetInt("_DstBlend",10);m.SetInt("_ZWrite",0);m.EnableKeyword("_ALPHABLEND_ON");m.renderQueue=3000;}
 AssetDatabase.CreateAsset(m,"Assets/Library/Atrium/"+pair.Key+".mat");mats[pair.Key]=m;}
 int n=0,tris=0;
 using(var r=new BinaryReader(File.OpenRead("Assets/Data/Atrium.bytes"))){
 while(r.BaseStream.Position<r.BaseStream.Length){
 int size=r.ReadInt32(),len=r.ReadInt32();string[] keys=Encoding.UTF8.GetString(r.ReadBytes(size)).Split('/');
 string g=keys[0],mat=keys[1];if(!groups.ContainsKey(g)){groups[g]=new GameObject(g).transform;groups[g].SetParent(anchor,false);}
 var go=new GameObject(mat);go.transform.SetParent(groups[g],false);
 var v=new Vector3[len/3];var ids=new int[v.Length];tris+=len/9;
 for(int i=0;i<v.Length;i++){v[i]=new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle());ids[i]=i;}
 var me=new Mesh{name=g+"-"+mat};me.vertices=v;me.triangles=ids;me.RecalculateNormals();me.RecalculateBounds();
 AssetDatabase.CreateAsset(me,"Assets/Library/Atrium/"+(n++)+"-"+me.name+".asset");
 go.AddComponent<MeshFilter>().sharedMesh=me;go.AddComponent<MeshRenderer>().sharedMaterial=mats[mat];}}

 EditorSceneManager.MarkSceneDirty(sc);EditorSceneManager.SaveScene(sc);AssetDatabase.SaveAssets();
 Debug.Log("Atrium saved "+tris);EditorApplication.delayCall+=Views;
 }
 [MenuItem("Nanhu/Atrium/Render section")]
 static void Views(){
 if(SceneManager.GetActiveScene().path!=path)return;
 var temp=new GameObject("Section inspector");var c=temp.AddComponent<Camera>();c.enabled=false;
 c.clearFlags=CameraClearFlags.SolidColor;c.backgroundColor=new Color(.11f,.16f,.21f);
 var amb=RenderSettings.ambientLight;var sd=QualitySettings.shadowDistance;
 try{
 QualitySettings.shadowDistance=230;
 var qr=axis*Quaternion.Euler(0,90,0);
 c.orthographic=true;c.orthographicSize=35;
 c.transform.SetPositionAndRotation(center+Vector3.up*30-qr*Vector3.forward*115,qr);
 c.nearClipPlane=115;c.farClipPlane=155;RenderSettings.ambientLight=new Color(.72f,.74f,.76f);
 Draw(c,"V5Section");
 c.orthographic=false;c.nearClipPlane=.08f;c.farClipPlane=360;c.fieldOfView=77;
 c.transform.SetPositionAndRotation(center+axis*new Vector3(-20,7,-8),axis*Quaternion.Euler(-15,69,0));Draw(c,"V5Hall");
 RenderSettings.ambientLight=amb;c.fieldOfView=64;
 c.transform.SetPositionAndRotation(center+axis*new Vector3(0,69,-7),axis*Quaternion.Euler(80,0,0));Draw(c,"V5Court");
 Debug.Log("V5 views ready");
 }finally{RenderSettings.ambientLight=amb;QualitySettings.shadowDistance=sd;Object.DestroyImmediate(temp);}
 }
 static void Draw(Camera c,string name){
 foreach(var label in GameObject.Find("Library V4").GetComponentsInChildren<GateLetters>())label.Bind();var rt=RenderTexture.GetTemporary(2800,2200,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,4);var prev=RenderTexture.active;
 try{c.targetTexture=rt;c.Render();RenderTexture.active=rt;var t=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);t.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);t.Apply();File.WriteAllBytes(name+".png",t.EncodeToPNG());Object.DestroyImmediate(t);}
 finally{c.targetTexture=null;RenderTexture.active=prev;RenderTexture.ReleaseTemporary(rt);}
 }
}


