using UnityEditor;
using UnityEngine;
using UnityEditor.SceneManagement;
using UnityEngine.SceneManagement;
using System.IO;
public static class LibDetail{
 [InitializeOnLoadMethod] static void Init(){EditorApplication.delayCall+=Run;}
 static void Run(){
 var sc=SceneManager.GetActiveScene();
 if(sc.path!="Assets/NanhuStudy.unity"||sc.isDirty||EditorApplication.isPlaying||GameObject.Find("South detail"))return;
 var holder=new GameObject("South detail");holder.transform.SetParent(GameObject.Find("Reported").transform.GetChild(0));
 foreach(var r in JsonUtility.FromJson<MassImport.Data>(File.ReadAllText("Assets/Data/DetailData.json")).rows){
 var go=new GameObject(r.label);go.transform.SetParent(holder.transform);go.transform.position=new Vector3(r.x,0,r.z);
 var vs=new Vector3[r.v.Length/3];var idx=new int[vs.Length];
 for(int i=0;i<vs.Length;i++){vs[i]=new Vector3(r.v[3*i],r.v[3*i+1],r.v[3*i+2]);idx[i]=i;}
 var mesh=new Mesh{name=r.key};mesh.vertices=vs;mesh.triangles=idx;mesh.RecalculateNormals();mesh.RecalculateBounds();
 AssetDatabase.CreateAsset(mesh,"Assets/Campus/Study/"+r.key+".asset");
 go.AddComponent<MeshFilter>().sharedMesh=mesh;
 string k=r.group switch {"Glass2"=>"Lobby","Steps"=>"Terraces","Frames"=>"Cores",_=>"Library"};
 go.AddComponent<MeshRenderer>().sharedMaterial=AssetDatabase.LoadAssetAtPath<Material>("Assets/Campus/Study/"+k+".mat");
 if(r.group=="Steps")go.AddComponent<MeshCollider>().sharedMesh=mesh;
 }
 EditorSceneManager.MarkSceneDirty(sc);EditorSceneManager.SaveScene(sc);AssetDatabase.SaveAssets();
 Debug.Log("Detail saved");EditorApplication.ExecuteMenuItem("Nanhu/Study views");
 }
}
