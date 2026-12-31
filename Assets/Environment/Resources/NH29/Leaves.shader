Shader "Nanhu29/Leaves" {
 Properties{ _Cutoff("Clip",Range(0,1))=.48 _MainTex("Leaves",2D)="white"{} _Cutout("Alpha",2D)="white"{}}
 SubShader{
 Tags{"Queue"="AlphaTest" "RenderType"="TransparentCutout"}
 Cull Off
 CGPROGRAM
 #pragma surface surf Lambert addshadow alphatest:_Cutoff noforwardadd
 #pragma target 3.0
 #pragma multi_compile_instancing
 sampler2D _MainTex,_Cutout;

 struct Input{float2 uv_MainTex;float4 color:COLOR;};
 void surf(Input i,inout SurfaceOutput o){
 o.Albedo=tex2D(_MainTex,i.uv_MainTex).rgb*i.color.rgb*float3(.81,.89,1.04);
 o.Alpha=tex2D(_Cutout,i.uv_MainTex).r;
 }
 ENDCG
 }
}
