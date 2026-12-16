from helpers import *
import os as _os
ROOT_DIR = _os.path.dirname(_os.path.dirname(_os.path.dirname(_os.path.abspath(__file__))))

# ───────────────────────── FLUJO 3D ─────────────────────────
def flujo_3d(ctx):
    S = lambda f, cap, cat='': shot('flujo-3d/' + f, cap, cat)
    return (
        hero('flujo-3d/tripo-lienzo-1.jpg', 'Producción 3D · Flujo de personajes', 'Flujo 3D de personajes',
             'Los 10 pasos que sigue Codex para llevar un personaje de una imagen a un modelo animado, según las pruebas de Eugenio en el lienzo de Tripo. Codex usa GPT-6.3 Astra con esfuerzo medio en todos ellos (D-023).',
             [('Norma para Codex', 'codex'), ('13-dic-2026', 'copper'), ('Pruebas de Eugenio', 'eugenio')])
        + callout('<p>Es la versión visual de <a href="../FLUJO-3D-PERSONAJES.md">FLUJO-3D-PERSONAJES.md</a>, que es la que lee Codex. Está también en la guía de colaboración (<a href="../COLLABORATION.md">COLLABORATION.md</a>) y como regla 8 del tablero de tareas. Los objetos sueltos (armas, props) siguen el flujo corto de abajo.</p>', 'cyan', 'Dónde está la norma')
        + '<h2>Los 10 pasos</h2>'
        + steps([
            ('Imagen del personaje', 'Referencia aprobada del estilo 5, hecha en un flujo de ElevenLabs.', 'Flujo de ElevenLabs · aprueba Eugenio'),
            ('Pasar el personaje a T-pose', 'Cuerpo entero, brazos abiertos, fondo neutro.', 'Edición de imagen'),
            ('Dividir en partes con sentido', 'Cabeza y pelo, cuerpo base, ropa, armaduras, cinturón, botas, arma, capa o tabardo. Siempre manteniendo el sentido de lo que se hace: cada parte debe encajar con las demás.', 'Extracción de elementos'),
            ('Modelar cada parte con Tripo P2', 'Más o menos quads según la complejidad: una cabeza o una armadura piden más que un cinturón liso.', 'Tripo Studio vía MCP'),
            ('Smart UV', 'UVs limpias en cada parte.', 'Tripo / Blender'),
            ('Textura por parte, sin PBR', 'Color solamente (D-014). Se conserva el original sin tocar.', 'Tripo Studio'),
            ('Marso y trabajo en Blender', 'Edit Texture y después Generate PBR, como en la espada. Revisión y arreglos.', 'Codex · GPT-6.3 Astra · Blender + Marso'),
            ('Ensamblaje', 'Todas las partes se juntan en un solo personaje en Blender.', 'Codex · GPT-6.3 Astra'),
            ('Rig', 'Esqueleto compatible con Unity Humanoid.', 'Codex · GPT-6.3 Astra'),
            ('Animación', 'Todo el movimiento corporal parte de vídeo personalizado. RGBMoCap → FBX → Blender → Unity Humanoid. Telas y colgantes con física en Unity.', 'Codex · GPT-6.3 Astra'),
        ])
        + '<h2>Las pruebas de Eugenio en el lienzo de Tripo</h2>'
        + '<p>Partió de la imagen <b>Héroes y compañeros</b>. El guerrero llegó hasta el ensamblaje, el rig y una animación; la hechicera, a la multivista, los vídeos de andar y sus partes. Pulsa una captura para verla grande.</p>'
        + gallery([
            S('tripo-lienzo-1.jpg', '<b>Vista general del lienzo.</b> Imagen de héroes → extracción de elementos → partes del guerrero → mallas → Smart UV → texturas → ensamblaje (a la derecha). Abajo, la hechicera con su multivista.', 'lienzo'),
            S('tripo-lienzo-2.jpg', '<b>Extracción de elementos.</b> De la imagen salen cuatro personajes. El guerrero pasa a T-pose y se divide en: cabeza y cabello, cuerpo base, cota de malla y jubón, armadura de hombros y brazos, tabardo, cinturón con bolsas, pantalones, armadura de piernas y botas, y espada. Cada parte pasa por «Malla de topología inteligente».', 'lienzo'),
            S('tripo-lienzo-3.jpg', '<b>Smart UV y texturas.</b> Cada parte del guerrero tiene su Smart UV y su generación de texturas, una a una.', 'lienzo'),
            S('tripo-lienzo-4.jpg', '<b>Ensamblaje → Rigging → Animación.</b> Todas las partes entran en un nodo de ensamblaje del personaje, y de ahí al rig y a la animación.', 'lienzo'),
            S('tripo-lienzo-5.jpg', '<b>La hechicera encapuchada.</b> Imagen → multivista (frente, derecha, izquierda, espalda) → vídeos de andar → extracción de partes: cabeza, capa con capucha, brazos con guantes, cinturones, falda larga y botas.', 'lienzo'),
        ], cls='canvas')
        + '<h2>Qué puede hacer Codex y qué no</h2>'
        + grid([
            card('Sí, con el MCP de Tripo', '<p>Generar cada parte con Smart Mesh P2, hacer Smart UV y texturizar sin PBR. Antes de cada tarea se comprueba qué operaciones ofrece el MCP en ese momento.</p>', 'green', '✅'),
            card('No: el Agentic Canvas', '<p>El MCP de Tripo <b>no da acceso al lienzo</b>. Los nodos de extracción de elementos, multivista, vídeo y ensamblaje no se lanzan desde Codex. Si un paso solo se puede hacer allí, Codex lo dice y Eugenio lo hace.</p>', 'red', '⛔'),
            card('Alternativa', '<p>Imágenes, partes y vídeos pueden hacerse en <b>flujos de ElevenLabs</b>, que también tienen MiniMax H3. Ver <a href="flujos-eleven.html">Flujos de ElevenLabs</a>.</p>', 'cyan', '🔀'),
        ], 'g3')
        + '<h2>Flujo corto para objetos (D-014)</h2>'
        + flow([('Tripo', 'Textura con color, sin PBR, Smart Mesh P2 en quads'), ('Blender', 'Escala, pivotes, topología y UVs'), ('Marso · Edit Texture', 'Mejora el original sin cambiarlo'), ('Marso · Generate PBR', 'Roughness, metallic, normal'), ('Unity URP', 'Importar y comprobar cel-shaded')])
        + '<p>Ejemplo completo: <a href="ascua.html">la espada Ascua de Hald</a>.</p>'
        + '<h2>Presupuesto y reintentos</h2>'
        + grid([
            card('Tripo', '<p>~21.000 créditos y <b>reintentos gratis ilimitados</b> (suscripción Max).</p>', 'copper', '🧊'),
            card('Orden si un modelo sale mal', '<p>1) Reintentar en Tripo. 2) Editar la parte en Tripo. 3) Solo después, Blender (Codex).</p>', 'amber', '🔁'),
            card('Marso', '<p>30 créditos de retextura + 30 de PBR por modelo (según Eugenio).</p>', 'violet', '🎨'),
            card('ElevenLabs', '<p>Mucho margen. Cada imagen o vídeo gasta créditos que se anotan.</p>', 'cyan', '🎬'),
        ], 'g4')
        + '<p class="small">Todo gasto de pago que la tarea no mencione requiere preguntar antes a Eugenio. Los costes reales se apuntan en <a href="equipo.html#costes-3d">Costes 3D</a>.</p>'
    )

