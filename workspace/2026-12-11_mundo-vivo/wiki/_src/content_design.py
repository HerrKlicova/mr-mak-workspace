from helpers import *

# ───────────────────────── MECÁNICAS ─────────────────────────
def mecanicas(ctx):
    return (
        hero('batalla/batalla_de_ejercitos.png', 'Diseño del juego · Mecánicas', 'Mecánicas',
             'Un mundo que se simula solo, inicios libres, personajes con moral y combate en tiempo real. Lo provisional está marcado.',
             [('Todo reversible', 'warn'), ('Lo decidido, en verde', 'ok')])
        + '<h2>Simulación del mundo · estilo Dwarf Fortress</h2>'
        + grid([
            card('Fijo en todas las partidas', '<p>Las <b>reglas</b> del mundo, el carácter de las culturas y la forma de la Veta. (En M2 v2 la geografía deja de ser fija: ver <a href="mundo-procedural.html">Mundo procedural</a>.)</p>', 'hald', '📌'),
            card('Aleatorio con semilla', '<p>Dónde están los asentamientos, quién manda, qué casas y compañías existen, cómo y cuándo estalla la guerra, traiciones, alianzas rotas, hambrunas y brotes de Marchitos.</p>', 'marenza', '🎲'),
            card('Coherencia causal', '<p>Cada hecho guarda <b>quién, qué, dónde, cuándo y por qué</b>. Nada ocurre «porque sí».</p>', 'amber', '🔗', [('Decidido', 'ok')]),
        ], 'g3')
        + ul(['<b>El mundo avanza sin ti.</b> Tu mano puede torcer su curso (ganar una batalla, matar a un general, entregar una ciudad), pero también pasan cosas sin ti.',
              '<b>Historia generada.</b> El mundo escribe su crónica y el jugador puede leerla. Ver <a href="historia.html">Historia y crónica</a>.',
              '<b>Consecuencia técnica.</b> El núcleo de simulación es determinista con semilla y se prueba sin abrir Unity. Es la pieza central del proyecto.'])
        + '<h2>Cuatro inicios · estilo Kenshi</h2>'
        + grid([
            card('Soldado', '<p>Sirves a Hald o a Marenza. Luchas en sus batallas… o desertas.</p>', 'hald', '⚔️', [('Decidido', 'ok')]),
            card('Mercenario', '<p>Te contratan facciones, casas o ciudades para misiones o campañas.</p>', 'amber', '💰', [('Decidido', 'ok')]),
            card('Fundador', '<p>Levantas un asentamiento en una frontera disputada con tus colonos.</p>', 'green', '🏕️', [('Decidido', 'ok')]),
            card('Sin bando', '<p>Superviviente libre en una tierra sin escudo.</p>', 'red', '🐺', [('Decidido', 'ok')]),
        ], 'g4')
        + '<p>Cada inicio trae equipo, relaciones y objetivos distintos. Puedes seguir en tu facción, desertar o cambiar de bando, con consecuencias (reputación, persecución). Tu grupo de seguidores y colonos puede crecer hasta ser tu propia fuerza o asentamiento. <span class="small">Reputación por facción, contratos, rangos y deserción son un hito propio, no entran en el prototipo inicial.</span></p>'
        + '<h2>Combate, derrota y partida</h2>'
        + table(['Tema', 'Decisión', 'Estado'], [
            ['Combate', 'En tiempo real, con tu personaje y tu grupo. En el prototipo se resuelve de forma simple.', chip('Decidido', 'ok')],
            ['Derrota', 'Se basa en cargar partida. Normalmente, si te derrotan, te capturan en lugar de morir.', chip('Decidido', 'ok')],
            ['Partida', 'Indefinida, sin final fijo.', chip('Decidido', 'ok')],
            ['Mundo', 'Hostil: facciones y terceros pueden atacarte, traicionarte o dejarte morir. El peligro viene del mundo, no de una dificultad artificial.', chip('Decidido', 'ok')],
            ['Tono', 'Muy crudo, estilo The Witcher, para adultos. La crudeza sale de la simulación y la historia, no de assets explícitos.', chip('Decidido', 'ok')],
        ])
        + '<h2>Dos escalas</h2>'
        + flow([('Local', 'Tu personaje en <b>tercera persona</b>, combate en tiempo real, tu grupo.'), ('Mundo y colonia', 'Vista superior para viajar entre asentamientos y gestionar el tuyo.'), ('El paso entre ambas', 'Pieza central, no un añadido. Hipótesis a probar en M4: sin cortes de carga.')])
        + '<h2>Niveles de detalle de la simulación</h2>'
        + steps([('Cerca de ti', 'Personajes completos, con necesidades, estados de ánimo y relaciones.'), ('Asentamientos próximos', 'Población y economía con detalle medio.'), ('Resto del mapa', 'Datos agregados por asentamiento y facción, por ticks de mundo.'), ('Historia pasada', 'Eventos resumidos en la crónica.')])
        + '<h2>De dónde sacamos las ideas</h2>'
        + grid([
            card('Dwarf Fortress', '<p>Mundo y crónica generados, personalidad profunda.</p>', 'copper', '⛏️'),
            card('RimWorld', '<p>Colonos con historias propias y un narrador que marca el ritmo como «director suave».</p>', 'red', '🪐'),
            card('Kenshi', '<p>Inicios libres, reputación y deserción.</p>', 'green', '🏜️'),
            card('Mount &amp; Blade', '<p>Mapa de campaña y mercenarios.</p>', 'amber', '🐎'),
            card('The Witcher', '<p>Tono y moral gris.</p>', 'violet', '🐺'),
        ], 'g3')
        + callout('<p>Ideas aún abiertas: la crueldad exacta de la guerra (civiles, hambrunas, ejecuciones), una tercera potencia jugable y una parte incremental. Están en <a href="ideas.html">Ideas</a>.</p>', '', 'Abierto')
    )

