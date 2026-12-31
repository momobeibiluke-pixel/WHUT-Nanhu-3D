Shader "Nanhu/TaffySilk" {
 Properties { _MainTex ("Texture",2D)="white"{} _Cutoff ("Cut",Range(0,1))=0.4 }
 SubShader{
 Tags{"Queue"="AlphaTest" "RenderType"="TransparentCutout"}
 Cull Off
 CGPROGRAM
 #pragma surface surf Soft fullforwardshadows addshadow alphatest:_Cutoff
 sampler2D _MainTex;
 struct Input {float2 uv_MainTex;};
 half4 LightingSoft(SurfaceOutput s, half3 l,half3 v,half atten){
 half k=smoothstep(-.28,.5,dot(s.Normal,l));
 half rim=pow(1-saturate(abs(dot(s.Normal,v))),3);
 return half4((s.Albedo*(.08+.23*k)+rim*.055)*_LightColor0.rgb*atten,s.Alpha);
 }
 void surf(Input i,inout SurfaceOutput s){fixed4 c=tex2D(_MainTex,i.uv_MainTex);s.Albedo=c.rgb*.37;s.Emission=c.rgb*.68;s.Alpha=c.a;}
 ENDCG
 }
 Fallback "Transparent/Cutout/Diffuse"
}