# ───────────────────────── ASCUA ─────────────────────────
def ascua(ctx):
    return (
        hero('sword-study/ascua.png', 'Producción 3D · Primer asset', 'Ascua de Hald',
             'La espada con corona de brasas y una sola gema ámbar. Primer asset llevado de la imagen a Unity.',
             [('Aceptada en Unity', 'ok'), ('T-001', 'codex'), ('Tripo → Blender → Marso', 'copper')])
        + '<h2>Camino de la espada</h2>'
        + timeline([('done', '12-dic', 'Referencia aprobada', '<p>Eugenio eligió Hald y aprobó el PNG: silueta de cobre, una sola gema ámbar. Una imagen de GPT Image 2.5 Sunburst, 675 créditos de ElevenLabs.</p>'),
                    ('done', '12-dic', 'Comparación Tripo contra modelado manual', '<p>Misma imagen, dos mallas: Tripo P2 y una hecha a mano en Blender. Eugenio se quedó con la de Tripo.</p>'),
                    ('done', '12-dic', 'Acabado con Marso', '<p>Edit Texture y PBR (120 créditos entre dos acabados). Resultado final: el par D-014.</p>'),
                    ('done', '13-dic', 'T-001: paquete para Unity', '<p>Codex lo entregó en <code>assets/unity-ready/ascua/</code>. Corregida la procedencia: la primera versión salía de la prueba antigua.</p>'),
                    ('done', '13-dic', 'M1b: integrada en Unity', '<p>Claude la integró con textura D-014; Eugenio la aprobó en Unity: +Y arriba, pivote en la empuñadura.</p>'),
                    ('done', '13-dic', 'V1: shader cel-shaded y en la mano', '<p>Claude la pasó al shader <code>MV/Toon</code> con una máscara de emisión para gemas y runas, y la puso en la mano del jugador de P1 (pivote en la empuñadura). En <code>main</code>.</p>'),
                    ('now', 'Pendiente', 'Mapas para el juego', '<p>Bajar los mapas de 4K a 2K/1K.</p>')])
        + '<h2>Comparativas</h2>'
        + tabs([
            ('Referencia aprobada', shot('sword-study/ascua.png', '<b>Referencia aprobada.</b> Silueta de cobre que repite la corona de la heráldica; una sola gema ámbar en el centro.')),
            ('Tripo contra manual', shot('sword-study/manual/comparison.png', '<b>Tripo P2 (izquierda de cada par) frente a Blender manual (derecha).</b> Vista frontal, a 50° y en wireframe, con la misma luz.')),
            ('Acabados con Marso', shot('sword-study/marso/Ascua_PBR.png', '<b>Acabados con Marso.</b> Delante y por detrás (151°), Tripo P2 y Blender. Es el estudio histórico previo a D-014.')),
            ('Entrega a Unity (T-001)', shot('unity-ready/ascua/compare.png', '<b>Comparación entregada por Codex</b> en <code>assets/unity-ready/ascua/</code>. Sustituye a la prueba antigua.')),
        ])
        + '<h2>Los números</h2>'
        + table(['Malla', 'Tripo P2', 'Manual', 'En Unity'], [
            ['Vértices', '1.309', '680', '5.052 (tras separar UV)'], ['Triángulos', '2.502', '1.320', '5.094'], ['Quads', '1.118', '660', '—'],
            ['Bordes abiertos', '114', '0', '—'], ['Editable', 'Ascua_P2.blend', 'Ascua_Manual.blend', 'PF_Ascua_Hald (prefab)']])
        + '<p class="small">Los recuentos de Unity dependen del importador. Ninguna cifra fija un presupuesto universal: hay que medir en Unity con una multitud representativa.</p>'
        + '<h2>Cuánto costó</h2>'
        + grid([card('ElevenLabs', '<p><b>675</b> créditos · una imagen de referencia.</p>', 'cyan', '🖼️'), card('Marso', '<p><b>120</b> créditos · dos acabados (30 retextura + 30 PBR cada uno).</p>', 'violet', '🎨'), card('Tripo', '<p>No verificado: una ejecución de Smart Mesh P2 sin recibo de créditos.</p>', 'copper', '🧊')], 'g3')
        + '<p>Prompt de Eugenio para Marso, resumen de decisiones y checks: <a href="../TECNICA.md">TECNICA.md</a>. Estudio completo con descargas: <a href="../ascua.html">ascua.html</a>.</p>'
    )

