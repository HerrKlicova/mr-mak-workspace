from helpers import *
import re

MARK = {'Claude': 'claude', 'Codex': 'codex', 'Eugenio': 'eugenio'}

# ───────────────────────── EQUIPO ─────────────────────────
def equipo(ctx):
    estados = {'propuesta': 'todo', 'lista': 'amber', 'en curso': 'copper', 'entregada': 'cyan', 'aceptada': 'ok'}
    def est(s):
        k = re.sub(r'[^a-záéíóú ]', ' ', s.lower()).split()
        k = k[0] if k else ''
        return chip(re.sub(r'\*', '', s.split('·')[0].split('(')[0].strip()) or '—', estados.get(k, ''))
    filas = [[f'<b>{t["id"]}</b>', t['title'], est(t['estado']), inline_md(t['dueno']) if t['dueno'] else '—'] for t in ctx['tareas']]
    costes = ctx['costes']
    tabla_costes = table(costes[0], costes[1:]) if len(costes) > 1 else '<p>Sin datos.</p>'
    return (
        hero('personajes/soldados_infanteria.png', 'Desarrollo · Equipo y reglas', 'Equipo y reglas de trabajo',
             'Claude lidera, Codex hace 3D y Eugenio decide. Cada cambio lleva la marca de quién lo hizo.',
             [('Claude', 'claude'), ('Codex', 'codex'), ('Eugenio', 'eugenio')])
        + '<h2>Reparto</h2>'
        + grid([
            card('Claude', '<p>Lidera diseño, planificación, simulación, jugabilidad e integración en Unity. Coordina escenas y prefabs compartidos, revisa las entregas 3D y mantiene el relevo del hito actual.</p>', 'copper', '🧭', [('[Claude]', 'claude')]),
            card('Codex', '<p>Convierte un encargo de arte aprobado en 3D: Tripo Studio, Blender, ensamblado, UVs, Marso, rig, animación, exportación y comprobaciones de importado.</p>', 'cyan', '🧊', [('[Codex]', 'codex')]),
            card('Eugenio', '<p>Elige la dirección, aprueba el arte y controla el gasto y la publicación. Cuando trabaja en Unity, recibe bloques completos de pasos con puntos de control.</p>', 'violet', '🎯', [('[Eugenio]', 'eugenio')]),
        ], 'g3')
        + '<h2>Mantener la wiki al día</h2>'
        + grid([
            card('Claude', '<p>Al cerrar un hito o una decisión, actualiza las páginas escritas a mano (<code>wiki/_src/content_*.py</code>) y reconstruye. Sube de versión el pie de la wiki cuando cambia algo grande.</p>', 'copper', '🧭', [('[Claude]', 'claude')]),
            card('Codex', '<p>Apunta cada entrega en <code>CHANGELOG.md</code>, el estado en <code>TAREAS-CODEX.md</code> y el gasto en <code>COSTES-3D.md</code>, deja los <code>.glb</code> en <code>assets/</code> y ejecuta <code>python wiki/_src/build.py</code>. Con eso se rellenan solos el DevLog, el tablero, los costes y la lista del <a href="visor-3d.html">Visor 3D</a>. Si una página escrita a mano se queda corta, lo anota en el changelog y Claude la actualiza.</p>', 'cyan', '🧊', [('[Codex]', 'codex')]),
            card('Eugenio', '<p>No tiene que hacer nada: si ve algo desfasado, lo dice y se corrige. La marca <code>[Claude]</code> o <code>[Codex]</code> del pie y del changelog dice quién tocó qué.</p>', 'violet', '🎯', [('[Eugenio]', 'eugenio')]),
        ], 'g3')
        + '<h2>Cómo se trabaja</h2>'
        + steps([
            ('Eugenio dice «revisa tus tareas»', 'Codex lee <code>TAREAS-CODEX.md</code> y trabaja <b>solo</b> las tareas en estado <code>Lista</code>.'),
            ('Claude marca <code>Lista</code> tras el OK de Eugenio', 'Nada de gasto de pago (Tripo, Marso, ElevenLabs) que la tarea no mencione.'),
            ('Codex entrega', 'Referencia, <code>.blend</code> editable, export, triángulos, escala, ejes y pivote, materiales, comprobaciones hechas y pendientes.'),
            ('Claude integra y Eugenio acepta', 'La aceptación distingue tres cosas: aprobación de la referencia, de la geometría y en el juego.'),
        ])
        + '<h2>Marcas y ramas</h2>'
        + ul(['Cada cambio del workspace lleva una entrada en el <a href="devlog.html">DevLog</a> (<code>CHANGELOG.md</code>) con <b>[Claude]</b>, <b>[Codex]</b> o <b>[Eugenio]</b> en el título.',
              'Cada commit empieza con la marca y el hito, p. ej. <code>[Codex] M04 (3D): …</code>. Ramas <code>claude/…</code> y <code>codex/…</code>.',
              'Un solo escritor por ruta. Un solo editor de Unity abierto a la vez. Nada a <code>main</code> ni <code>push</code> forzado sin OK de Eugenio.',
              'Binarios por Git LFS. El repo no guarda masters pesados: solo exports y mapas finales.',
              'Claves solo en variables de entorno.'])
        + '<h2>Modelos de Codex</h2>'
        + table(['Modelo', 'Para qué', 'Esfuerzo'], [['GPT-6.3 Astra', 'Todo el flujo 3D: imágenes, partes, Tripo, texturas, Marso, Blender, ensamblaje, rig y animación (D-023)', 'Medio'], ['GPT-6.2 Sol', 'Código del día a día fuera del flujo 3D, herramientas, pruebas y relevos', 'Medio'],
            ['GPT-6.1 Terra', 'Revisión de capturas y comparaciones visuales con lista', '—'], ['GPT-6 Luna', 'Ediciones pequeñas, inventarios, nombres de ficheros, resúmenes', 'Ligero']])
        + '<h2>Modelos de Claude</h2>'
        + table(['Tipo de tarea', 'Modelo · esfuerzo'], [['Hilo de coordinación del día a día', 'Opus 5.5 · medio'], ['Concepto, arquitectura del núcleo, sistemas grandes', 'Opus 5.5 · alto'], ['Núcleo C# y jugabilidad en Unity', 'Opus 5.5 · alto'],
            ['CSV, QA corto, docs pequeños', 'Sonnet 5.5 · medio/alto'], ['Trabajo mecánico', 'Haiku 5.5 · bajo'], ['Bug que no cae en 2 intentos', 'Opus 5.5 · xhigh, luego max'], ['Fable 5.2', 'Solo con OK expreso de Eugenio (caro)']])
        + '<h2>Herramientas externas en reserva</h2>'
        + '<p>Cuatro herramientas de código abierto que estudiaron Eugenio y Codex. No se instala ninguna ni cambia la arquitectura: se reconsideran en su hito y solo entran con una ventaja medida. Detalle en <code>EXTERNAL-TOOLS.md</code> y en <code>TECNICA.md</code>.</p>'
        + table(['Herramienta', 'Para qué', 'Se reconsidera en'], [['<a href="https://github.com/Effekseer/Effekseer">Effekseer</a>', 'Magia, fuego, partículas y ambiente', 'VFX (primera prueba: la llama del farol de Hald)'], ['<a href="https://github.com/recastnavigation/recastnavigation">Recast Navigation</a>', 'Multitudes y grupos', 'Batallas y multitudes, si Unity AI Navigation se queda corto'], ['<a href="https://github.com/guillaumeblanc/ozz-animation">ozz-animation</a>', 'Animar muchos personajes a la vez', 'Batallas y multitudes, si el perfilado lo pide'], ['<a href="https://github.com/Zylann/godot_voxel">Godot Voxel</a>', 'Terreno editable, excavación y cuevas (solo ideas)', 'Construcción y excavación']])
        + '<h2>Tablero de Codex</h2>'
        + '<p>Leído de <a href="../TAREAS-CODEX.md">TAREAS-CODEX.md</a> al reconstruir la wiki. Estados: Propuesta → Lista → En curso → Entregada → Aceptada.</p>'
        + table(['Tarea', 'Título', 'Estado', 'Dueño'], filas)
        + '<h2>Costes 3D</h2>'
        + '<p>De <a href="../COSTES-3D.md">COSTES-3D.md</a>. Los créditos son de cada proveedor y no se suman entre servicios. Un cargo desconocido no es cero.</p>'
        + tabla_costes
    )

