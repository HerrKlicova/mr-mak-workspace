from helpers import *

# ───────────────────────── RESUMEN ─────────────────────────
def index(ctx):
    n_dec = len(ctx['decisiones'][0])
    explora = [
        ('personajes', 'personajes/heroes_y_companeros.png', 'Personajes y criaturas', 'Soldados, héroes, enemigos y los rasgos que los hacen personas.'),
        ('lugares', 'lore/mapa_peninsula_vareth.png', 'Lugares', 'El mapa interactivo de Vareth, edificios y entornos.'),
        ('facciones', 'lore/heraldica.png', 'Facciones y culturas', 'Hald, Marenza, Pasoferro y los terceros en comparación.'),
        ('mecanicas', 'batalla/batalla_de_ejercitos.png', 'Mecánicas', 'Simulación estilo Dwarf Fortress, inicios estilo Kenshi, combate.'),
        ('mundo-procedural', 'entornos/entornos.png', 'Mundo procedural', 'La arquitectura M2 v2: mapa, culturas, historia y mercado.'),
        ('historia', 'lore/los_marchitos.png', 'Historia y crónica', 'La Veta, la guerra fría y cómo el mundo escribe su historia.'),
        ('arte', 'estilo/estilo5_escena_ciudad.png', 'Dirección de arte', 'Estilo 5: cel-shaded, cobre y tierra, magia ámbar y cian.'),
        ('flujo-3d', 'equipo/armas_y_equipo.png', 'Flujo 3D de personajes', 'Los 10 pasos que sigue Codex, con las pruebas de Eugenio.'),
        ('ascua', 'sword-study/ascua.png', 'Espada Ascua de Hald', 'El primer asset de punta a punta: Tripo, Blender, Marso y Unity.'),
        ('visor-3d', 'personajes/soldado_hald/rig16.png', 'Soldado de Hald · Visor 3D', 'Prueba de articulaciones. Las físicas se ejecutan en Unity.'),
        ('prototipo-p1', 'edificios/edificios.png', 'Prototipo P1', 'Blockout jugable y control en tercera persona.'),
    ]
    return (
        hero('estilo/estilo5_escena_ciudad.png', 'Sandbox de fantasía cruda · Unity 6.7 LTS · nombre de trabajo',
             'MUNDO VIVO', 'Un mundo hostil que vive solo, con magia dominante y tecnología sutil, y que cuenta una historia distinta a cada jugador.',
             [('Cel-shaded', 'copper'), ('Magia ámbar y cian', 'amber'), ('Mundo muy crudo', 'red'), ('Núcleo en C# puro', 'cyan'), ('Tercera persona', 'ok')])
        + stats([(n_dec, 'decisiones tomadas por Eugenio'), ('15', 'imágenes de referencia, una por tema'), ('94', 'PR fusionados en main (15-dic)'), ('491', 'pruebas del núcleo, sin abrir Unity')])
        + '<h2>La idea en una frase</h2>'
        + quote('Eres un capitán en una tierra cruda y hostil, con tu grupo de seguidores y colonos, mientras una guerra que no controlas avanza sola hacia ti, y lo que hagas la torcerá un poco.', 'Concepto M0 · 13-dic-2026')
        + '<h2>Los cuatro pilares</h2>'
        + grid([
            card('El mundo vive sin ti', '<p>Facciones, asentamientos, caravanas y guerras avanzan solos. Puedes torcer su curso, no controlarlo.</p>', 'amber', '🌍'),
            card('Una historia distinta cada partida', '<p>Motivos, personajes y detonante se sortean con semilla, siempre con coherencia causal.</p>', 'cyan', '📜'),
            card('Personas, no unidades', '<p>Cada colono, seguidor y líder tiene personalidad, pasado, motivaciones y ética.</p>', 'copper', '🧑‍🤝‍🧑'),
            card('Libertad de inicio y de bando', '<p>Soldado, mercenario, fundador o sin bando. Puedes desertar o cambiar de lado, con consecuencias.</p>', 'violet', '🗡️'),
        ], 'g4')
        + '<h2>Dónde estamos</h2>'
        + timeline([
            ('done', '11-dic', 'Brainstorming y dirección de arte', '<p>Época, tono, lore de Vareth y estilo 5 aprobado como dirección provisional. 15 imágenes de referencia.</p>'),
            ('done', '13-dic', 'M0 y M1: concepto, plan y montaje', '<p>Documento de concepto, repositorio privado, proyecto Unity 6000.7.0f1 con URP.</p>'),
            ('done', '13-dic', 'M1b: la espada Ascua en Unity', '<p>Primer asset 3D de punta a punta con el flujo Tripo → Blender → Marso. Aceptada por Eugenio en Unity.</p>'),
            ('done', '13-dic', 'P1: primer prototipo jugable', '<p>Blockout a escala real y control en tercera persona. Eugenio: «se siente bien». Fusionado en <code>main</code>.</p>'),
            ('done', '13-dic', 'M2: el mundo procedural, cerrado', '<p>Mapa, culturas y facciones, historia de 0 a 750 años, economía de mercado de 38 productos y equilibrio comprobado con 50 mundos. Todo en <code>main</code>. Ver <a href="mundo-procedural.html">Mundo procedural</a>.</p>'),
            ('done', '13-dic', 'V1: dirección visual en Unity', '<p>Sombreado cel, contornos de tinta, luz y postprocesado en P1, todo ajustable desde un asset; la Ascua ya va en la mano. Aprobado por Eugenio y en <code>main</code> (ver <a href="arte.html">Dirección de arte</a>).</p>'),
            ('done', '13-dic', 'M3: el mundo vivo en Unity', '<p>Crear partida y ver el mundo, guardar y cargar, tu grupo en el mapa, entrar a pie en una plaza, alistarse, contratos, compañías, desertar y comerciar. Ver <a href="m3.html">M3</a>.</p>'),
            ('done', '13-15 dic', 'M4: ejércitos y batallas', '<p>Motor de batalla en C# puro, tu banda, encuentros, escaramuza en 3D, batallas de tu ejército, multitud lejana horneada en la GPU (1000 por bando), mando por grupos y vista táctica estilo Total War. El Hald de Codex camina, golpea, cae, dispara y forma (T-004 a T-009); los soldados de la IA eligen solos su gesto (D-155). Ver <a href="m4.html">M4</a>.</p>'),
            ('done', '14-dic', 'M5: personajes vivos', '<p>Ficha con pasado sacado de la crónica, ánimo, relaciones, decisiones propias, salud por partes del cuerpo, prótesis, enfermedades y conversaciones. Ver <a href="m5.html">M5</a>.</p>'),
            ('done', '14-15 dic', 'M6: tu asentamiento', '<p>Fundar, colonos con trabajos animados (T-014, T-016), pueblo en 3D con generador procedural y pincel de estructuras, comercio, defensa y asaltos con causa, familias y señorío. Heridas visibles en los colonos (T-011) y 20 colonos articulados a 3 ms (T-017). Ver <a href="m6.html">M6</a>.</p>'),
            ('done', '14-15 dic', 'Magia (T-015)', '<p>Diseño de Codex (D-097) y cuatro fases de Claude: duelo jugable, aprender y crear recetas, magia en la batalla con la Veta, recetas en combate y la magia guardada con la partida. Efectos VII.1 y Bola de fuego Ascua 3. Sello armado en suelo libre (D-157). <a href="magia/index.html">Magia de Vareth</a>.</p>'),
            ('done', '14-15 dic', 'M8 equipo y M9 economía orgánica', '<p>Inventario en tres niveles (persona, grupo y pueblo, panel I). Procedencia de los bienes, caravanas con tiempo y caravanas y barcos en el mapa con los envíos reales (D-148). Ver <a href="economia.html">Economía</a>.</p>'),
            ('now', 'En curso', 'Poses de soldado de Codex y tareas T-018 a T-021', '<p>El soldado Aunari (T-010) ya está en la campaña de cerca y de lejos (D-158). Las poses de manos compartidas de Codex ya siguen al equipo y a la IA (D-160). Codex hace además el jugador automático de M7 (T-022). En la cola de Codex: LOD ligero de la multitud Aunari, arco y ballesta ligeros, foco y runas, VFX de las formas, vuelo de los proyectiles y carro y barco del mapa.</p>'),
        ])
        + '<h2>Explora la wiki</h2>'
        + grid([pic_card(img, t, d, href=f'{slug}.html') for slug, img, t, d in explora], 'g3')
        + callout('<p>Esta wiki es el <b>escaparate vivo</b> del proyecto. Las páginas de <a href="decisiones.html">Decisiones</a>, <a href="devlog.html">DevLog</a> y el tablero de Codex en <a href="equipo.html">Equipo</a> se rellenan solas desde los .md del workspace; el resto lo escribe Claude y lo puede pedir cualquiera de vosotros. Nada se ha borrado: los documentos originales siguen en la carpeta y están enlazados en <a href="notas.html">Notas y documentos</a>.</p>', 'cyan', 'Cómo usar esto')
    )