# ───────────────────────── MUNDO PROCEDURAL ─────────────────────────
def mundo_procedural(ctx):
    paso = lambda n, t, x: details(f'<span class="chip copper">{n}</span> {t}', x)
    return (
        hero('entornos/entornos.png', 'Diseño del juego · M2 v2', 'El mundo procedural',
             'Primero el mapa, después quién vive en él según el terreno, y después la historia. Como en Dwarf Fortress, pero con nuestra identidad.',
             [('M2 cerrado', 'ok'), ('Todo en main', 'ok'), ('Núcleo determinista', 'cyan')])
        + callout('<p>Documento completo: <a href="https://claude.ai/artifact/UojHwWKJFvYAHRw2zZY9iN">M2 v2 · Arquitectura del mundo procedural</a>. Esta página es su resumen visual. La versión 1 (PR 1 del repo, rama <code>claude/m2-mundo-papel</code>) ya funciona con el mapa fijo de Vareth.</p><p><b>Estado (13-dic): M2 cerrado.</b> Las cinco fases están fusionadas en <code>main</code>: el <a href="#m2a-el-mapa-procedural">mapa (M2a, PR 3)</a>, las culturas y facciones (M2b, PR 4), la <a href="historia-mundo.html">historia (M2c, PR 5)</a>, la <a href="economia.html">economía (M2d, PR 6)</a> y el <a href="equilibrio.html">equilibrio de 50 mundos (M2e, PR 7)</a>.</p>', 'cyan', 'Fuente y estado')
        + '<h2>De la versión 1 a la 2</h2>'
        + grid([
            card('Antes · M2 v1', '<p>Mapa fijo (península), dos reinos fijos más Pasoferro, un solo bien (grano) y 100 años desde el tratado.</p>', 'hald', '🏛️', [('Hecho', 'ok')]),
            card('Ahora · M2 v2', '<p>Mapa procedural de 4 tamaños y 5 formas (continente, dos tierras, archipiélago, costa, mar interior), de 2 a 8 facciones que salen de las culturas, de 0 a 750 años de historia a elegir y un mercado con ~30 productos encadenados.</p>', 'amber', '🌍', [('Propuesta', 'warn')]),
            card('Lo que no cambia', '<p>Núcleo determinista con semilla, crónica con causas y secretos, personajes con rasgos y valores, y las reglas de sucesión, conjuras, guerra y bandas, que pasan de dos reinos a N facciones.</p>', 'green', '♻️'),
        ], 'g3')
        + '<h2>Orden de generación</h2>'
        + '<p>Cada paso solo usa lo que dejó el anterior, así la historia encaja con el mapa: si salen islas, salen potencias marítimas; si hay una sola cordillera con hierro, por ella se pelea.</p>'
        + flow([('1 · Mapa', 'Relieve, ríos, clima, biomas y recursos'), ('2 · Lectura', 'Nota por región; pasos estratégicos'), ('3 · Culturas', 'Muchas, a mano, en CSV'), ('4 · Facciones', 'Nacen en cada partida'), ('5 · Historia', '0-750 años simulados'), ('6 · Inicio', 'Eliges año e inicio')])
        + paso('1', 'Mapa', '<p>El jugador elige forma y tamaño (península, archipiélago, costa rota, continente con cordilleras) o deja que salga sola. Se generan relieve, ríos, clima, biomas y recursos: tierras fértiles, bosques, pesca, minerales y vetas de la Veta. El mapa se divide en unas 150-400 regiones con caminos y rutas de mar.</p>')
        + paso('2', 'Lectura del mapa', '<p>Cada región recibe una nota por fertilidad, costa, minas, defensa y conexiones. Se marcan los pasos estratégicos: estrechos, desfiladeros y puertos únicos. <b>Pasoferro deja de ser fijo</b> y pasa a ser el tipo de lugar que el mapa puede tener o no.</p>')
        + paso('3', 'Culturas (a mano, en CSV)', '<p>Cada una dice qué terreno prefiere, qué sabe hacer (marinos, mineros, jinetes, magos), sus valores, su relación con la Veta, sus gobiernos posibles y sus nombres. Se colocan donde el terreno les conviene. Una cultura marinera solo aparece si hay costa que la sostenga.</p>')
        + paso('4', 'Facciones (procedurales)', '<p>Nacen de los primeros asentamientos de cada cultura: nombre, emblema, gobierno sorteado entre los que permite la cultura (monarquía, liga mercantil, teocracia, ciudad libre, clan), casas nobles y primer líder. Con el tiempo se parten, se unen, se conquistan o desaparecen.</p>')
        + paso('5', 'Historia', '<p>Se simulan los años que pida el jugador con los sistemas del PR 1 generalizados: fundaciones, crecimiento, comercio, guerras, sucesiones, traiciones y pulsos de la Veta. La historia lejana va en grueso (por meses, solo los personajes importantes) para que sea rápida, y queda en la crónica con ruinas, rencores y figuras históricas.</p>')
        + paso('6', 'Inicio', '<p>Como en Dwarf Fortress, el jugador ve el mapa y la crónica, elige el año y uno de los cuatro inicios. A partir de ahí el mundo sigue con todo el detalle cerca del jugador.</p>')
        + '<h2>Economía de mercado</h2>'
        + '<p>Empezamos con unos <b>30 productos</b> bien enlazados y se amplía añadiendo filas en un CSV, sin tocar código.</p>'
        + '<div class="card">' + ''.join([
            chain(['mineral de hierro', 'lingotes', 'armas y armaduras']), chain(['vetalita bruta', 'vetalita refinada', 'munición rúnica y amuletos']),
            chain(['grano', 'harina', 'pan y raciones de campaña']), chain(['madera', 'tablones', 'barcos y máquinas de asedio']),
            chain(['lana y cuero', 'ropa y arneses']), chain(['sal', 'conservar comida en invierno y asedios'])]) + '</div>'
        + grid([
            card('Quién produce qué', '<p>Cada asentamiento produce según lo que tiene cerca (minas, bosque, tierra fértil, costa). Una ciudad minera no come de su mina: necesita comprar grano.</p>', 'copper', '⛏️'),
            card('Precios vivos', '<p>El precio sube si hay poca oferta, mucha demanda o poco almacén. Una guerra dispara el hierro y el grano; una buena cosecha lo hunde.</p>', 'amber', '📈'),
            card('Mercaderes y caravanas', '<p>Compran barato y venden caro por rutas reales, con distancia, peajes y riesgo. Si una ruta es peligrosa la evitan y algunas ciudades se quedan sin suministro.</p>', 'green', '🐪'),
            card('Monopolio, conquista, escasez', '<p>Quien controla la única mina de un producto puede subir el precio o cortar la venta. Si un enemigo la arrasa, el precio se dispara en todo el mapa: sustitutos peores, contrabando y, a veces, una guerra por el recurso.</p>', 'red', '⚔️'),
        ], 'g4')
        + '<h2>Arte a mano, combinado por la máquina</h2>'
        + '<p>Producimos a mano cientos de piezas y el juego las combina con reglas. La máquina no inventa arte: elige y mezcla el que le damos.</p>'
        + grid([
            card('Kit por cultura', '<p>Casas, murallas, torres, tejados, estandartes, armaduras, cascos, armas, telas, motivos heráldicos y tablas de nombres.</p>', 'copper', '🧰'),
            card('Piezas con etiquetas', '<p>Cultura, riqueza, clima, época o tecnología, estado (nuevo, gastado, quemado) y función (vivienda, defensa, templo, taller).</p>', 'cyan', '🏷️'),
            card('Mezclas gratis', '<p>Una ciudad conquistada hace 80 años mezcla piezas de las dos culturas. Sale de la historia simulada.</p>', 'violet', '🧬'),
            card('Estándares comunes', '<p>Misma escala, pivotes, puntos de conexión y paleta, para que encajen y Codex pueda producir en serie con Tripo.</p>', 'green', '📐'),
        ], 'g4')
        + '<h2>M2a · El mapa procedural</h2>'
        + callout('<p>Terminado el 13-dic y <b>fusionado en main</b> (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/3">PR 3</a>). Todo lo de abajo sale de <code>MAPA_PROCEDURAL.md</code>. Las decisiones de Eugenio que lo guían: tamaño elegible, muchas culturas a mano, historia de 0 a 750 años y Vareth solo como mapa interno de pruebas.</p>', 'ok', 'Estado: en main')
        + '<p>Con una semilla, un tamaño y una forma, genera una rejilla de celdas de unos 3 km. Cada mapa lleva relieve, lagos y mar interior, ríos, clima, 16 biomas, yacimientos, estrechos y los mejores sitios para asentarse. Después, en M2b-M2e, culturas, facciones, historia y economía se adaptan a él.</p>'
        + stats([('4', 'tamaños, de 384 × 288 a 1.152 × 864 km'), ('5', 'formas de mundo, y «aleatoria»'), ('16', 'biomas'), ('~60 ms', 'un mapa mediano'), ('~300 ms', 'un mapa enorme')])
        + shot('mapas/galeria_formas_semilla11.png', '<b>Las cinco formas con la misma semilla (11), más un mapa enorme.</b> Los cuadrados blancos son los sitios para asentarse, los círculos rojos los estrechos, las líneas azules los ríos y los puntos de color los yacimientos. Arriba: continente, dos tierras enfrentadas y archipiélago; abajo: costa abierta, mar interior y dos tierras en tamaño enorme.', 'mapa')
        + '<h3>Tamaños</h3>'
        + table(['Tamaño', 'Celdas', 'Kilómetros', 'Sitios para asentarse'], [['Pequeño', '128 × 96', '384 × 288', '45'], ['Mediano', '192 × 144', '576 × 432', '90'], ['Grande', '256 × 192', '768 × 576', '150'], ['Enorme', '384 × 288', '1.152 × 864', '300']])
        + '<h3>Formas</h3>'
        + grid([
            card('Un gran continente', '<p>Una masa de tierra con cordilleras y alguna isla suelta.</p>', 'green', '🌎'),
            card('Dos tierras enfrentadas', '<p>Un canal entre ellas que a veces deja un estrecho: de ahí saldrá un Pasoferro.</p>', 'hald', '⚔️'),
            card('Archipiélago', '<p>Muchas islas. Salen más sitios en la costa y, luego, potencias marítimas.</p>', 'marenza', '🏝️'),
            card('Costa abierta al mar', '<p>Un lado del mapa se abre al océano.</p>', 'cyan', '🌊'),
            card('Mar interior', '<p>Tierras alrededor de un gran mar interior.</p>', 'amber', '🛶'),
            card('Aleatoria', '<p>Elige una de las anteriores por peso (<code>formas.csv</code>).</p>', 'violet', '🎲'),
        ], 'g3')
        + '<h3>Orden de generación</h3>'
        + paso('1', 'Relieve', '<p>Manchas de tierra según la forma, ruido fractal retorcido y cordilleras con ruido de crestas. El borde se hunde salvo el lado abierto de «costa».</p>')
        + paso('2', 'Nivel del mar', '<p>Deja la fracción de tierra de la forma. La montaña ocupa entre el 12 y el 22 % de la tierra, según la semilla.</p>')
        + paso('3', 'Agua', '<p>El agua cerrada pequeña es lago y la grande, mar interior. Cada celda sabe a dónde baja su agua y las hondonadas se llenan formando lagos.</p>')
        + paso('4', 'Clima', '<p>La temperatura depende de la latitud (el norte es frío) y de la altura. El viento húmedo carga lluvia sobre el mar y la suelta en tierra al subir laderas: hay sombras de lluvia detrás de las cordilleras.</p>')
        + paso('5', 'Ríos', '<p>Nacen donde se acumula bastante lluvia y siempre llegan al mar, a un lago o fuera del mapa.</p>')
        + paso('6', 'Biomas', '<p>16 biomas (<code>biomas.csv</code>) por temperatura, humedad y altura.</p>')
        + paso('7', 'Masas de tierra y estrechos', '<p>Clasifica continente, isla e islote y busca el paso de mar más corto entre dos tierras, de hasta 6 celdas. Pasoferro saldrá de aquí.</p>')
        + paso('8', 'Yacimientos', '<p>Hierro, cobre, plata, oro, carbón, sal, mármol, vetalita y ámbar vivo, cada uno en sus biomas (<code>recursos.csv</code>).</p>')
        + paso('9', 'Sitios', '<p>Los mejores lugares para asentarse, separados entre sí: fertilidad, río, costa, lago y yacimientos cerca. M2b pondrá asentamientos en ellos.</p>')
        + '<h3>Las formas, una a una</h3>'
        + gallery([
            shot('mapas/mapa_11_mediano_continente.png', '<b>Continente · mediano.</b> Semilla 11.', 'mapa'),
            shot('mapas/mapa_11_mediano_dos_continentes.png', '<b>Dos tierras enfrentadas · mediano.</b> El canal deja un estrecho.', 'mapa'),
            shot('mapas/mapa_11_mediano_archipielago.png', '<b>Archipiélago · mediano.</b> Los círculos rojos son estrechos entre islas.', 'mapa'),
            shot('mapas/mapa_11_mediano_costa.png', '<b>Costa abierta al mar · mediano.</b>', 'mapa'),
            shot('mapas/mapa_11_mediano_mar_interior.png', '<b>Mar interior · mediano.</b>', 'mapa'),
            shot('mapas/mapa_11_enorme_dos_continentes.png', '<b>Dos tierras · enorme.</b> Hasta 300 sitios para asentarse.', 'mapa'),
        ], cls='canvas')
        + '<h3>Principios</h3>'
        + grid([
            card('Todo ajustable sin código', '<p>Unos 45 parámetros con nota en <code>Datos/mapa/*.csv</code>. En Unity se podrá exponer como <code>AjustesP1</code>.</p>', 'amber', '🎚️'),
            card('Determinista en cualquier máquina', '<p>Ruido propio que solo usa sumas, multiplicaciones, divisiones y raíz cuadrada: mismo resultado exacto en .NET, Mono e IL2CPP.</p>', 'cyan', '🔁'),
            card('Rápido', '<p>Un mapa mediano en unos 60 ms y uno enorme en unos 300 ms, medidos en la nube.</p>', 'green', '⚡'),
        ], 'g3')
        + '<h3>Resultados (20 semillas, tamaño mediano)</h3>'
        + ul(['<b>Archipiélagos:</b> de 5 a 12 tierras habitadas, del 59 al 80 % de los sitios en la costa y la mitad de la tierra a 3 celdas o menos del mar.', '<b>Continentes:</b> del 20 al 46 % de sitios costeros y una quinta parte de la tierra costera.', '<b>Dos tierras enfrentadas:</b> hay estrecho entre ellas en la mitad de las semillas.', 'Es la base para que M2b cree potencias marítimas donde hay islas.'])
        + '<h3>Cómo probarlo</h3>'
        + '<pre class="code">dotnet run --project Tools/mundo-consola -- --mapa --semilla 7 --tamano grande --forma archipielago\ndotnet run --project Tools/mundo-consola -- --mapa --semilla 7 --ascii\ndotnet run --project Tools/mundo-consola -- --informe-mapas 20 --tamano mediano</pre>'
        + '<p>Escribe <code>salida/mapa_&lt;semilla&gt;_&lt;tamaño&gt;_&lt;forma&gt;.png</code> (biomas con sombreado, costa entintada, ríos, yacimientos, sitios en blanco y estrechos en rojo) y un <code>.txt</code> con el resumen y el mapa en texto. <b>22 pruebas nuevas</b> del mapa (49 en total en <code>Tools/nucleo-tests</code>): tablas, determinismo, tamaños, tierra y montaña, drenaje sin ciclos, ríos continuos, sitios separados, yacimientos y rendimiento.</p>'
        + callout('<p>Siguiente: <b>M2b</b>. Culturas a mano en CSV con sus preferencias de terreno, colocadas por el mapa (una cultura marinera solo donde hay costa), y facciones procedurales con nombre, capital, fronteras y líderes sobre los sitios. Istmos y puertos de montaña se detectarán con las rutas.</p>', 'violet', 'Después')
        + '<h2>Plan por fases</h2>'
        + timeline([('done', 'M2a', 'Mapa', '<p>Generador con semilla (relieve, costas, islas, ríos, climas, recursos). En main (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/3">PR 3</a>). Un mapa de islas da más sitios en la costa: la base de las potencias marítimas.</p>'),
                    ('done', 'M2b', 'Culturas y facciones', '<p>Muchas culturas a mano en CSV, reglas para colocarlas y facciones procedurales con nombre, capital, fronteras y líderes. En main (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/4">PR 4</a>).</p>'),
                    ('done', 'M2c', 'Historia de N años', '<p>De 0 a 750 años para N facciones, con crónica de causas y secretos. Ver <a href="historia-mundo.html">Historia del mundo</a>. En main (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/5">PR 5</a>).</p>'),
                    ('done', 'M2d', 'Economía de mercado', '<p>38 productos, mercados con precio vivo, caravanas, monopolios y escasez. Ver <a href="economia.html">Economía y comercio</a>. En main (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/6">PR 6</a>).</p>'),
                    ('done', 'M2e', 'Informe de 50 mundos', '<p>46 de 50 mundos sanos y guerras de 4 años de media. Ver <a href="equilibrio.html">Un mundo distinto cada vez</a>. En main (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/7">PR 7</a>).</p>')])
        + '<h2>Lo que ya funciona (M2 v1)</h2>'
        + stats([('~0,1 s', 'por partida de 100 años'), ('27', 'pruebas en verde'), ('~90', 'parámetros en CSV, cada uno con su nota'), ('30 × 100', 'mundos y años probados')])
        + table(['Qué (media de 30 mundos × 100 años)', 'Media', 'Rango'], [
            ['Guerras por siglo', '2,3', '0-7 (26 de 30 mundos tienen guerra)'], ['Meses en guerra', '46 (3,8 % del tiempo)', '0-113'], ['Conquistas', '20', '0-59'], ['Saqueos', '7', '0-25'],
            ['Traiciones (señores y mercenarios)', '0,9', '0-5'], ['Hambrunas', '16', '8-30'], ['Pulsos de la Veta', '8', '3-22'], ['Cambios de soberano (3 facciones)', '14', '10-19']])
        + '<h2>Decisiones de Eugenio sobre M2 v2</h2>'
        + grid([
            card('1 · Culturas', '<p><b>Decidido (13-dic):</b> muchas culturas a mano, escalables por datos, y facciones concretas procedurales.</p>', 'green', '✅'),
            card('2 · Tamaño del mundo', '<p><b>Decidido:</b> elegible entre pequeño, mediano, grande y enorme (de 45 a 300 sitios).</p>', 'green', '✅'),
            card('3 · Años de historia', '<p><b>Decidido:</b> de 0 a 750 años.</p>', 'green', '✅'),
            card('4 · Vareth', '<p><b>Decidido:</b> solo como mapa interno de pruebas.</p>', 'green', '✅'),
            card('5 · El PR 1 (M2 v1)', '<p><b>Decidido:</b> el PR 1 queda como base, sin fusionar, y la v2 se construye encima. El <a href="https://github.com/HerrKlicova/mundo-vivo/pull/3">PR 3</a> (M2a) ya lo contiene.</p>', 'green', '✅'),
        ], 'g3')

        + callout('<p><b>Riesgos:</b> el arte limita la variedad (cada cultura exige su kit); el alcance es mucho mayor que el del PR 1 (se mitiga por fases visibles en consola); el equilibrio es más difícil con mapas distintos (informe de 50 mundos y tests); y la coherencia: el mapa manda. <b>Sin ingeniería inversa de Dwarf Fortress:</b> su código es cerrado; nos inspiramos en lo que Tarn Adams ha explicado públicamente.</p>', 'red', 'Riesgos')
    )

