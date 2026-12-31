Shader "Nanhu34/Botany" {
 Properties{_MainTex("Color",2D)="white"{} _Cut("Mask",2D)="white"{} _Cutoff("Clip",Range(0,1))=.225 _Color("Tint",Color)=(1,1,1,1)}
 SubShader{
 Tags{"Queue"="AlphaTest" "RenderType"="TransparentCutout"}
 Cull Off
 CGPROGRAM
 #pragma surface surf Lambert addshadow alphatest:_Cutoff noforwardadd
 #pragma target 3.0
 #pragma multi_compile_instancing
 sampler2D _MainTex,_Cut;
 float4 _Color;
 struct Input{float2 uv_MainTex;float3 worldPos;};
 void surf(Input i,inout SurfaceOutput o){
  float3 c=tex2D(_MainTex,i.uv_MainTex).rgb*_Color.rgb;
  o.Albedo=c*(.94+.06*sin(i.worldPos.x*.8+i.worldPos.z));
  o.Emission=c*.065;
  o.Alpha=tex2D(_Cut,i.uv_MainTex).r;
 }
 ENDCG
 }
}