# ───────────────────────── PERSONAJES ─────────────────────────
def personajes(ctx):
    return (
        hero('personajes/heroes_y_companeros.png', 'El mundo · Personajes', 'Personajes y criaturas',
             'Gente cansada, armadura abollada y símbolos ámbar. Nadie se ve limpio ni amable: es un mundo hostil.',
             [('Concept art', 'copper'), ('Referencia, no arte final', 'warn')])
        + '<h2>Héroes y compañeros</h2>'
        + '<p>Cuatro arquetipos del grupo del jugador. Sirven como referencia visual y como banco de pruebas del <a href="flujo-3d.html">flujo 3D de personajes</a>.</p>'
        + gallery([shot('personajes/heroes_y_companeros.png', '<b>Héroes y compañeros</b> · guerrero acorazado, hechicera encapuchada, exploradora con ballesta, sanadora viajera', 'heroes')], big=True)
        + grid([
            card('Guerrero acorazado con espada', '<p>Tabardo rojo desgarrado, cota de malla, armadura de hombros y brazos, cinturón con bolsas. Llegó hasta el ensamblaje, el rig y una animación en las pruebas de Eugenio.</p>', 'red', '⚔️', [('Probado en Tripo', 'ok')]),
            card('Hechicera encapuchada con bastón', '<p>Capa con capucha desgarrada, falda larga, brazos con guantes. Tiene multivista y vídeos de andar de frente y de perfil. Ver <a href="animaciones.html">Animaciones</a>.</p>', 'cyan', '🔮', [('Multivista y vídeos', 'cyan')]),
            card('Exploradora con ballesta', '<p>Concept de exploradora con ballesta. Todavía no se ha llevado a 3D.</p>', 'green', '🏹', [('Concept', 'copper')]),
            card('Sanadora viajera con mochila', '<p>Concept de sanadora de viaje con mochila. Todavía no se ha llevado a 3D.</p>', 'amber', '🩹', [('Concept', 'copper')]),
        ], 'g4')
        + '<h2>Soldados de infantería</h2>'
        + '<p>La infantería de las facciones: armadura abollada, estandartes y símbolos ámbar. La propuesta T-003 es construir primero <b>un soldado base de Hald sin armadura individual</b>, con rig y animaciones, porque es el mayor riesgo del pipeline.</p>'
        + gallery([shot('personajes/soldados_infanteria.png', '<b>Soldados de infantería</b> · cuatro soldados con armadura abollada y símbolos ámbar', 'soldados')], big=True)
        + '<h2>Enemigos y criaturas</h2>'
        + gallery([shot('criaturas/enemigos_y_criaturas.png', '<b>Enemigos y criaturas</b> · lobo de cristal cian, bruto con maza, sacerdote hechicero y gólem de vetalita', 'criaturas'),
                   shot('lore/los_marchitos.png', '<b>Los Marchitos</b> · gente y bestias deformadas por la Veta en un campo seco', 'criaturas')])
        + '<h2>El comandante</h2>'
        + gallery([shot('estilo/estilo5_personaje_comandante.png', '<b>Comandante</b> · bastón de cristal y pistola de chispa en un campamento al atardecer. Base del estilo 5.', 'comandante')], big=True)
        + '<h2>Qué los hace personas</h2>'
        + '<p>Cada personaje con nombre (líderes, herederos, señores, capitanes y, más adelante, colonos y seguidores) se define por <b>rasgos</b> y <b>valores</b>. De ahí salen sus decisiones, sus rencores y, por tanto, las historias. Es el sistema de M2 y se amplía en el nivel 2 completo.</p>'
        + grid([
            card('8 rasgos · de 0 a 100', chips([('valor', 'red'), ('crueldad', 'red'), ('ambición', 'amber'), ('codicia', 'amber'), ('prudencia', 'cyan'), ('ira', 'red'), ('honestidad', 'ok'), ('lealtad', 'ok')]) + '<p class="small" style="margin-top:10px">Nacen de la cultura con algo de ruido; los hijos mezclan a los padres.</p>', 'copper', '🎚️'),
            card('6 valores · de -50 a 50', chips([('deber', 'hald'), ('lucro', 'amber'), ('Veta', 'cyan'), ('honor', 'copper'), ('familia', 'ok'), ('paz', 'marenza')]) + '<p class="small" style="margin-top:10px">Deciden con quién se llevan bien y qué consideran imperdonable.</p>', 'violet', '⚖️'),
            card('Opinión entre personas', '<p>Afinidad de valores + choque de caracteres + familia + rencores (agravios de hechos pasados) + lo vivido: derrotas, hambre, ejecuciones.</p>', 'green', '🤝'),
        ], 'g3')
        + callout('<p>Referente: <b>RimWorld</b> y <b>Dwarf Fortress</b>. La idea es que un colono o un general produzca historias solo, por su pasado y su código moral. El detalle de rasgos, necesidades y estados mentales sigue por concretar: ver <a href="mecanicas.html">Mecánicas</a>.</p>', 'violet', 'Diseño pendiente')
    )

