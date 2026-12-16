# LORE v0 · La península de Vareth (borrador para revisar)

Provisional. Todo reversible. Nombres de trabajo. Mundo hostil: magia dominante, tecnología sutil (mosquetes de chispa, relojería, faroles).

## 1. La tierra
**Vareth** es una península larga con una columna de montañas, **la Espina**, que la recorre. Se divide en:
- **El Norte, Hald:** altiplanos, valles helados, minas y pasos de montaña. Piedra, pinos y niebla.
- **El Sur, Marenza:** costa cálida, marismas, ciudades-puerto y llanuras de cultivo.
- **El Gozne:** el estrecho que une ambas mitades, una garganta de roca de 3 km de ancho. Un solo puente-fortaleza lo cruza: **Pasoferro**, ciudad en tierra de nadie, mantenida por ambos bandos.

## 2. La magia: la Veta
Bajo Vareth corren **venas de energía (la Veta)**, que cristaliza como **vetalita** (ámbar o cian según su estado). Quien la domina tiene poder; quien la explota demasiado paga un precio (los **Marchitos**, gente y bestias deformadas). La Veta no es amable: se agota y muerde. La tecnología nace para **aprovechar la Veta sin tocarla**: balas rúnicas, lámparas, engranajes pequeños de latón.

## 3. Facciones
### Hald (Norte) · La Hegemonía de la Corona de Ceniza
- **Régimen:** monarquía militar y teocrática. Manda un Consejo de **Sellados**, magos-guerreros marcados con sigilos de ámbar.
- **Creencia:** la Veta es sagrada y hay que **contenerla**. Racionan la vetalita y condenan su uso comercial.
- **Fuerza:** infantería pesada en formación cerrada, magos de batalla, bestias entrenadas. Pocas armas de pólvora (las ven impuras).
- **Estética:** piedra gris, cuero y acero abollado, estandartes negros con corona de brasas, magia ámbar.
- **Fortaleza:** sociedad disciplinada. **Debilidad:** pocos recursos, hambre en invierno, rigidez.

### Marenza (Sur) · La Liga de las Mil Velas
- **Régimen:** confederación de ciudades-puerto gobernadas por casas mercantes y **compañías mercenarias**.
- **Creencia:** la Veta es un recurso: **extraerla, venderla y mejorarla**.
- **Fuerza:** mosquetes de chispa con cargas de vetalita, flotas, mercenarios, oro. Magos como profesionales a sueldo.
- **Estética:** madera, lonas, latón y cobre, velas con emblemas de colores, magia cian.
- **Fortaleza:** riqueza y adaptación. **Debilidad:** lealtades en venta, ciudades que se pelean entre sí.

### Terceros (semillas de caos)
- **Los Marchitos:** víctimas de la Veta, errantes y peligrosos, cada vez más numerosos.
- **Bandas de saqueadores** en las montañas y las marismas.
- **Culto del Pulso:** gente que cree que la Veta despierta y quiere ayudarla.

## 4. La guerra fría
Hace 20 años la **Guerra de la Espina** acabó en tablas. El **Tratado del Gozne** repartió el control de Pasoferro y prohibió las tropas en la garganta. Desde entonces: espías, bloqueos de comercio y propaganda cruzada.

### Lo que se cuece (el detonante, a elegir)
- **A. Latido:** la Veta bajo el Gozne empieza a **pulsar**. Cada pulso mata cosechas y crea Marchitos. Hald culpa a la minería sureña; Marenza culpa a los rituales del Norte.
- **B. El heredero muerto:** el heredero de la Corona de Ceniza aparece muerto en Pasoferro, con munición de la Liga. Nadie sabe quién lo hizo.
- **C. La veta nueva:** se descubre un yacimiento enorme bajo la garganta. Quien lo controle decide la guerra.

*Recomendación:* **A + B**. El latido da una amenaza común que nadie admite, y el crimen da la chispa política.

## 5. El jugador y su lugar
Un capitán sin bando, con su grupo de seguidores y colonos, en una tierra sin escudo. Puede fundar un asentamiento en una frontera disputada, reclutar y vender su espada o elegir bando. El mundo avanza solo hacia la guerra, tú decides cuándo y cómo te alcanza.