# ───────────────────────── FLUJOS DE ELEVENLABS ─────────────────────────
def flujos_eleven(ctx):
    return (
        hero('estilo/estilo5_personaje_comandante.png', 'Desarrollo · Flujos de ElevenLabs', 'Flujos de ElevenLabs',
             'Aquí vive todo el brainstorming: imágenes, los audios ligados a cada idea y los vídeos de referencia.',
             [('Norma · 13-dic', 'ok'), ('MiniMax H3', 'violet')])
        + callout('<p><b>Regla de Eugenio:</b> todo el brainstorming de imágenes y cosas se hace en <b>flujos de ElevenLabs</b>. Ahí también se generan los audios conectados a su idea de imagen, y los <b>vídeos con MiniMax H3</b>, igual que en el lienzo de Tripo. Así hay una salida para crear vídeos sin depender del lienzo.</p>', 'cyan', 'Norma')
        + '<h2>El flujo de arte actual</h2>'
        + grid([card('Flujo de arte de MUNDO VIVO', '<p>Imágenes de estilo, personajes, enemigos, edificios, armas, entornos, batalla y lore, más los nodos «LORE – …».</p><p><a href="https://elevenlabs.io/app/flows/A9MFToGD4h1B4REv8bHL">Abrir el flujo en ElevenLabs ↗</a></p>', 'cyan', '🎬', [('A9MFToGD4h1B4REv8bHL', 'cyan')])], 'g2')
        + '<h2>Una idea, un grupo de nodos</h2>'
        + flow([('Imagen', 'La idea visual (gpt-image-2.5-sunburst, 1280×720)'), ('Audio', 'Efecto, ambiente o música conectada a esa imagen'), ('Vídeo', 'Referencia en movimiento con MiniMax H3'), ('Decisión', 'Eugenio elige; la elegida pasa a la wiki y al encargo 3D')])
        + '<h2>Qué se hace dónde</h2>'
        + table(['Necesidad', 'Dónde', 'Notas'], [
            ['Brainstorming de imágenes', 'Flujo de ElevenLabs', 'Una imagen por tema; las variantes se apartan sin borrarlas.'], ['Audios ligados a una idea', 'Flujo de ElevenLabs', '100 % ElevenLabs (D-005).'], ['Vídeos de referencia (andar, golpes)', 'Flujo de ElevenLabs con MiniMax H3', 'Desde una multivista, de frente y de perfil. Son referencia, no animación final.'],
            ['Mallas, UV y texturas', 'Tripo Studio vía MCP', 'Sin acceso al Agentic Canvas.'], ['Acabado PBR', 'Marso en Blender', 'Edit Texture y Generate PBR.'], ['Ensamblado, rig y animación', 'Blender (Codex)', 'Ver <a href="flujo-3d.html">Flujo 3D de personajes</a>.']])
        + '<h2>Costes que ya conocemos</h2>'
        + ul(['Una imagen de la espada Ascua con GPT Image 2.5 Sunburst: <b>675 créditos</b> de ElevenLabs.', 'Eugenio tiene mucho margen en ElevenLabs. Cada generación se apunta en <a href="equipo.html#costes-3d">Costes 3D</a>.', 'Las generaciones de pago que una tarea no mencione requieren preguntar antes.'])
        + '<h2>Cómo se enlaza con esta wiki</h2>'
        + '<p>Cada idea aprobada se queda con su imagen en <code>assets/</code> y se cita en <a href="arte.html">Dirección de arte</a>. Cuando una idea tenga audio o vídeo propio, se enlazará aquí al nodo del flujo.</p>'
    )

