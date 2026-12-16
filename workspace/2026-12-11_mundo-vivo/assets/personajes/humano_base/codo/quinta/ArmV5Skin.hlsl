// ---- Globales que escribe DirectorVisual (AjustesVisuales.asset) ----
half _MV_Bandas;            // escalones de luz (2-5)
half _MV_SuavidadBanda;     // anchura del borde entre escalones
half _MV_UmbralSombra;      // desplaza el paso a la sombra
half4 _MV_ColorSombra;      // tinte de las zonas en sombra
half _MV_FuerzaSombraProy;  // cuánto oscurecen las sombras proyectadas
half4 _MV_ColorBorde;       // luz de borde (rim)
half _MV_FuerzaBorde;
half _MV_AnchoBorde;
half _MV_Brillo;            // brillo especular duro
half _MV_DurezaBrillo;
half _MV_FuerzaAO;
half4 _MV_AmbienteCielo;
half4 _MV_AmbienteHorizonte;
half4 _MV_AmbienteSuelo;
half4 _MV_ColorAmbar;
half4 _MV_ColorCian;
half _MV_Emision;
half _MV_ToonActivo;        // 0 = luz suave (para comparar), 1 = cel

struct Varyings
{
    float4 positionCS : SV_POSITION;
    float2 uv : TEXCOORD0;
    float4 seam : TEXCOORD5;
    float3 positionWS : TEXCOORD1;
    float3 normalWS : TEXCOORD2;
    #if defined(_NORMALMAP)
    float4 tangentWS : TEXCOORD3;
    #endif
    float fogFactor : TEXCOORD4;
    UNITY_VERTEX_INPUT_INSTANCE_ID
    UNITY_VERTEX_OUTPUT_STEREO
};

// Rejilla de 1 m en coordenadas de mundo (igual que el blockout): 1 en las líneas, 0 fuera.
float LineaRejilla(float2 uv, float grosor)
{
    float2 d = abs(frac(uv + 0.5) - 0.5);
    float2 w = max(fwidth(uv), 1e-5);
    float2 l = 1.0 - smoothstep(grosor * 0.5 - w, grosor * 0.5 + w, d);
    return max(l.x, l.y);
}

// Cuantiza una luz 0-1 en escalones con borde suave.
half Escalones(half x)
{
    half pasos = max(_MV_Bandas - 1.0, 1.0);
    half t = saturate(x) * pasos;
    half b = floor(t);
    half f = t - b;
    half w = max(_MV_SuavidadBanda * pasos, 1e-3);
    half q = (b + smoothstep(0.5 - w, 0.5 + w, f)) / pasos;
    return lerp(saturate(x), saturate(q), _MV_ToonActivo);
}

half3 Ambiente(float3 n)
{
    half3 arriba = lerp(_MV_AmbienteHorizonte.rgb, _MV_AmbienteCielo.rgb, saturate(n.y));
    half3 abajo = lerp(_MV_AmbienteHorizonte.rgb, _MV_AmbienteSuelo.rgb, saturate(-n.y));
    return n.y >= 0 ? arriba : abajo;
}

float4 _MV_Dibujo;
float4 _MV_Temple; // strength, ground multiplier, stroke scale, strategic map
float4 _MV_Trazo;  // texture, fade distance, cool edge
half3 _MV_Tinta, _MV_Verdin, _MV_Arcilla, _MV_Laton;

float PigmentHash(float2 cell)
{
    float3 h = frac(cell.xyx * float3(.1031, .1030, .0973));
    h += dot(h, h.yzx + 33.33);
    return frac((h.x + h.y)*h.z);
}

float Pigment(float2 p)
{
    float2 c = floor(p);
    float2 f = smoothstep(0, 1, frac(p));
    float row0 = lerp(PigmentHash(c), PigmentHash(c+float2(1,0)), f.x);
    float row1 = lerp(PigmentHash(c+float2(0,1)), PigmentHash(c+1), f.x);
    return lerp(row0, row1, f.y) - .5;
}

