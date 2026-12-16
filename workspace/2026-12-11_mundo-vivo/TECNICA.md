# Técnica y herramientas

[Herramientas para evaluar con Claude](EXTERNAL-TOOLS.md) · Effekseer, Recast Navigation, ozz-animation y Godot Voxel. Primera prueba propuesta para la llama del farol de Hald. Sin dependencias instaladas.

Resumen del [documento de arranque](ARRANQUE-TECNICO.md) con el flujo 3D vigente. Las versiones del motor quedan pendientes de confirmar al montar el proyecto.

## Motor
- **Unity**, con URP. La recomendación del arranque era la LTS vigente (Unity 6.7 LTS, publicada el 9-dic-2026). Unity 7 se espera a principios de 2027.
- **Núcleo de simulación en C# puro** (sin `UnityEngine`), por ticks de mundo, determinista con semilla y probado con `dotnet test` **sin abrir Unity**. Es lo que permite trabajar desde la nube y en paralelo.
- Datos del diseño en tablas **CSV** con un lector estricto.
- Escenas y prefabs construidos **por script**, no a mano.
- ECS/Entities solo si una prueba de rendimiento lo exige.

## Herramientas externas en reserva (13-dic-2026)

Eugenio y Codex han estudiado cuatro herramientas de código abierto. **No se instala ninguna ni cambia la arquitectura**: se reconsideran en el hito que toque y solo entran si una prueba aislada demuestra una ventaja medible. Las pruebas de animación o de efectos se coordinan con Codex. Posibilidades, compatibilidad y criterios de evaluación en [EXTERNAL-TOOLS.md](EXTERNAL-TOOLS.md).