# ───────────────────────── DECISIONES ─────────────────────────
def decisiones(ctx):
    dec, abiertas, prop = ctx['decisiones']
    filas = [[f'<b>{i}</b>', inline_md(t), chip(f, 'copper')] for i, t, f in dec]
    return (
        hero('estilo/estilo5_escena_ciudad.png', 'Desarrollo · Decisiones', 'Decisiones',
             f'{len(dec)} decisiones tomadas por Eugenio y {len(abiertas)} preguntas abiertas. Se lee de DECISIONES.md cada vez que se reconstruye la wiki.',
             [(f'{len(dec)} decididas', 'ok'), (f'{len(abiertas)} abiertas', 'todo')])
        + '<h2>Decididas</h2>' + table(['ID', 'Decisión', 'Fecha'], filas)
        + '<h2>Propuestas aceptadas implícitamente</h2><p class="small">Revisables.</p>' + ul([inline_md(p) for p in prop])
        + '<h2>Preguntas abiertas</h2>' + ''.join(f'<div class="callout violet"><b class="t">Pregunta {n}</b>{inline_md(q)}</div>' for n, q in enumerate(abiertas, 1))
        + '<p class="small">Fuente: <a href="../DECISIONES.md">DECISIONES.md</a>. Para cambiar algo, díselo a Claude o a Eugenio; no se edita aquí.</p>'
    )