# ───────────────────────── HISTORIA ─────────────────────────
def historia(ctx):
    return (
        hero('lore/los_marchitos.png', 'Diseño del juego · Historia', 'Historia y crónica',
             'Bajo la tierra corre la Veta. Cuando alguien la explota demasiado, la tierra responde. Y dos potencias se culpan la una a la otra.',
             [('Lore v0', 'warn'), ('Crónica generada por el juego', 'cyan')])
        + callout('<p>En M2 v2 la historia se generará <b>sobre el mapa</b> y no sobre un mapa fijo (fase M2c). M2 está cerrado y la historia procedural ya funciona: ver <a href="historia-mundo.html">Historia del mundo</a>. Esta página describe el lore de Vareth, que pasa a ser un mapa interno de pruebas.</p>', 'cyan', 'Del lore a la historia procedural')
        + '<h2>La Veta</h2>'
        + grid([
            card('Qué es', '<p>Venas de energía bajo Vareth que cristalizan como <b>vetalita</b>, ámbar o cian según su estado. Quien la domina tiene poder.</p>', 'cyan', '💎'),
            card('Qué cuesta', '<p>La Veta no es amable: se agota y muerde. Quien la explota demasiado paga con los <b>Marchitos</b>, gente y bestias deformadas.</p>', 'red', '☠️'),
            card('Cómo se usa', '<p>La tecnología nace para aprovecharla sin tocarla: balas rúnicas, lámparas, engranajes pequeños de latón.</p>', 'amber', '⚙️'),
        ], 'g3')
        + '<h2>La guerra fría</h2>'
        + timeline([('done', 'Hace 20 años', 'Guerra de la Espina', '<p>Acabó en tablas.</p>'),
                    ('done', 'Hace 20 años', 'Tratado del Gozne', '<p>Repartió el control de Pasoferro y prohibió las tropas en la garganta.</p>'),
                    ('now', 'Desde entonces', 'Espías, bloqueos y propaganda', '<p>Comercio con trabas y culpas cruzadas, a punto de estallar.</p>')])
        + '<h2>Lo que se cuece · el detonante</h2>'
        + '<p>El detonante de la guerra no es fijo: en cada partida se sortea o se combina, y los motivos salen con coherencia causal.</p>'
        + grid([
            card('A · Latido', '<p>La Veta bajo el Gozne empieza a <b>pulsar</b>. Cada pulso mata cosechas y crea Marchitos. Hald culpa a la minería del sur; Marenza, a los rituales del norte.</p>', 'cyan', '🫀', [('Recomendado', 'ok')]),
            card('B · El heredero muerto', '<p>El heredero de la Corona de Ceniza aparece muerto en Pasoferro, con munición de la Liga. Nadie sabe quién lo hizo.</p>', 'red', '🗡️', [('Recomendado', 'ok')]),
            card('C · La veta nueva', '<p>Se descubre un yacimiento enorme bajo la garganta. Quien lo controle decide la guerra.</p>', 'amber', '⛏️'),
        ], 'g3')
        + callout('<p>Ya <b>emergen solos</b> en la simulación: los pulsos salen de la presión de los yacimientos y el «heredero muerto» puede ser una conjura con pruebas falsas. Dejar A + B como base es la recomendación; la decisión sigue siendo de Eugenio (ver <a href="decisiones.html">Decisiones</a>).</p>', 'cyan', 'En la simulación')
        + '<h2>Verdad y versión pública</h2>'
        + '<p>Algunos hechos tienen una <b>verdad oculta</b> (falsas banderas, quién cargó la Veta). Cada bando culpa al otro en público y la verdad queda en secreto. El juego podrá dejar que el jugador la descubra.</p>'
        + '<h2>Un fragmento de crónica real</h2>'
        + '<p class="small">Generada por el núcleo (semilla 4, resumida). Cada hecho guarda su «porque» y sus secretos.</p>'
        + '<div class="chronicle">'
        '<p><span class="y">Año 1, invierno.</span> Pulso de la Veta del Gozne: las cosechas se pudren en 3 plazas y mueren 70 personas. Hald culpa a las minas de la Liga. La Liga responde que son los ritos de los Sellados. <span class="s">(Secreto: la presión venía sobre todo de Marenza, 35 %.)</span></p>'
        '<p><span class="y">Año 2, primavera.</span> Runa Ceniza, Monarca de Hald, prohíbe todo comercio con Marenza. <em>Porque:</em> humillaron a un emisario y por el pulso.</p>'
        '<p><span class="y">Año 2.</span> GUERRA. Runa Ceniza declara la guerra. Pasoferro cierra el puente. Runa en persona asalta Pasoferro con 1.134 soldados: «El Tratado del Gozne ha muerto».</p>'
        '<p><span class="y">Año 3.</span> Saqueo de Torresca: durante tres días las tropas de Runa Ceniza queman y matan. Una compañía mercenaria sin cobrar vende sus espadas a Marenza. Tregua: Hald se queda Pasoferro, Miralba y Torresca.</p>'
        '<p><span class="y">Año 11.</span> Nuevo pulso. Hald vuelve a culpar a la Liga… pero esta vez la presión venía de Hald (65 %). Embargo, escaramuzas, y otra guerra en el año 13: la flota de la Liga desembarca en la costa de Hald.</p></div>'
        + callout('<p>La crónica completa de ejemplo y sus curvas están en la carpeta del proyecto (<code>m2/cronica_ejemplo_semilla4.txt</code> y <code>curvas_ejemplo_semilla4.csv</code>, en los archivos compartidos del proyecto).</p>', '', 'Más')
    )

# ───────────────────────── INTERFAZ ─────────────────────────
def interfaz(ctx):
    return (
        hero('estilo/estilo5_escena_ciudad.png', 'Diseño del juego · Interfaz', 'Interfaz',
             'Todavía no hay interfaz diseñada. Esto es lo que ya sabemos que tiene que resolver.',
             [('Por diseñar', 'todo')])
        + callout('<p>Aquí se irá guardando el diseño de interfaz (pantallas, menús, mapa de mundo, registro de noticias). Hoy solo hay requisitos que salen del diseño y la ayuda de controles del prototipo P1.</p>', 'violet', 'Estado')
        + '<h2>Lo que la interfaz tiene que resolver</h2>'
        + grid([
            card('Legibilidad del mundo', '<p>El jugador debe entender qué pasa en un mundo que se mueve solo. Hace falta una <b>crónica</b> y un <b>registro de noticias</b> desde el principio (riesgo n.º 3 del concepto).</p>', 'cyan', '📰'),
            card('Dos escalas', '<p>Vista de personaje en tercera persona y vista superior para viajar y gestionar. El cambio entre ambas es una pieza central.</p>', 'copper', '🔭'),
            card('Reputación y relaciones', '<p>Reputación por facción, contratos, rangos y deserción, más las relaciones y el estado de ánimo de seguidores y colonos.</p>', 'amber', '🎖️'),
            card('Órdenes al grupo', '<p>P1 ya usa tres órdenes: seguidme, quietos, atacad. La interfaz definitiva las ampliará.</p>', 'green', '📣'),
        ], 'g4')
        + '<h2>Lo que ya existe en P1</h2>'
        + ul(['Ayuda de controles abajo a la izquierda (<kbd>F1</kbd> la muestra u oculta). Si conectas un mando, cambia sola a sus controles.',
              'Arriba a la derecha, la velocidad real en m/s y el estado (esquiva, golpe 1-3) para ajustar el tacto.',
              'Preferencia de Eugenio: <b>todo lo jugable tiene que poder ajustarse en vivo</b> desde el Inspector, como <code>AjustesP1.asset</code>.'])
        + '<h2>Preguntas abiertas</h2>'
        + ul(['¿Cómo se ve la crónica y el registro de noticias en pantalla sin saturar la tercera persona?', '¿Qué parte del mapa de mundo se muestra y cuál se descubre?', '¿Qué estilo gráfico para los menús: papel y tinta, latón y cobre?', '¿Cuánta información de la simulación enseñar de un personaje (rasgos, opiniones)?'])
    )

# ───────────────────────── ANIMACIONES ─────────────────────────
def animaciones(ctx):
    vid = lambda f, p, cap: f'<figure class="shot"><video controls preload="metadata" playsinline poster="../assets/flujo-3d/{p}" src="../assets/flujo-3d/{f}"></video><figcaption>{cap}</figcaption></figure>'
    return (
        hero('flujo-3d/tripo-lienzo-5.jpg', 'Diseño del juego · Animaciones', 'Animaciones',
             'Del andar de la hechicera en vídeo a la animación real del soldado base. Referencias, tiempos del combate y lo que se anima además del cuerpo.',
             [('Referencia en vídeo', 'cyan'), ('MiniMax H3', 'violet')])
        + '<h2>Vídeos de referencia · andar</h2>'
        + '<p>Eugenio hizo una <b>multivista</b> de la hechicera encapuchada y generó con <b>MiniMax H3</b> (el modelo de vídeo del lienzo de Tripo) un vídeo andando de frente y otro de perfil. Son <b>referencia de animación</b>, no la animación final. Los prompts se hicieron deprisa con Gemini; la forma definitiva de escribirlos está por decidir.</p>'
        + gallery([vid('minimax-andar-frente.mp4', 'andar-frente.jpg', '<b>Andar de frente</b> · hechicera encapuchada, MiniMax H3'), vid('minimax-andar-perfil.mp4', 'andar-perfil.jpg', '<b>Andar de perfil</b> · se ve cómo se mueven la capa y el faldón')])
        + callout('<p>Claude no puede ver los vídeos enteros: revisó solo fotogramas sueltos de cada uno (de frente: sale de la T-pose y camina; de perfil: camina con la capa ondeando). Si algo no encaja con lo que ves tú, el vídeo manda.</p>', 'warn', 'Nota')
        + '<h2>Qué hay que animar</h2>'
        + grid([
            card('Cuerpo', '<p>Reposo, andar, correr y golpe: las cuatro animaciones de la propuesta T-003.</p>', 'copper', '🏃'),
            card('Capas y telas', '<p>Capa, tabardo, faldón y bordes desgarrados se mueven con el cuerpo. Se separan como piezas desde el principio.</p>', 'cyan', '🧣'),
            card('Objetos dinámicos', '<p>Bolsas, correas, cinturones y pelo también llevan animación, no solo el esqueleto base.</p>', 'amber', '🎒'),
            card('Combate', '<p>Un montaje por golpe con anticipación, activo y recuperación. En P1 son tiempos fijos sin animación.</p>', 'red', '⚔️'),
        ], 'g4')
        + '<h2>Tiempos del combate en P1</h2>'
        + '<p>Valores iniciales en <code>AjustesP1.asset</code>, ajustables en vivo. Cuando haya un personaje con rig, las animaciones se encajarán en estos tiempos.</p>'
        + table(['Acción', 'Campo', 'Valor inicial'], [['Golpe · anticipación', '<code>golpeAnticipacion</code>', '0,13 s'], ['Golpe · activo', '<code>golpeActivo</code>', '0,10 s'], ['Golpe · recuperación', '<code>golpeRecuperacion</code>', '0,32 s'], ['Esquiva · duración', '<code>esquivaDuracion</code>', '0,38 s'], ['Esquiva · invulnerable', 'ventana', '0,02 - 0,28 s'], ['Parada al acertar', '<code>paradaGolpe</code>', '0,06 s'], ['Bandido · aviso antes de golpear', '<code>bandidoAnticipacion</code>', '0,6 s']])
        + '<h2>Camino hasta la animación real</h2>'
        + flow([('Multivista', 'Frente, lados y espalda del personaje'), ('Vídeo de referencia', 'Andar de frente y de perfil con MiniMax H3'), ('Rig', 'Esqueleto Unity Humanoid'), ('Animación en Blender', 'Con capas y dinámicos'), ('Unity', 'Animator y montajes de combate')])
        + '<p class="small">Detalle del flujo y de lo que puede o no hacer Codex: <a href="flujo-3d.html">Flujo 3D de personajes</a>.</p>'
        + '<h2>Hald en P1: la postura la pone el mocap (D-025)</h2>'
        + '<p>El controlador de P1 inclinaba el cuerpo hasta 10° hacia delante según la velocidad (7,2° a la velocidad de la prueba). Ahora esa inclinación es <code>inclinacionAdelante</code> en <code>AjustesP1</code>, con 0 por defecto, y se ve la marcha de FlowHMR tal cual: el tronco pasa de 15,4° a 8,2° de media. El ladeo al moverse de lado se queda en 8°. Las físicas de las capas siguen igual (los 15 huesos se mueven). En main (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/15">PR 15</a>).</p>'
        + shot('personajes/soldado_hald/inclinacion/hald_inclinacion_antes_despues.png', '<b>Antes y después</b> · cámara fija de perfil: arranque, andando, girando y parando')
    )

# ───────────────────────── AUDIO ─────────────────────────
def audio(ctx):
    return (
        hero('batalla/batalla_de_ejercitos.png', 'Diseño del juego · Audio', 'Audio',
             'Todo el audio sale de ElevenLabs: efectos, música y voces, ligados a la idea de imagen de la que nacen.',
             [('100 % ElevenLabs', 'cyan'), ('Decidido (D-005)', 'ok')])
        + callout('<p>Los audios se generan <b>en los mismos flujos de ElevenLabs</b> que las imágenes, conectados a su idea visual. Ver <a href="flujos-eleven.html">Flujos de ElevenLabs</a>. Eugenio tiene margen de créditos de ElevenLabs.</p>', 'cyan', 'Dónde se hace')
        + '<h2>Qué se necesita (borrador)</h2>'
        + grid([
            card('Ambientes por región', '<p>Altiplano helado de Hald, costa y marismas de Marenza, la garganta de Pasoferro.</p>', 'hald', '🌬️'),
            card('La Veta', '<p>Zumbido y <b>pulso</b> (latido) que sube con el peligro. Suena distinto en ámbar y en cian.</p>', 'cyan', '🫀'),
            card('Combate', '<p>Acero, mosquetes de chispa, impactos y magia.</p>', 'red', '⚔️'),
            card('Música', '<p>Una pieza por facción, el viaje, el combate y los Marchitos.</p>', 'violet', '🎼'),
            card('Voces', '<p>Barks cortos de personajes con personalidad. Aún sin decidir.</p>', 'amber', '🗣️', [('Por decidir', 'todo')]),
        ], 'g3')
        + '<h2>Pendiente</h2>'
        + ul(['Lista de sonidos de la primera versión jugable.', 'Cuánta voz hablada (barks, diálogos) frente a solo texto.', 'Presupuesto de créditos de ElevenLabs.', 'Biblioteca de pago: solo si la dirección de audio lo pide (decisión de Eugenio).'])
    )