# ───────────────────────── P1 ─────────────────────────
def prototipo_p1(ctx):
    return (
        hero('edificios/edificios.png', 'Producción 3D · Prototipo', 'P1 · Primer prototipo jugable',
             'Un campamento, una muralla, un barranco y cuestas en cajas grises a escala real, para sentir el control en tercera persona.',
             [('Fusionado en main', 'ok'), ('«Se siente bien»', 'eugenio'), ('Sin arte nuevo', 'warn')], alt='Edificios de referencia')
        + stats([('11/11', 'comprobaciones automáticas en un ejecutable de Windows'), ('0', 'errores en el log'), ('1 m', 'es 1 unidad, todo a escala real')])
        + quote('Se siente bien.', 'Eugenio tras probar P1 · 13-dic-2026')
        + callout('<p><b>Magia, 15-dic (D-141, PR 80, fusionado en main):</b> en el duelo de P1 los estallidos de Ascua, Marea y Luto son los de <b>VII.1</b> y la Bola de fuego vuela como la <b>Ascua 3</b> de Bruma. V6 sigue de respaldo en <code>AjustesMagia</code>. <a href="../assets/magia-vfx/juego/index.html">Capturas y vídeos en el juego</a>.</p>')
        + '<h2>Controles</h2>'
        + table(['Acción', 'Teclado y ratón', 'Mando'], [
            ['Mover', 'WASD', 'Stick izquierdo (poco inclinado = andar)'], ['Cámara', 'Ratón · rueda = zoom', 'Stick derecho'], ['Esprint', 'Shift (mantener)', 'L3'], ['Andar', 'Alt izquierdo (alterna)', '—'],
            ['Saltar', 'Espacio', 'A'], ['Esquivar', 'Ctrl izquierdo, V o botón lateral', 'B'], ['Golpear (combo de 3)', 'Clic izquierdo', 'X o RB'], ['Fijar objetivo', 'Clic central o Tab', 'R3'],
            ['Cambiar de objetivo', 'Q / E o rueda', 'Stick derecho a un lado'], ['Órdenes', '1 seguidme · 2 quietos · 3 atacad', 'Cruceta ↑ · ← · →'], ['Reaparecer', 'R', 'Cruceta ↓']])
        + '<h2>Qué hay en el mapa</h2>'
        + grid([
            card('Campamento', '<p>Empalizada de 24 × 24 m con portón al norte, tiendas, cajas de 1 m, marco de puerta de 1 × 2,1 m y torre a 5 m.</p>', 'copper', '⛺'),
            card('Muralla', '<p>40 m, 7 m de alto, puerta de 4 m y escalera al adarve con escalones de 25 cm.</p>', 'hald', '🧱'),
            card('Barranco', '<p>10 m de hondo y 10 de ancho, con puente de 1,6 m. Salto de 2,5 m corriendo y de 3,5 m con esprint.</p>', 'red', '🌉'),
            card('Cuestas', '<p>Meseta de 6 m con rampas de 20°, 35° y 50°. La de 50° no se sube (límite 45°).</p>', 'green', '⛰️'),
            card('Bandidos y muñecos', '<p>Tres bandidos que se ponen rojos antes de golpear, y muñecos para probar el combo y el fijado de objetivo.</p>', 'amber', '🎯'),
            card('Túnel y escalones', '<p>Túnel de 4 × 3 m para la cámara en sitios estrechos y escalones de 0,25 a 1,5 m.</p>', 'violet', '🚇'),
        ], 'g3')
        + '<h2>Ajustar el tacto en vivo</h2>'
        + '<p>Todos los números están en un solo asset, <code>Assets/_MV/Juego/AjustesP1.asset</code> (como un Data Asset de Unreal). Se cambia en el Inspector <b>mientras juegas</b>; se aplica al momento y se queda guardado al salir de Play.</p>'
        + table(['Sensación', 'Campos', 'Valor inicial'], [
            ['Velocidad', '<code>velocidadAndar</code> · <code>velocidadCorrer</code> · <code>velocidadEsprint</code>', '1,8 · 4,5 · 7 m/s'], ['Inercia', '<code>aceleracion</code> · <code>frenada</code>', '30 · 40 m/s²'], ['Salto', '<code>alturaSalto</code> · <code>gravedad</code> · <code>controlAereo</code>', '1,1 m · 25 · 0,35'],
            ['Esquiva', '<code>esquivaDistancia</code> · <code>esquivaDuracion</code>', '4,5 m · 0,38 s'], ['Cámara', '<code>camaraDistancia</code> · <code>camaraAltura</code> · <code>camaraHombro</code> · <code>camaraFov</code>', '4,5 m · 1,55 m · 0,45 m · 60°'], ['Seguidores', '<code>seguidorDistancia</code> · <code>seguidorSeparacion</code>', '1 m detrás · 2,2 m al lado']])
        + callout('<p>Los valores iniciales de la tabla son los de fábrica. Después se adoptaron los valores de la prueba de Eugenio como predeterminados. Preferencia de Eugenio: toda la jugabilidad futura debe tener ajustes tuneables a mano, en vivo, como estos.</p>', 'violet', 'Ojo')
        + '<h2>Cómo está hecho, para quien viene de Unreal</h2>'
        + table(['Unity (aquí)', 'Equivalente en Unreal'], [
            ['<code>CharacterController</code> en el Jugador', 'Cápsula + CharacterMovementComponent, más simple'], ['<code>CamaraOrbital</code>', 'SpringArm + Camera, con choque contra el escenario'], ['<code>EntradaJugador</code> (Input System en código)', 'Input Actions + Input Mapping Context'],
            ['<code>CombateJugador</code> (anticipación / activo / recuperación)', 'Un montage con notifies, con tiempos fijos (aún sin animaciones)'], ['<code>NavMeshSurface</code> + <code>NavMeshAgent</code>', 'NavMeshBoundsVolume + AIController con MoveTo'],
            ['<code>Salud</code> con eventos', 'Componente de salud con delegados OnTakeDamage'], ['<code>AjustesP1</code> (ScriptableObject)', 'Data Asset'], ['<code>ConstruirEscenaP1</code> (script de editor)', 'Editor Utility que monta el nivel']])
        + '<h2>Siguiente</h2>'
        + ul(['Trepar bordes y muros bajos (no entra en este corte).', 'Estamina, bloqueo y golpe fuerte, si el combate lo pide.', 'Animaciones reales cuando haya un personaje con rig (Codex): ver <a href="animaciones.html">Animaciones</a>.', 'Los seguidores solo atacan con la orden 3: pueden defender por su cuenta en «seguidme».'])
        + '<p class="small">Guía completa para abrirlo y jugar: <code>docs/P1_PROTOTIPO.md</code> en el repo del juego.</p>'
    )

