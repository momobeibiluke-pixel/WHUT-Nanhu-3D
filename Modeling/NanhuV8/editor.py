from pathlib import Path
e=Path(__file__).resolve().parents[2]/'Assets/Editor'
s=(e/'FinishV7.cs').read_text(encoding='utf8')
a=s[:s.index(' var root=')].replace('FinishV7','DistrictV8').replace('NanhuLibraryV7.unity','NanhuDistrict.unity').replace('NanhuLibraryDetail.unity','NanhuLibraryV7.unity').replace('Nanhu/Finish','Nanhu/District')
a+="""
 var parents=new Dictionary<string,Transform>();var mats=new Dictionary<string,Material>();var groups=new Dictionary<string,Transform>();
 foreach(string k in new[]{"Estimated","Pending"})foreach(Transform t in GameObject.Find(k).transform)parents[t.name.Split(' ')[0]]=t;
 var anchor=new GameObject("Site V8").transform;
 var colors=new Dictionary<string,string>{{"Roof","929C9F"},{"Stone","D7DADC"},{"Base","899398"},{"Trim","E8E7DF"},{"Reveal","4E606B"},{"Frame","344C5B"},{"Sand","DCCFBA"},{"Coffee","9A6445"},{"Blue","668799"},{"Teal","56767B"},{"Track","B35F51"},{"Mark","F9F5E6"},{"Clay","397980"},{"Court","507995"},{"Field","63966A"},{"Leaf","588268"},{"Sage","86A275"},{"Fir","355E51"},{"Bark","68554B"},{"Missing","A65720"}};
 foreach(var line in File.ReadAllLines("Assets/RoofColors.txt")){var pair=line.Split(' ');colors[pair[0]]=pair[1];}
 if(!AssetDatabase.IsValidFolder("Assets/District8"))AssetDatabase.CreateFolder("Assets","District8");
 foreach(var kv in colors){
 var m=new Material(Shader.Find("Standard"));ColorUtility.TryParseHtmlString("#"+kv.Value,out var col);
 m.color=kv.Key.StartsWith("R")&&char.IsDigit(kv.Key[1])?Color.Lerp(col,new Color(.48f,.52f,.55f),.37f):col;
 m.SetFloat("_Glossiness",.08f);AssetDatabase.CreateAsset(m,"Assets/District8/"+kv.Key+".mat");mats[kv.Key]=m;}
"""
a+=s[s.index('int n=0,tris'):s.index(' var inside=')].replace('Finish.bytes','District.bytes').replace('Assets/Facades7','Assets/District8').replace('groups[g].SetParent(anchor,false);','groups[g].SetParent(g.StartsWith("Site-")?anchor:parents[g],false);').replace('v[i]=new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle());','v[i]=go.transform.InverseTransformPoint(new Vector3(r.ReadSingle(),r.ReadSingle(),r.ReadSingle()));')
a+="""
 var cam=GameObject.Find("Campus").GetComponent<Camera>();
 cam.orthographic=true;cam.orthographicSize=770;cam.farClipPlane=4000;
 var rot=Quaternion.Euler(56,-17,0);cam.transform.SetPositionAndRotation(rot*Vector3.back*1600,rot);
 cam.GetComponent<NanhuOrbit>().enabled=false;
 EditorSceneManager.MarkSceneDirty(sc);EditorSceneManager.SaveScene(sc);AssetDatabase.SaveAssets();
 Debug.Log("District saved groups="+groups.Count+" meshes="+n+" tris="+tris);
 Overview();EditorApplication.delayCall+=Render;
 }
 static void Go(float x,float z,float yaw,float size,float pitch=30){
 if(SceneView.lastActiveSceneView)SceneView.lastActiveSceneView.LookAt(new Vector3(x,6,z),Quaternion.Euler(pitch,yaw,0),size,true,true);}
 [MenuItem("Nanhu/District/01 Overview")]static void Overview(){Go(0,0,-17,850,56);}
 [MenuItem("Nanhu/District/02 Zhiyuan")]static void Dorm(){Go(-435,293,24,155);}
 [MenuItem("Nanhu/District/03 Science")]static void Lab(){Go(264,62,-14,175);}
 [MenuItem("Nanhu/District/04 Innovation")]static void Park(){Go(510,107,84,130);}
 [MenuItem("Nanhu/District/05 Canteen")]static void Cafe(){Go(-292,252,155,78);}
 [MenuItem("Nanhu/District/06 Plan")]static void Top(){Go(0,0,0,850,90);}
 [MenuItem("Nanhu/District/Render")]
 static void Render(){
 if(SceneManager.GetActiveScene().path!=path)return;
 var temp=new GameObject("District check"){hideFlags=HideFlags.HideAndDontSave};var c=temp.AddComponent<Camera>();c.enabled=false;c.orthographic=true;c.clearFlags=CameraClearFlags.SolidColor;c.backgroundColor=new Color(.15f,.22f,.26f);c.farClipPlane=4000;
 var sd=QualitySettings.shadowDistance;var sr=QualitySettings.shadowResolution;
 try{QualitySettings.shadowResolution=ShadowResolution.VeryHigh;
 void Shot(string name,float x,float z,float yaw,float pitch,float size){
 var q=Quaternion.Euler(pitch,yaw,0);c.orthographicSize=size;
 c.transform.SetPositionAndRotation(new Vector3(x,5,z)-q*Vector3.forward*size*2.5f,q);QualitySettings.shadowDistance=size*4;
 Draw(c,"D8"+name);}
 Shot("Site",0,0,-17,56,745);Shot("Plan",0,0,0,90,782);
 Shot("Dorm",-435,293,24,33,142);Shot("Rear",-445,300,206,34,147);
 Shot("Lab",260,68,-16,39,156);Shot("Cafe",-292,252,154,23,53);
 Shot("Park",510,110,80,31,103);Shot("South",0,-300,-12,52,425);
 Debug.Log("District views done");
 }finally{QualitySettings.shadowDistance=sd;QualitySettings.shadowResolution=sr;Object.DestroyImmediate(temp);}
 }
 """
a+=(e/'LibraryInteriorV6.cs').read_text(encoding='utf8').split(' static void Draw(')[1].join(['static void Draw(',''])
(e/'DistrictV8.cs').write_text(a,encoding='utf8')