# ───────────────────────── VFX ─────────────────────────
def vfx(ctx):
    return (
        hero('entornos/entornos.png', 'Diseño del juego · VFX', 'Efectos visuales',
             'La magia tiene dos colores y la Veta late. Esto es lo que ya dicen las referencias; el resto está por diseñar.',
             [('Por definir', 'todo'), ('Ámbar y cian', 'amber')])
        + '<h2>El lenguaje de color</h2>'
        + grid([
            card('Ámbar · Veta contenida', '<p>Magia de Hald: sigilos de los Sellados, brasas, báculos y la corona de la Ascua.</p>', 'amber', '🔥'),
            card('Cian · Veta explotada', '<p>Magia de Marenza: cargas de vetalita, lámparas, cristal. Lobos de cristal y gólems de vetalita en las referencias.</p>', 'cyan', '❄️'),
            card('El pulso', '<p>Cuando la presión de un yacimiento sube, la Veta late: aviso («los mineros oyen latir la roca») y después pulso con cosechas podridas y Marchitos.</p>', 'violet', '🫀'),
        ], 'g3')
        + gallery([shot('entornos/entornos.png', '<b>Entornos</b> · ruinas con veta cian y bosque en llamas', 'v'), shot('criaturas/enemigos_y_criaturas.png', '<b>Criaturas</b> · lobo de cristal cian y gólem de vetalita', 'v')])
        + '<h2>Ideas para definir</h2>'
        + ul(['Pulso de la Veta como evento visible en el mundo (luz, partículas, onda), con aviso previo.', 'Chispa y humo de los mosquetes de chispa.', 'Hechizos de batalla de los Sellados (ámbar) y de los magos a sueldo (cian).', 'Brasas y cenizas ambientales en Hald.', 'Contornos suaves de cel-shading coherentes con los efectos.'])
        + callout('<p>Son ideas a partir de las referencias, no decisiones. Los efectos se harán sobre el shader cel-shaded propio de V1 (ver <a href="arte.html">Dirección de arte</a>).</p>', '', 'Ojo')
    )

# ───────────────────────── ARTE ─────────────────────────
IMGS = [
    ('estilo/estilo5_escena_ciudad.png', 'Escena de ciudad', 'estilo'), ('estilo/estilo5_personaje_comandante.png', 'Comandante en el campamento', 'estilo'),
    ('personajes/soldados_infanteria.png', 'Soldados de infantería', 'personajes'), ('personajes/heroes_y_companeros.png', 'Héroes y compañeros', 'personajes'), ('criaturas/enemigos_y_criaturas.png', 'Enemigos y criaturas', 'personajes'),
    ('edificios/edificios.png', 'Edificios', 'mundo'), ('equipo/armas_y_equipo.png', 'Armas y equipo', 'mundo'), ('entornos/entornos.png', 'Entornos', 'mundo'), ('batalla/batalla_de_ejercitos.png', 'Batalla de ejércitos', 'mundo'),
    ('lore/mapa_peninsula_vareth.png', 'Mapa de Vareth', 'lore'), ('lore/hald_corona_de_ceniza.png', 'Hald · Corona de Ceniza', 'lore'), ('lore/marenza_liga_mil_velas.png', 'Marenza · Liga de las Mil Velas', 'lore'), ('lore/pasoferro.png', 'Pasoferro', 'lore'), ('lore/heraldica.png', 'Heráldica', 'lore'), ('lore/los_marchitos.png', 'Los Marchitos', 'lore'),
]
def arte(ctx):
    sw = lambda c, n, h: f'<div class="sw"><i style="background:{c}"></i><b>{n}</b><small>{h}</small></div>'
    return (
        hero('estilo/estilo5_escena_ciudad.png', 'Diseño del juego · Dirección de arte', 'Dirección de arte · Estilo 5',
             'Magia dominante, tecnología sutil. Cel-shaded con contornos de tinta suaves, cobre y tierra, magia en ámbar y cian. Sin zepelines.',
             [('Estilo 5 aprobado', 'ok'), ('Provisional', 'warn'), ('D-004', 'copper')])
        + '<h2>Cómo llegamos al estilo 5</h2>'
        + timeline([('done', '11-dic', 'Estilo 2 · fantasía oscura', '<p>Gustó el cel shading y la tinta, pero resultó demasiado oscuro.</p>'),
                    ('done', '11-dic', 'Estilo 4 · punto medio cálido', '<p>Cobre y latón, ámbar y cian. Más claro, pero con demasiada tecnología: zepelines y similares.</p>'),
                    ('done', '11-dic', 'Estilo 5 · magia dominante', '<p><b>Aprobado</b> como dirección provisional: magia en primer plano, tecnología sutil, mundo hostil, nada amigable.</p>'),
                    ('done', '13-dic', 'Una imagen por tema', '<p>De 46 imágenes se quedaron las 15 mejores. Las variantes se apartaron, sin borrarlas, fuera del workspace.</p>')])
        + '<h2>Paleta</h2>'
        + '<p>Colores tomados de los conceptos aprobados (muestreo de las imágenes) y de la regla de la magia.</p>'
        + '<div class="swatches">' + sw('#362217', 'Tierra oscura', '#362217') + sw('#6c4c35', 'Cuero', '#6c4c35') + sw('#c9783a', 'Cobre', '#c9783a') + sw('#ddaa74', 'Latón claro', '#ddaa74') + sw('#656268', 'Piedra gris', '#656268') + sw('#1b1919', 'Ceniza negra', '#1b1919') + sw('#ffb23f', 'Magia ámbar', '#ffb23f · Hald') + sw('#4fd9cf', 'Magia cian', '#4fd9cf · Marenza') + '</div>'
        + grid([
            card('Hald', '<p>Gris piedra, negro y brasas. Magia ámbar.</p>', 'hald', '🏔️'), card('Marenza', '<p>Madera, lona, latón y velas de colores. Magia cian.</p>', 'marenza', '⛵'),
            card('Base común', '<p>Cobre, latón, cuero, piedra gris y tierra.</p>', 'copper', '🪙'), card('Tono', '<p>Aventurero y con los pies en el suelo, pero muy crudo: moral gris, guerra sucia.</p>', 'red', '🩸'),
        ], 'g4')
        + '<h2>Reglas</h2>'
        + ul(['Cel-shaded con contornos suaves de tinta.', 'Tecnología <b>sutil</b>: mosquetes de chispa, relojería, faroles. Sin zepelines.', 'Mundo hostil: nada es amigable ni limpio.', 'Las imágenes son <b>referencia</b>, no arte final.', 'La crudeza viene de la simulación, la historia y los efectos; no se generan assets explícitos.'])
        + '<h2>Galería de referencia</h2>'
        + '<p>Pulsa una imagen para verla grande y descargarla; con las flechas pasas a la siguiente. Todas salen del flujo de ElevenLabs (gpt-image-2.5-sunburst, 1280×720).</p>'
        + filters('galeria-arte', [('estilo', 'Estilo'), ('personajes', 'Personajes'), ('mundo', 'Mundo'), ('lore', 'Lore')])
        + gallery([shot(p, f'<b>{t}</b>', c) for p, t, c in IMGS], gid='galeria-arte')
        + '<h2>El estilo en Unity (V1)</h2>'
        + '<p>Desde el 13-dic el blockout de P1 ya se ve en estilo 5: sombreado cel propio (<code>MV/Toon</code>) por bandas con sombra tintada, contornos de tinta suaves por pantalla, luz lateral, niebla y postprocesado. Todo se ajusta en vivo desde un solo asset, <code>Assets/_MV/Visual/AjustesVisuales.asset</code> (como un Material Parameter Collection más el Post Process Volume de Unreal). Eugenio lo aprobó y está en <code>main</code>. Guía: <code>docs/V1_DIRECCION_VISUAL.md</code> del repo.</p>'
        + gallery([shot('unity-v1/v01_juego.png', '<b>Vista de juego</b> · cel por bandas y contornos de tinta'), shot('unity-v1/v02_espada.png', '<b>La Ascua en la mano</b> · gemas y runas en ámbar'), shot('unity-v1/v04_campamento.png', '<b>Campamento</b> · paleta cobre y tierra'), shot('unity-v1/v05_muralla.png', '<b>Muralla</b> · niebla y contornos que se apagan con la distancia')])
        + '<h2>Pendiente</h2>'
        + ul(['Fijar una hoja de estilo en una frase para las referencias y los encargos de Tripo.', 'Bajar los mapas de 4K a 2K/1K para el juego.'])
    )

# ───────────────────────── HISTORIA DEL MUNDO (M2c) ─────────────────────────
def historia_mundo(ctx):
    return (
        hero('mapas/historia_11_mediano_dos_continentes_300_politico.png', 'Diseño del juego · M2c', 'Historia del mundo',
             'El mundo no empieza en blanco. Antes de jugar se simulan hasta 750 años de reinos, guerras, traiciones y ruinas.',
             [('M2c · en main', 'ok'), ('PR 5 fusionado', 'ok'), ('0 a 750 años', 'amber')])
        + callout('<p>Terminado el 13-dic y <b>fusionado en main</b> (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/5">PR 5</a>). Todo sale de <code>docs/diseno/HISTORIA_PROCEDURAL.md</code>. Va encima del <a href="mundo-procedural.html">mapa procedural (M2a)</a> y de las culturas y facciones (M2b).</p>', 'ok', 'Estado: en main')
        + '<h2>Un mundo con pasado</h2>'
        + '<p>Antes de jugar se simulan hasta 750 años: reinos que nacen, se parten y caen; herederos que envenenan, guerras de sucesión, ciudades arrasadas que quedan en ruinas, rencores entre pueblos que duran siglos y héroes cuyos apodos se cantan. Toda guerra tiene una causa que se puede rastrear en la crónica, y hay secretos que solo el jugador puede llegar a descubrir. Luego eliges cómo entrar: soldado, mercenario, fundador o sin bando.</p>'
        + gallery([shot('mapas/historia_11_mediano_dos_continentes_300_politico.png', '<b>Mapa político tras 300 años</b> · semilla 11, mundo mediano de dos continentes. Cada color es una facción viva; las cruces son ruinas.')])
        + '<h2>Qué se simula</h2>'
        + grid([
            card('Personas', '<p>Líder, heredero y familia con rasgos y valores. Sucesiones, regencias, uniones dinásticas, conjuras, venenos que nadie descubre y apodos ganados en vida («la Ensanchadora», «el Invicto»).</p>', 'copper', '👑'),
            card('Relaciones', '<p>Tensión y rencor entre todas las facciones, que se heredan y se olvidan despacio. Alianzas, embargos, treguas e incidentes. También rencor entre pueblos, que crece con cada conquista.</p>', 'violet', '🤝'),
            card('Guerras', '<p>Varias a la vez y siempre con causa: sucesión, reclamación, venganza, un pulso de la Veta, hambre o codicia. Aliados que acuden o traicionan, asedios, saqueos y ciudades que acaban en ruinas.</p>', 'red', '⚔️'),
            card('Partirse y unirse', '<p>Provincias hartas que se escinden, guerras de independencia, federaciones, revueltas y facciones caídas que vuelven, a veces con un falso heredero.</p>', 'amber', '🧩'),
            card('Demografía', '<p>Crecimiento según la tierra, hambrunas, pestes, plazas abandonadas y asentamientos nuevos. En historias largas el mundo empieza vacío y se va llenando.</p>', 'ok', '🌾'),
            card('Los últimos 50 años', '<p>Con todo el detalle y mes a mes: señores de cada plaza, bandas de bandidos con nombre, compañías de mercenarios que a veces traicionan y Marchitos alrededor de las vetas.</p>', 'cyan', '🔎'),
        ], 'g3')
        + '<h2>La crónica: todo tiene un porqué</h2>'
        + '<p>Cada hecho guarda su fecha, sus actores, sus causas y, si procede, un <b>secreto</b>: la verdad que el mundo no sabe. Un trozo real (semilla 11, 300 años):</p>'
        + '<pre>Año 103 · Muere Aletta Rompeescudos, princesa de Porona, ahogada al cruzar un río.\n         SECRETO: la envenenó Barero Lanenti, su heredero.\nAño 112 · Barero declara la guerra a Orden de Belello «para lavar las ofensas».\n         porque: mercaderes degollados (año 108) · ganado robado (año 110)\nAño 114 · Porona toma Belenenza y cae Orden de Belello.\nAño 115 · Una provincia harta se escinde: nace Casa Feroni.\nAño 120 · Muere Barero Rompeescudos «de la tos sangrante».\n         SECRETO: lo envenenó su propio heredero.</pre>'
        + '<p>El heredero que envenenó a su princesa acaba envenenado por su propio heredero, y el mundo nunca lo sabe. El jugador podría descubrirlo.</p>'
        + '<h2>Cómo entras tú</h2>'
        + grid([
            card('Soldado', '<p>De una facción viva, mejor si está en guerra, destinado en una fortaleza o un paso.</p>', 'red', '🛡️'),
            card('Mercenario', '<p>En la compañía más grande, o en una recién formada.</p>', 'amber', '💰'),
            card('Fundador', '<p>Llegas con colonos a un sitio libre o a unas ruinas, con la historia del lugar y sus vecinos.</p>', 'ok', '🏕️'),
            card('Sin bando', '<p>Un vagabundo en una plaza cualquiera.</p>', 'violet', '🎒'),
        ], 'g2')
        + '<h2>Ajuste actual</h2>'
        + '<p>Con 12 mundos medianos y 300 años salen entre 18 y 83 guerras, de 10 a 27 facciones caídas, de 5 a 28 ruinas, y al final quedan entre 2 y 10 facciones vivas. 300 años tardan unos 0,1 s y 750 años en un mundo enorme unos 2,3 s. Todo se ajusta con ficheros CSV en <code>Datos/historia/</code>.</p>'
        + callout('<p>Pendiente para M2e: escisiones que caen al año de nacer, guerras algo cortas y algunos mundos que acaban con muy pocas facciones. Siguiente fase, M2d: la economía de mercado de unos 30 productos.</p>', 'cyan', 'Lo que falta')
    )