## 6. Preguntas abiertas
1. ¿Detonante: A, B, C o mezcla?
2. ¿Nombres? (Vareth, Hald, Marenza, Pasoferro, la Veta) ¿cambiar alguno?
3. ¿Hald y Marenza equilibradas o una claramente más fuerte?
4. ¿Hay una tercera potencia jugable (mercenarios, culto)?
5. ¿Qué tan cruel es la guerra (civiles, hambrunas, ejecuciones)?

---

## 7. Principios de diseño (de Eugenio, 11-dic)

### Estilo Dwarf Fortress: el mundo vive solo y es distinto cada partida
- **Fijo en todas las partidas:** las facciones (Hald, Marenza, terceros), su carácter, la geografía general (norte, sur, estrecho) y las reglas de la Veta.
- **Aleatorio con semilla en cada partida:** dónde están los asentamientos, quién manda en cada uno, qué casas y compañías existen, cómo y cuándo estalla la guerra (el detonante A/B/C se sortea o se combina), traiciones, alianzas rotas, batallas, hambrunas, brotes de Marchitos.
- **El mundo avanza sin ti:** la guerra progresa aunque no estés. Tu mano puede torcer su curso (ganar una batalla, matar a un general, entregar una ciudad), pero también pueden pasar cosas sin ti.
- **Historia generada:** el mundo escribe su crónica (quién traicionó a quién, qué batalla cambió la guerra) y el jugador puede leerla.
- **Consecuencia técnica:** el núcleo de simulación determinista con semilla, probado sin Unity (ya previsto en el documento de arranque), pasa a ser aún más central.

### Estilo Kenshi: empiezas donde quieras y eres libre
- **Inicios distintos:** soldado de Hald, soldado de Marenza, mercenario, colono/fundador, forajido o superviviente sin bando. Cada uno con equipo, relaciones y objetivos diferentes.
- **Libertad de bando:** puedes seguir en tu facción y combatir en las batallas que ocurren, desertar y marcharte por libre, o cambiar de bando (con consecuencias: reputación, persecución).
- **Mercenario:** te pueden contratar facciones, casas o ciudades para misiones o campañas.
- **Equipo propio:** seguidores y colonos que te acompañan; tu grupo puede crecer hasta ser tu propia fuerza o asentamiento.
- **Consecuencia técnica:** sistema de reputación por facción, contratos, rangos y deserción. Es un hito propio, no se hace en el prototipo inicial.

### Mundo hostil
Nada es amigable: facciones y terceros pueden atacarte, traicionarte o dejarte morir. Sin dificultad artificial: el peligro viene del mundo.

## 8. Preguntas nuevas
1. ¿El detonante de la guerra se sortea entre A/B/C en cada partida, o se mezcla siempre?
2. ¿La partida tiene final (guerra ganada, mundo en ruinas) o es indefinida?
3. ¿Muerte permanente, o te recoge alguien y sigues?
4. ¿Cuántos inicios para la versión 1.0? Propongo 4: soldado, mercenario, fundador y superviviente sin bando.

## 9. Respuestas de Eugenio (11-dic, 22:23)
1. **Detonante procedural:** los motivos, personajes, hechos pasados y futuros cambian en cada partida, siempre con coherencia causal.
2. **Partida indefinida:** sin final fijo.
3. **Derrota:** se basa en cargar partida. Normalmente, si te derrotan, te capturan.
4. **Cuatro inicios para la 1.0:** soldado, mercenario, fundador y superviviente sin bando. Conforme.
5. **Visión:** un juego que cuenta una historia distinta para cada jugador. Personajes con personalidad, motivaciones, pasado, ética y código moral. Referentes de fondo: RimWorld y Dwarf Fortress.

---

## 10. Imágenes del lore
Concept art de ElevenLabs (referencia, no arte final).

### Mapa de la península de Vareth
![Mapa de la península de Vareth](assets/lore/mapa_peninsula_vareth.png)

### Hald, la Corona de Ceniza
![Hald, la Corona de Ceniza](assets/lore/hald_corona_de_ceniza.png)

### Marenza, la Liga de las Mil Velas
![Marenza, la Liga de las Mil Velas](assets/lore/marenza_liga_mil_velas.png)

### Pasoferro
![Pasoferro, el puente-fortaleza del estrecho](assets/lore/pasoferro.png)

### Heráldica
![Heráldica de Hald, Marenza, los Marchitos y el Culto del Pulso](assets/lore/heraldica.png)

### Los Marchitos
![Los Marchitos](assets/lore/los_marchitos.png)
