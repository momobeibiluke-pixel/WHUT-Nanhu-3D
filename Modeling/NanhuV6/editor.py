from pathlib import Path
u=Path(__file__).resolve().parents[2]/'Assets'
s=(u/'Editor/AtriumV5.cs').read_text(encoding='utf-8-sig')
a=s[:s.index(' var temp=')].replace('AtriumV5','LibraryInteriorV6').replace('NanhuAtrium.unity','NanhuInterior.unity').replace('NanhuLibrary.unity','NanhuAtrium.unity').replace('Nanhu/Atrium/','Nanhu/Interior/').replace('Assets/Atrium.bytes','Assets/Interior.bytes').replace('Atrium saved','Interior saved').replace('new GameObject("Atrium V5")','new GameObject("Interior V6")')
a=a.replace('palette["Diffuser"]','''root.Find("Atrium V5").gameObject.SetActive(false);
 orig.Find("South portal").gameObject.SetActive(false);orig.Find("North portal").gameObject.SetActive(false);
 palette["Light"]="FFF1D2";palette["Mint"]="D6F6DC";palette["Mat"]="354550";palette["Clear"]="9CC4CD";palette["Brass"]="BC945F";
 palette["Diffuser"]''').replace('if(pair.Key=="Fabric"||','if(pair.Key=="Light"||pair.Key=="Mint"){m.EnableKeyword("_EMISSION");m.SetColor("_EmissionColor",c*(pair.Key=="Light"?1.2f:.36f));} if(pair.Key=="Clear"||pair.Key=="Fabric"||').replace('c*(pair.Key=="Fabric"?.23f:.7f)','c*(pair.Key=="Fabric"?.23f:pair.Key=="Clear"?.035f:.7f)').replace('c.a=pair.Key=="Fabric"?.46f:.86f','c.a=pair.Key=="Fabric"?.45f:pair.Key=="Clear"?.21f:.86f')
a=a.replace(' EditorSceneManager.MarkSceneDirty','''var fill=anchor.gameObject.AddComponent<Light>();fill.type=LightType.Point;fill.range=49;fill.intensity=2.3f;fill.color=new Color(1,.94f,.81f);
 var lamp=new GameObject("Hall fill");lamp.transform.SetParent(anchor,false);lamp.transform.localPosition=new Vector3(0,15,0);
 var l=lamp.AddComponent<Light>();l.type=LightType.Point;l.range=38;l.intensity=2.5f;l.color=new Color(1,.93f,.82f);
 EditorSceneManager.MarkSceneDirty''')
a+=s[s.index(' var temp='):s.index(' Draw(c,"V5Section")')].replace('35;','37;')+'''
 Draw(c,"V6Section");
 c.orthographic=false;c.nearClipPlane=.06f;c.farClipPlane=500;
 void Shot(string title,float x,float y,float z,float yaw,float pitch,float fov){
 c.fieldOfView=fov;c.transform.SetPositionAndRotation(center+axis*new Vector3(x,y,z),axis*Quaternion.Euler(pitch,yaw,0));Draw(c,"V6"+title);}
 Shot("Hall",-16,8,-10,57,-10,77);
 Shot("Stair",7,9,-3,125,-5,80);
 Shot("Spiral",-32,8,1,129,-9,72);
 Shot("Gallery",0,8,-17,0,-4,67);
 Shot("Door",4,7.8f,-38,-22,-8,62);
 Shot("Upper",0,64,-6,0,80,74);
 RenderSettings.ambientLight=amb;c.backgroundColor=new Color(.63f,.76f,.86f);
 Shot("Front",0,9,-70,0,-8,45);
 Shot("Whole",84,50,-131,-32,10,42);
 Debug.Log("Interior views finished");
 }finally{RenderSettings.ambientLight=amb;QualitySettings.shadowDistance=sd;Object.DestroyImmediate(temp);}
 }
 static void Look(float x,float y,float z,float yaw,float pitch){
 var q=axis*Quaternion.Euler(pitch,yaw,0);SceneView.lastActiveSceneView?.LookAt(center+axis*new Vector3(x,y,z)+q*Vector3.forward*10,q,5,false,true);}
 [MenuItem("Nanhu/Interior/01 Doors")]static void Doors(){Look(4,7.8f,-38,-22,-8);}
 [MenuItem("Nanhu/Interior/02 Stairs")]static void Stairs(){Look(7,9,-3,125,-5);}
 [MenuItem("Nanhu/Interior/03 Spiral")]static void Spiral(){Look(-32,8,1,129,-9);}
 [MenuItem("Nanhu/Interior/04 Hall")]static void Hall(){Look(-16,8,-10,57,-10);}
 '''+s[s.index('static void Draw'):]
(u/'Editor/LibraryInteriorV6.cs').write_text(a,encoding='utf8')

