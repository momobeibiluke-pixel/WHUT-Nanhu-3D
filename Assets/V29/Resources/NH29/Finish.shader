Shader "Nanhu29/Finish"{
 Properties{_MainTex("Image",2D)="white"{}}
 SubShader{Cull Off ZWrite Off ZTest Always
 CGINCLUDE
 #include "UnityCG.cginc"
 sampler2D _MainTex,_Halo,_Pavers,_NHMirror;float4x4 _NHInverse,_NHLocal;float _NHReflect;
 UNITY_DECLARE_DEPTH_TEXTURE(_CameraDepthTexture);
 float4 _MainTex_TexelSize;float _NHWet,_NHNight,_NHOutside;
 float hash(float2 p){return frac(52.982*frac(dot(p,float2(.06711056,.00583715))));}
 float streak(float2 p,float z){
 p.x+=p.y*.14;p*=float2(117,5)*z;p.y+=_Time.y*(2+z*1.7);
 p.y+=hash(floor(p.xx)*13)*8;
 float r=hash(floor(p));float2 q=frac(p);
 return smoothstep(.67,.96,r)*saturate(1-abs(q.x-.15-.68*r)*12/z)*saturate(1-abs(q.y-.5)*5);}
 float depth(float2 p){return LinearEyeDepth(SAMPLE_DEPTH_TEXTURE(_CameraDepthTexture,p));}
 float ao(float d,float2 p){
 float a=d-depth(p);return smoothstep(.02,.18,a)*(1-smoothstep(.3,1.5,a));}
 ENDCG
 Pass{
 CGPROGRAM
 #pragma vertex vert_img
 #pragma fragment bright
 float4 bright(v2f_img i):SV_Target{
 float3 x=tex2D(_MainTex,i.uv).rgb;
 return float4(max(0,x-.55),1);}
 ENDCG
 }
 Pass{
 CGPROGRAM
 #pragma vertex vert_img
 #pragma fragment frag
 #pragma target 3.5
 float4 frag(v2f_img i):SV_Target{
 float2 uv=i.uv;float2 p=uv;
 #if UNITY_UV_STARTS_AT_TOP
 if(_MainTex_TexelSize.y<0)p.y=1-p.y;
 #endif
 float d=depth(p);float2 h=abs(_MainTex_TexelSize.xy)*clamp(220/max(d,1),2,9);
 float occ=ao(d,p+h)+ao(d,p-h)+ao(d,p+float2(h.x,-h.y))+ao(d,p+float2(-h.x,h.y));
 float3 c=tex2D(_MainTex,uv).rgb*(1-.058*occ);
 float z=SAMPLE_DEPTH_TEXTURE(_CameraDepthTexture,p);
 float4 coord=mul(_NHInverse,float4(p*2-1,z,1));
 float3 lp=mul(_NHLocal,float4(coord.xyz/coord.w,1)).xyz;
 float zone=saturate((51-abs(lp.x))*.13)*saturate((131+lp.z)*.12)*saturate((-67.9-lp.z)*4);
 if(lp.y<.08&&lp.y> -1.1&&zone>0){
 float2 tile=lp.xz*.5;
 float grain=tex2D(_Pavers,tile).r;
 float3 stone=c*(.52+.41*grain)*float3(.99,.96,.92);
 float wet=tex2D(_Pavers,lp.xz*.039).r;
 float ripple=sin(length(frac(lp.xz*1.35)-.5)*48-_Time.y*12);
 float2 jitter=float2(.009,.028)*(grain-.42)+.002*ripple;
 float3 reflection=tex2Dlod(_NHMirror,float4(uv+jitter,0,1.3)).rgb;
 c=lerp(c,lerp(stone,reflection*1.33,_NHWet*_NHReflect*saturate(wet*1.24-.12)),zone);
 }
 float3 b=0;
 [unroll]for(int k=0;k<8;k++){float a=k*.785398;b+=tex2D(_Halo,uv+float2(cos(a),sin(a))*.009).rgb;}
 c+=b*.055*_NHNight;
 c=lerp(dot(c,float3(.26,.66,.08)).xxx,c,1.08);
 c=(c-.38)*1.06+.38;
 c*=lerp(float3(1.02,1,.974),float3(.93,.99,1.08),_NHNight);
 c*=1-.17*dot(uv-.5,uv-.5);
 if(_NHWet>.5)c+=_NHOutside*(streak(p,1)*.19+streak(p+2,2.3)*.1)*saturate(d*.24);
 return float4(c,1);}
 ENDCG
 }}
}
