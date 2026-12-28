using UnityEngine;
[ExecuteAlways]
[RequireComponent(typeof(TextMesh))]
public class GateLetters:MonoBehaviour {
 static Font font;
 static Material depth;
 public void Bind(){
 if(!font || !transform.parent || (transform.parent.name!="Library V4" && name!="Inscription"))return;
 if(!depth){var s=Shader.Find("Nanhu/DepthLetters");if(!s)return;depth=new Material(s){hideFlags=HideFlags.HideAndDontSave};}
 depth.mainTexture=font.material.mainTexture;
 GetComponent<MeshRenderer>().sharedMaterial=depth;
 }
 void LateUpdate(){if(depth && GetComponent<MeshRenderer>().sharedMaterial!=depth)Bind();} void OnWillRenderObject(){if(font && depth && depth.mainTexture!=font.material.mainTexture)Bind();}
 void OnEnable(){
 if(!font)font=Font.CreateDynamicFontFromOSFont(new[]{"KaiTi","STKaiti","Microsoft YaHei","SimHei"},110);
 var t=GetComponent<TextMesh>();
 if(font){t.font=font;GetComponent<MeshRenderer>().sharedMaterial=font.material;Bind();}
 }
}