// UVs follow skinned fabric. The blockout grid identifies static geometry in metres.
half3 Temple(half3 rgb, half lightBand, half edge, float2 uv, float3 pw, float3 n)
{
    float2 q = uv * float2(31, 93);
    half strength = _MV_Temple.x;
    if (_Rejilla > .001)
    {
        float3 an = abs(n);
        float2 plane = an.y >= max(an.x,an.z) ? pw.xz : (an.x >= an.z ? pw.zy : pw.xy);
        q = float2(plane.x+.23*plane.y,plane.y-.23*plane.x)*float2(2.2,6.6);
        strength *= lerp(1, _MV_Temple.y, smoothstep(.58,.93,an.y));
    }
    q /= max(.25,_MV_Temple.z);
    float fade = 1-smoothstep(.35,1.0,distance(_WorldSpaceCameraPos,pw)/max(1,_MV_Trazo.y));
    fade *= 1-smoothstep(.35,1.2,max(fwidth(q.x),fwidth(q.y)));
    half wash = 0;
    UNITY_BRANCH if (fade > 0)
        wash = fade * _MV_Trazo.x * (Pigment(q) + .42*Pigment(q*float2(2.8,4.1)));
    half value = sqrt(max(0,dot(rgb,half3(.25,.65,.10)))) + wash*.068;
    half3 dye = lerp(_MV_Tinta, _MV_Verdin, smoothstep(.17,.34,value));
    dye = lerp(dye, _MV_Arcilla, smoothstep(.38,.51,value));
    dye = lerp(dye, _MV_Laton, smoothstep(.75,.91,value));
    half3 paint = lerp(rgb,dye,.44)*(1+wash*.17);
    paint += _MV_Verdin * _MV_Trazo.z * edge * (1-lightBand);
    return lerp(rgb,paint,strength);
}

// Brush direction follows the UV grain. Mesh UVs on fabric stay attached to the rig.
float2 Pincel(float2 uv, float3 pw, float3 n)
{
    float2 q = uv * float2(20, 66);
    if (_Oficio == 1 || _Rejilla > .001)
    {
        float3 an = abs(n);
        float2 p = an.y >= max(an.x,an.z) ? pw.xz : (an.x > an.z ? pw.zy : pw.xy);
        q = float2(p.x+.42*p.y, p.y-.42*p.x)*float2(4,16);
    }
    if (_Oficio == 2) q = uv * float2(27,1.8);
    if (_Oficio == 3) q = uv * float2(68,18);
    if (_Oficio == 5) q = uv * float2(39,46);
    q /= max(.25,_MV_Temple.z);
    float fade = 1-smoothstep(.35,1.25,max(fwidth(q.x),fwidth(q.y)));
    fade *= 1-smoothstep(.4,1,distance(_WorldSpaceCameraPos,pw)/max(1,_MV_Trazo.y));
    float a = Pigment(q*.36);
    q.y += a*1.6;
    float b = Pigment(q);
    float c = Pigment(q*float2(1.7,3.8));
    float dry = smoothstep(.10,.19,b+.42*c);
    return float2((a+.72*b+.42*c)*fade,(dry-.25)*fade);
}

