using UnityEngine;
using UnityEditor;
using UnityEngine.SceneManagement;
using UnityEditor.SceneManagement;
using System.IO;
using System.Collections.Generic;
using System.Text;
public static class LibraryGarden{
 [InitializeOnLoadMethod]static void Init(){EditorApplication.delayCall+=Build;}
 static void Build(){
 var sc=SceneManager.GetActiveScene();
 if(sc.path!="Assets/NanhuLibrary.unity"||sc.isDirty||EditorApplication.isPlaying||GameObject.Find("Terrace beds"))return;
 var anchor=GameObject.Find("Library V4").transform;
 var mats=new Dictionary<string,Material>();var groups=new Dictionary<string,Transform>();
 foreach(var m in new[]{"Stone","Shade","Wood","Sage","Leaves","Lawn","Cap","Paving"})mats[m]=AssetDatabase.LoadAssetAtPath<Material>("Assets/Library/Structure/"+m+".mat");
 int n=100,tris=0;
 using(var r=new BinaryReader(File.OpenRead("Assets/Data/Garden.bytes"))){
 while(r.BaseStream.Position<r.BaseStream.Length){
 int size=r.ReadInt32(),len=r.ReadInt32();string[] keys=Encoding.UTF8.GetString(r.ReadBytes(size)).Split('/');
 string g=keys[0],mat=keys[1];if(!groups.ContainsKey(g)){groups[g]=new GameObject(g).transform;groups[g].SetParent(anchor,false);}
 var go=new GameObject(mat);go.transform.SetParent(groups[g],false);
 var v=new Vector3[len/3];var ids=new int[v.Length];tris+=len/9;
 for(int i=0;i<v.Length;i++){v[i]=new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle());ids[i]=i;}
 var me=new Mesh{name=g+"-"+mat};me.vertices=v;me.triangles=ids;me.RecalculateNormals();me.RecalculateBounds();
 AssetDatabase.CreateAsset(me,"Assets/Library/Structure/"+(n++)+"-"+me.name+".asset");
 go.AddComponent<MeshFilter>().sharedMesh=me;go.AddComponent<MeshRenderer>().sharedMaterial=mats[mat];}}
 
 void Label(string content,float y,float z,float yaw,float height,Color color){
 var t=new GameObject("Library inscription");t.transform.SetParent(anchor,false);
 t.transform.localPosition=new Vector3(0,y,z);t.transform.localRotation=Quaternion.Euler(0,yaw,0);
 var tm=t.AddComponent<TextMesh>();tm.anchor=TextAnchor.MiddleCenter;tm.alignment=TextAlignment.Center;tm.text=content;tm.color=color;tm.fontSize=110;tm.characterSize=height/11;
 t.AddComponent<GateLetters>();}
 Label("圖 書 館",7.99f,-37.24f,0,2.53f,new Color(.26f,.26f,.26f));
 Label("圖 書 館",8.08f,-37.41f,0,2.53f,new Color(.99f,.98f,.94f));
 var marker=new GameObject("Boxue Plaza marker");
 marker.transform.SetParent(anchor,false);
 marker.transform.localPosition=new Vector3(0,0,70);
 marker.AddComponent<MeshFilter>().sharedMesh=AssetDatabase.LoadAssetAtPath<Mesh>("Assets/PlazaMarker.asset");
 var finishes=System.Array.ConvertAll(new[]{"Shade","Stone","Brass"},k=>AssetDatabase.LoadAssetAtPath<Material>("Assets/Library/Detail/"+k+".mat"));
 marker.AddComponent<MeshRenderer>().sharedMaterials=finishes;
 EditorSceneManager.MarkSceneDirty(sc);EditorSceneManager.SaveScene(sc);AssetDatabase.SaveAssets();
 Debug.Log("Garden ready "+tris);
 EditorApplication.delayCall+=()=>EditorApplication.ExecuteMenuItem("Nanhu/Library/Render");
 }
}