# ───────────────────────── ECONOMÍA Y COMERCIO (M2d) ─────────────────────────
def economia(ctx):
    return (
        hero('mapas/economia_semilla11_dos_continentes_300_politico.png', 'Diseño del juego · M2d', 'Economía y comercio',
             'Cada mundo tiene su propia economía: lo que se produce depende del mapa, los precios de lo que hay y lo que se pide, y la guerra lo cambia todo.',
             [('M2d · en main', 'ok'), ('PR 6 fusionado', 'ok'), ('38 productos', 'amber')])
        + callout('<p>Terminado el 13-dic y <b>fusionado en main</b> (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/6">PR 6</a>). Todo sale de <code>docs/diseno/ECONOMIA_MERCADO.md</code>. Va encima de la <a href="historia-mundo.html">historia del mundo (M2c)</a>.</p>', 'ok', 'Estado: en main')
        + '<h2>Un mercado vivo</h2>'
        + '<p>Las minas sacan hierro, cobre, plata o vetalita según dónde caen los yacimientos; las costas pescan y salan, las praderas crían ganado y los talleres de las ciudades funden, forjan, tejen y refinan. Cada mercado tiene sus precios, que suben y bajan con lo que hay y lo que se pide, y las caravanas van de uno a otro por los caminos reales pagando peajes y esquivando bandidos y frentes de guerra. Quien conquista la ciudad que da el cobre del mundo se hace con el monopolio y lo cobra caro; los demás se quedan sin él, buscan sustitutos, pasan contrabando... o declaran la guerra para quitárselo.</p>'
        + gallery([shot('mapas/economia_semilla11_dos_continentes_300_politico.png', '<b>Mapa político tras 300 años con economía</b> · semilla 11, dos continentes.')])
        + '<h2>Qué se simula</h2>'
        + grid([
            card('38 productos', '<p>Materias primas, comida, metal, guerra, magia y lujo. Añadir uno es añadir filas a un CSV, sin código.</p>', 'amber', '📦'),
            card('Producción por el mapa', '<p>Cada lugar produce según su tierra, sus bosques, su costa, sus ríos y sus yacimientos. Rinde menos si está asediado, saqueado o revuelto.</p>', 'ok', '⛏️'),
            card('Talleres y sustitutos', '<p>Cada ciudad fabrica lo que le compensa. Hay recetas alternativas, así que cuando falta algo aparecen los sustitutos solos.</p>', 'copper', '🔨'),
            card('Precio por oferta y demanda', '<p>Cada mercado tiene su precio: sube cuando falta y baja cuando sobra, entre un cuarto y seis veces el precio base.</p>', 'cyan', '⚖️'),
            card('Caravanas', '<p>Llevan lo que sobra donde falta por tierra y por mar. Pagan peajes y aranceles y se arriesgan a bandas, frentes y piratas.</p>', 'violet', '🐫'),
            card('Monopolios y choques', '<p>Quien controla más del 60 % de un producto lo grava. Si se conquista o arruina un gran productor, los precios lo notan durante años.</p>', 'red', '👑'),
        ], 'g3')
        + '<h2>El bucle con la historia</h2>'
        + '<p>La economía empuja a la historia y la historia a la economía: la escasez lleva a guerras por codicia, la carestía a hambrunas y la riqueza llena el tesoro; la conquista crea choques y monopolios, y la guerra cierra caminos. Todo queda en la crónica con su porqué. Un trozo real (semilla 11, 300 años):</p>'
        + '<pre>Año 33  · Anadra toma al asalto Belenenza.\nAño 38  · En Vorfell el cobre cuesta ya cuatro veces lo normal:\n          desde que Anadra tomó Belenenza, que daba una de cada diez partes del cobre del mundo.\nAño 171 · Oresion toma y arrasa Belona.\nAño 181 · Falta sal en Anadra: la carne salada cuesta el doble.\nAño 184 · GUERRA: Anadra ataca a Belino para hacerse con la sal de Serona.</pre>'
        + '<h2>Ajuste actual</h2>'
        + '<p>Con 12 mundos medianos y 300 años salen entre 32 y 63 mercados, de 4 a 28 monopolios, de 66 a 139 precios disparados y de 2 a 12 guerras por codicia. La economía añade unos 0,4 s a un mundo mediano de 300 años. Todo se ajusta en CSV en <code>Datos/economia/</code>.</p>'
        + callout('<p>Pendiente para M2e: algunos precios se disparan de más (lujo y magia en mundos sin oro ni vetalita), se fabrican pocas armas y barcos, y en el mundo enorme la economía es lo que más tarda.</p>', 'cyan', 'Lo que falta')
        + '<h2>M9 · de dónde viene lo que hay en el mercado (PR 74)</h2>'
        + '<p>Cada mercado recuerda ahora de dónde llegó cada producto: hasta seis orígenes con su parte y su antigüedad. Las caravanas se anotan con día de salida y de llegada. No cambia la economía (el mundo sale idéntico con ello apagado) y cuesta un 36 % más de tiempo en un mundo enorme de 750 años (de 5,9 a 8,0 s). La herramienta <code>--traza lugar:producto</code> cuenta la historia de un lingote. Quedan explotaciones con dueño, trabajo repartido por precio y convoyes visibles (E2b, E3 a E6). <b>Ojo:</b> el formato de guardado cambia, las partidas viejas no cargan (D-112 a D-123).</p>'
    )

# ───────────────────────── UN MUNDO DISTINTO CADA VEZ (M2e) ─────────────────────────
def equilibrio(ctx):
    finales = [('Reinos de taifas', 20), ('Equilibrio de potencias', 9), ('Imperio', 5), ('Dos colosos', 3), ('Tierra quemada', 3), ('Amanecer (menos de 50 años)', 10)]
    barra = lambda n: f'<div class="vz-bar" style="margin:0"><i style="width:{n*5}%"></i></div>'
    return (
        hero('mapas/equilibrio_48_grande_dos_continentes_400_politico.png', 'Diseño del juego · M2e', 'Un mundo distinto cada vez',
             'Cada partida es un mundo nuevo. Para que todos cuenten una historia que merezca la pena, el juego se pone a prueba a sí mismo con 50 mundos de golpe.',
             [('M2e · en main', 'ok'), ('M2 cerrado', 'ok'), ('46 de 50 mundos sanos', 'ok')])
        + callout('<p>Terminado el 13-dic y <b>fusionado en main</b> (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/7">PR 7</a>). Todo sale de <code>docs/diseno/EQUILIBRIO.md</code>. Cierra M2 junto con el <a href="mundo-procedural.html">mapa</a>, la <a href="historia-mundo.html">historia</a> y la <a href="economia.html">economía</a>.</p>', 'ok', 'Estado: en main')
        + '<h2>50 mundos de golpe</h2>'
        + '<p>Continentes, archipiélagos, mares interiores, de 0 a 750 años de historia. El juego mide si las guerras duran lo que tienen que durar (ahora unos 4 años de media, alguna hasta 10), si los reinos que se separan sobreviven, si los precios se vuelven locos, si el hambre o la guerra vacían el mapa, y si de verdad salen finales distintos: un imperio que lo domina todo, dos colosos frente a frente, un mosaico de reinos de taifas o una tierra quemada. Cada guerra tiene su causa en la crónica.</p>'
        + stats([('46 de 50', 'mundos sanos (antes 16)'), ('4,1 años', 'guerra media (antes 1,7)'), ('19 %', 'escisiones que caen antes de 3 años (antes 42 %)'), ('0', 'mundos rotos de 50 (antes 15)')])
        + '<h2>Cómo acaban los mundos</h2>'
        + table(['Final', 'Mundos', ''], [[f, str(n), barra(n)] for f, n in finales])
        + '<p class="small">Los mundos de menos de 50 años no se clasifican. Las mayores facciones son de 8 culturas distintas y ningún final pasa del 60 %.</p>'
        + '<h2>Tres mundos destacados</h2>'
        + gallery([
            shot('mapas/equilibrio_48_grande_dos_continentes_400_politico.png', '<b>Reinos de taifas</b> · semilla 48, dos continentes grandes, 400 años'),
            shot('mapas/equilibrio_20_enorme_continente_750_politico.png', '<b>Equilibrio de potencias</b> · semilla 20, continente enorme, 750 años'),
            shot('mapas/equilibrio_18_pequeno_costa_400_politico.png', '<b>Tierra quemada</b> · semilla 18, costa pequeña, 400 años'),
        ])
        + '<h2>Qué se ha ajustado</h2>'
        + grid([
            card('Guerras más largas', '<p>Las plazas aguantan más, los asedios se alargan sin matar de hambre a toda la ciudad y la paz cuesta más.</p>', 'red', '⚔️'),
            card('Escisiones que aguantan', '<p>La provincia que se separa se lleva más plazas y más dinero, y la madre ya no la aplasta ese mismo año.</p>', 'amber', '🧩'),
            card('La Veta', '<p>Ya no estalla cientos de veces por siglo en los mundos grandes: ahora estalla donde grandes ciudades mineras la explotan.</p>', 'cyan', '💥'),
            card('Economía', '<p>Menos precios disparados repetidos, más mercaderes y menos hambre crónica en las islas pequeñas.</p>', 'ok', '⚖️'),
        ], 'g2')
        + callout('<p>Quedan decisiones para Eugenio: si la Veta debe ser un peligro en todos los mundos o solo en los que la explotan; si se quieren más imperios (hoy lo más común son los reinos de taifas); y si conviene subir los precios base. También falta que la historia lejana, que va en pasos de 3 meses, y los últimos 50 años, que van mes a mes, se comporten igual. Es lo primero propuesto para M3.</p>', 'cyan', 'Lo que queda')
    )

