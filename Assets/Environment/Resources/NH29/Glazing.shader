Shader "Nanhu29/Glazing" {
 Properties{_ScreenType("Atrium",Float)=0 _Portal("Portal",Float)=0 _Door("Door",Float)=0}
 SubShader{ Tags{"Queue"="Transparent" "RenderType"="Transparent"}
 Pass{Blend SrcAlpha OneMinusSrcAlpha ZWrite Off Cull Back
 CGPROGRAM
 #pragma target 3.5
 #pragma vertex vert
 #pragma fragment frag
 #pragma multi_compile_fog
 #include "UnityCG.cginc"
 #include "UnityStandardUtils.cginc"
 samplerCUBE _WestCourt,_EastCourt;float _SideBound;
 float _ScreenType,_NHNight,_Portal,_Door;float4x4 _NHLocal;
 struct data{float4 pos:SV_POSITION;float3 world:TEXCOORD0;float3 normal:TEXCOORD1;UNITY_FOG_COORDS(2)};
 data vert(appdata_base v){data o;o.world=mul(unity_ObjectToWorld,v.vertex).xyz;o.pos=UnityObjectToClipPos(v.vertex);o.normal=UnityObjectToWorldNormal(v.normal);UNITY_TRANSFER_FOG(o,o.pos);return o;}
 float4 frag(data i):SV_Target{
 float3 p=mul(_NHLocal,float4(i.world,1)).xyz;
 float lobby=max(_Door,_Portal*step(abs(p.z+26.82),.04)*step(abs(p.x),13.01));
 float3 n=normalize(i.normal),v=normalize(_WorldSpaceCameraPos-i.world);
 float f=.045+.955*pow(1-saturate(dot(n,v)),5);
 float3 ray=reflect(-v,n);
 #if UNITY_SPECCUBE_BOX_PROJECTION
 ray=BoxProjectedCubemapDirection(ray,i.world,unity_SpecCube0_ProbePosition,unity_SpecCube0_BoxMin,unity_SpecCube0_BoxMax);
 #endif
 float3 env=DecodeHDR(UNITY_SAMPLE_TEXCUBE_LOD(unity_SpecCube0,ray,.85),unity_SpecCube0_HDR);
 if(_SideBound>.5 && abs(p.x)>37 && abs(p.z)<33 && p.y<17){
  float3 dir=reflect(-v,n);
  float3 court=p.x<0?texCUBElod(_WestCourt,float4(dir,1)).rgb:texCUBElod(_EastCourt,float4(dir,1)).rgb;
  env=lerp(env,court,.85*saturate((17-p.y)/6));
 }
 // Diffusing roof and suspended patterned screens have different optical depths.
 if(_ScreenType>.5){
  float rim=pow(1-saturate(dot(n,v)),3);
  float daylight=1-.57*_NHNight;
  if(_ScreenType>1.5)return float4(daylight*float3(.69,.745,.75)+.13*env,.76+.15*rim);
  float weave=.975+.025*cos(p.y*145)*saturate(1-fwidth(p.y)*50);
  return float4(daylight*float3(.315,.46,.397)*weave+env*(.065+.18*rim),.25+.36*rim);
 }
 float band=floor((p.y-6)/4.5);
 float rooms=frac(sin(dot(float2(floor((p.x+p.z)*.2),band),float2(31.4,17.1)))*1207);
 float glow=lerp(.28,1,smoothstep(.24,.36,rooms));
 float3 glass=lerp(float3(.19,.28,.33),float3(.045,.09,.16),_NHNight)+env*(.32+f*.95);
 glass+=_NHNight*float3(1,.68,.36)*glow*(.98-.29*lobby);
 if(lobby>.5 && p.y<11.41){
  float grazing=pow(1-saturate(dot(n,v)),2);
  glass=lerp(glass,env*(.73+.39*grazing)+float3(.072,.108,.124),.8);
  f=.16+.69*grazing;
 }
 if(lobby<.5){
  float angle=pow(1-saturate(dot(n,v)),3);
  float horizon=saturate(.52+.48*ray.y);
  float3 sky=lerp(float3(.115,.148,.165),float3(.49,.63,.765),horizon);
  glass=lerp(.61*env+.24*sky+float3(.036,.056,.066),glass,saturate(_NHNight));
  float inner=step(abs(p.x),34)*step(abs(p.z),19);
  f=lerp(.138+.76*angle,-.234+.77*angle,inner);
  glass*=lerp(1,.84,inner);
 }
 UNITY_APPLY_FOG(i.fogCoord,glass);
 return float4(glass,saturate(lerp(.39,.128,lobby)+.82*f+_NHNight*(.33-lobby*.19)));
 }
 ENDCG
 }}
}
