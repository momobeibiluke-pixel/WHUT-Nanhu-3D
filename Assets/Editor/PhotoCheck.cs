using UnityEngine;
using UnityEditor;
using UnityEngine.SceneManagement;
using System.IO;
public static class PhotoCheck{
 [InitializeOnLoadMethod]static void Start(){EditorApplication.delayCall+=()=>{if(File.Exists("Revise.once")&&!EditorApplication.isPlaying&&SceneManager.GetActiveScene().path=="Assets/NanhuLibraryDetail.unity"){File.Move("Revise.once","Revise.done");Render();}};}
 [MenuItem("Nanhu/Interior/Photo comparison")]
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
 c.Render();RenderTexture.active=rt;var t=new Texture2D(1700,h,TextureFormat.RGB24,false);t.ReadPixels(new Rect(0,0,1700,h),0,0);t.Apply();File.WriteAllBytes("Check"+n+".png",t.EncodeToPNG());Object.DestroyImmediate(t);}
 finally{c.targetTexture=null;RenderTexture.active=prev;RenderTexture.ReleaseTemporary(rt);}}
 Shot(62,0,3,-150,0,0,.91f,.26f,1202);
 Shot(63,0,5,-85,0,0,1.23f,.12f,717);
 Shot(66,121,4,0,-90,0,1.48f,.335f,1202);
 Shot(72,104,15,6,-90,0,1.04f,.39f,1185);
 Shot(70,0,7.6f,-44.5f,0,0,3.58f,.90f,1211);
 Shot(77,-18,10,-11,55,0,1.65f,.22f,1702);
 Shot(64,-102,6,-134,37,0,1.12f,.22f,1133);
 Debug.Log("Library comparison rendered");}finally{QualitySettings.shadowDistance=sd;Object.DestroyImmediate(go);}}
}