# ───────────────────────── M3 · EL MUNDO EN UNITY ─────────────────────────
def m3(ctx):
    return (
        hero('mapas/equilibrio_20_enorme_continente_750_politico.png', 'Diseño del juego · M3', 'El mundo vivo en Unity',
             'El mundo simulado entra en el juego: un mapa del mundo donde el tiempo no se para y escenas a pie en las mismas coordenadas.',
             [('M3 completo en main', 'ok'), ('M3a en main', 'ok'), ('M3b en main', 'ok'), ('M3c en main', 'ok'), ('M3d en main', 'ok'), ('M3e en main', 'ok'), ('D-020 a D-022', 'ok')])
        + callout('<p>Arquitectura completa, con diagrama, en el documento <a href="https://claude.ai/artifact/SWSZL4fREuMYcGqpTcTW2Z">M3 · Arquitectura: mapa del mundo, escenas a pie y tiempo continuo</a>. Resumen en <code>docs/diseno/M3_MUNDO_EN_UNITY.md</code> del repo.</p>', 'cyan', 'Fuente')
        + '<h2>Decisiones de Eugenio (13-dic)</h2>'
        + grid([
            card('Tiempo continuo', '<p>Pasa aunque estés quieto, no solo al moverte. En el mapa hay pausa y velocidades ×1, ×2 y ×4.</p>', 'amber', '⏳', [('D-020', 'ok')]),
            card('Dos ritmos de reloj', '<p>En el mapa, unos 30 minutos reales por mes (un día por minuto). A pie, un día dura unos 30 minutos, con día y noche. Los dos se ajustan en vivo en <code>AjustesMundo.asset</code>.</p>', 'cyan', '🕰️', [('D-020', 'ok')]),
            card('Mapa del mundo + escenas a pie', '<p>Las dos escalas comparten coordenadas. A pie ves una ventana de unos 1,5 km generada del sitio: pueblo, ciudad, batalla o campo. Al llegar al borde vuelves al mapa.</p>', 'copper', '🗺️', [('D-020', 'ok')]),
            card('Dentro de un ejército', '<p>Si eres soldado o mercenario con contrato, vas donde vaya tu ejército. Solo te separas desertando.</p>', 'red', '⚔️', [('D-020', 'ok')]),
            card('Ciudades y guardado', '<p>Se entra en pueblos y ciudades como escenas a pie, y se puede guardar en cualquier momento.</p>', 'violet', '💾', [('D-020', 'ok')]),
            card('La Veta', '<p>Solo es peligrosa para quien la explota. Es lo que ya hace la mecánica desde M2e.</p>', 'hald', '💥', [('D-021', 'ok')]),
        ], 'g3')
        + '<h2>Las piezas</h2>'
        + table(['Pieza', 'Dónde', 'Qué hace'], [
            ['<code>MundoVivo</code>', 'Unity, un objeto que no se destruye al cambiar de escena (como un subsistema del <code>GameInstance</code> de Unreal)', 'Carga los CSV, genera el mundo en un hilo aparte, lleva el reloj y avanza el núcleo cada mes'],
            ['<code>Partida</code>', 'Núcleo', 'Historia, economía, jugador y reloj, con versión: es lo que se guarda'],
            ['Grupo del jugador', 'Núcleo', 'Posición en km, ruta y el ejército al que va pegado'],
            ['Acciones del jugador', 'Núcleo', 'Alistarse, desertar, contrato, comerciar o fundar, como hechos con causa en la crónica'],
            ['Capa viva', 'Unity', 'Mueve lo visible día a día entre dos meses del núcleo y detecta encuentros'],
        ])
        + '<h2>Pasos</h2>'
        + timeline([
            ('done', 'M3a', 'Toda la historia mes a mes', '<p>La historia lejana iba en pasos de 3 meses y salía 2,5 veces más guerra, sobre todo por la economía en bloque. Ahora todo va mes a mes y se reequilibró: 47 de 50 mundos sanos, 13 guerras por siglo de 4,2 años de media. Un mundo mediano de 300 años tarda unos 1,5 s. En main (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/8">PR 8</a>).</p>'),
            ('done', 'M3b', 'Crear partida y ver el mundo', '<p>Pantalla de partida nueva, generación en otro hilo, mapa del mundo en 3D, crónica navegable, ficha de cada lugar y reloj. Compila en Unity y su prueba automática pasa con 3 capturas (abajo). Falta probar a mano la interfaz. En main (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/9">PR 9</a>).</p>'),
            ('done', 'M3c', 'Guardar y cargar', '<p>Foto completa del estado con versión y huella de los CSV (D-022). 6 ranuras, F5 y F9, autoguardado cada 10 minutos de juego y al salir, y panel «Partidas (G)». Guardar, cargar y seguir da el mismo mundo que seguir sin guardar. Un mundo pequeño se guarda en unos 70 ms y ocupa 102 KB. La prueba automática pasa en Unity; falta probar a mano F5, F9 y el panel. En main (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/11">PR 11</a>).</p>'),
            ('done', 'M3d', 'El jugador en el mapa', '<p>Tu grupo en el mapa (de soldado empiezas de guarnición), el ejército que te arrastra, entrar a pie en cualquier plaza con una escena generada a partir de ella y volver al mapa, y la cámara con tope de alejamiento. La prueba automática pasa en Unity. Pendiente: al volver al mapa la cámara no enfoca al grupo, y el HUD a pie se pisa con el panel de la plaza. En main (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/12">PR 12</a>).</p>'),
            ('done', 'M3e', 'Acciones del jugador', '<p>Alistarse, contrato de espada a sueldo, compañías, desertar y comerciar desde el panel de la plaza (T), en el mapa y a pie. Arregla la cámara al volver al mapa y el HUD pisado de M3d. La prueba automática pasa en Unity con 30 comprobaciones. Pendiente menor: el aviso de carga fallida se queda en pantalla. En main (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/13">PR 13</a>).</p>'),
        ])
        + '<h2>M3b · el mapa del mundo en Unity</h2>'
        + gallery([shot('m3b/m01_mapa_politico.png', '<b>Mapa político</b> · mundo pequeño de 120 años, una marca por plaza'), shot('m3b/m03_mapa_relieve.png', '<b>Relieve</b> · el mismo mundo con biomas'), shot('m3b/m02_capital_cerca.png', '<b>Una capital de cerca</b> · la cámara del mapa acercándose')])
        + '<p class="small">Capturas de la prueba automática del ejecutable, con ventana, con los arreglos del <a href="https://github.com/HerrKlicova/mundo-vivo/pull/10">PR 10</a> (costas sin paredes, relieve a un tercio, mar de fondo, aro de selección e interfaz) y los retoques de interfaz de M3c, ya en main.</p>'
        + '<h2>M3c · guardar y cargar</h2>'
        + gallery([shot('m3c/m04_partidas.png', '<b>Panel «Partidas (G)»</b> · una ranura guardada, otra con un archivo dañado marcado como no cargable, y el aviso de que la carga falló'), shot('m3c/m02_capital_cerca.png', '<b>Retoques de interfaz</b> · mercado en letra de ancho fijo y panel «Tú» con scroll')])
        + '<h2>M3d · el jugador en el mapa</h2>'
        + gallery([shot('m3d/m05_marcha.png', '<b>De camino</b> · tu grupo en el mapa con su ruta'), shot('m3d/m06_a_pie.png', '<b>A pie en Clerelle</b> · la plaza generada, con el control de P1'), shot('m3d/m07_vuelta_al_mapa.png', '<b>Vuelta al mapa (M3d)</b> · la cámara aún no enfocaba al grupo; arreglado en M3e')])
        + '<h2>M3e · acciones del jugador</h2>'
        + gallery([shot('m3e/m08_plaza.png', '<b>La plaza en el mapa</b> · te ofrecen alistarte y el mercado para comprar y vender'), shot('m3e/m06b_plaza_a_pie.png', '<b>La plaza a pie</b> · el mismo panel con T'), shot('m3e/m07_vuelta_al_mapa.png', '<b>Vuelta al mapa</b> · la cámara ya vuelve sobre tu grupo')])
        + '<h2>Cierre de M3 · retoques finales</h2>'
        + '<p>El <a href="https://github.com/HerrKlicova/mundo-vivo/pull/14">PR 14</a> (en main) quita el aviso de carga fallida que se quedaba entre escenas, hace más opaco el panel de la plaza y borra la raya negra de la escena a pie. La prueba automática sigue en 30 comprobaciones. La nota de cierre, con la deuda pendiente y la propuesta para el siguiente hito, está en <a href="https://github.com/HerrKlicova/mundo-vivo/blob/main/docs/diseno/CIERRE_M3.md">docs/diseno/CIERRE_M3.md</a>.</p>'
        + gallery([shot('m3f/m06_a_pie.png', '<b>A pie</b> · sin aviso pegado ni raya negra'), shot('m3f/m06b_plaza_a_pie.png', '<b>La plaza a pie</b> · panel más opaco'), shot('m3f/m08_plaza.png', '<b>La plaza en el mapa</b> · título y botón de cerrar visibles')])
        + '<p class="small">M3 está cerrado en main. Falta probar a mano el Play de M3b a M3e.</p>'
    )

# ───────────────────────── M4 ─────────────────────────
def m4(ctx):
    return (
        hero('m4/m11_escaramuza_3d.png', 'Diseño del juego · M4', 'Ejércitos y batallas',
             'Tu banda, los encuentros en el camino y las peleas: resueltas al momento con el mismo motor o luchadas en persona, en 3D, con Hald.',
             [('M4a en main', 'ok'), ('M4b en main', 'ok'), ('M4c en main', 'ok'), ('Hald jugable', 'ok'), ('M4d en main', 'ok'), ('M4e-1 en main', 'ok'), ('Vista táctica', 'ok'), ('Golpes y caídas', 'ok'), ('Multitud en GPU', 'ok'), ('D-027 a D-034', 'ok')])
        + callout('<p>Detalle técnico en <code>docs/diseno/M4_EJERCITOS_Y_BATALLAS.md</code> del repositorio.</p>')
        + '<h2>Las siete decisiones</h2>'
        + grid([
            card('Primero tu banda', '<p>Primero tu banda y las escaramuzas; después las batallas de tu ejército.</p>', 'amber', '🧭', [('D-027', 'ok')]),
            card('3D solo si estás', '<p>Si estás presente, peleas en 3D. Si no, se resuelve al momento con el mismo motor.</p>', 'cyan', '⚔️', [('D-028', 'ok')]),
            card('Tope y oleadas', '<p>Hasta 300 en el campo a la vez, ajustable, y el resto entra por oleadas. Cada baja es real.</p>', 'copper', '🌊', [('D-029', 'ok')]),
            card('Mando por teclas', '<p>Cuatro grupos, órdenes y formaciones con el teclado. La vista táctica, más adelante.</p>', 'violet', '🎖️', [('D-030', 'ok')]),
            card('Tropas', '<p>Unas 25 personas con nombre y levas sin nombre. En M4 solo hay infantería y tiradores.</p>', 'hald', '🛡️', [('D-031', 'ok')]),
            card('No mueres', '<p>Si caes y tu bando pierde, te capturan. De tus tropas caídas muere un tercio y el resto queda herido.</p>', 'red', '⛓️', [('D-032', 'ok')]),
            card('Todo vuelve al mundo', '<p>Muertos, heridos, botín, moral y crónica vuelven a la simulación.</p>', 'amber', '🌍', [('D-033', 'ok')]),
        ], 'g3')
        + '<h2>Pasos</h2>'
        + timeline([
            ('done', 'M4a', 'Motor de batalla y banco de rendimiento', '<p>Un motor propio en C# puro, determinista. Resuelve la batalla con o sin pintarla. Medido en el PC: el motor tarda 0,11 ms con 250 soldados por bando y 1,35 ms con 1.000. El coste está en pintar a los Hald. Con el Hald ligero de Codex (LOD1) caben 250 por bando en 6,4 ms por fotograma, frente a 18,1 ms con el Hald completo (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/17">PR 17</a>, <a href="https://github.com/HerrKlicova/mundo-vivo/pull/19">19</a>, <a href="https://github.com/HerrKlicova/mundo-vivo/pull/20">20</a> y <a href="https://github.com/HerrKlicova/mundo-vivo/pull/21">21</a>).</p>'),
            ('done', 'M4b', 'Tu banda', '<p>En la plaza (T) reclutas levas sin nombre y gente con nombre, que pasa a ser un personaje del mundo con su carácter y su lealtad. Cada mes cobran y comen: sin paga o sin comida baja la moral y desertan. Tope de 150 (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/21">PR 21</a>).</p>'),
            ('done', 'M4c', 'Encuentros y escaramuzas', '<p>Bandidos y Marchitos te salen al paso en el mapa y el reloj espera. Puedes luchar o dejar que se resuelva sin pelear. Se pelea en 3D con tu banda: los soldados tienen cuerpo, se pueden fijar como objetivo y obedecen las órdenes 1, 2 y 3. Al terminar vuelves al mapa con heridas, muertes, botín o captura (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/22">PR 22</a> y <a href="https://github.com/HerrKlicova/mundo-vivo/pull/25">25</a>).</p>'),
            ('done', 'Hald', 'Hald es tu personaje', '<p>Los siete clips de locomoción de Codex mueven al jugador en P1, a pie y en la escaramuza. Van según su LEEME: andar 0,83, correr 3,05 y esprint 4,35 m/s; en guardia, 0,70 adelante, 0,52 atrás y 0,40 de lado (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/27">PR 27</a>). Codex lo revisó después: reposo libre con respiración, ocho direcciones de guardia (1,05 adelante, 0,85 atrás, 0,65 de lado y diagonales propias), botas apoyadas en el suelo y el escudo que aportó Eugenio (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/30">PR 30</a>).</p>'),
            ('done', 'M4d', 'Batallas de tu ejército', '<p>Si vas en un ejército y choca con uno enemigo, la batalla espera y el reloj también. Eliges luchar en 3D, con un tope de 300 en el campo y oleadas, o «Que se decida sin mí». La prueba automática resolvió una de 1.496 contra 861 en 3,1 s (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/26">PR 26</a>).</p>'),
            ('done', 'M4d-2', 'La multitud lejana en la tarjeta gráfica', '<p>De lejos, los soldados se pintan con su animación horneada en texturas, como los Vertex Animation Tools de Unreal. De cerca siguen con Animator. Con 1.000 por bando el fotograma pasa de 71,4 ms a 3,8 ms (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/28">PR 28</a> y <a href="https://github.com/HerrKlicova/mundo-vivo/pull/35">35</a>).</p>'),
            ('done', 'M4e-1', 'Mando por grupos', '<p>En la escaramuza, Z elige el grupo, 1-6 dan seis órdenes (seguidme, quietos, atacad, avanzad, retroceded y a su aire) y X cambia la formación. El reloj del mapa va más rápido, hasta ×16 (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/29">PR 29</a>, <a href="https://github.com/HerrKlicova/mundo-vivo/pull/32">32</a>, <a href="https://github.com/HerrKlicova/mundo-vivo/pull/33">33</a> y <a href="https://github.com/HerrKlicova/mundo-vivo/pull/34">34</a>).</p>'),
            ('done', 'M4e-2', 'Vista táctica', '<p>T para la batalla y sube la cámara. Con el ratón eliges un grupo y lo mandas a un punto; las órdenes 1-6 y las formaciones siguen. En la batalla de tu ejército solo sirve para mirar (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/38">PR 38</a>).</p>'),
            ('done', 'M4e-3', 'Vista táctica estilo Total War', '<p>La batalla sigue en tiempo real al mirar desde arriba: Espacio la pausa y L la pone lenta. La cámara se mueve con WASD, los bordes de la pantalla o el botón central, y gira con Q/E o Alt+central. Eliges grupos con clic, rectángulo, Mayús o Ctrl+número. Arrastrar con el clic derecho dibuja el frente con su vista previa, y el clic derecho sobre un enemigo lanza la carga (D-080, <a href="https://github.com/HerrKlicova/mundo-vivo/pull/65">PR 65</a>). Arriba, la ayuda va en tres renglones y la de andar se esconde (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/67">PR 67</a>).</p>'),
            ('done', 'Combate', 'Golpes y caídas', '<p>Los clips de Codex (T-006 y T-007) ya están en el juego. Hald encadena tres golpes y bloquea con el escudo con clic derecho o LT. Encaja los golpes de frente o por la espalda, cae herido, se queda en el suelo y se levanta. La multitud, de cerca y horneada de lejos, golpea, encaja y cae igual. Con 1.000 por bando el banco va a 4,2 ms (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/51">PR 51</a>, que incluye el <a href="https://github.com/HerrKlicova/mundo-vivo/pull/44">PR 44</a> de Codex).</p>'),
            ('done', 'D-156', 'Tiradores y formaciones', '<p>Los soldados de la IA usan solos los clips de Codex de T-008 y T-009: tensan, apuntan y sueltan el arco en el instante del disparo, recargan la ballesta, esperan en la fila con tres variantes desfasadas, alzan y mantienen el muro, huyen y vitorean. Sale igual de cerca y en la multitud horneada, por +0,02 ms con 1.000 por bando (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/92">PR 92</a>, <a href="../assets/batalla/d155/README.md">vídeo y capturas</a>). Falta el arco en la mano de la multitud.</p>'),
            ('done', 'D-158', 'Los Aunari en la campaña', '<p>Cada bando de la batalla lleva su cultura. Los ejércitos, bandas y asaltos Aunari salen con el soldado de Codex (T-010) de cerca y con su propia multitud horneada de lejos; los demás, con el Hald. Con 1.000 por bando la multitud Aunari cuesta 9,06 ms frente a 3,98 del Hald: Codex hará un LOD más ligero (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/96">PR 96</a>).</p>'),
            ('done', 'D-160', 'Manos según el equipo', '<p>Las poses de manos compartidas de Codex: lo que llevas en cada mano (arco, hacha, escudo, arma a dos manos) decide cómo cierran los dedos, y los soldados completos de la IA las siguen según su clip. El disparo usa el arco provisional hasta que llegue uno de verdad (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/97">PR 97</a>).</p>'),
            ('now', 'Siguiente', 'Look de la multitud y cuerpo base', '<p>Codex: el cuerpo base humano (T-012) y el look de la multitud horneada. Claude: probar el combate en la escena completa.</p>'),
        ])
        + '<h2>M4a · el banco de rendimiento</h2>'
        + gallery([shot('m4/banco_250.png', '<b>250 por bando</b> · Hald en el banco, cada bando con su color')])
        + table(['Por bando', 'Hald completo', 'Hald ligero (LOD1)'], [
            ['100', '7,35 ms', '1,86 ms'], ['250', '18,12 ms', '6,41 ms'], ['500', '31,73 ms', '12,26 ms'], ['1.000', '71,4 ms', '23,83 ms']])
        + '<p class="small">Milisegundos por fotograma en el PC de Eugenio (RTX 5080), con el motor y el Animator. A 60 fps hay 16,7 ms.</p>'
        + '<h2>M4b y M4c · tu banda y la escaramuza</h2>'
        + gallery([shot('m4/m08_plaza.png', '<b>La plaza</b> · reclutar levas y gente con nombre'), shot('m4/m09_encuentro.png', '<b>Encuentro</b> · una banda os cierra el camino y el reloj espera'), shot('m4/m10_escaramuza.png', '<b>Resultado</b> · el aviso cabe en su caja'), shot('m4/m11_escaramuza_3d.png', '<b>Escaramuza 3D</b> · tú (Hald), tu banda en azul y los bandidos en rojo')])
        + '<h2>M4d · las batallas de tu ejército</h2>'
        + gallery([shot('m4/m13_batalla.png', '<b>Batalla pendiente</b> · el reloj espera a que elijas'), shot('m4/m14_batalla_resultado.png', '<b>Resultado</b> · bajas de los dos lados y tu parte del botín')])
        + '<h2>M4d-2 y M4e-1 · la multitud en la GPU y el mando</h2>'
        + gallery([shot('m4/banco_horneado_1000.png', '<b>2.000 soldados horneados</b> · 3,8 ms por fotograma'), shot('m4/m11b_mando.png', '<b>Mando</b> · ayuda F1 a la izquierda y tus grupos abajo a la derecha'), shot('m4/m11c_tactica.png', '<b>Vista táctica (T)</b> · la batalla sigue; cámara libre y grupos con el ratón'), shot('m4/m11e_rectangulo.png', '<b>Rectángulo</b> · arrastras y eliges varios grupos'), shot('m4/m11d_formacion.png', '<b>Formación arrastrada</b> · con el clic derecho, los huecos en verde antes de soltar')])
        + '<h2>Hald como jugador</h2>'
        + gallery([shot('m4/hald_golpe3.png', '<b>Golpe 3</b> · el último del combo'), shot('m4/hald_bloqueo_frente.png', '<b>Bloqueo</b> · con el escudo arriba'), shot('m4/hald_levantarse.png', '<b>Levantarse</b> · tras caer herido')])
        + gallery([shot('m4/hald_escudo_guardia.png', '<b>Hald en guardia</b> · con el escudo y la revisión de Codex (PR 30)')])
        + gallery([shot('m4/hald_p1_locomocion.png', '<b>Locomoción en P1</b> · reposo, andar, correr, esprint y las guardias'), shot('m4/m06_a_pie_hald.png', '<b>A pie en una plaza</b> · ya con Hald')])
        + '<p class="small">Falta un clip de reposo (de momento son poses fijas) y los de salto y esquiva. Están apuntados en el tablero de Codex.</p>'
    )

