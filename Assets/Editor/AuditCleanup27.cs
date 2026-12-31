using System.IO;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;
using System.Linq;
public static class AuditCleanup27 {
 [InitializeOnLoadMethod] static void Init(){EditorApplication.delayCall+=Check;}
 static void Check(){
 const string dir="Cleanup27/", target="Assets/Scenes/NanhuMain.unity";
 if(!File.Exists(dir+"request")||EditorApplication.isPlaying)return;
 var s=SceneManager.GetActiveScene();
 if(s.path!=target||SceneManager.sceneCount!=1||s.isDirty){File.WriteAllText(dir+"blocked",s.path+" "+s.isDirty);return;}
 var mode=File.ReadAllText(dir+"request").Trim();File.Delete(dir+"request");
 if(mode=="after")s=EditorSceneManager.OpenScene(target,OpenSceneMode.Single);
 var keep=new[]{"Assets/Scenes/NanhuDistrict.unity",target,"Assets/Scenes/NanhuWhite.unity","Assets/Scenes/NanhuSurvey.unity"};
 var deps=AssetDatabase.GetDependencies(keep,true).OrderBy(x=>x).ToArray();
 File.WriteAllLines(dir+mode+".deps",deps);
 var all=s.GetRootGameObjects().SelectMany(x=>x.GetComponentsInChildren<Transform>(true)).ToArray();
 var ms=all.Select(x=>x.GetComponent<MeshFilter>()).Where(m=>m).ToArray();
 var rs=all.Select(x=>x.GetComponent<MeshRenderer>()).Where(r=>r).ToArray();
 var box=GameObject.Find("Boxue refined").transform;
 int blocked=0;Physics.SyncTransforms();
 for(int x=-5;x<=5;x++)for(int h=1;h<=15;h++)foreach(var hit in Physics.RaycastAll(box.TransformPoint(new Vector3(x,h,32)),box.forward,31))if(hit.transform.IsChildOf(box.parent))blocked++;
 string line=$"objects {all.Length} meshes {ms.Length} nullMeshes {ms.Count(m=>!m.sharedMesh)} renderers {rs.Length} nullMaterials {rs.Sum(r=>r.sharedMaterials.Count(m=>!m||!m.shader))} missingScripts {all.Sum(x=>GameObjectUtility.GetMonoBehavioursWithMissingScriptCount(x.gameObject))} deps {deps.Length} blocked {blocked} dirty {s.isDirty}";
 File.WriteAllText(dir+mode+".txt",line);
 Debug.Log(line);
 }
}
// Verify after cleanup
