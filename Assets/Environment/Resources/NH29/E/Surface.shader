Shader "Nanhu34/Site" {
 Properties { _MainTex("Base",2D)="white"{} _Micro("Normal",2D)="gray"{} _Packed("AO rough metal",2D)="white"{} _Other("Undergrowth",2D)="white"{} _Type("Surface",Float)=0 }
 SubShader {
 Tags {"RenderType"="Opaque"}
 CGPROGRAM
 #pragma surface surf Standard fullforwardshadows vertex:vert
 #pragma target 3.5
 sampler2D _MainTex,_Micro,_Packed,_Other;
 float4x4 _NHLocal;
 float _Type,_NHWet;
 struct Input{float3 worldPos;};
 void vert(inout appdata_full v){
  v.tangent=float4(normalize(cross(v.normal,abs(v.normal.z)<.9?float3(0,0,1):float3(1,0,0))),-1);
 }
 void surf(Input i,inout SurfaceOutputStandard o){
  float3 p=mul(_NHLocal,float4(i.worldPos,1)).xyz;
  float2 uv=p.xz/(_Type<.5?3:(_Type<1.5?2.51:2));
  float2 other=mul(float2x2(.8,.6,-.6,.8),uv)*.73;
  float mask=smoothstep(.26,.68,tex2D(_Micro,uv*.084).g*.68+tex2D(_Packed,uv*.173).g*.32);
  float3 al=tex2D(_MainTex,uv).rgb;
  float3 arm=tex2D(_Packed,uv).rgb;
  float2 slope=tex2D(_Micro,uv).xy*2-1;
  if(_Type<.5){
   al=lerp(al,tex2D(_MainTex,other).rgb,mask)*float3(.61,.66,.71);
   float lane=abs(p.z+80.55+.003*p.x);
   if(abs(p.x)<81 && lane<2.82) al*=1-.1*exp(-9*(lane-1.36)*(lane-1.36));
  }else if(_Type<1.5){
   al=lerp(al,tex2D(_Other,other).rgb,mask)*float3(.67,.89,.63);
   al*=.77+.25*tex2D(_Packed,uv*.12).g;
  }else al=lerp(al,al.rrr,.63)*1.19;
  o.Albedo=al*(1-.19*_NHWet);o.Occlusion=arm.r;
  o.Smoothness=saturate(1-arm.g+.22*_NHWet);o.Metallic=arm.b;
  o.Normal=normalize(float3(slope*.58,1));
 }
 ENDCG
 }
 Fallback "Diffuse"
}
