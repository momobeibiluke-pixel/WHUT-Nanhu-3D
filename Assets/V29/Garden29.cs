using UnityEngine;
using System.Collections.Generic;
public sealed partial class NanhuVisual29{
 // Shared branch and leaf meshes. All distances in library-local metres.
 Mesh Foliage(int count){
  var v=new List<Vector3>();var colors=new List<Color>();var uv=new List<Vector2>();var tri=new List<int>();
  for(int j=0;j<count;j++){
   Vector3 center=Random.insideUnitSphere;center.y*=.78f;
   Vector3 n=(center+Vector3.up*.6f+Random.insideUnitSphere*.55f).normalized;
   var r=Vector3.Cross(n,Random.onUnitSphere).normalized*(count>300?.125f:.235f)*Random.Range(.72f,1.4f);
   Vector3 up=Vector3.Cross(r,n)*1.42f;
   int o=v.Count;v.AddRange(new[]{center-r-up,center+r-up,center+r+up,center-r+up});
   tri.AddRange(new[]{o,o+2,o+1,o,o+3,o+2});
   var c=Color.Lerp(new Color(.27f,.39f,.19f),new Color(.86f,.94f,.62f),Mathf.Clamp01(.47f+center.y*.52f+Random.Range(-.21f,.22f)));
   for(int i=0;i<4;i++)colors.Add(c);
   Rect rect=j%2==0?new Rect(.209f,.65f,.19f,.35f):new Rect(.69f,.47f,.25f,.36f);
   uv.AddRange(new[]{rect.min,new Vector2(rect.xMax,rect.yMin),rect.max,new Vector2(rect.xMin,rect.yMax)});
  }
  var m=new Mesh{name="NH shrub"};m.SetVertices(v);m.SetTriangles(tri,0);m.SetUVs(0,uv);m.SetColors(colors);m.RecalculateNormals();m.RecalculateBounds();meshes.Add(m);return m;
 }
 void Plant(){
  var saved=Random.state;Random.InitState(29013);
  var leaf=Make("Leaves");leaf.enableInstancing=true;
  leaf.SetTexture("_MainTex",Tex("shrub_01_diff_1k"));leaf.SetTexture("_Cutout",Tex("shrub_01_alpha_1k"));
  var close=Foliage(555);var far=Foliage(115);
  void Cluster(Vector3 p,float scale,float height){
   var plant=Child("Leaf cluster",p);plant.transform.localRotation=Quaternion.Euler(0,Random.Range(0,360),0);
   plant.transform.localScale=new Vector3(scale,height,scale*Random.Range(.79f,1.07f));
   Renderer Part(Mesh m){
    var obj=new GameObject("Leaves");obj.transform.SetParent(plant.transform,false);
    obj.AddComponent<MeshFilter>().sharedMesh=m;var r=obj.AddComponent<MeshRenderer>();r.sharedMaterial=leaf;
    r.shadowCastingMode=UnityEngine.Rendering.ShadowCastingMode.Off;r.lightProbeUsage=UnityEngine.Rendering.LightProbeUsage.Off;return r;
   }
   var lod=plant.AddComponent<LODGroup>();lod.SetLODs(new[]{new LOD(.055f,new[]{Part(close)}),new LOD(.004f,new[]{Part(far)})});lod.RecalculateBounds();
  }
  void Solid(PrimitiveType kind,Vector3 p,Vector3 size,Material material,Quaternion rot){
   var obj=GameObject.CreatePrimitive(kind);obj.name="Garden";var col=obj.GetComponent<Collider>();col.enabled=false;Destroy(col);
   obj.transform.SetParent(lib,false);obj.transform.localPosition=p;obj.transform.localScale=size;obj.transform.localRotation=rot;obj.GetComponent<Renderer>().sharedMaterial=material;
  }
  var wood=Finish("593e2d");var stone=Finish("aba395",1);var soil=Finish("403d2b");
  void Branch(Vector3 a,Vector3 b,float radius){
   Solid(PrimitiveType.Cylinder,(a+b)/2,new Vector3(radius,(b-a).magnitude/2,radius),wood,Quaternion.FromToRotation(Vector3.up,b-a));
  }
  foreach(int sign in new[]{-1,1}){
   for(int i=0;i<5;i++){
    float x0=10.5f+.15f*i,x1=15+1.55f*i;
    for(float x=x0+.45f;x<x1-.1f;x+=Random.Range(.52f,.99f)){
     float h=Random.Range(.29f,.58f);
     Cluster(new Vector3(x*sign,1.49f+i*1.2f+h*.66f,-51.1f+i*3+Random.Range(-.16f,1.14f)),Random.Range(.43f,.72f),h);
    }
   }
   for(int j=0;j<4;j++){
    var p=new Vector3(sign*(21.5f+j*6.45f+Random.Range(-.83f,.83f)),0,-54.7f-Random.Range(-.86f,1.1f));
    Solid(PrimitiveType.Cube,p+Vector3.up*.13f,new Vector3(3.55f,.28f,3.55f),stone,Quaternion.identity);
    Solid(PrimitiveType.Cube,p+Vector3.up*.263f,new Vector3(3.23f,.04f,3.23f),soil,Quaternion.identity);
    for(int k=0;k<7;k++){
     float a=k*6.283f/7;Cluster(p+new Vector3(Mathf.Cos(a)*1.19f,.54f,Mathf.Sin(a)*1.19f),.59f,.39f);
    }
    float height=Random.Range(5.1f,8.7f);
    var joint=p+new Vector3(.18f,height*.4f,-.1f);Branch(p,joint,.32f);
    for(int k=0;k<7;k++){
     var dir=Quaternion.Euler(0,51*k+17*j,0)*Vector3.right;
     var end=joint+dir*Random.Range(.83f,2.12f)+Vector3.up*Random.Range(1.25f,height*.49f);
     Branch(joint,end,.115f);Cluster(end,Random.Range(1.43f,2.07f),Random.Range(1.32f,2.02f));
    }
    Cluster(p+Vector3.up*height+Vector3.right*Random.Range(-.78f,.78f),Random.Range(1.42f,2.06f),Random.Range(1.23f,1.88f));
   }
  }
  Random.state=saved;
 }
}
