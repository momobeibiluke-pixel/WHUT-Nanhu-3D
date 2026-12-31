using UnityEngine;
using UnityEditor;
using System.IO;
using System.Linq;
public class BuildingLookup:EditorWindow{
 string term="";
 Vector2 scroll;
 string[] rows;
 [MenuItem("Nanhu/Building lookup")]
 static void ShowList(){GetWindow<BuildingLookup>("南湖建筑核查");}
 void OnEnable(){rows=File.ReadAllLines("Assets/Data/HeightEvidence.csv").Skip(1).ToArray();}
 void OnGUI(){
 GUILayout.Label("南湖校区  /  95 处候选建筑",EditorStyles.boldLabel);
 EditorGUILayout.HelpBox("白色为估算或待核资料，橙色仅有轮廓。单位为米。",MessageType.Info);
 term=EditorGUILayout.TextField("名称或 ID",term);
 scroll=EditorGUILayout.BeginScrollView(scroll);
 foreach(var row in rows){
 var a=row.Split(',');
 if(UnityEngine.SceneManagement.SceneManager.GetActiveScene().name=="NanhuCampus"&&(a[0]=="100"||a[0]=="101"))a[2]=a[0]=="100"?"文治街南门 西侧候选":"文治街南门 东侧候选";
 if(a.Length!=12||!(a[1]+a[2]).Contains(term.Trim()))continue;
 string caption=a[0]+"  "+a[2]+"   "+(a[8]==""?"高度待查":"约 "+a[8]+" m")+(a[3]==""?"":"  / "+a[3]+" 层");
 if(a[0]=="43" && UnityEngine.SceneManagement.SceneManager.GetActiveScene().name!="NanhuWhite"){caption="43  南湖图书馆  剖面顶部 +59.400 m";a[10]="详见 StudyNotes，旧高度仅用于第一版";} if(GUILayout.Button(new GUIContent(caption,a[1]+"  "+a[10]),GUILayout.Height(25))){
 var g=GameObject.Find(a[9]);
 if(g!=null)foreach(Transform t in g.transform)if(t.name.StartsWith(a[1]+" ")){
 Selection.activeGameObject=t.gameObject;SceneView.lastActiveSceneView?.FrameSelected();break;}
 }
 }
 EditorGUILayout.EndScrollView();
 }
}