# ───────────────────────── LUGARES (mapa interactivo) ─────────────────────────
PINS = [
    # id, x%, y%, kind, tone, group, title, text, more, canon, first
    ('hald', 52.0, 14.0, 'Región · Norte', 'hald', 'reg', 'Hald', 'Altiplanos, valles helados, minas y pasos de montaña. Piedra, pinos y niebla. Sede de la Hegemonía de la Corona de Ceniza, monarquía militar y teocrática que quiere <b>contener</b> la Veta.', 'Fortaleza: sociedad disciplinada. Debilidad: pocos recursos, hambre en invierno, rigidez.', False, True),
    ('frostcrown', 54.6, 4.6, 'Ciudad', 'hald', 'ciu', 'Frostcrown', 'Plaza del extremo norte, junto a la cordillera nevada.', 'El mapa es concept art: el nombre no es canon.', True, False),
    ('whiteglen', 57.4, 18.8, 'Ciudad', 'hald', 'ciu', 'Whiteglen', 'Población en un valle nevado del interior de Hald, cerca de la ruta que baja hacia la Espina.', 'El mapa es concept art: el nombre no es canon.', True, False),
    ('espina', 47.0, 31.0, 'Cordillera', 'copper', 'reg', 'La Espina', 'Columna de montañas que recorre toda la península. Por su roca corren las venas de la Veta (línea cian y línea ámbar en el mapa).', 'En el mundo procedural, las cordilleras salen del generador de mapas.', False, False),
    ('veta', 49.0, 41.0, 'La Veta', 'cyan', 'reg', 'La Veta', 'Venas de energía bajo Vareth. Cristaliza como <b>vetalita</b>, ámbar o cian según su estado. Quien la domina tiene poder; quien la explota demasiado paga con los Marchitos.', 'Bajo el Gozne late la Veta más fuerte: es el detonante «Latido».', False, False),
    ('pasoferro', 50.6, 46.6, 'Ciudad-puente', 'amber', 'ciu', 'Pasoferro', 'El único puente-fortaleza que cruza el Gozne, una garganta de roca de 3 km. Ciudad en tierra de nadie, mantenida por ambos bandos desde el Tratado del Gozne.', 'En M2 v2 deja de ser un lugar fijo: es el tipo de paso estratégico que el mapa puede tener o no.', False, False),
    ('marenza', 55.5, 71.0, 'Región · Sur', 'marenza', 'reg', 'Marenza', 'Costa cálida, marismas, ciudades-puerto y llanuras de cultivo. La Liga de las Mil Velas: casas mercantes y compañías mercenarias que ven la Veta como un <b>recurso</b>.', 'Fortaleza: riqueza y adaptación. Debilidad: lealtades en venta y ciudades que se pelean.', False, False),
    ('solland', 41.0, 75.0, 'Ciudad', 'marenza', 'ciu', 'Solland', 'Puerto del suroeste de Marenza.', 'El mapa es concept art: el nombre no es canon.', True, False),
    ('velora', 60.0, 75.0, 'Ciudad', 'marenza', 'ciu', 'Velora', 'Ciudad de la costa este de Marenza.', 'El mapa es concept art: el nombre no es canon.', True, False),
    ('thalmarsh', 49.0, 87.0, 'Ruinas · Marisma', 'marenza', 'ciu', 'Thalmarsh', 'Ciudad entre marismas, en el extremo sur.', 'El mapa es concept art: el nombre no es canon.', True, False),
    ('brasas', 25.0, 43.0, 'Mar', 'cyan', 'mar', 'Mar de las Brasas', 'El mar occidental, con rutas de barcos de la Liga.', 'En el mapa: «The Ember Sea».', False, False),
    ('gris', 75.0, 33.0, 'Mar', 'cyan', 'mar', 'La Costa Gris', 'Aguas del este frente a Hald.', 'En el mapa: «The Grey Reach».', False, False),
    ('sol', 77.0, 84.0, 'Mar', 'cyan', 'mar', 'Golfo de la Llama Solar', 'Golfo del sureste, frente a Marenza.', 'En el mapa: «Sunspire Gulf».', False, False),
]

