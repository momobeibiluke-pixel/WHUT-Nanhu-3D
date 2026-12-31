Shader "Nanhu/DepthLetters" {
 Properties { _MainTex ("Font",2D)="white"{} }
 SubShader{
 Tags {"Queue"="Transparent" "RenderType"="Transparent"}
 Pass{
 ZTest LEqual ZWrite Off Cull Back Blend SrcAlpha OneMinusSrcAlpha
 CGPROGRAM
 #pragma vertex vert
 #pragma fragment frag
 #include "UnityCG.cginc"
 struct data {float4 pos:SV_POSITION;float2 uv:TEXCOORD0;fixed4 col:COLOR;};
 sampler2D _MainTex;
 data vert(appdata_full v){data o;o.pos=UnityObjectToClipPos(v.vertex);o.col=v.color;o.uv=v.texcoord.xy;return o;}
 fixed4 frag(data i):SV_Target {return fixed4(i.col.rgb,i.col.a*tex2D(_MainTex,i.uv).a);}
 ENDCG
 }
 }
}