def m6(ctx):
    return (
        hero('m6/m16_tu_pueblo_a_pie.png', 'Diseño del juego · M6', 'Fundar un asentamiento',
             'Fundas un pueblo con tus colonos y lo gestionas desde el mapa o a pie: encargas edificios, ves crecer las obras y los colonos van a lo suyo. Las casas se montan solas con piezas sueltas, según la cultura y el nivel.',
             [('M6a en main', 'ok'), ('M6b en main', 'ok'), ('M6b-2 pincel en main', 'ok'), ('M6b-3 plazas en main', 'ok'), ('M6b-4 colonos trabajando (PR)', 'ok'), ('M6c-1 comercio en main', 'ok'), ('M6c-2 llegadas en main', 'ok'), ('M6d defensa en main', 'ok'), ('M6e crecer y mandar en main', 'ok'), ('D-060 a D-068', 'ok')])
        + callout('<p>Arquitectura explicada en <a href="https://claude.ai/artifact/BRLqATjYFUy6KDsifuX7Qy">la página de M6</a>. Codex hace los trabajos del cuerpo base (T-014) y el kit de arquitectura de Hald (T-013), que el generador encaja sin tocar código.</p>')
        + '<h2>Pasos</h2>'
        + timeline([
            ('done', 'M6a', 'El núcleo del pueblo', '<p>Fundas un pueblo con cinco colonos. Encargas una choza, un almacén, un campo o un taller, y los mejoras después. Cada día hay trabajos, el almacén se llena o se vacía, y tu pueblo sale en el mapa. El panel «Tu pueblo» se abre con P (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/58">PR 58</a>).</p>'),
            ('done', 'M6b', 'Tu pueblo en 3D', '<p>Desde el mapa entras a pie en tu pueblo. Las casas las monta un generador procedural con piezas sueltas, y las paredes tienen colisión. Con G pasas al modo gestión: ratón libre, reloj propio y casas que colocas y giras con R. La obra crece por etapas y los colonos se ven yendo a lo suyo (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/61">PR 61</a>).</p>'),
            ('done', 'M6b-2', 'Pincel de estructuras', '<p>Una herramienta del editor para pintar pueblos con el mismo generador del juego: edificios en una rejilla de 2 m, murallas que se trazan nodo a nodo con torres y puertas, y zonas que se rellenan de casas solas. Hay ocho culturas con su estilo. Las ruinas se hacen con un control de daño. El resultado se puede hornear como prefab o exportar a CSV para que el juego monte pueblos ya diseñados. Cómo probarlo: <code>GUIA-PINCEL-ESTRUCTURAS.md</code> en el workspace (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/62">PR 62</a>).</p>'),
            ('done', 'M6b-3', 'Las plazas del mundo', '<p>Aldeas, villas, ciudades, capitales, puertos, fortalezas, minas y ruinas se montan a pie con el mismo generador que tu pueblo: calles, plaza mayor con pozo y puestos, ciudadela, muralla con torres y puertas, barrios y campos. Cada cultura tiene su estilo. Las ruinas y las plazas saqueadas salen dañadas, y se puede entrar en una ruina. Un diseño hecho con el pincel puede usarse entero o como centro de una plaza. El atajo del pincel pasa a Ctrl+Alt+B y las torres de muralla ya no salen pegadas (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/64">PR 64</a>).</p>'),
            ('done', 'M6b-4', 'Los colonos hacen su trabajo', '<p>Los colonos varones talan, labran, martillean, recogen, comen sentados en un banco y duermen al raso con las animaciones de Codex; los de taller van con el fardo a cuestas. Los tres más cercanos a la cámara llevan además la superficie corregida de hombros, codos y manos (cuesta 1,5 ms de CPU por colono, así que no se extiende a toda la población sin optimizarla antes). Talar y martillear los rehace Codex (T-016) (D-098).</p>'),
            ('done', 'M6c-1', 'El comercio del pueblo', '<p>El pueblo tiene arcas y órdenes por producto: cuánto guardar y hasta cuánto comprar. Llegan mercaderes con causa a llevarse lo que sobra y traer lo que falta, y puedes mandar el carro al mercado más cercano. Todo está en la pestaña «Comercio» del panel P, y a pie el mercader llega con su carro (D-081, <a href="https://github.com/HerrKlicova/mundo-vivo/pull/66">PR 66</a>).</p>'),
            ('done', 'M6c-2', 'Quién llega y quién reclama', '<p>A tu pueblo llega gente por un motivo: refugiados de un pueblo asaltado, hambrientos, desertores o labriegos. Tú decides si los acoges. Un señor cercano puede reclamar tu tierra y mandarte un recaudador que pide tributo o vasallaje; si pagas o te niegas, queda escrito en la crónica (D-082, D-083, <a href="https://github.com/HerrKlicova/mundo-vivo/pull/69">PR 69</a>).</p>'),
            ('done', 'M6d', 'Defender tu pueblo', '<p>En el modo gestión trazas una empalizada con M, y los colonos la levantan con torres y puerta. Quien se negó a pagar puede venir a cobrárselo. Con «¡A las armas!», el asalto se pelea en 3D en tu propio pueblo, con su muralla en la batalla. El resultado, con muertos y brechas, queda en el pueblo y en la crónica, y después vuelves a pie (D-084 a D-088, <a href="https://github.com/HerrKlicova/mundo-vivo/pull/71">PR 71</a>).</p>'),
            ('done', 'M6e', 'Crecer y mandar', '<p>Tu pueblo pasa de campamento a aldea y después a villa, con requisitos a la vista. Llegan vecinos sin ficha, hay bodas e hijos, y nombras un heredero. Puedes hacerte vasallo de un señor o proclamarte señor de tu tierra: tu casa pasa a ser una facción más. Tu estandarte ondea en la plaza y sobre tu tierra en el mapa político. Se gestiona en la pestaña «Casa» del panel P (D-089 a D-095, <a href="https://github.com/HerrKlicova/mundo-vivo/pull/72">PR 72</a>).</p>'),
            ('now', 'Pausa', 'Eugenio revisa todo M6', '<p>La serie M6 está cerrada. Antes de seguir, Eugenio la prueba a mano. Queda pendiente el kit de Hald (T-013) y los retoques de talar y martillear (T-016), de Codex.</p>'),
        ])
        + '<h2>En el juego</h2>'
        + gallery([shot('m6/m15_tu_pueblo.png', '<b>Tu pueblo (P)</b> · edificios, encargos con su coste y el almacén'), shot('m6/m16_tu_pueblo_a_pie.png', '<b>A pie</b> · Hald en Seviois, con la choza y el campamento'), shot('m6/m16b_gestion.png', '<b>Modo gestión (G)</b> · colocas una casa; en verde, dónde irá'), shot('m6/m15c_comercio.png', '<b>Comercio (P)</b> · arcas, el mercader con sus precios, órdenes y el carro al mercado'), shot('m6/m15d_piden_entrar.png', '<b>Piden entrar</b> · refugiados de Temtai, con el asalto como motivo'), shot('m6/m15d_recaudador.png', '<b>El recaudador</b> · pagar 16 sueldos o negarse'), shot('m6/m16d_recaudador_a_pie.png', '<b>A pie</b> · el recaudador espera a la entrada'), shot('m6/m16e_empalizada.png', '<b>Empalizada</b> · trazada con M y levantada por los colonos'), shot('m6/m17_asalto_puerta.png', '<b>¡A las armas!</b> · la milicia contigo en la puerta'), shot('m6/m17b_asalto_tactica.png', '<b>El asalto desde arriba</b> · tu pueblo cercado en la vista táctica'), shot('m6/m18_casa.png', '<b>Casa (P)</b> · qué falta para ser villa, tu estandarte y tus vecinos'), shot('m6/m18b_mapa_politico.png', '<b>Tu señorío</b> · tu tierra en verde en el mapa político'), shot('m6/m18c_estandarte_a_pie.png', '<b>Tu estandarte</b> · en la plaza de tu pueblo'), shot('m6/g03_galeria_todo.png', '<b>Galería de estructuras</b> · todos los niveles y etapas de obra del generador')])
        + '<h2>Los colonos trabajando</h2>'
        + gallery([shot('m6/m6b4_varios_articulados.png', '<b>Tres a la vez</b> · azada, martillo y hacha, cada uno en un punto distinto del ciclo'), shot('m6/m6b4_talar_lado.png', '<b>Talar</b> · el hachazo vertical que no convence: T-016'), shot('m6/m6b4_martillear_lado.png', '<b>Martillear</b> · también se rehace en T-016'), shot('m6/m6b4_comer_frente.png', '<b>Comer</b> · en un banco de 0,45 m, con cuenco y cuchara')])
        + '<h2>El pincel de estructuras</h2>'
        + gallery([shot('m6/p01_pincel_pueblo.png', '<b>Pueblo amurallado</b> · muro con torres y puertas, y un barrio relleno solo'), shot('m6/p03_pincel_culturas.png', '<b>Culturas</b> · la misma casa en el estilo de cada cultura'), shot('m6/p04_pincel_ruinas.png', '<b>Ruinas</b> · el control de daño rompe paredes y tejados'), shot('m6/g04_galeria_defensas.png', '<b>Defensas</b> · empalizada, muro, torres y puerta'), shot('m6/g05_galeria_culturas.png', '<b>Las ocho culturas</b> · la misma casa con el estilo de cada una')])
        + gallery([shot('m6/pl04_capital.png', '<b>Una capital</b> · 191 edificios, ciudadela y muralla, en menos de un segundo'), shot('m6/pl09_capital_calle.png', '<b>Por sus calles</b> · a la altura de los ojos'), shot('m6/pl01_aldea.png', '<b>Una aldea</b> · plaza con pozo y campos alrededor'), shot('m6/pl05_ruinas.png', '<b>Ruinas</b> · muralla y casas rotas, se puede entrar'), shot('m6/m06c_plaza_generada.png', '<b>En el juego</b> · Clerelle montada con el generador, a 61 fps')])
    )

