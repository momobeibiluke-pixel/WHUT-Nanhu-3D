using UnityEngine;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine.SceneManagement;
using System.IO;
public static class NanhuReview{
 [InitializeOnLoadMethod] static void Begin(){EditorApplication.delayCall+=()=>{
 var s=SceneManager.GetActiveScene();
 if(s.path!="Assets/NanhuCampus.unity"||s.isDirty||EditorApplication.isPlaying||!File.Exists("RefreshCampus.once"))return;
 File.Move("RefreshCampus.once","RefreshCampus.done");var m=AssetDatabase.LoadAssetAtPath<Material>("Assets/Campus/Buildings/Roof.mat");ColorUtility.TryParseHtmlString("#BDC5C6",out var c);m.color=c;EditorUtility.SetDirty(m);AssetDatabase.SaveAssets();
 EditorApplication.ExecuteMenuItem("Nanhu/V3 views");
 };}
 static void Frame(float x,float y,float z,float a,float pitch,float size){
 var p=Quaternion.Euler(0,13.5f,0)*new Vector3(x,y,z);
 SceneView.lastActiveSceneView.LookAt(p,Quaternion.Euler(pitch,a,0),size,false,true);
 }
 [MenuItem("Nanhu/Views/01 Boxue")]
 static void B(){Frame(21,10,350,13.5f,6,103);}
 [MenuItem("Nanhu/Views/02 Cluster")]
 static void C(){Frame(-5,0,364,16,37,285);}
 [MenuItem("Nanhu/Views/03 Arena")]
 static void A(){Frame(-148,6,-389,39,10,80);}
 [MenuItem("Nanhu/Views/04 South gate")]
 static void S(){Frame(15.6f,5,-622,13.5f,5,47);}
 [MenuItem("Nanhu/Views/05 Xiongchu gate")]
 static void N(){SceneView.lastActiveSceneView.LookAt(new Vector3(584,1.6f,411.32f),Quaternion.Euler(4,-129.55f,0),19,false,true);}
}

