using UnityEngine;
using UnityEditor;
using UnityEditor.SceneManagement;
using System.Collections.Generic;
public static class SurveyCheck {
 [System.Serializable] public class Row { public string layer,label; public float[] xy; }
 [System.Serializable] public class Data { public Row[] rows; }
 public static void Build(){
 var scene=EditorSceneManager.NewScene(NewSceneSetup.EmptyScene);
 var data=JsonUtility.FromJson<Data>(System.IO.File.ReadAllText("Assets/Data/Survey.json"));
 var mat=AssetDatabase.LoadAssetAtPath<Material>("Assets/Campus/Line.mat");
 if(!mat){mat=new Material(Shader.Find("Sprites/Default"));AssetDatabase.CreateAsset(mat,"Assets/Campus/Line.mat");}
 var groups=new Dictionary<string,Transform>();
 var objects=new Dictionary<string,Transform>();
 foreach(var r in data.rows){
 if(!groups.ContainsKey(r.layer))groups[r.layer]=new GameObject(r.layer).transform;
 if(!objects.ContainsKey(r.label)){var obj=new GameObject(r.label).transform;obj.SetParent(groups[r.layer]); objects.Add(r.label,obj);}
 var go=new GameObject("Outline");go.transform.SetParent(objects[r.label]);
 var line=go.AddComponent<LineRenderer>();line.sharedMaterial=mat;line.useWorldSpace=false;
 var color=r.layer switch {"Buildings"=>"FFE1A2","Water"=>"42CFFF","Green"=>"54AB81","Boundary"=>"FF736B","Paths"=>"657991","Sports"=>"C18FD9","Plazas"=>"F39D57",_=>"ABC5D3"};
 ColorUtility.TryParseHtmlString("#"+color,out var c);line.startColor=line.endColor=c;
 line.widthMultiplier=r.layer=="Buildings"?2.6f:r.layer=="Boundary"?4:1.6f;
 line.positionCount=r.xy.Length/2;
 for(int i=0;i<line.positionCount;i++)line.SetPosition(i,new Vector3(r.xy[i*2],0,r.xy[i*2+1]));
 }
 var cam=new GameObject("Survey Camera").AddComponent<Camera>();cam.orthographic=true;cam.orthographicSize=800;cam.farClipPlane=2500;cam.transform.position=Vector3.up*1200;cam.transform.rotation=Quaternion.Euler(90,0,0);cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.045f,.09f,.14f);
 if(groups["Buildings"].childCount!=95 || !EditorSceneManager.SaveScene(scene,"Assets/Scenes/NanhuSurvey.unity"))throw new System.Exception("Survey validation failed");
 Debug.Log("Survey saved buildings=95 lines="+data.rows.Length);
 if(SceneView.lastActiveSceneView)SceneView.lastActiveSceneView.LookAt(Vector3.zero,cam.transform.rotation,820,true,true);
 }
}