| Herramienta | Para qué | Cuándo se reconsidera | Condición para adoptarla |
| --- | --- | --- | --- |
| [Effekseer](https://github.com/Effekseer/Effekseer) ([para Unity](https://github.com/Effekseer/EffekseerForUnity)) | Efectos: magia, fuego, partículas, ambiente | Hito de **VFX**. Primera prueba: la llama del farol de Hald | Mejor aspecto y coste que el efecto actual, medido en una copia aislada de P1 (Unity 6, URP con RenderGraph) |
| [Recast Navigation](https://github.com/recastnavigation/recastnavigation) (DetourCrowd) | Navegación avanzada, multitudes y grupos | Hitos de **batallas y multitudes**, y asentamientos con muchos NPC | Solo si Unity AI Navigation no pasa la prueba de grupos en una puerta estrecha después de ajustarlo |
| [ozz-animation](https://github.com/guillaumeblanc/ozz-animation) | Animación esquelética barata para muchos personajes | Hitos de **batallas y multitudes** | Solo si el perfilado muestra que el muestreo de animación es el cuello de botella (con Hald, Humanoid y Playables como referencia) |
| [Godot Voxel](https://github.com/Zylann/godot_voxel) | Referencia de terreno editable: excavación, cuevas y construcción | Hitos de **construcción y excavación** | Solo sus conceptos; es para Godot y no se migra de motor |

## Pipeline 3D
1. Partir de una referencia aprobada y del estilo 5 de la [dirección de arte](ARTE.md).
2. Choose a mesh budget for each object. Start editable game assets with **Tripo Studio Smart Mesh P2.0** in quad mode with color enabled and PBR disabled. Keep the approved source, private task receipt and untouched export.
3. Preparar y ensamblar en **Blender**. Revisar escala, pivotes, topología y UVs según el uso de la pieza.
4. Usar **Marso en Blender** para retexturizar y crear los materiales PBR. Conservar la fuente editable y las texturas.
5. Exportar a **Unity URP** y comprobar el importado, los materiales y la lectura cel-shaded en la cámara de juego.

Codex lleva los encargos de 3D y Claude coordina la integración en el juego. Ver la [guía de colaboración](COLLABORATION.md).

### Mesh decisions for each game asset

1. Record closest camera view, typical screen size, maximum simultaneous copies, deformation needs, silhouette landmarks and expected material slots. Compare with an accepted asset in that scene. Set a provisional triangle and vertex budget per visible instance. If the scene already has a measured budget for this asset class, divide it by peak visible copies, allowing for the mix of LODs. For a first prototype, label the estimate and measure again in Unity.
2. Prefer [Smart Mesh P2.0](https://www.tripo3d.ai/product-doc/studio/ai-3d-models/p-series-smart-mesh) for editable game meshes. Use `family=smart_mesh`, `model_version=Nexus-v2.0-20260801`, `quad=true` and an explicit `face_limit`. Check the live MCP schema before each run. P2 accepts 500–25,000 quad faces or 500–50,000 triangles. Its 5,000 default is a service setting. P1 is triangle only. Consider HD when a dense source for baking or fine sculptural detail warrants a separate optimization pass. For simple assets below the service minimum, review the lowest supported output and simplify a copy if needed.
3. Allocate faces to contours, curvature, deformation and visible relief. Keep painted motifs, wear and fine surface grain in maps. Start near half the triangle allowance for quad work. Choose triangles for a fixed, static delivery when controlling triangulation matters more than subsequent editing. Request symmetry only for genuinely symmetric shapes. Use only approved images and variations.
4. The requested face count is a target. Preserve the FBX with quads and the editable Blender file. Count geometric vertices, quads, triangles, other faces and evaluated triangles. Each ordinary quad becomes two triangles. Check boundaries, intersections, winding, normals, seams, disconnected shells, UV overlap and material slots. Compare the silhouette at gameplay distance and test a lower LOD where repeated instances warrant it.
5. Estimate vertex splits from distinct position indices, normals and UVs, then verify the imported Unity mesh's vertex count, triangle count, submeshes, draw calls and frame time in a representative crowd. UV seams and discontinuous normals can duplicate render vertices. Count the imported build separately from the editable source. See [Unity vertex data](https://docs.unity3d.com/6000.0/Documentation/Manual/mesh-vertex-data.html) and [Unity geometry costs](https://docs.unity3d.com/kr/2018.3/Manual/OptimizingGraphicsPerformance.html).

### Marso finish in Blender

Eugenio's current workflow for Mundo Vivo, tested on a sword and boots, is **Tripo → Blender → Marso Edit Texture → Generate PBR Textures**. Manual modelling only on explicit request.

1. Generate the textured asset in Tripo with `texture=true` and `pbr=false`. Keep the original export. Import it in Blender with the color texture connected. Verify UVs and preserve them. If a check fails, diagnose on a copy.
2. Use **Load 3D Model → 3D Retexture → Edit texture** through Blender. Select `mode=edit` and clear any inherited enhancement and reference. Improve the existing paint. Preserve all colors, motifs, shapes and material boundaries. Avoid New Texture and restyling. Adapt only object-specific details in the prompt below.
3. Compare the edited paint to the source on both sides. Check for lost details, color changes, seams and baked shadows. Eugenio observed 3–5 minutes for this edit. Feed the edited model into **Generate PBR Textures** with automatic image selection as in his example.
4. Save the editable Blender file, textured USDZ and separate maps with `materials.json`. Check albedo, roughness, metallic, normal and IOR under neutral light. Verify emission separately when requested. A bright albedo does not establish emission. Check smoothness conversion and shading in Unity URP.

#### Eugenio's sword prompt · verbatim

> Enhance the existing texture without changing it. Keep every color, pattern, detail, emblem, gemstone, material layout and the UV layout exactly as they are. Do not add, remove, redesign or reinterpret anything. Only improve quality: sharpen and clean the details, remove baked lighting and baked shadows from the albedo, remove blur, noise and artifacts, and increase the texture resolution. Generate full PBR maps from the existing look: roughness variation (polished edges, rougher recesses), metallic only on the metal parts and zero on leather and gem, subtle normal detail following the current surface details, and slight natural edge wear using only the existing colors. Keep the gemstone slightly emissive. The result must look like the same texture, just higher quality.

**Worked example** · [Ascua de Hald](ascua.html) uses a provisional 1,200-quad target for a rigid third-person prop with long flat surfaces and a detailed crown. The P2 FBX measured 1,309 vertices and 2,502 triangles. The manual mesh measured 680 vertices and 1,320 triangles. Neither count sets a universal allowance. Unity profiling is pending.

## Equipo de agentes (ligero)
| Rol | Qué hace |
| --- | --- |
| **jefe** | Diseño, plan, órdenes, revisión única y relevo |
| **simulacion** | Núcleo en C# puro: mundo, facciones, economía, IA, guardado |
| **juego** | Lo que se ve en Unity: personaje, vista superior, construcción, integración |
| **datos-qa** | CSV, validación, jugador automático y comprobación corta |

El equipo base mantiene estos cuatro roles. Codex toma encargos de 3D cuando el hito los necesita. Cada hito tiene una idea, una sesión y un relevo escrito, con un máximo de 2-3 ayudantes.

## Trabajo desde varios sitios
GitHub es la fuente de verdad (repo privado con Git LFS). El PC Windows hace todo, el MacBook sirve para probar y editar, y la nube para docs, núcleo y pruebas. Misma versión exacta de Unity en todas partes.

## Eugenio en el desarrollo
Eugenio quiere participar él mismo en Unity, **guiado paso a paso**: una lista completa por bloques con puntos de aviso, no una pantalla por turno.
