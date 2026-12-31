using UnityEngine;
using UnityEditor;
using UnityEngine.SceneManagement;
using UnityEditor.SceneManagement;
using System.IO;
using System.Collections.Generic;
public static class CampusV3{
 [System.Serializable]public class R{public string id,mat;public float[] v;}
 [System.Serializable]public class Data{public R[] rows;}
 const string dest="Assets/NanhuCampus.unity";
 static Vector3 P(float x,float h,float z)=>Quaternion.Euler(0,13.5f,0)*new Vector3(x,h,z);
 static Dictionary<string,string> colors=new Dictionary<string,string>{
 {"Chalk","E9E6DE"},{"Porcelain","D5D6D4"},{"Granite","B69D8E"},{"Joint","716460"},{"Stone","A99F92"},{"Frame","536169"},{"Windows","486877"},{"Shade","243640"},{"Doors","234554"},{"Screen","292932"},{"ArenaGlass","24535E"},{"Zinc","BCC4C5"},{"Steel","536974"},{"Roof","BDC5C6"},{"NorthStone","503831"},{"Hedge","3F6740"}};
 [InitializeOnLoadMethod]static void Init(){EditorApplication.delayCall+=()=>{if(!File.Exists(dest)&&!EditorApplication.isPlaying)Make();};}
 [MenuItem("Nanhu/Build V3")]
 static void Make(){
 var old=SceneManager.GetActiveScene();
 if(old.path!="Assets/NanhuStudy.unity"||old.isDirty||File.Exists(dest))return;
 if(!AssetDatabase.CopyAsset(old.path,dest))return;
 var sc=EditorSceneManager.OpenScene(dest);
 var anchors=new Dictionary<string,Transform>();
 foreach(string g in new[]{"Estimated","Pending"})foreach(Transform t in GameObject.Find(g).transform)anchors[t.name.Split(' ')[0]]=t;
 var gate=new GameObject("NH-GATE-XC 雄楚门 估位").transform;gate.position=new Vector3(584.02f,0,411.32f);anchors["NH-GATE-XC"]=gate;
 if(!AssetDatabase.IsValidFolder("Assets/Campus/Buildings"))AssetDatabase.CreateFolder("Assets/Campus","Buildings");
 var mats=new Dictionary<string,Material>();
 foreach(var kv in colors){
 var m=new Material(Shader.Find("Standard"));ColorUtility.TryParseHtmlString("#"+kv.Value,out var c);m.color=c;m.SetFloat("_Glossiness",kv.Key=="Windows"?.32f:.07f);
 AssetDatabase.CreateAsset(m,"Assets/Campus/Buildings/"+kv.Key+".mat");mats[kv.Key]=m;}
 int n=0;
 foreach(var r in JsonUtility.FromJson<Data>(File.ReadAllText("Assets/Data/CampusData.json")).rows){
 var root=anchors[r.id];
 if(r.id=="NH-W1028365831"||r.id=="NH-W1527960405"||r.id=="NH-W688038718"){
 root.GetComponent<MeshRenderer>().enabled=false;
 var col=root.GetComponent<MeshCollider>();if(col)col.enabled=false;}
 var go=new GameObject(r.mat);go.transform.SetParent(root,false);
 var vs=new Vector3[r.v.Length/3];var idx=new int[vs.Length];
 for(int i=0;i<vs.Length;i++){vs[i]=go.transform.InverseTransformPoint(new Vector3(r.v[3*i],r.v[3*i+1],r.v[3*i+2]));idx[i]=i;}
 var mesh=new Mesh{name=r.id+"-"+r.mat};mesh.vertices=vs;mesh.triangles=idx;mesh.RecalculateNormals();mesh.RecalculateBounds();
 AssetDatabase.CreateAsset(mesh,"Assets/Campus/Buildings/"+mesh.name+"-"+(n++)+".asset");
 go.AddComponent<MeshFilter>().sharedMesh=mesh;go.AddComponent<MeshRenderer>().sharedMaterial=mats[r.mat];
 }
 void Sign(Transform parent,Vector3 p,float yaw,string s,float size){
 var go=new GameObject("Inscription");go.transform.SetParent(parent);
 go.transform.SetPositionAndRotation(p,Quaternion.Euler(0,yaw,0));
 var t=go.AddComponent<TextMesh>();t.anchor=TextAnchor.MiddleCenter;t.alignment=TextAlignment.Center;t.fontSize=110;t.characterSize=size/11;t.color=new Color(1,.78f,.36f);t.text=s;
 go.AddComponent<GateLetters>();}
 Sign(anchors["NH-W1527960405"],P(15.6f,1.83f,-624.72f),13.5f,"武　汉　理　工　大　学",1.36f);
 Sign(gate,gate.position+Quaternion.Euler(0,-129.55f,0)*new Vector3(0,1.96f,-.9f),-129.55f,"武　汉　理　工　大　学",1.45f);
 Sign(gate,gate.position+Quaternion.Euler(0,-129.55f,0)*new Vector3(0,.95f,-.91f),-129.55f,"W U H A N   U N I V E R S I T Y   O F   T E C H N O L O G Y",.36f);
 anchors["NH-W1527960405"].name="NH-W1527960405 文治街南门 西侧候选";
 anchors["NH-W688038718"].name="NH-W688038718 文治街南门 东侧候选";
 var cam=GameObject.Find("Campus").GetComponent<Camera>();
 cam.fieldOfView=42;View(cam,P(21,10,350),13.5f,6,167);
 EditorSceneManager.MarkSceneDirty(sc);EditorSceneManager.SaveScene(sc);AssetDatabase.SaveAssets();
 if(SceneView.lastActiveSceneView)SceneView.lastActiveSceneView.LookAt(P(21,9,350),cam.transform.rotation,98,false,true);
 Debug.Log("V3 saved groups="+n);EditorApplication.delayCall+=Views;
 }
 static void View(Camera c,Vector3 target,float yaw,float pitch,float d){
 var q=Quaternion.Euler(pitch,yaw,0);c.transform.SetPositionAndRotation(target-q*Vector3.forward*d,q);}
 [MenuItem("Nanhu/V3 views")]
 static void Views(){
 if(SceneManager.GetActiveScene().path!=dest)return;
 var cam=GameObject.Find("Campus").GetComponent<Camera>();var pos=cam.transform.position;var rot=cam.transform.rotation;float sd=QualitySettings.shadowDistance;
 var sun=GameObject.Find("Sun").transform;var sr=sun.rotation;
 var board=GameObject.CreatePrimitive(PrimitiveType.Plane);
 board.name="Preview background only";board.hideFlags=HideFlags.HideAndDontSave;
 board.transform.position=Vector3.down*.72f;board.transform.localScale=Vector3.one*350;
 var mat=new Material(Shader.Find("Standard"));mat.color=new Color(.42f,.47f,.49f);mat.SetFloat("_Glossiness",0);
 board.GetComponent<Renderer>().sharedMaterial=mat;
 var bg=cam.backgroundColor;
 try{cam.backgroundColor=new Color(.72f,.8f,.86f);QualitySettings.shadowDistance=450;
 sun.rotation=Quaternion.Euler(42,-18,0);
 View(cam,P(21,10,350),13.5f,5,195);Draw(cam,"Boxue");
 View(cam,P(161,10,345),-15,9,104);Draw(cam,"East");
 View(cam,P(-145,9,345),-4,8,175);Draw(cam,"West");
 float near=cam.nearClipPlane;try{cam.nearClipPlane=63;View(cam,P(21,10,425),13.5f,6,81);Draw(cam,"North");}finally{cam.nearClipPlane=near;}
 View(cam,P(-148,6,-389),39,10,159);Draw(cam,"Arena");
 View(cam,P(15.6f,5,-622),13.5f,5,87);Draw(cam,"SouthGate");
 sun.rotation=Quaternion.Euler(40,-107,0);
 View(cam,new Vector3(584,1.6f,411.32f),-129.55f,4,34);Draw(cam,"Gate");
 sun.rotation=Quaternion.Euler(41,-22,0);
 View(cam,P(-5,0,364),16,37,525);Draw(cam,"Cluster");
 View(cam,P(0,0,30),-15,52,1860);Draw(cam,"Site");
 Debug.Log("Rendered all V3 views");
 }finally{Object.DestroyImmediate(board);Object.DestroyImmediate(mat);cam.backgroundColor=bg;cam.transform.SetPositionAndRotation(pos,rot);sun.rotation=sr;QualitySettings.shadowDistance=sd;}
 }
 static void Draw(Camera c,string name){
 var rt=RenderTexture.GetTemporary(2800,2200,24,RenderTextureFormat.ARGB32,RenderTextureReadWrite.Default,4);var prev=RenderTexture.active;
 try{c.targetTexture=rt;c.Render();RenderTexture.active=rt;var t=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);t.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);t.Apply();File.WriteAllBytes(name+".png",t.EncodeToPNG());Object.DestroyImmediate(t);}
 finally{c.targetTexture=null;RenderTexture.active=prev;RenderTexture.ReleaseTemporary(rt);}
 }
}