# ───────────────────────── IDEAS ─────────────────────────
def ideas(ctx):
    return (
        hero('batalla/batalla_de_ejercitos.png', 'Desarrollo · Ideas', 'Ideas',
             'Lo que está sobre la mesa y todavía no se ha decidido: propuestas, preguntas y cosas que podrían entrar más adelante.',
             [('Nada aquí es decisión', 'warn')])
        + '<h2>Propuestas en espera</h2>'
        + grid([
            card('Vareth como mapa opcional', '<p>Conservar la península como escenario prediseñado, además del mundo aleatorio.</p>', 'hald', '🗺️', [('Recomendación', 'amber')]),
            card('Simular 20 años antes de empezar', '<p>Como en Dwarf Fortress: llegas a un mundo con pasado, rencores y quizá ya en guerra. En M2 v2 se elige entre 0 y 500 años.</p>', 'amber', '⏳', [('Recomendación', 'amber')]),
            card('Hald no puede ser aniquilada del todo', '<p>Si se queda con 2-3 plazas, revueltas y tregua forzada. Las culturas son parte del lore.</p>', 'red', '🏔️', [('Recomendación', 'amber')]),
        ], 'g2')
        + '<h2>Ideas abiertas de diseño</h2>'
        + grid([
            card('Crueldad de la guerra', '<p>Hasta dónde llegan civiles, hambrunas y ejecuciones. El tono es muy crudo, pero la dosis exacta está por fijar.</p>', 'red', '🩸', [('Pregunta', 'todo')]),
            card('Tercera potencia jugable', '<p>Mercenarios o culto. Fuera de la 1.0 por ahora.</p>', 'violet', '🔱', [('Pregunta', 'todo')]),
            card('Parte incremental', '<p>Que se valore, sin forzarla. De momento fuera.</p>', 'green', '📈', [('Pregunta', 'todo')]),
            card('Rumores e información incompleta', '<p>Qué sabe cada personaje de cada secreto. Siguiente paso de la simulación.</p>', 'cyan', '👂'),
            card('Recuerdos que cambian la personalidad', '<p>Metas personales y relaciones entre personajes cercanos: el nivel 2 completo para colonos y seguidores.</p>', 'violet', '🧠'),
            card('Textos de crónica en CSV', '<p>Ahora están en el código; llevarlos a datos para darles variedad y voz.</p>', 'amber', '✒️'),
        ], 'g3')
        + '<h2>Ideas de producción</h2>'
        + ul(['Kits de arte modulares por cultura con etiquetas (cultura, riqueza, clima, estado, función) y estándares comunes de escala y pivotes.', 'Vídeos de referencia de animación con MiniMax H3 desde una multivista, con un método de prompts por decidir.', 'Una hoja de estilo en una frase para pegar en cada encargo de Tripo.', 'Que esta wiki tenga más mapas interactivos cuando exista el mapa procedural.'])
        + callout('<p>Eugenio decide. Cuando una idea se acepta, pasa a <a href="decisiones.html">Decisiones</a>; cuando se descarta, se queda aquí con su motivo.</p>', 'cyan', 'Cómo funciona esto')
    )