def lugares(ctx):
    pins = ''
    for pid, x, y, kind, tone, grp, title, text, more, canon, first in PINS:
        num = {'reg': '◆', 'ciu': '●', 'mar': '≈'}[grp]
        cls = 'pin ' + ('sea' if grp == 'mar' else 'reg' if grp == 'reg' else '') + (' veta' if pid == 'veta' else '')
        pins += (f'<button class="{cls}" type="button" style="left:{x}%;top:{y}%" data-group="{grp}" data-kind="{kind}" data-tone="{tone}" data-title="{esc(title)}" data-text="{esc(text)}" data-more="{esc(more)}"'
                 f'{" data-canon=1" if canon else ""}{" data-first=1" if first else ""} aria-label="{esc(title)}">{num}</button><span class="pin-tip" style="left:{x}%;top:{y}%">{title}</span>')
    mapa = ('<div class="mapwrap"><div class="filters" data-pinfilter><button type="button" data-f="*" aria-pressed="true">Todo</button><button type="button" data-f="reg" aria-pressed="false">Regiones</button>'
            '<button type="button" data-f="ciu" aria-pressed="false">Ciudades</button><button type="button" data-f="mar" aria-pressed="false">Mares</button></div>'
            '<div class="map" style="margin-top:14px"><img src="../assets/lore/mapa_peninsula_vareth.png" alt="Mapa de la península de Vareth" loading="lazy">' + pins + '</div>'
            '<div class="card mapinfo" style="margin-top:18px"></div></div>')
    return (
        hero('lore/mapa_peninsula_vareth.png', 'El mundo · Lugares', 'Lugares de Vareth',
             'Una península larga partida por una cordillera y unida por un solo puente. Norte helado, sur de puertos y, en medio, la Veta.',
             [('Mapa interactivo', 'cyan'), ('Lore v0, provisional', 'warn')])
        + '<h2>Mapa interactivo</h2>'
        + '<p>Pulsa un punto para ver qué es. Los filtros muestran solo regiones, ciudades o mares.</p>'
        + mapa
        + callout('<p>El mapa es <b>concept art</b> generado en el flujo de ElevenLabs. Sus nombres de ciudades (Frostcrown, Whiteglen, Solland, Velora, Thalmarsh) son del dibujo y <b>no son canon</b>. En el mundo procedural (M2 v2) Vareth pasará a ser un mapa opcional prediseñado, además de los mundos aleatorios.</p>', 'warn', 'Ojo')
        + '<h2>Los tres lugares clave</h2>'
        + grid([
            pic_card('lore/hald_corona_de_ceniza.png', 'Hald · Corona de Ceniza', 'Fortaleza de piedra, infantería pesada y Sellados con báculos de ámbar.', tags=[('Norte', 'hald')]),
            pic_card('lore/pasoferro.png', 'Pasoferro', 'Puente-fortaleza sobre la garganta, con la Veta brillando debajo.', tags=[('El Gozne', 'amber')]),
            pic_card('lore/marenza_liga_mil_velas.png', 'Marenza · Liga de las Mil Velas', 'Puerto con velas de colores, mosqueteros y mercaderes.', tags=[('Sur', 'marenza')]),
        ], 'g3')
        + '<h2>Edificios</h2>'
        + gallery([shot('edificios/edificios.png', '<b>Edificios</b> · atalaya, herrería, torre de magos y cuartel', 'edif')], big=True)
        + '<h2>Catálogo de estructuras</h2>'
        + '<p>20 hojas del 14-dic: cada cultura con su casa en 4 niveles (choza → casa → dos plantas → edificio mayor), defensas, utilidades, viviendas de Hondos y Perennes y el despiece modular que usa Codex en T-013. Tabla pieza → hoja en <code>assets/estructuras/LEEME.md</code>. <a href="https://claude.ai/artifact/HgHazA3Gkf4nL82sPFyrE3">Galería completa ↗</a></p>'
        + gallery([
                   shot('estructuras/E01_hald.jpg', '<b>Hald</b>', 'estr'),
                   shot('estructuras/E02_marenza.jpg', '<b>Marenza</b>', 'estr'),
                   shot('estructuras/E03_ysmar.jpg', '<b>Ysmar</b>', 'estr'),
                   shot('estructuras/E04_kharuun.jpg', '<b>Kharuun</b>', 'estr'),
                   shot('estructuras/E05_teodra.jpg', '<b>Teodra</b>', 'estr'),
                   shot('estructuras/E06_brennoc.jpg', '<b>Brennoc</b>', 'estr'),
                   shot('estructuras/E07_corvane.jpg', '<b>Corvane</b>', 'estr'),
                   shot('estructuras/E08_aunari.jpg', '<b>Aunari</b>', 'estr'),
                   shot('estructuras/D1_hald_teodra.jpg', '<b>Defensas · Hald + Teodra</b>', 'estr'),
                   shot('estructuras/D2_marenza_aunari.jpg', '<b>Defensas · Marenza + Aunari</b>', 'estr'),
                   shot('estructuras/D3_ysmar_brennoc.jpg', '<b>Defensas · Ysmar + Brennoc</b>', 'estr'),
                   shot('estructuras/D4_kharuun_corvane.jpg', '<b>Defensas · Kharuun + Corvane</b>', 'estr'),
                   shot('estructuras/U1_hald_teodra.jpg', '<b>Utilidades · Hald + Teodra</b>', 'estr'),
                   shot('estructuras/U2_marenza_aunari.jpg', '<b>Utilidades · Marenza + Aunari</b>', 'estr'),
                   shot('estructuras/U3_ysmar_brennoc.jpg', '<b>Utilidades · Ysmar + Brennoc</b>', 'estr'),
                   shot('estructuras/U4_kharuun_corvane.jpg', '<b>Utilidades · Kharuun + Corvane</b>', 'estr'),
                   shot('estructuras/K1_despiece_hald.jpg', '<b>Despiece modular Hald (T-013)</b>', 'estr'),
                   shot('estructuras/K2_despiece_marenza.jpg', '<b>Despiece modular Marenza</b>', 'estr'),
                   shot('estructuras/R1_hondos.jpg', '<b>Hondos · viviendas excavadas</b>', 'estr'),
                   shot('estructuras/R2_perennes.jpg', '<b>Perennes · residencias</b>', 'estr')])
        + '<h2>Entornos</h2>'
        + gallery([shot('entornos/entornos.png', '<b>Entornos</b> · ruinas con veta cian, bosque en llamas, muralla de montaña y marisma', 'ent'),
                   shot('estilo/estilo5_escena_ciudad.png', '<b>Escena de ciudad</b> · muralla, torre de vetalita y mercado (base del estilo 5)', 'ent')])
        + callout('<p>En el juego, estos lugares se construirán con <b>kits modulares por cultura</b> que la simulación combina según la riqueza, el clima y el estado de cada asentamiento (nuevo, gastado, quemado). Ver <a href="mundo-procedural.html">Mundo procedural</a>.</p>', 'cyan', 'Cómo se verán')
    )

