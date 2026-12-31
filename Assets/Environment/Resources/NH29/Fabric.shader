Shader "Nanhu29/Fabric" {
 Properties { _Color("Tint",Color)=(1,1,1,1) _Kind("Finish",Float)=0
 _Grain("Albedo",2D)="white"{} _NormalTex("Detail normal",2D)="gray"{} _Rough("Roughness",2D)="gray"{} }
 SubShader {Tags{"RenderType"="Opaque"}
 Pass { Tags{"LightMode"="ForwardBase"}
 CGPROGRAM
 #pragma vertex vert
 #pragma fragment frag
 #pragma multi_compile_fwdbase nolightmap nodirlightmap nodynlightmap novertexlight
 #pragma multi_compile_fog
 #pragma target 3.5
 #include "UnityCG.cginc"
 #include "Lighting.cginc"
 #include "AutoLight.cginc"
 sampler2D _Grain,_NormalTex,_Rough,_NHMirror;
 float4 _Color;float _Kind,_NHNight,_NHWet,_NHReflect;
 float4x4 _NHLocal;
 struct v2f {float4 pos:SV_POSITION;float3 world:TEXCOORD0;float3 n:TEXCOORD1;float4 screen:TEXCOORD2;SHADOW_COORDS(3) UNITY_FOG_COORDS(4)};
 v2f vert(appdata_base v){
 v2f o;o.pos=UnityObjectToClipPos(v.vertex);o.world=mul(unity_ObjectToWorld,v.vertex).xyz;
 o.n=UnityObjectToWorldNormal(v.normal);o.screen=ComputeScreenPos(o.pos);TRANSFER_SHADOW(o);UNITY_TRANSFER_FOG(o,o.pos);return o;}
 float hash(float2 p){return frac(52.982*frac(dot(p,float2(.06711056,.00583715))));}
 float ripple(float2 p){
 float2 cell=floor(p);float rnd=hash(cell);float age=frac(_Time.y*1.28+rnd*9);
 float r=length(frac(p)-.5-(float2(rnd,hash(cell+71))-.5)*.4);
 return cos(75*(r-age*.28))*saturate(1-abs(r-age*.28)*18)*(1-age);}
 fixed4 frag(v2f i):SV_Target{
 float3 p=mul(_NHLocal,float4(i.world,1)).xyz;
 float3 n=normalize(i.n),a=abs(mul((float3x3)_NHLocal,n));
 float2 uv=a.y>.65?p.xz:(a.x>a.z?p.zy:p.xy);
 float stone=step(.5,_Kind)*step(_Kind,1.5);
 float metal=step(1.5,_Kind)*step(_Kind,2.5);
 float wood=step(3.5,_Kind)*step(_Kind,4.5);
 float2 q=uv/(1+stone);
 if(wood>.5)q=uv*float2(1.7,.31);
 bool entrance=abs(p.x)<13.1 && p.z< -26.7 && p.z> -52.1 && p.y<25.6;
 float2 slab=floor(uv/float2(1.2,.84));
 float2 seed=frac(sin(float2(dot(slab,float2(12.23,37.78)),dot(slab,float2(39.32,97.31))))*1345.75);
 if(stone>.5)q+=seed;
 float3 base=_Color.rgb;
 float3 tex=tex2D(_Grain,q).rgb;
 float rough=tex2D(_Rough,q).r;
 float2 micro=tex2D(_NormalTex,q).rg-.5;
 float macro=tex2D(_Grain,uv*.073+float2(.17,.21)).r;
 float variation=dot(tex,float3(.3,.6,.1))-.5;
 base*=1+variation*(stone*.58+.24-.20*metal)+(macro-.5)*(.12-.10*metal);
 float2 cell=uv/float2(1.5,1.2);
 float2 edge=min(frac(cell),1-frac(cell));
 float2 seam=saturate((.003+fwidth(cell)*.38-edge)/max(.0001,fwidth(cell)));
 if(_Kind<.5)base*=1-.085*max(seam.x,seam.y)*saturate(1-5*max(fwidth(cell.x),fwidth(cell.y)));
 if(metal>.5){
  rough=.26+.22*rough; base*=1+.026*variation;
 }
 if(wood>.5){
  if(entrance){
   bool beam=(p.y>15.09&&p.y<15.85)||(p.y>20.17&&p.y<20.93)||(p.y>10.53&&p.y<11.29&&p.z> -33.05);
   float2 w=beam?float2(a.y>.6?p.x:p.y,p.z):float2(a.x>.6?p.z:p.x,p.y);
   w.x+=.006*sin(w.y*3.4+w.x*17)+.002*sin(w.y*9+w.x*29);
   float fiber=tex2D(_Grain,w*float2(12,.37)).r-.5;
   float ribbon=tex2D(_Grain,w*float2(2.8,.16)).g-.5;
   float vein=sin(w.x*490+10*ribbon+w.y*.7)*saturate(1-100*fwidth(w.x));
   base*=float3(1.01,1.11,1.16)*(1+.73*fiber+.55*ribbon+.045*vein);
   micro*=float2(1.2,.23);rough=.74+.15*rough;
  }else{float grain=tex2D(_Grain,q*float2(5,.65)).r;base*=.96+.095*grain;rough=.43+.24*rough;}
 }
 if(_Kind>6.5){
  // Distant massing only. Recessed bands approximate occupied floors.
  float2 module=float2(uv.x/3.6,p.y/3.65);
  float2 edgeDist=abs(frac(module)-.5);
  float2 blur=max(fwidth(module),.015);
  float2 panes=1-smoothstep(float2(.31,.22)-blur,float2(.31,.22)+blur,edgeDist);
  float tint=frac(sin(dot(floor(module),float2(13.2,67.7)))*361.7);
  if(a.y<.2)base=lerp(base,float3(.19,.26,.30)*(.7+.5*tint),panes.x*panes.y);
 }else if(_Kind>5.5){
  float moss=tex2D(_Grain,uv*.17).r;
  base*=lerp(float3(.72,.78,.69),float3(1.12,1.07,.92),moss);
  base*=.64+.37*macro+.34*tex2D(_Grain,q*2).g;
 } else if(_Kind>4.5)base*=.91+.12*tex2D(_Grain,q*8).g;
 if(stone>.5){
  float2 st=uv/float2(1.2,.84);
  if(entrance){
   float speck=tex2D(_Grain,q*3.21+seed.yx).r-.5;
   base*=float3(1.105,1.098,1.09)*(.97+.063*seed.x+.27*speck);
   rough=saturate(.22+.73*rough);
   if(abs(p.x)<4.61&&p.z> -41.05&&p.z< -39.02&&p.y>=5.38&&p.y<=5.991&&a.y<.6)st.y=.5;
  }
  float2 gap=abs(frac(st+.5)-.5);
  float2 width=max(fwidth(st),.00001);
  float2 lines=saturate((.0018-gap)/width+.5)*saturate(.012/width);
  base*=1-.36*max(lines.x,lines.y);
 }
 float3 bump=a.y>.65?float3(micro.x,0,micro.y):(a.x>a.z?float3(0,micro.y,micro.x):float3(micro,0));
 n=normalize(n+mul(bump,(float3x3)_NHLocal)*(.065+.14*stone-.042*metal));
 float3 view=normalize(_WorldSpaceCameraPos-i.world);
 float3 l=normalize(_WorldSpaceLightPos0.xyz);
 float shadow=SHADOW_ATTENUATION(i);
 float occ=lerp(.72,1,saturate(n.y*.7+.6));
 float3 sky=lerp(unity_AmbientGround.rgb,unity_AmbientSky.rgb,saturate(.54+.46*n.y));
 float lambert=saturate(dot(n,l));
 float3 lit=base*(sky*occ*1.10+_LightColor0.rgb*lambert*shadow*.77);
 if(_Kind<.5){
  float recess=max(saturate((42.32-abs(p.x))*.44),0);
  recess=min(recess,saturate((36.15-abs(p.z))*.46));
  float wash=tex2D(_Grain,float2(uv.x*.45,uv.y*.062)).g;
  if(abs(p.x)<34&&abs(p.z)<25)recess*=.22;
  lit*=lerp(float3(1,1,1),float3(.72,.755,.80),recess*(1-shadow*.45));
  lit*=.965+.065*wash;
 }
 // Indirect daylight in covered spaces, attenuated over the distance to the exterior.
 float edgeDistance=min(40-abs(p.x),33-abs(p.z));
 if(edgeDistance>0&&p.y>5.5&&p.y<54){
  float bounce=saturate(edgeDistance*.65)*(.105+.15*exp(-.16*edgeDistance));
  lit+=base*float3(1,.96,.88)*bounce*(1-saturate(_NHNight));
 }
 if(p.y<.05 && p.z>48 && p.z<201 && abs(p.x)<46 && stone>.5){
  float band=min(abs(frac((p.x+.5)/9)-.5)*9,abs(frac(p.z/12)-.5)*12);

  lit*=lerp(.65,1,smoothstep(.14,.16+fwidth(band),band));
  lit*=lerp(float3(1.12,.96,.84),float3(1,1,1),smoothstep(5.8,6,abs(p.x)));
 }
 if(abs(p.x)<4.7 && abs(p.z+40)<2 && p.y>4.45 && p.y<5.99 && stone>.5)
  lit+=base*(.22+.15*saturate(-n.y))*(1-_NHNight);
 float3 h=normalize(view+l);
 float gloss=pow(saturate(dot(h,n)),lerp(23,95,1-rough));
 lit+=_LightColor0.rgb*gloss*shadow*(.055+metal*.27)*(wood>.5&&entrance?.24:1);
 float f=pow(1-saturate(dot(view,n)),4);
 if(metal>.5){
 float3 env=DecodeHDR(UNITY_SAMPLE_TEXCUBE_LOD(unity_SpecCube0,reflect(-view,n),4),unity_SpecCube0_HDR);
 lit+=env*(.082+.32*f);
 }
  float3 signDelta=(p-float3(0,7,-40))*float3(.135,.295,.31);
 float3 entryDelta=(p-float3(0,14,-34))*float3(.058,.084,.117);
 float flood=0.78*saturate(1-length(signDelta))+0.90*saturate(1-length(entryDelta));
 lit+=base*float3(1,.69,.37)*_NHNight*flood;
 float warm=saturate(1-abs(abs(p.x)-9.2)*.13)*saturate(1-abs(p.z+44)*.1);
 lit+=_NHNight*base*float3(1,.65,.34)*(.44*warm+.3*saturate(1-length(float2(p.x*.10,(p.z+40)*.16))));
 if(_Kind>2.5&&_Kind<3.5)lit+=_NHNight*float3(1,.71,.38);
 if(stone>.5&&_NHWet>.1&&n.y>.6){
 float wet=saturate(.47+2.3*(macro-.43)+(.52-rough)*.84);
 float wave=ripple(p.xz*2.65)+ripple(p.zx*1.6+24);
 float2 offset=(micro*.033+float2(.006,.012)*wave+float2(.002,.003)*sin(p.zx*23))*wet;
 float2 screen=i.screen.xy/i.screen.w;
 float3 refl=tex2Dlod(_NHMirror,float4(saturate(screen+offset),0,1.5)).rgb;
 float3 skyR=float3(.19,.27,.4);
 refl=lerp(skyR,refl,_NHReflect*saturate(1-abs(p.y)*.65));
 lit=lerp(lit*.78,refl*1.36,wet*(.4+.59*f))+abs(wave)*.082*wet;
 }
 UNITY_APPLY_FOG(i.fogCoord,lit);return float4(lit,1);
 }
 ENDCG
 }
 UsePass "Legacy Shaders/VertexLit/SHADOWCASTER"
 }
 Fallback "Diffuse"
}
