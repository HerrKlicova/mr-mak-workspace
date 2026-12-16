# Mecánicas

Todo provisional y reversible, salvo lo que Eugenio ya ha respondido (marcado como decidido).

## 1. Simulación del mundo (estilo Dwarf Fortress)
**Fijo en todas las partidas:** las facciones (Hald, Marenza, terceros), su carácter, la geografía general (norte, sur, estrecho) y las reglas de la Veta.

**Aleatorio con semilla en cada partida:** dónde están los asentamientos, quién manda en cada uno, qué casas y compañías existen, cómo y cuándo estalla la guerra (el detonante A, B o C se sortea o se combina), traiciones, alianzas rotas, batallas, hambrunas y brotes de Marchitos.

- **El mundo avanza sin ti.** Tu mano puede torcer su curso (ganar una batalla, matar a un general, entregar una ciudad), pero también pasan cosas sin ti.
- **Historia generada:** el mundo escribe su crónica (quién traicionó a quién, qué batalla cambió la guerra) y el jugador puede leerla.
- **Coherencia causal** *(decidido)*: motivos, personajes, hechos pasados y futuros cambian en cada partida, pero siempre con causa.
- **Consecuencia técnica:** el núcleo de simulación es determinista con semilla y se prueba sin abrir Unity. Es la pieza central del proyecto.

## 2. Inicios y libertad (estilo Kenshi)
Cuatro inicios para la 1.0 *(decidido)*:
1. **Soldado** (de Hald o de Marenza).
2. **Mercenario**: te contratan facciones, casas o ciudades para misiones o campañas.
3. **Fundador** (colono): levantas un asentamiento en una frontera disputada.
4. **Superviviente sin bando.**

Cada inicio con equipo, relaciones y objetivos distintos. Puedes seguir en tu facción y combatir en sus batallas, desertar o cambiar de bando, con consecuencias (reputación, persecución). Tu grupo de seguidores y colonos puede crecer hasta ser tu propia fuerza o asentamiento.

Consecuencia técnica: reputación por facción, contratos, rangos y deserción. Es un hito propio, no entra en el prototipo inicial.

## 3. Personajes con personalidad (estilo RimWorld)
Cada personaje, con personalidad, motivaciones, pasado, ética y código moral, produce historias por sí solo. Esto alimenta tanto a colonos y seguidores como a los líderes de facción. *Diseño por concretar* (rasgos, necesidades, relaciones, estados mentales): ver [la investigación de RimWorld y DF](INVESTIGACION-RIMWORLD-DF.md).

## 4. Combate, derrota y partida
- **Combate en tiempo real** *(decidido)*, con tu personaje y tu grupo. Es lo más caro de hacer bien: en el prototipo se puede resolver de forma simple.
- **Derrota** *(decidido)*: se basa en cargar partida; normalmente te capturan en lugar de morir.
- **Partida indefinida** *(decidido)*: no hay final fijo.
- **Mundo hostil** *(decidido)*: facciones y terceros pueden atacarte, traicionarte o dejarte morir.

## 5. Dos escalas
**Local:** tu personaje en tercera persona. **Mundo y colonia:** vista superior para viajar, construir y gestionar. Pasar de una a otra es una pieza central, no un añadido.

## 6. Ideas abiertas
- Parte incremental: que el jefe lo valore, sin forzarla.
- Crueldad de la guerra (civiles, hambrunas, ejecuciones).
- Tercera potencia jugable (mercenarios, culto).