half4 Frag(Varyings i, FRONT_FACE_TYPE face : FRONT_FACE_SEMANTIC) : SV_Target
{
    UNITY_SETUP_INSTANCE_ID(i);
    float3 pw = i.positionWS;
    float3 n = normalize(i.normalWS) * IS_FRONT_VFACE(face, 1.0, -1.0);

#if defined(MV_MULTITUD)
    half4 bando = UNITY_ACCESS_INSTANCED_PROP(PorSoldado, _ColorBando);
    half3 albedo = bando.rgb;
#else
    half4 tex = SAMPLE_TEXTURE2D(_BaseMap, sampler_BaseMap, i.uv);
    half3 albedo = lerp(tex.rgb,i.seam.rgb,smoothstep(.15,1,i.seam.a)*.95) * _BaseColor.rgb;
#endif

    // M3 owns its palette. No texture strokes, outlines or local exposure on strategic markers.
    UNITY_BRANCH if (_MV_Temple.w > .5)
    {
        Light sun = GetMainLight();
        half relief = saturate(dot(n,sun.direction));
        half3 glaze = lerp(_MV_Verdin, _MV_Laton, relief);
        half3 paper = albedo * (.82 + .25*relief);
        return half4(lerp(paper, paper*(.8+.4*glaze), _MV_Temple.x), 1);
    }

    // Rejilla de blockout (solo si el material la pide)
    if (_Rejilla > 0.001)
    {
        float3 an = abs(n);
        float2 uvR = (an.y >= an.x && an.y >= an.z) ? pw.xz : ((an.x >= an.z) ? pw.zy : pw.xy);
        float l1 = LineaRejilla(uvR, _GrosorLinea);
        float l5 = LineaRejilla(uvR / 5.0, _GrosorLinea * 0.4);
        albedo = lerp(albedo, _ColorLinea.rgb, saturate(l1 * 0.55 + l5) * _Rejilla);
    }

    #if defined(_NORMALMAP)
    half3 nTS = UnpackNormalScale(SAMPLE_TEXTURE2D(_BumpMap, sampler_BumpMap, i.uv), _BumpScale);
    float3 bit = i.tangentWS.w * cross(n, i.tangentWS.xyz);
    n = normalize(TransformTangentToWorld(nTS, half3x3(i.tangentWS.xyz, bit, n)));
    #endif

    half metal = _Metalico;
    half suave = _Suavidad;
    #if defined(_METALLICSPECGLOSSMAP)
    half4 ms = SAMPLE_TEXTURE2D(_MetallicGlossMap, sampler_MetallicGlossMap, i.uv);
    metal = ms.r;
    suave = ms.a;
    #endif

    float3 v = GetWorldSpaceNormalizeViewDir(pw);
    float2 uvPantalla = GetNormalizedScreenSpaceUV(i.positionCS);

    // ---- Luz principal (sol) en escalones ----
    float4 coordSombra = TransformWorldToShadowCoord(pw);
    Light sol = GetMainLight(coordSombra, pw, half4(1, 1, 1, 1), true, false);
    half sombraProy = lerp(1.0, sol.shadowAttenuation, _MV_FuerzaSombraProy);
    half ndl = dot(n, sol.direction);
    half rawLight = (ndl + _MV_UmbralSombra) * sombraProy;
    float2 stroke = 0;
    half style = _MV_Dibujo.x;
    UNITY_BRANCH if (style > 0)
        stroke = Pincel(i.uv,pw,n)*(1-smoothstep(.12,1,i.seam.a));
    half luz = Escalones(rawLight + stroke.x*.31*style) * sol.distanceAttenuation;

    half ao = 1.0;
    #if defined(_SCREEN_SPACE_OCCLUSION)
    AmbientOcclusionFactor aoF = GetScreenSpaceAmbientOcclusion(uvPantalla, false);
    ao = lerp(1.0, aoF.indirectAmbientOcclusion, _MV_FuerzaAO);
    #endif

    half3 difusa = albedo * (1.0 - metal * 0.55);
    half3 color = difusa * (Ambiente(n) * ao + sol.color * luz);
    // Las zonas en sombra toman el tinte de AjustesVisuales (sombras cálidas o frías, no grises).
    color *= lerp(_MV_ColorSombra.rgb, half3(1, 1, 1), luz);

    // ---- Brillo duro (sobre todo en metal) ----
    float3 h = normalize(sol.direction + v);
    half exponente = lerp(8.0, 256.0, suave);
    half esp = pow(saturate(dot(n, h)), exponente);
    half corte = lerp(esp, smoothstep(_MV_DurezaBrillo - 0.04, _MV_DurezaBrillo + 0.04, esp), _MV_ToonActivo);
    half3 colorEsp = lerp(half3(0.25, 0.25, 0.25), albedo * 1.6 + 0.1, metal);
    color += colorEsp * corte * _MV_Brillo * luz * suave * sol.color;

    // ---- Luces adicionales (hogueras, antorchas), también en escalones ----
    #if defined(_ADDITIONAL_LIGHTS)
    uint cuenta = GetAdditionalLightsCount();
    InputData inputData = (InputData)0;
    inputData.positionWS = pw;
    inputData.normalizedScreenSpaceUV = uvPantalla;
    #if USE_CLUSTER_LIGHT_LOOP
    [loop] for (uint lightIndex = 0; lightIndex < min(URP_FP_DIRECTIONAL_LIGHTS_COUNT, MAX_VISIBLE_LIGHTS); lightIndex++)
    {
        Light l = GetAdditionalLight(lightIndex, pw, half4(1, 1, 1, 1), true);
        half x = Escalones(dot(n, l.direction) * l.shadowAttenuation);
        color += difusa * l.color * x * l.distanceAttenuation;
    }
    #endif
    LIGHT_LOOP_BEGIN(cuenta)
        Light l = GetAdditionalLight(lightIndex, pw, half4(1, 1, 1, 1), true);
        half x = Escalones(dot(n, l.direction) * l.shadowAttenuation);
        color += difusa * l.color * x * saturate(l.distanceAttenuation);
    LIGHT_LOOP_END
    #endif

    // ---- Luz de borde ----
    half fres = 1.0 - saturate(dot(n, v));
    half borde = smoothstep(1.0 - _MV_AnchoBorde, 1.0 - _MV_AnchoBorde + 0.08, fres);
    color += _MV_ColorBorde.rgb * borde * _MV_FuerzaBorde * (0.35 + 0.65 * luz);

    UNITY_BRANCH if (_MV_Temple.x > 0)
        color = lerp(Temple(color, luz, borde, i.uv, pw, n),color,smoothstep(.12,1,i.seam.a)*.45);

    UNITY_BRANCH if (style > 0)
    {
        half grain = _MV_Dibujo.y * (stroke.x*.65 + stroke.y*.45);
        half y = max(.002, dot(color,half3(.24,.68,.08)));
        // Quantise luminance while keeping the original hue of the albedo.
        half l = sqrt(y);
        half t = l*6 + grain*.48;
        half band = (floor(t)+smoothstep(.38,.62,frac(t)))/6;
        half ratio = clamp(band*band/y,.48,1.52);
        half hatch = 1 + grain * (_Oficio == 5 ? .52 : .84);
        half shade = 1 - .30*(1-luz)*smoothstep(.08,.47,-stroke.x);
        color *= lerp(1, max(.18,hatch)*shade*lerp(1,ratio,.72),style);
        // Cut a broad, broken reflection on the lit edge of plate and brass.
        half plate = max(metal, _Oficio == 4 ? 1 : 0);
        half catchLight = dot(n,h) + .075*stroke.x;
        half glint = smoothstep(.83,.86,catchLight) + .6*smoothstep(.963,.98,catchLight);
        half rim = smoothstep(.48,.58,fres+.21*stroke.x);
        color += style * plate * _MV_Dibujo.w * _MV_ColorBorde.rgb
              * (.32*glint*(.28+.72*luz)+.14*rim*(.6+.4*stroke.y));
    }

    // ---- Magia (emisión) ----
    #if defined(_EMISSION)
    half mascara = SAMPLE_TEXTURE2D(_EmissionMap, sampler_EmissionMap, i.uv).r;
    half3 magia = lerp(_MV_ColorAmbar.rgb, _MV_ColorCian.rgb, _Magia);
    color += mascara * magia * _EmissionColor.rgb * _MV_Emision;
    #endif

    color = MixFog(color, i.fogFactor);
    return half4(color, 1.0);
}