# ───────────────────────── DEVLOG ─────────────────────────
def devlog(ctx):
    ents = ctx['changelog']
    tot = {m: sum(1 for e in ents if e['mark'] == m) for m in MARK}
    out = []
    for e in ents:
        cuerpo = re.sub(r'\n(?=\S)', ' ', e['body']).strip()
        paras = [inline_md(p.strip()) for p in re.split(r'\n\s*\n', e['body']) if p.strip()]
        paras = [re.sub(r'\s*\n\s*', ' ', p) for p in paras]
        corto = paras[0] if paras else ''
        resto = ''.join(f'<p>{p}</p>' for p in paras[1:])
        cuerpo_html = f'<p>{corto}</p>' + (details('Ver el resto', resto) if resto else '')
        out.append(f'<li class="{"now" if e is ents[0] else "done"}"><span class="when">{e["date"]} · {chip("[" + e["mark"] + "]", MARK.get(e["mark"], ""))}</span><h3>{inline_md(e["title"])}</h3>{cuerpo_html}</li>')
    return (
        hero('estilo/estilo5_personaje_comandante.png', 'Desarrollo · DevLog', 'DevLog',
             'Todo lo que se ha hecho, quién lo hizo y cuándo. Se lee de CHANGELOG.md al reconstruir la wiki.',
             [(f'{len(ents)} entradas', 'copper'), (f'Claude {tot["Claude"]}', 'claude'), (f'Codex {tot["Codex"]}', 'codex'), (f'Eugenio {tot["Eugenio"]}', 'eugenio')])
        + '<h2>Cronología</h2><ul class="timeline">' + ''.join(out) + '</ul>'
        + '<p class="small">Fuente: <a href="../CHANGELOG.md">CHANGELOG.md</a>. Para añadir una entrada, edita ese fichero con tu marca; esta página la recogerá sola.</p>'
    )

