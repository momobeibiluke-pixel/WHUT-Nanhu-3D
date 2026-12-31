using UnityEngine;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine.SceneManagement;
using System.IO;
public class CampusView {
 [InitializeOnLoadMethod] static void Once(){EditorApplication.delayCall+=()=>{if(!File.Exists("Campus.png")&&!EditorApplication.isPlaying)Export();};}
 [MenuItem("Nanhu/Render campus")]
 static void Export(){
 var scene=SceneManager.GetActiveScene();
 if(scene.path!="Assets/Scenes/NanhuWhite.unity"||scene.isDirty)return;
 var cam=GameObject.Find("Campus").GetComponent<Camera>();
 var sun=GameObject.Find("Sun").GetComponent<Light>();
 RenderSettings.ambientLight=new Color(.32f,.37f,.44f);
 sun.intensity=.85f;sun.transform.rotation=Quaternion.Euler(34,-52,0);sun.shadowStrength=.76f;
 cam.orthographicSize=675;
 EditorSceneManager.MarkSceneDirty(scene);EditorSceneManager.SaveScene(scene);
 var rot=cam.transform.rotation;var pos=cam.transform.position;
 float sd=QualitySettings.shadowDistance;
 try{
 QualitySettings.shadowDistance=3000;
 Draw(cam,"Campus");
 cam.transform.rotation=Quaternion.Euler(33,24,0);
 cam.transform.position=new Vector3(10,0,90)-cam.transform.forward*470;cam.orthographicSize=162;
 Draw(cam,"Library");
 }finally{cam.transform.rotation=rot;cam.transform.position=pos;cam.orthographicSize=675;QualitySettings.shadowDistance=sd;}
 Debug.Log("Nanhu views rendered");
 }
 static void Draw(Camera c,string name){
 var rt=RenderTexture.GetTemporary(2800,2200,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,4);var prev=RenderTexture.active;
 try{c.targetTexture=rt;c.Render();RenderTexture.active=rt;var t=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);t.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);t.Apply();File.WriteAllBytes(name+".png",t.EncodeToPNG());Object.DestroyImmediate(t);}
 finally{c.targetTexture=null;RenderTexture.active=prev;RenderTexture.ReleaseTemporary(rt);}
 }
}
