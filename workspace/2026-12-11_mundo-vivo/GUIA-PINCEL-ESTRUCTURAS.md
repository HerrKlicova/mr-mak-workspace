# Pincel de estructuras · guía para probarlo a mano

**[Claude] 14-dic-2026 · M6b-2 (D-068, D-076, D-077).** Diez minutos. Todo se deshace con Ctrl+Z.

En Unreal sería un **Editor Mode** con un panel en el viewport: cada casa es como un Blueprint con *Construction Script* (cambias un
parámetro y se rehace), cada muralla es un **Spline** con *Spline Mesh* por tramos y cada zona es un **PCG Volume** que se rellena
de casas. El grafo PCG es el mismo generador del juego (núcleo C#), así que lo que pintas es exactamente lo que el juego montaría.

## 1. Abrir

1. **MV ▸ Pueblo ▸ Escena nueva para pintar** (crea `M6_Pincel.unity` con suelo, luz y un *conjunto de estructuras*).
2. La herramienta queda activa (en cualquier otra escena: **Ctrl+Mayús+B** o **MV ▸ Pueblo ▸ Pincel de estructuras**). Sale el panel **Pincel de estructuras** en la
   vista de escena, con cuatro modos: **Elegir · Edificio · Muralla · Zona**. Arriba eliges la **cultura** (Hald, Marenza, Ysmar…).

El *conjunto* (objeto raíz con `ConjuntoEstructuras`) es como un Level Instance: todo lo que pintas cuelga de él.

## 2. Edificio (como arrastrar un Blueprint al nivel)

- Modo **Edificio**, elige tipo y nivel. El fantasma va pegado a la rejilla de 2 m: **verde cabe, rojo no**.
- **Clic** pone. **R** gira, **1-4** nivel, **T / Mayús+T** tipo, **N** otra semilla. **Obra** deja la casa a medio construir.
- **Daño (ruinas)** de 0 a 1: paredes rotas, tejados caídos. Pon una casa con daño 0,7 al lado de una sana.
- Elige una casa ya puesta (modo **Elegir**) y en el Inspector: *Otra semilla*, *Girar*, *Subir/Bajar nivel*. Se rehace en el sitio.
- Moverla con la flecha normal de Unity: se pega sola a la rejilla.

## 3. Muralla (como un Spline)

- Modo **Muralla**, tipo **Empalizada** o **Muro**.
- **Clic** pone nodos. **Clic en el primero** la cierra; **Intro** la deja abierta; **Retroceso** quita el último; **Esc** cancela.
- **Ctrl+clic en un tramo**: pone o quita una **puerta**.
- Las torres salen solas en las esquinas fuertes, en los extremos y cada 8 tramos (se cambia en el Inspector de la muralla y en
  `AjustesPincel`). El muro lleva **adarve** por dentro; si queda por fuera, *Cambiar de lado* en el Inspector.
- Para retocarla: modo **Elegir**, clic en la muralla, **arrastra sus nodos**; **Mayús+clic** en un tramo añade un nodo.

## 4. Zona de casas (como un PCG Volume)

- Modo **Zona**, **arrastra** para pintar celdas (**Mayús** borra, **Ctrl+rueda** cambia el radio). Al soltar se **rellena**.
- Pinta dentro de la muralla cerrada: las casas respetan la muralla, dejan libre la puerta y todas las puertas de las casas quedan
  alcanzables desde fuera.
- **Separación**, **Densidad** y **Puertas hacia** (centro, fuera, al azar) se tocan en vivo. *Otra semilla* rehace el barrio.
- Qué casas salen y en qué proporción: **Mezcla** en `Assets/_MV/Mundo/Pueblo/AjustesPincel.asset` (o en la zona, con *Copiar la
  mezcla para tocarla*).
- Si tocas a mano una casa de la zona (la mueves, le cambias el nivel), queda **fijada** y sobrevive a *Otra semilla*.

## 5. Cultura y estilo

Cambia la cultura y pon la misma casa: cada cultura tiene su `EstiloArquitectura_<Cultura>.asset` (como un Data Asset) con pendiente,
tejado (paja, teja, junco, pizarra, tela) y colores. Tócalo en el Inspector y la escena se rehace sola. Hoy todo es **blockout**; el
día que una cultura tenga kit (Hald: T-013 de Codex), **MV ▸ Pueblo ▸ Buscar piezas del kit** lo enchufa sin tocar código.

## 6. Sacarlo de aquí

- **Hornear prefab**: copia el resultado a un prefab estático en `Assets/_MV/Escenas/Estructuras/` (como convertir a Static Mesh),
  sin generador. Para decorar escenas a mano.
- **Exportar datos**: escribe `Datos/disenos/<nombre>.csv` (tipos, niveles, posiciones, semillas, nodos de murallas). Es lo que el
  núcleo leerá para montar plazas del mundo y pueblos ya hechos con el mismo generador. **Importar** (en el Inspector del conjunto) lo vuelve a cargar.

## Qué mirar y contarme

- ¿Se entiende el panel? ¿Falta algún atajo?
- Sensación de las murallas: ¿las torres salen donde esperas? ¿el adarve se ve bien?
- Barrios: ¿demasiado apretados o sueltos con los valores de partida?
- Ruinas: ¿se leen como ruina?
- La escena de prueba automática está en **MV ▸ Pueblo ▸ Probar el pincel** (monta un pueblo amurallado completo y lo guarda en
  `M6_PincelPrueba.unity`).