# ───────────────────────── FACCIONES ─────────────────────────
def facciones(ctx):
    return (
        hero('lore/heraldica.png', 'El mundo · Facciones y culturas', 'Facciones y culturas',
             'Dos potencias en guerra fría, una ciudad en el medio y tres semillas de caos. Todo con su propia heráldica.',
             [('Lore v0', 'warn'), ('En el juego pasan a ser culturas', 'cyan')])
        + '<h2>Hald contra Marenza</h2>'
        + grid([
            card('Hald · Hegemonía de la Corona de Ceniza', kv([('Régimen', 'Monarquía militar y teocrática. Manda un Consejo de <b>Sellados</b>, magos-guerreros con sigilos de ámbar.'), ('Creencia', 'La Veta es sagrada y hay que <b>contenerla</b>. Raciona la vetalita y condena su uso comercial.'),
                    ('Fuerza', 'Infantería pesada en formación cerrada, magos de batalla, bestias entrenadas. Pocas armas de pólvora: las ven impuras.'), ('Estética', 'Piedra gris, cuero y acero abollado, estandartes negros con corona de brasas. Magia <b style="color:var(--amber)">ámbar</b>.'),
                    ('Fortaleza', 'Disciplina.'), ('Debilidad', 'Pocos recursos, hambre en invierno, rigidez.')]), 'hald', '🏔️', [('Norte', 'hald'), ('Ámbar', 'amber')]),
            card('Marenza · Liga de las Mil Velas', kv([('Régimen', 'Confederación de ciudades-puerto gobernadas por casas mercantes y <b>compañías mercenarias</b>.'), ('Creencia', 'La Veta es un recurso: <b>extraerla, venderla y mejorarla</b>.'),
                    ('Fuerza', 'Mosquetes de chispa con cargas de vetalita, flotas, mercenarios, oro. Magos como profesionales a sueldo.'), ('Estética', 'Madera, lonas, latón y cobre, velas con emblemas de colores. Magia <b style="color:var(--cyan)">cian</b>.'),
                    ('Fortaleza', 'Riqueza y adaptación.'), ('Debilidad', 'Lealtades en venta, ciudades que se pelean entre sí.')]), 'marenza', '⛵', [('Sur', 'marenza'), ('Cian', 'cyan')]),
        ], 'g2')
        + '<h2>Comparativa rápida</h2>'
        + table(['', 'Hald', 'Marenza', 'Pasoferro'], [
            ['Gobierno', 'Monarquía, primogenitura', 'Liga: el Primer Mercader sale de entre los señores', 'Ciudad libre, Alcaide elegido'],
            ['Cómo ve la Veta', 'Contenerla', 'Explotarla', 'Neutral'],
            ['Fuerte en', 'Ejército: más leva, disciplina y Sellados', 'Dinero: impuestos, venta de vetalita, mercenarios y flota', 'Peajes y murallas'],
            ['Valores de cultura', 'Deber, honor', 'Lucro', 'Paz, lucro'],
            ['Color de magia', 'Ámbar', 'Cian', '—'],
            ['Punto débil', 'Depende del grano del sur en invierno', 'Lealtades en venta', 'Está entre los dos'],
        ])
        + '<h2>Terceros: semillas de caos</h2>'
        + grid([
            card('Los Marchitos', '<p>Víctimas de la Veta: gente y bestias deformadas, errantes y peligrosas, cada vez más numerosas. Una horda aparece tras un <b>pulso</b>.</p>', 'red', '💀'),
            card('Bandas de saqueadores', '<p>Nacen del hambre, del desorden y de los desertores tras una guerra. Asaltan caravanas y aldeas débiles.</p>', 'copper', '🪓'),
            card('Culto del Pulso', '<p>Gente que cree que la Veta despierta y quiere ayudarla. Su peso en el juego aún está por decidir.</p>', 'violet', '🌀'),
            card('Compañías mercenarias', '<p>Se contratan en Pasoferro. Si pasan dos meses sin cobrar, se venden al enemigo o se marchan.</p>', 'amber', '💰'),
        ], 'g4')
        + '<h2>Heráldica</h2>'
        + gallery([shot('lore/heraldica.png', '<b>Heráldica</b> · Hald, Marenza, los Marchitos y el Culto del Pulso', 'her')], big=True)
        + callout('<p><b>Reinterpretación (M2 v2):</b> Hald y Marenza dejan de ser facciones fijas y pasan a ser dos <b>culturas</b> de un catálogo hecho a mano (estética, magia, valores, relación con la Veta). Las facciones concretas, con su nombre, emblema, gobierno y primer líder, nacen en cada partida a partir de esas culturas y del mapa. La heráldica se combina y se hereda con bodas y conquistas. Detalle en <a href="mundo-procedural.html">Mundo procedural</a>.</p>', 'cyan', 'Hacia dónde va')
    )

DISCOVER = [dict(slug='index', title='Resumen', icon='🏰', desc='Qué es MUNDO VIVO, pilares, estado actual y mapa de la wiki.', body=index)]
WORLD = [
    dict(slug='personajes', title='Personajes y criaturas', icon='🧙', desc='Héroes, soldados, enemigos, rasgos y valores de los personajes.', body=personajes),
    dict(slug='lugares', title='Lugares', icon='🗺️', desc='Mapa interactivo de Vareth, Hald, Marenza, Pasoferro, edificios y entornos.', body=lugares),
    dict(slug='facciones', title='Facciones y culturas', icon='⚑', desc='Hald, Marenza, Pasoferro, Marchitos, saqueadores, culto y heráldica.', body=facciones),
]
