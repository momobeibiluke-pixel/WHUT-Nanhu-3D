using UnityEditor;
using UnityEngine;
using System.IO;
public class StudySmoke {
 [InitializeOnLoadMethod] static void Check(){
 if(SessionState.GetBool("CampusRun",false)){EditorApplication.update+=Tick;return;}
 if(!File.Exists("TestRequested"))return;
 EditorApplication.delayCall+=()=>{
 var s=UnityEngine.SceneManagement.SceneManager.GetActiveScene();
 if(s.path!="Assets/NanhuStudy.unity"||s.isDirty||EditorApplication.isPlaying)return;
 File.Move("TestRequested","TestStarted");
 SessionState.SetBool("CampusRun",true);EditorApplication.isPlaying=true;
 };
 }
 static void Tick(){
 if(!EditorApplication.isPlaying||Time.time<1)return;
 EditorApplication.update-=Tick;
 var c=Object.FindFirstObjectByType<NanhuOrbit>();
 Debug.Log("Orbit test: "+(c&&c.enabled&&c.GetComponent<Camera>().enabled)+" position "+c.transform.position);
 SessionState.SetBool("CampusRun",false);EditorApplication.isPlaying=false;
 }
}
