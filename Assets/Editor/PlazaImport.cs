using System.Collections.Generic;
using System.IO;
using UnityEditor;
using UnityEngine;

public static class PlazaImport {
    public static void Run() {
        const string path = "Assets/PlazaMarker.asset";
        var mesh = AssetDatabase.LoadAssetAtPath<Mesh>(path);
        bool create = !mesh;
        if(create) mesh = new Mesh { name = "Boxue Plaza" };
        var vertices = new List<Vector3>();
        var indices = new int[3][];
        using(var reader = new BinaryReader(File.OpenRead("Build/Plaza/marker.bin"))) {
            for(int i=0; i<3; i++) {
                indices[i] = new int[reader.ReadInt32()];
                for(int j=0; j<indices[i].Length; j++) {
                    indices[i][j] = vertices.Count;
                    vertices.Add(new Vector3(reader.ReadSingle(), reader.ReadSingle(), reader.ReadSingle()));
                }
            }
        }
        mesh.Clear();
        mesh.indexFormat = vertices.Count > 65535 ? UnityEngine.Rendering.IndexFormat.UInt32 : UnityEngine.Rendering.IndexFormat.UInt16;
        mesh.SetVertices(vertices);
        mesh.subMeshCount = indices.Length;
        for(int i=0; i<indices.Length; i++) mesh.SetTriangles(indices[i],i);
        mesh.RecalculateNormals();
        mesh.RecalculateBounds();
        if(create) AssetDatabase.CreateAsset(mesh,path);
        else EditorUtility.SetDirty(mesh);
        AssetDatabase.SaveAssets();
        Debug.Log("PLAZA OK " + vertices.Count + " vertices");
    }
}
