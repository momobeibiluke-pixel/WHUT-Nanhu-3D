Shader "Nanhu29/Sky"{
 Properties{_Clouds("Sky",2D)="gray"{}}
 SubShader{Tags{"Queue"="Background" "RenderType"="Background" "PreviewType"="Skybox"} Cull Off ZWrite Off
 Pass{
 CGPROGRAM
 #pragma vertex vert
 #pragma fragment frag
 #include "UnityCG.cginc"
 sampler2D _Clouds;float _NHNight,_NHWet;
 struct data{float4 pos:SV_POSITION;float3 dir:TEXCOORD0;};
 data vert(appdata_base v){data o;o.pos=UnityObjectToClipPos(v.vertex);o.dir=v.vertex.xyz;return o;}
 float4 frag(data i):SV_Target{
 float3 d=normalize(i.dir);float h=saturate(d.y);
 float2 uv=float2(atan2(d.z,d.x)*.159155+.5,asin(h)*.31831+.5);
 float3 e=tex2D(_Clouds,uv).rgb;
 float3 day=lerp(float3(.795,.846,.902),float3(.31,.515,.747),pow(h,.55));
 float c=saturate((e.r-e.b*.58)*1.8);day=lerp(day,float3(.96,.96,.95),c*.58);
 float3 eve=lerp(float3(1,.64,.4),float3(.22,.26,.52),smoothstep(0,.56,h))+.14*c;
 float3 night=lerp(float3(.18,.255,.35),float3(.038,.071,.14),sqrt(h))+.04*c;
 return float4(lerp(lerp(day,eve,saturate(_NHNight*1.7)),night,_NHWet),1);}
 ENDCG
 }}
}
