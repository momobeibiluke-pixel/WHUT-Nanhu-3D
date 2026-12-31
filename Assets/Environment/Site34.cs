using UnityEngine;
using System.IO;
using System.Collections.Generic;

public sealed partial class NanhuVisual29 {
 readonly Dictionary<string,Mesh> plantMeshes=new Dictionary<string,Mesh>();
 Mesh PlantMesh(string key){
  if(plantMeshes.TryGetValue(key,out var cached))return cached;
  var bytes=Resources.Load<TextAsset>("NH29/E/"+key);
  using var input=new BinaryReader(new MemoryStream(bytes.bytes));
  var mesh=new Mesh{name=key,indexFormat=UnityEngine.Rendering.IndexFormat.UInt32};
  var vertices=new List<Vector3>();var normals=new List<Vector3>();var uv=new List<Vector2>();
  int count=input.ReadInt32();var triangles=new int[count][];
  for(int m=0;m<count;m++){
   int n=input.ReadInt32(),length=input.ReadInt32(),offset=vertices.Count;
   for(int j=0;j<n;j++){
    vertices.Add(new Vector3(input.ReadSingle(),input.ReadSingle(),input.ReadSingle()));
    normals.Add(new Vector3(input.ReadSingle(),input.ReadSingle(),input.ReadSingle()));
    uv.Add(new Vector2(input.ReadSingle(),input.ReadSingle()));
   }
   var ids=triangles[m]=new int[length];
   for(int j=0;j<length;j++)ids[j]=offset+input.ReadInt32();
  }
  mesh.SetVertices(vertices);mesh.SetNormals(normals);mesh.SetUVs(0,uv);mesh.subMeshCount=count;
  for(int m=0;m<count;m++)mesh.SetTriangles(triangles[m],m);
  mesh.UploadMeshData(true);meshes.Add(mesh);plantMeshes[key]=mesh;return mesh;
 }
 Material SiteSurface(string id,int mode){
  if(finishes.TryGetValue(id,out var m))return m;
  m=Make("E/Surface");m.SetFloat("_Type",mode);
  m.SetTexture("_MainTex",Tex("E/"+id+"Diffuse"));
  m.SetTexture("_Packed",Tex("E/"+id+"arm"));
  m.SetTexture("_Micro",Tex("E/"+id+"nor_gl"));
  if(mode==1)m.SetTexture("_Other",Tex("E/leafy_grassDiffuse"));
  finishes[id]=m;return m;
 }
 Material PlantSkin(string id,bool alpha,Color tint){
  if(finishes.TryGetValue(id,out var m))return m;
  m=Make("E/Botany");m.enableInstancing=true;m.color=tint;
  m.SetTexture("_MainTex",Tex("E/"+id+"_diff_1k"));
  if(alpha)m.SetTexture("_Cut",Tex("E/"+id+"_alpha_1k"));
  finishes[id]=m;return m;
 }
 void Specimen(string key,Vector3 root,Vector3 scale,float yaw,Material[] skin,float cutoff=0){
  var o=Child(key,root);o.transform.localScale=scale;o.transform.localRotation=Quaternion.Euler(0,yaw,0);
  o.AddComponent<MeshFilter>().sharedMesh=PlantMesh(key);
  var r=o.AddComponent<MeshRenderer>();r.sharedMaterials=skin;
  if(cutoff>0){
   r.shadowCastingMode=UnityEngine.Rendering.ShadowCastingMode.Off;
   var lod=o.AddComponent<LODGroup>();lod.SetLODs(new[]{new LOD(cutoff,new Renderer[]{r})});lod.RecalculateBounds();
  }
 }
}
