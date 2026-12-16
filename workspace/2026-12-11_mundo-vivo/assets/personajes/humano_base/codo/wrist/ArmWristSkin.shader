// MUNDO VIVO · sombreado cel (toon) del estilo 5: luz en escalones con borde suave, sombras teñidas,
// brillo duro en el metal, luz de borde y emisión de «magia» (ámbar o cian).
//
// Como un Material Master de Unreal con una Material Parameter Collection: el aspecto común (escalones,
// color de sombra, borde, ambiente…) NO vive en cada material, sino en variables globales que escribe
// DirectorVisual a partir de AjustesVisuales.asset. Cada material solo lleva su color, sus mapas y,
// si es blockout, la rejilla de 1 m.
//
// Los nombres de propiedades coinciden con URP/Lit (_BaseMap, _BaseColor, _BumpMap...) para que pasar
// un material de Lit a este shader conserve sus mapas.
Shader "Hidden/ArmWristSkin"
{
    Properties
    {
        [Enum(UnityEngine.Rendering.CullMode)] _Cull ("Caras descartadas (Off para tela sin forro)", Float) = 2
        [Enum(General,0,Piedra,1,Madera,2,Tela,3,Metal,4,Cuero,5)] _Oficio ("Temple · superficie", Float) = 0
        _BaseMap ("Textura de color", 2D) = "white" {}
        _BaseColor ("Color", Color) = (1, 1, 1, 1)

        [Toggle(_NORMALMAP)] _UsarNormal ("Usar mapa de normales", Float) = 0
        [Normal][NoScaleOffset] _BumpMap ("Mapa de normales", 2D) = "bump" {}
        _BumpScale ("Fuerza de normales", Range(0, 2)) = 1

        [Toggle(_METALLICSPECGLOSSMAP)] _UsarMetal ("Usar mapa metal/suavidad", Float) = 0
        [NoScaleOffset] _MetallicGlossMap ("Metal (R) · Suavidad (A)", 2D) = "black" {}
        _Metalico ("Metálico (sin mapa)", Range(0, 1)) = 0
        _Suavidad ("Suavidad (sin mapa)", Range(0, 1)) = 0.3

        [Toggle(_EMISSION)] _UsarEmision ("Usar emisión", Float) = 0
        [NoScaleOffset] _EmissionMap ("Máscara de emisión (R)", 2D) = "white" {}
        [HDR] _EmissionColor ("Multiplicador de emisión", Color) = (1, 1, 1, 1)
        _Magia ("Magia: 0 ámbar · 1 cian", Range(0, 1)) = 0

        _Rejilla ("Rejilla de 1 m (blockout)", Range(0, 1)) = 0
        _ColorLinea ("Color de la rejilla", Color) = (0.38, 0.38, 0.38, 1)
        _GrosorLinea ("Grosor de la rejilla (m)", Float) = 0.025
    }

    SubShader
    {
        Tags { "RenderType" = "Opaque" "RenderPipeline" = "UniversalPipeline" "Queue" = "Geometry" }

        HLSLINCLUDE
        #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Core.hlsl"

        CBUFFER_START(UnityPerMaterial)
            float _Cull;
            float _Oficio;
            float4 _BaseMap_ST;
            half4 _BaseColor;
            half _BumpScale;
            half _Metalico;
            half _Suavidad;
            half4 _EmissionColor;
            half _Magia;
            half _Rejilla;
            half4 _ColorLinea;
            float _GrosorLinea;
        CBUFFER_END

        TEXTURE2D(_BaseMap);          SAMPLER(sampler_BaseMap);
        TEXTURE2D(_BumpMap);          SAMPLER(sampler_BumpMap);
        TEXTURE2D(_MetallicGlossMap); SAMPLER(sampler_MetallicGlossMap);
        TEXTURE2D(_EmissionMap);      SAMPLER(sampler_EmissionMap);
        ENDHLSL

        Pass
        {
            Name "ForwardToon"
            Cull [_Cull]
            Tags { "LightMode" = "UniversalForward" }

            HLSLPROGRAM
            #pragma target 3.0
            #pragma vertex Vert
            #pragma fragment Frag

            #pragma shader_feature_local _NORMALMAP
            #pragma shader_feature_local_fragment _METALLICSPECGLOSSMAP
            #pragma shader_feature_local_fragment _EMISSION

            #pragma multi_compile _ _MAIN_LIGHT_SHADOWS _MAIN_LIGHT_SHADOWS_CASCADE _MAIN_LIGHT_SHADOWS_SCREEN
            #pragma multi_compile _ _ADDITIONAL_LIGHTS_VERTEX
            #pragma multi_compile_fragment _ _ADDITIONAL_LIGHTS
            #pragma multi_compile_fragment _ _ADDITIONAL_LIGHT_SHADOWS
            #pragma multi_compile_fragment _ _SHADOWS_SOFT _SHADOWS_SOFT_LOW _SHADOWS_SOFT_MEDIUM _SHADOWS_SOFT_HIGH
            #pragma multi_compile_fragment _ _SCREEN_SPACE_OCCLUSION
            #pragma multi_compile_fragment _ _CLUSTER_LIGHT_LOOP
            #pragma multi_compile _ _LIGHT_LAYERS
            #pragma multi_compile_instancing
            #include_with_pragmas "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Fog.hlsl"

            #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Lighting.hlsl"

            #include "ArmWristSkin.hlsl"

            struct Attributes
            {
                float4 positionOS : POSITION;
                float3 normalOS : NORMAL;
                float4 tangentOS : TANGENT;
                float2 uv : TEXCOORD0;
                float4 seam : TEXCOORD1;
                UNITY_VERTEX_INPUT_INSTANCE_ID
            };

            Varyings Vert(Attributes v)
            {
                Varyings o = (Varyings)0;
                UNITY_SETUP_INSTANCE_ID(v);
                UNITY_TRANSFER_INSTANCE_ID(v, o);
                UNITY_INITIALIZE_VERTEX_OUTPUT_STEREO(o);
                VertexPositionInputs p = GetVertexPositionInputs(v.positionOS.xyz);
                VertexNormalInputs n = GetVertexNormalInputs(v.normalOS, v.tangentOS);
                o.positionCS = p.positionCS;
                o.positionWS = p.positionWS;
                o.normalWS = n.normalWS;
                #if defined(_NORMALMAP)
                o.tangentWS = float4(n.tangentWS, v.tangentOS.w * GetOddNegativeScale());
                #endif
                o.seam = v.seam; o.uv = TRANSFORM_TEX(v.uv, _BaseMap);
                o.fogFactor = ComputeFogFactor(p.positionCS.z);
                return o;
            }

            ENDHLSL
        }

        Pass
        {
            Name "ShadowCaster"
            Tags { "LightMode" = "ShadowCaster" }
            ZWrite On
            ZTest LEqual
            ColorMask 0
            Cull [_Cull]

            HLSLPROGRAM
            #pragma target 2.0
            #pragma vertex VertSombra
            #pragma fragment FragVacio
            #pragma multi_compile_instancing
            #pragma multi_compile_vertex _ _CASTING_PUNCTUAL_LIGHT_SHADOW
            #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/Shadows.hlsl"

            float3 _LightDirection;
            float3 _LightPosition;

            struct A { float4 positionOS : POSITION; float3 normalOS : NORMAL; UNITY_VERTEX_INPUT_INSTANCE_ID };
            struct V { float4 positionCS : SV_POSITION; };

            V VertSombra(A a)
            {
                V o;
                UNITY_SETUP_INSTANCE_ID(a);
                float3 pw = TransformObjectToWorld(a.positionOS.xyz);
                float3 nw = TransformObjectToWorldNormal(a.normalOS);
                #if defined(_CASTING_PUNCTUAL_LIGHT_SHADOW)
                float3 dir = normalize(_LightPosition - pw);
                #else
                float3 dir = _LightDirection;
                #endif
                o.positionCS = ApplyShadowClamping(TransformWorldToHClip(ApplyShadowBias(pw, nw, dir)));
                return o;
            }

            half4 FragVacio(V i) : SV_Target { return 0; }
            ENDHLSL
        }

        Pass
        {
            Name "DepthOnly"
            Tags { "LightMode" = "DepthOnly" }
            ZWrite On
            ColorMask R
            Cull [_Cull]

            HLSLPROGRAM
            #pragma target 2.0
            #pragma vertex VertProf
            #pragma fragment FragProf
            #pragma multi_compile_instancing

            struct A { float4 positionOS : POSITION; UNITY_VERTEX_INPUT_INSTANCE_ID };
            struct V { float4 positionCS : SV_POSITION; };

            V VertProf(A a)
            {
                V o;
                UNITY_SETUP_INSTANCE_ID(a);
                o.positionCS = TransformObjectToHClip(a.positionOS.xyz);
                return o;
            }

            half FragProf(V i) : SV_Target { return i.positionCS.z; }
            ENDHLSL
        }

        Pass
        {
            // Profundidad + normales: las usan los contornos (MV/Contornos) y el SSAO.
            Name "DepthNormals"
            Tags { "LightMode" = "DepthNormals" }
            ZWrite On
            Cull [_Cull]

            HLSLPROGRAM
            #pragma target 2.0
            #pragma vertex VertNormales
            #pragma fragment FragNormales
            #pragma multi_compile_instancing
            #include "Packages/com.unity.render-pipelines.universal/ShaderLibrary/PackNormalsTexture.hlsl"

            struct A { float4 positionOS : POSITION; float3 normalOS : NORMAL; UNITY_VERTEX_INPUT_INSTANCE_ID };
            struct V { float4 positionCS : SV_POSITION; float3 normalWS : TEXCOORD0; };

            V VertNormales(A a)
            {
                V o;
                UNITY_SETUP_INSTANCE_ID(a);
                o.positionCS = TransformObjectToHClip(a.positionOS.xyz);
                o.normalWS = TransformObjectToWorldNormal(a.normalOS);
                return o;
            }

            half4 FragNormales(V i, FRONT_FACE_TYPE face : FRONT_FACE_SEMANTIC) : SV_Target
            {
                return half4(PackNormalWSToTexture(normalize(i.normalWS) * IS_FRONT_VFACE(face, 1.0, -1.0)), 0.0);
            }
            ENDHLSL
        }
    }

    FallBack "Hidden/Universal Render Pipeline/FallbackError"
}
