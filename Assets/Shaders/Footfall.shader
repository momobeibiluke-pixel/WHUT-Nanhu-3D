Shader "Nanhu/Footfall" {
 SubShader {
 Tags {"Queue"="Transparent-60" "RenderType"="Transparent"}
 Pass {
 Cull Off ZWrite Off Blend SrcAlpha OneMinusSrcAlpha
 CGPROGRAM
 #pragma vertex vert
 #pragma fragment frag
 #include "UnityCG.cginc"
 struct v2f {float4 pos:SV_POSITION;float2 uv:TEXCOORD0;};
 v2f vert(appdata_base a){v2f o;o.pos=UnityObjectToClipPos(a.vertex);o.uv=a.texcoord.xy*2-1;return o;}
 fixed4 frag(v2f i):SV_Target{float d=saturate(1-dot(i.uv,i.uv));return fixed4(.12,.075,.12,.35*d*d);}
 ENDCG
 }
 }
}