def m5(ctx):
    return (
        hero('m5/m08b_ficha.png', 'Diseño del juego · M5', 'Personajes vivos',
             'Cada persona del mundo tiene carácter, un pasado que sale de la crónica real, cosas que sabe hacer, lo que quiere, sus manías, su ánimo y a quién aprecia o no soporta. Además tiene salud por partes del cuerpo, decide por su cuenta y puedes hablar con ella. M5 está completo.',
             [('M5a en main', 'ok'), ('M5b en main', 'ok'), ('M5c en main', 'ok'), ('M5f-1 a M5f-3 en main', 'ok'), ('M5d-1 y M5d-2 en main', 'ok'), ('M5e en main · M5 completo', 'ok'), ('D-035 a D-043', 'ok')])
        + callout('<p>Detalle técnico en <code>docs/diseno/M5_PERSONAJES_VIVOS.md</code> del repositorio. Arquitectura explicada en <a href="https://claude.ai/artifact/K46W3oR7ePJDMQNR7EZSUB">la página de M5</a>. M5 no pide trabajo a Codex.</p>')
        + '<h2>Las decisiones</h2>'
        + grid([
            card('Por niveles', '<p>Quien está cerca (tu banda, tu plaza, con quien hablas) vive cada día. Los importantes, cada mes. El resto se crea con la semilla cuando tratas con ellos.</p>', 'amber', '🧭', [('D-035', 'ok')]),
            card('Carácter en texto', '<p>12 rasgos, 10 valores y una o dos manías. Los números no se enseñan: se lee como texto.</p>', 'cyan', '🎭', [('D-036', 'ok')]),
            card('El pasado sale del mundo', '<p>Infancia y vida adulta enlazadas con hechos reales de la crónica. Encajan con su carácter y no cambian la historia ya simulada.</p>', 'copper', '📜', [('D-037', 'ok')]),
            card('Ánimo legible', '<p>Pensamientos que caducan, filtrados por personalidad. Por debajo del umbral, crisis. Hasta cinco recuerdos que pueden cambiar a la persona.</p>', 'violet', '🌦️', [('D-038', 'ok')]),
            card('Tus actos tienen testigos', '<p>Saquear, ejecutar presos, romper contratos, desertar o perdonar cambia lo que piensa quien lo ve, según sus valores, y corre como rumor.</p>', 'red', '👁️', [('D-039', 'ok')]),
            card('Relaciones con causa', '<p>Solo entre quienes se conocen, unas 30 por persona: amistad, rivalidad, enemistad, amor y celos. Lo que piensan de ti va aparte.</p>', 'hald', '🤝', [('D-040', 'ok')]),
            card('Deciden con su porqué', '<p>Eligen por utilidad, con datos en CSV, y cada decisión guarda su motivo. Las traiciones y conjuras de la historia saldrán de personas.</p>', 'amber', '⚖️', [('D-041', 'ok')]),
            card('Heridas que se quedan', '<p>Salud por partes del cuerpo, como en RimWorld: heridas, amputaciones, cicatrices y enfermedades que cambian lo que alguien puede hacer y siente. Se verá en el modelo con piezas y muñones, y habrá prótesis simples, mecánicas y mágicas.</p>', 'red', '🩹', [('D-043', 'ok')]),
            card('Hablar sin IA en vivo', '<p>Frases de plantillas rellenadas con datos reales: siempre igual, gratis y sin conexión. Voces de ElevenLabs más adelante para frases fijas.</p>', 'cyan', '💬', [('D-042', 'ok')]),
        ], 'g3')
        + '<h2>Pasos</h2>'
        + timeline([
            ('done', 'M5a', 'Quién es', '<p>Carácter, manías, pasado enlazado con la crónica, habilidades, metas y recuerdos. En la plaza (T) hay «Tu ficha» y una «Ficha» por compañero. Un mundo mediano de 300 años tiene unos 45 personajes vivos con ficha (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/41">PR 41</a>).</p>'),
            ('done', 'M5b', 'Cómo está', '<p>Tu banda vive día a día: pensamientos que caducan, ánimo, crisis, recuerdos que cambian y testigos de tus actos. En la plaza se ve el ánimo de cada compañero en color, lo que piensa de ti y el diario de la banda, y la ficha suma «Ánimo» y «De ti». Los ajustes están en <code>AjustesPersonas.asset</code>, que se crea al reconstruir el mapa (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/43">PR 43</a>).</p>'),
            ('done', 'M5c', 'Con quién', '<p>Relaciones con causa: cada persona guarda a quien conoce, y la opinión es la suma de sus motivos (parecerse en lo que creen, la química, la misma tierra, pelear juntos). Hay amistad, rivalidad, amor y celos. Lo que piensan de ti es ahora su lealtad, y la ficha dice el porqué. Quien se va en una crisis puede llevarse a su mejor amigo (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/46">PR 46</a>).</p>'),
            ('done', 'M5f-1', 'Heridas por partes', '<p>Heridas en una parte del cuerpo, con su causa: un mordisco de Marchito en el torso cierra en un mes, y mientras tanto le cuesta respirar y se cansa. Curan, se infectan o dejan marca según el tiempo y la medicina. Los ajustes están en <code>AjustesPersonas.asset</code> ▸ Salud (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/48">PR 48</a>).</p>'),
            ('done', 'M5f-2', 'Prótesis y enfermedades', '<p>Prótesis simples, mecánicas y mágicas, cada una con su precio. Enfermedades que se contagian, que pegan más con hambre y que, superadas, dejan medio año de inmunidad. Los ajustes están en <code>AjustesPersonas.asset</code> ▸ Salud (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/49">PR 49</a>).</p>'),
            ('done', 'M5f-3', 'Lo que quedaba de la salud', '<p>La tos de la Veta. El peaje de las prótesis mágicas: cada cierto tiempo pueden apagarse unos días y piden aguante. Y en P1, sin la mano izquierda no se puede llevar el escudo, así que se encaja más daño. Las partidas guardadas antes de este cambio ya no cargan (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/56">PR 56</a>).</p>'),
            ('done', 'M5d-1', 'Las intrigas las deciden personas', '<p>Las conjuras, las defecciones y los asesinatos de la historia ya no salen de una tirada: los decide alguien concreto, por su carácter y su situación, y cada decisión guarda su porqué. Cambia la historia de todas las semillas, así que las partidas guardadas antes dejan de cargar o salen distintas. Se calibró con 50 mundos, 45 de ellos sanos (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/50">PR 50</a>).</p>'),
            ('done', 'M5d-2', 'Las decisiones de tu gente', '<p>Tu gente decide por su cuenta. Puede despedirse, pedirte más paga o negarse a una pelea que ve perdida, y su ánimo pesa en la moral de la banda. Cuando te piden algo sale la caja «Te piden algo» abajo a la derecha del mapa. Si no contestas en 15 días, cuenta como un no. Los ajustes están en <code>AjustesPersonas.asset</code> ▸ Decisiones de tu gente (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/52">PR 52</a>).</p>'),
            ('done', 'M5e', 'Hablar', '<p>En la plaza (T), «Gente de aquí» lista a quien hay en el pueblo, con Ficha y Hablar, y también puedes hablar con los de tu banda. La conversación sale de plantillas rellenadas con datos reales. Puedes preguntar quién es o qué se cuenta (rumores y, si te aprecia, quizá un secreto), pedirle dinero, amenazarle, sobornarle o pedirle que se una a tu banda. Cada cosa cambia lo que piensa de ti. Los ajustes están en <code>AjustesPersonas.asset</code> ▸ Conversaciones (<a href="https://github.com/HerrKlicova/mundo-vivo/pull/55">PR 55</a>).</p>'),
        ])
        + '<h2>En el juego</h2>'
        + gallery([shot('m5/m08_plaza.png', '<b>La plaza (T)</b> · «Tu ficha» arriba; cada compañero con su ánimo en color, lo que piensa de ti y su «Ficha»'), shot('m5/m08b_ficha.png', '<b>La ficha</b> · ánimo, lo que piensa de ti y por qué, sus relaciones, carácter, pasado, lo que sabe, lo que quiere y sus manías'), shot('m5/m08c_salud.png', '<b>Herido</b> · la ficha suma «Salud»: un desgarro en el torso por un mordisco de Marchito'), shot('m5/m08d_peticion.png', '<b>Te piden algo</b> · Odoran cree que vale más y pide subida de paga'), shot('m5/m08e_charla.png', '<b>Hablar</b> · Beaaut cuenta algo de su vida y el rumor del pueblo')])
    )

PAGES = [
    dict(slug='mecanicas', title='Mecánicas', icon='⚙️', desc='Simulación estilo Dwarf Fortress, inicios estilo Kenshi, combate, derrota y escalas.', body=mecanicas),
    dict(slug='mundo-procedural', title='Mundo procedural', icon='🌍', desc='M2 v2: mapa, culturas, facciones, historia de N años, economía de mercado y arte modular.', body=mundo_procedural),
    dict(slug='historia-mundo', title='Historia del mundo', icon='⏳', desc='M2c: hasta 750 años de reinos, guerras, secretos y ruinas antes de jugar, y los cuatro inicios.', body=historia_mundo),
    dict(slug='economia', title='Economía y comercio', icon='⚖️', desc='M2d: 38 productos, mercados con precio vivo, caravanas, monopolios y escasez con causa en la crónica.', body=economia),
    dict(slug='equilibrio', title='Un mundo distinto cada vez', icon='🎲', desc='M2e: el juego se pone a prueba con 50 mundos de golpe; cómo acaban y qué se ha ajustado.', body=equilibrio),
    dict(slug='m6', title='Tu asentamiento (M6)', icon='🏘️', desc='M6: fundar un pueblo, gestionarlo desde el mapa o a pie, y casas que se montan solas con piezas sueltas.', body=m6),
    dict(slug='m5', title='Personajes vivos (M5)', icon='🧑‍🤝‍🧑', desc='M5: carácter, pasado sacado de la crónica, ánimo, relaciones, decisiones y conversaciones de cada persona.', body=m5),
    dict(slug='m4', title='Ejércitos y batallas (M4)', icon='⚔️', desc='M4: tu banda, encuentros, escaramuzas en 3D con Hald y las batallas de tu ejército.', body=m4),
    dict(slug='m3', title='El mundo en Unity (M3)', icon='🧭', desc='M3: tiempo continuo con dos ritmos, mapa del mundo y escenas a pie, y los pasos M3a a M3e.', body=m3),
    dict(slug='historia', title='Historia y crónica', icon='📜', desc='La Veta, la guerra fría, detonantes A B C y crónica generada.', body=historia),
    dict(slug='interfaz', title='Interfaz', icon='🖥️', desc='Requisitos de interfaz y preguntas abiertas.', body=interfaz),
    dict(slug='animaciones', title='Animaciones', icon='🎞️', desc='Vídeos de referencia con MiniMax H3, tiempos de combate y qué se anima.', body=animaciones),
    dict(slug='audio', title='Audio', icon='🔊', desc='Audio 100 % ElevenLabs: ambientes, la Veta, combate, música y voces.', body=audio),
    dict(slug='vfx', title='VFX', icon='✨', desc='Lenguaje de color de la magia, pulso de la Veta e ideas de efectos.', body=vfx),
    dict(slug='arte', title='Dirección de arte', icon='🎨', desc='Estilo 5, paleta, reglas y galería de 15 imágenes de referencia.', body=arte),
]