# ───────────────────────── NOTAS ─────────────────────────
DOCS = [
    ('VISION.md', 'Visión', 'La idea, lo que quiere ser y las decisiones de Eugenio.'), ('CONCEPTO.md', 'Concepto (M0)', 'Pilares, bucles, escalas, riesgos y lo que queda fuera de la 1.0.'),
    ('LORE.md', 'Lore', 'Península de Vareth, facciones, la Veta y principios de diseño.'), ('MECANICAS.md', 'Mecánicas', 'Simulación, inicios, personajes, combate y escalas.'),
    ('ARTE.md', 'Arte', 'Estilo 5, paleta y galería.'), ('AUDIO.md', 'Audio', 'Qué se necesita y qué falta.'), ('TECNICA.md', 'Técnica', 'Motor, núcleo C#, pipeline 3D, Marso y prompt de Eugenio.'),
    ('DECISIONES.md', 'Decisiones', 'D-001 a D-019 y preguntas abiertas.'), ('PLAN.md', 'Plan', 'Hitos M0 a M7.'), ('INVESTIGACION-RIMWORLD-DF.md', 'Investigación RimWorld y DF', 'Qué sacar de RimWorld y Dwarf Fortress.'),
    ('ARRANQUE-TECNICO.md', 'Arranque técnico', 'Documento de arranque con el plan técnico.'), ('COLLABORATION.md', 'Colaboración', 'Reparto, marcas, entrega 3D, modelos de Codex.'),
    ('FLUJO-3D-PERSONAJES.md', 'Flujo 3D de personajes', 'Los 10 pasos para Codex.'), ('TAREAS-CODEX.md', 'Tareas para Codex', 'Tablero de encargos.'), ('COSTES-3D.md', 'Costes 3D', 'Créditos por modelo y proveedor.'), ('CHANGELOG.md', 'Changelog', 'Historial con marcas.'),
]
def notas(ctx):
    return (
        hero('estilo/estilo5_escena_ciudad.png', 'Desarrollo · Notas y documentos', 'Notas y documentos',
             'Los documentos originales de la carpeta, que siguen siendo la fuente. La wiki los resume y los enlaza.',
             [('Nada se ha movido', 'ok')])
        + '<h2>Documentos del proyecto</h2>'
        + grid([card(f'<a href="../{f}">{t}</a>', f'<p class="small">{d}</p><p class="small"><code>{f}</code></p>', 'copper') for f, t, d in DOCS], 'g3')
        + '<h2>Cómo está montada esta wiki</h2>'
        + grid([
            card('Es HTML con el sistema de informes de Mr. Mak', '<p>Usa <code>report.css</code> y <code>report.js</code> (visor de imágenes con zoom y descarga) con tema propio, como los demás proyectos de juego del workspace. Pestaña «Wiki» en la tarjeta de MUNDO VIVO.</p>', 'cyan', '🧱'),
            card('Se reconstruye con un comando', '<p><code>python wiki/_src/build.py</code> regenera las páginas. Decisiones, DevLog y el tablero de Codex se leen de los .md; el resto está en <code>wiki/_src/content_*.py</code>.</p>', 'amber', '🔧'),
            card('Un escritor por ruta', '<p>La carpeta <code>wiki/</code> la mantiene [Claude]. Codex y Eugenio pueden pedir cambios o añadir entradas al changelog y al tablero; la wiki las recogerá.</p>', 'violet', '✍️'),
        ], 'g3')
        + callout('<p>Inspiración: la wiki del juego <b>OVERLORD</b> de la persona que creó Mr. Mak (barra lateral con logo y secciones, cabeceras, tarjetas, galerías, mapas interactivos, comparativas). Aquí se sigue esa estructura con el estilo 5 de MUNDO VIVO. Todavía no están el visor de niveles ni el editor de mapas: llegarán con el mapa procedural.</p>', '', 'Referencia')
    )

PAGES = [
    dict(slug='equipo', title='Equipo y reglas', icon='🤝', desc='Reparto Claude Codex Eugenio, marcas, modelos, tablero de tareas y costes 3D.', body=equipo),
    dict(slug='flujos-eleven', title='Flujos de ElevenLabs', icon='🎬', desc='Dónde vive el brainstorming: imágenes, audios y vídeos MiniMax H3 en flujos.', body=flujos_eleven),
    dict(slug='decisiones', title='Decisiones', icon='✅', desc='Decisiones D-001 en adelante y preguntas abiertas, leídas de DECISIONES.md.', body=decisiones),
    dict(slug='ideas', title='Ideas', icon='💡', desc='Propuestas, preguntas abiertas e ideas de producción aún sin decidir.', body=ideas),
    dict(slug='devlog', title='DevLog', icon='📓', desc='Historial de cambios con marcas Claude Codex Eugenio, leído de CHANGELOG.md.', body=devlog),
    dict(slug='notas', title='Notas y documentos', icon='🗂️', desc='Índice de los documentos originales y cómo está montada esta wiki.', body=notas),
]
