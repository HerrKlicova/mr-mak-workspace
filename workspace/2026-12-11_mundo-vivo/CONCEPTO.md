# Concepto · MUNDO VIVO (M0)

Documento de concepto del hito M0. Versión 13-dic-2026, provisional y reversible. Lo decidido por Eugenio está en [Decisiones](DECISIONES.md); aquí se ordena en un solo sitio y se marca qué es hipótesis.

## La fantasía del jugador, en una frase
Eres un capitán en una tierra cruda y hostil, con tu grupo de seguidores y colonos, mientras una guerra que no controlas avanza sola hacia ti, y lo que hagas la torcerá un poco.

## Tono
Mundo **muy crudo, estilo The Witcher** *(decidido 13-dic)*: moral gris, guerra sucia, consecuencias reales (hambrunas, ejecuciones de capturados, saqueos). Para adultos. La crudeza sale de la simulación, la historia y los efectos del juego; no de generar assets explícitos (las herramientas de IA pueden rechazarlos). Estilo visual cel-shaded con contornos suaves, cobre y tierra, magia en ámbar y cian.

## Pilares
1. **El mundo vive sin ti.** Facciones, asentamientos, caravanas y guerras avanzan solos. El jugador puede torcer su curso, no controlarlo.
2. **Una historia distinta cada partida.** Los motivos, los personajes y el detonante de la guerra se sortean con semilla, siempre con coherencia causal (no al azar puro).
3. **Personas, no unidades.** Cada colono, seguidor y líder tiene personalidad, pasado, motivaciones y ética, y eso genera historias solo.
4. **Libertad de inicio y de bando** (Kenshi): soldado, mercenario, fundador o superviviente sin bando; puedes desertar o cambiar de lado, con consecuencias.

## Los bucles
- **5 minutos:** moverte por un lugar en tercera persona, hablar, pelear en tiempo real, mandar a tus seguidores, recoger o construir algo.
- **1 hora:** una misión o contrato, un asalto o una defensa, avanzar en tu asentamiento, y una noticia del mundo que cambia tus planes (una caravana asaltada, un general muerto).
- **10 horas:** tu asentamiento o compañía crece y se hace relevante para la guerra; eliges de qué lado estás, traicionas o te traicionan; la crónica del mundo se lee como una historia propia.

## Las dos escalas
- **Local:** tu personaje en tercera persona, combate en tiempo real, tu grupo.
- **Mundo y colonia:** vista superior para viajar entre asentamientos y gestionar el tuyo.
Pasar de una a otra es una pieza central, no un añadido. **Hipótesis a probar en M4:** que el cambio no tenga cortes de carga y que el núcleo de simulación no dependa de qué cámara se use.

## Qué simula el mundo y con qué detalle
Niveles de detalle (propuesta de la [investigación](INVESTIGACION-RIMWORLD-DF.md)):
1. **Cerca de ti:** personajes completos, con necesidades, estados de ánimo y relaciones.
2. **Asentamientos próximos:** población y economía en detalle medio.
3. **Resto del mapa:** datos agregados por asentamiento y facción, por ticks de mundo.
4. **Historia pasada:** eventos resumidos en la crónica.
Todo en un **núcleo de C# puro**, determinista con semilla, por ticks, probado sin abrir Unity.

## Lo que se queda fuera de la 1.0
Multijugador, mods, mundo infinito, física de combate compleja, mundo de más de una península, tercera potencia jugable, parte incremental.

## Lore, en una línea
La península de Vareth: Hald (norte, monarquía militar que contiene la Veta) y Marenza (sur, puertos y comercio que la explota) unidas por el estrecho de Pasoferro, en guerra fría a punto de estallar. Detalle en [Lore](LORE.md).

## Referentes y qué tomar de cada uno
- **Dwarf Fortress:** mundo y crónica generados, personalidad profunda.
- **RimWorld:** colonos con historias propias, narrador como «director suave» de ritmo.
- **Kenshi:** inicios libres, reputación y deserción.
- **Mount & Blade:** mapa de campaña y mercenarios. **The Witcher:** tono y moral.

## Riesgos principales
1. **Alcance.** Es el género que más proyectos abandona. Primero el mundo en papel y un prototipo vertical muy pequeño.
2. **Dos juegos en uno** (acción + gestión) con calidad desigual. Se mide con el prototipo P1 y M4.
3. **Legibilidad:** que el jugador entienda qué pasa en el mundo. Pide una crónica y un registro de noticias desde el principio.
4. **Rendimiento** de simulaciones grandes. Núcleo por niveles de detalle; ECS solo si una medida lo pide.
5. **Arte 3D** nuevo para cada tipo de personaje y edificio. Presupuesto por objeto y pipeline probado antes de encargar en cantidad.

## Pendiente (no decide Claude)
- Revisar el lore y los nombres (provisionales).
- Estudio de mercado completo (`MERCADO.md`): no se ha hecho; este concepto se apoya en la investigación de RimWorld y DF ya existente.