# ───────────────────────── VISOR 3D ─────────────────────────
def _modelos():
    """GLB/glTF que haya en assets/ (se buscan al reconstruir). Devuelve [(ruta relativa a assets, nombre, MB)]."""
    import os
    base = os.path.join(ROOT_DIR, 'assets'); out = []
    for dp, dn, fn in os.walk(base, followlinks=True):
        dn[:] = sorted(d for d in dn if d not in ('flujo-3d',))
        for f in sorted(fn):
            if f.lower().endswith(('.glb', '.gltf')):
                full = os.path.join(dp, f); rel = os.path.relpath(full, base).replace(os.sep, '/')
                out.append((rel, {'Hald_Walk_QA.glb': 'Hald · GVHMR (anterior)', 'Hald_FlowHMR.glb': 'Hald · Marcha FlowHMR'}.get(f, os.path.splitext(f)[0].replace('_', ' ')), os.path.getsize(full) / 1048576))
    return out

def visor_3d(ctx):
    ms = sorted(_modelos(), key=lambda row: not row[0].endswith('Hald_FlowHMR.glb'))
    if ms:
        lista = ''.join(
            f'<button type="button" class="vz-model" data-src="../assets/{esc(r)}" data-name="{esc(n)}" data-mb="{mb:.1f}"><b>{esc(n)}</b>'
            f'<small>{esc(r.rsplit("/", 1)[0])} · {mb:.1f} MB</small></button>' for r, n, mb in ms)
    else:
        lista = '<p class="small">Aún no hay ningún .glb en <code>assets/</code>. Arrastra uno aquí al lado.</p>'
    return (
        hero('sword-study/ascua.png', 'Producción 3D · Herramienta', 'Visor 3D',
             'Mira los modelos del proyecto girando, con zoom y luz, sin abrir Blender ni Unity. Funciona con cualquier .glb.',
             [('Hald · Marcha FlowHMR', 'cyan'), ('Arrastra tu .glb', 'copper'), ('Sin internet', 'ok')])
        + '''<div class="vz" data-vz>
<div class="vz-stage"><model-viewer id="vzv" camera-controls touch-action="pan-y" auto-rotate rotation-per-second="18deg" shadow-intensity="1" shadow-softness="0.9" exposure="1" environment-image="neutral" interaction-prompt="none" alt="Modelo 3D" loading="eager" reveal="auto"></model-viewer>
<div class="vz-hud"><div class="vz-name" id="vzname">Elige un modelo →</div><div class="vz-dim" id="vzdim"></div></div>
<div class="vz-load" id="vzload" hidden><div class="vz-bar"><i id="vzbar"></i></div><span id="vzlt">Cargando…</span></div>
<div class="vz-err" id="vzerr" hidden></div>
<div class="vz-drop" id="vzdrop" hidden>Suelta el .glb para verlo</div></div>
<aside class="vz-panel">
<h3>Modelos del proyecto</h3><div class="vz-list" id="vzlist">''' + lista + '''</div>
<label class="vz-file"><input type="file" id="vzfile" accept=".glb,.gltf,model/gltf-binary"><span>📂 Abrir un .glb de tu PC</span></label>
<h3>Vista</h3>
<div class="vz-row"><label><input type="checkbox" id="vzrot" checked> Girar solo</label><label><input type="checkbox" id="vzshadow" checked> Sombra</label></div>
<div class="vz-row"><label>Fondo <select id="vzbg"><option value="forja">Forja (oscuro cálido)</option><option value="neutro">Gris neutro</option><option value="cian">Cian mágico</option><option value="claro">Claro</option></select></label></div>
<div class="vz-row"><label>Luz <input type="range" id="vzexp" min="0.3" max="2.5" step="0.05" value="1"></label></div>
<div class="vz-row" id="vzanimrow" hidden><label>Animación <select id="vzanim"></select></label><button type="button" id="vzplay">⏸ Pausa</button></div>
<div class="vz-row"><button type="button" id="vzreset">↺ Restablecer cámara</button><button type="button" id="vzshot">📷 Captura PNG</button></div>
<p class="small vz-keys">Ratón: arrastra = girar, rueda = zoom, clic derecho o Mayús + arrastrar = mover. Móvil: un dedo gira, dos hacen zoom.</p>
</aside></div>'''
        + '<h2>Cómo añadir modelos</h2>'
        + grid([
            card('Arrastrar y soltar', '<p>Suelta cualquier <b>.glb</b> sobre el visor, o usa «Abrir un .glb de tu PC». No hace falta reconstruir nada y no se sube a ningún sitio.</p>', 'cyan', '🖱️'),
            card('Que salga en la lista', '<p>Guarda el .glb en cualquier carpeta de <code>assets/</code> y ejecuta <code>python wiki/_src/build.py</code>. Aparece solo, con su carpeta y su peso.</p>', 'copper', '📁'),
            card('Qué formatos vale', '<p><b>.glb y .gltf</b> sí. Un .fbx o un .blend no: hay que exportarlo a GLB desde Blender (los acabados de Marso ya salen en GLB).</p>', 'amber', '📦'),
        ], 'g3')
        + callout('<p>Los GLB de Marso pesan unos 30 MB por las texturas de 4K, así que el primero tarda unos segundos en cargar. Los modelos con rig y animación muestran un selector de animación en el panel. Si algún día un GLB va comprimido con Draco, el visor necesitará internet para ese caso.</p>', 'violet', 'Ojo')
        + '<p class="small">Hecho con la pieza de código abierto <code>model-viewer</code> de Google (licencia Apache 2.0), copiada en <code>wiki/_src/vendor/</code> para que funcione sin conexión. Es un visor de comprobación rápida: el aspecto final con el shader cel-shaded se ve en Unity.</p>'
    )

PAGES = [
    dict(slug='flujo-3d', title='Flujo 3D de personajes', icon='🧊', desc='Los 10 pasos de imagen a personaje animado, pruebas de Eugenio en Tripo y límites del MCP.', body=flujo_3d),
    dict(slug='ascua', title='Espada Ascua de Hald', icon='🗡️', desc='Primer asset de punta a punta: Tripo P2, Blender, Marso y Unity, con comparativas.', body=ascua),
    dict(slug='visor-3d', title='Visor 3D', icon='🔮', desc='Visor de modelos .glb en el navegador: gira, zoom, luz, animaciones y arrastrar tus propios archivos.', head='<script type="module" src="_src/vendor/model-viewer.min.js"></script>\n<script defer src="_src/visor.js"></script>\n', body=visor_3d),
    dict(slug='prototipo-p1', title='Prototipo P1', icon='🎮', desc='Blockout jugable, controles, ajustes en vivo y equivalencias con Unreal.', body=prototipo_p1),
]
