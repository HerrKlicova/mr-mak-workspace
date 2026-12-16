# [Claude] M7 · Diagnóstico causal · D-161

> **Corrección del 16-dic, tras hablarlo con Eugenio.** El jugador real puede contestar al recaudador desde el cuadro del mapa, esté donde esté, así que **P1 (mayordomo) queda descartada**. Lo que hay que hacer es programar al jugador automático para que conteste (T-024). P5 y P6 también son solo del jugador automático: el juego ya tiene una salida de la ruina, que es alistarse. Del juego real quedan P2, P3, P7 y P8, y P4 y P9 como menores. Se deciden después de volver a medir con T-024.

16-dic-2026. Revisa los resultados de T-022 (D-159, Codex) antes de abrir M9-E3. **No cambia ningún parámetro de equilibrio.** Las propuestas son para decidirlas con Eugenio.

## Cómo se ha comprobado

- La rama `codex/m7-jugador` (e8d4459) se fusiona sin conflictos sobre `main` f7b02c2. Pasan las 493 pruebas del núcleo. Las 120 campañas salen idénticas byte a byte a las del informe de Codex: los cambios de D-158 y D-160 no las mueven.
- Se instrumentó una copia del jugador automático sin cambiar sus decisiones: el CSV sale idéntico al original. La copia registra la causa de cada colono que sale del pueblo, los asaltos que entran y los rechazados, el dinero por concepto y los días que el soldado pasa en cada modo y con su bando en guerra. También se añadieron dos perfiles de contraste, `Paga` y `PagaAcoge`: el fundador base y su variante con acogida, que además pagan al recaudador y a quien pide en la puerta cuando les llega el dinero.
- Fuentes de la traza: [diagnostico/Program.cs](diagnostico/Program.cs). Datos en `C:\Dev\mv-m7-logs\diag-run2` (archivos `*.diag.txt` por semilla y perfil).

## Resumen

| Resultado de M7 | Causa principal | Tipo |
|---|---|---|
| 95 % de pueblos sin acogida vacíos | El bot nunca contesta al recaudador. No contestar cuenta como negarse, y llega una tropa de castigo cada 6 meses. | **Jugador automático**, con un problema de diseño debajo |
| 70 % con acogida conserva gente | Las llegadas reponen a los que se llevan o matan los asaltos. Con adultos quedan 11 de 20, no 14 (Codex cuenta también a los niños). | Jugador automático |
| Todos los mixtos sin dinero | Fichan con 40 sueldos de capital. El comercio con tan poco no cubre la paga y, al llegar a 0, no hay forma de volver a ganar. | **Jugador automático y equilibrio** (trampa de pobreza) |
| 60 % de soldados sin combate | 7 de los 12 estuvieron en paz o casi; 5 vivieron una guerra larga en guarnición sin que su ejército saliera de su plaza. | **Mundo y sistema sin conectar** |
| 80 de 80 sobreviven | El jugador no puede morir por ninguna vía del núcleo (D-032). La métrica no puede fallar. | Diseño; la métrica no informa |

## 1. Pueblos que se vacían

**Lo que pasa.** Cada pueblo empieza con 5 adultos. En los 20 pueblos del fundador salen 100 colonos en diez años: 34 cautivos, 61 muertos al defender el pueblo y 5 de enfermedad. Por pueblo y década entran 10,4 asaltos y se rechazan 1,8. Casi todos son «la tropa de» un reino. En diez años solo nace 0,1 niño por pueblo, así que no hay reposición.

**Por qué.** El README dice que el bot «deja las visitas hasta que vencen». En el núcleo, si el recaudador se va sin respuesta, cuenta como una negativa (`Reclamaciones.Responder(..., sinRespuesta: true)`). Esa negativa trae una tropa de castigo (`castigo_*`), que vuelve cada 6 meses (`castigo_otra_vez_meses`) con un 50 % más de gente cada vez que la rechazas. A eso se suman las tropas de las guerras contra el pueblo y los bandidos a los que no se paga. Hay 7,2 negativas por pueblo.

**Contraste.** El mismo fundador, pagando cuando puede:

| Perfil | Pueblos con adultos al final | Adultos de media | Asaltos que entran |
|---|---:|---:|---:|
| Fundador (T-022) | 0 / 20 | 0,0 | 10,4 |
| Paga | **14 / 20** | 2,6 | 2,2 |
| Acogida (T-022) | 11 / 20 | 3,4 | 10,8 |
| PagaAcoge | **15 / 20** (18 con gente) | **7,1** | 3,4 |

**Conclusión.** La causa principal es la política del bot. Pero deja ver un problema real del juego: un jugador que se va de viaje no puede contestar a nadie, y el pueblo hereda una guerra que nadie eligió. Además, la tropa sigue volviendo aunque solo se lleve 0 sueldos. Y aun pagando, el pueblo casi no crece sin acogida (2,6 adultos).

**Propuestas para decidir:**
- **P1.** Un **mayordomo del pueblo** cuando no estás: una regla por defecto que elijas tú (pagar si hay arcas, negociar o negarse). Hoy, callar es negarse.
- **P2.** Que la tropa de castigo **se canse**: que deje de volver si no hay nada que llevarse o tras N rechazos, y que nunca escale contra un pueblo de menos de X colonos.
- **P3.** **Crecimiento propio** sin acogida: hoy solo nacen 0,1 niños por década. Revisar bodas y partos dentro del pueblo (M6e), o los vecinos que llegan solos.

## 2. Mixtos sin dinero

**Lo que pasa** (media por campaña en diez años):

| Perfil | Ventas | Compras para comerciar | Paga y mes | Comida de la banda | Fichajes | Final |
|---|---:|---:|---:|---:|---:|---:|
| Mercader | +1.029 | −516 | 0 | 0 | 0 | 544 |
| Mixto | +108 | −47 | −58 | −31 | −13 | 0 |
| Reserva (ficha con 150) | +535 | −271 | −142 | −82 | −13 | 56 |

**Por qué.** El inicio sin bando trae 40 sueldos. El mixto ficha en el primer mercado (8 sueldos más 2 al mes) y compra dos meses de comida. Comercia con el 80 % de lo que queda, sin productos de comida. Con unos 30 sueldos de capital, el comercio deja 61 sueldos de margen en toda la campaña, frente a 102 de nómina, comida y fichajes. Se queda a 0 entre el mes 10 y el 36 (mediana 18; uno en el 70). A partir de ahí no puede comprar ni pagar: la banda pasa hambre, se va, y el jugador sigue a 0 el resto de la campaña. El bot no busca contratos ni otros ingresos.

**Conclusión.** Lo provoca el bot, porque ficha demasiado pronto. Pero el juego tiene una **trampa de pobreza**: con 0 sueldos el comercio no puede volver a empezar.

**Propuestas:**
- **P4.** Un **aviso de nómina** antes de fichar («con lo que ganas, te dura N meses»). Es la que propone Codex en MERCADO.md.
- **P5.** Una **salida de la ruina**: un trabajo a jornal o un contrato de escolta que no pida capital, para que quedarse a 0 tenga remedio.
- **P6.** Revisar el capital del inicio sin bando (40) frente a la paga de un recluta (2 al mes), una vez medido el bot con T-024.

## 3. Soldados que no combaten

**Lo que pasa.** Las peleas solo ocurren mientras el soldado marcha con un ejército. De los 12 que no pelean:

- 5 vivieron diez años sin guerra de su bando.
- 2 tuvieron guerras de menos de 13 meses.
- 5 pasaron entre 2 y 7 años de guerra en guarnición. El soldado solo se une a un ejército que sale de su plaza o a una leva nueva a menos de 25 celdas (`radio_leva_celdas`). Si su bando pelea lejos, se queda de guardia.

No he encontrado ningún camino del núcleo por el que la guarnición del jugador participe en el asedio de su plaza. Está por confirmar en juego.

El soldado cobra 720 sueldos en diez años sin gastar nada.

**Conclusión.** Es sobre todo el mundo (paz) y una regla de llamada a filas muy local, con el asedio de tu plaza sin conectar. El bot tampoco pide traslado, ni deserta, ni cambia de bando.

**Propuestas:**
- **P7.** Si tu bando está en guerra y tú en guarnición, **ofrecer traslado al frente** (o llamarte a filas a cualquier distancia tras N meses).
- **P8.** Conectar **la defensa de tu plaza** cuando la asedian (pelear en el muro).
- **P9.** Algo en qué gastar la paga del soldado (equipo de M8, comprar el licenciamiento, mandar dinero al pueblo).

## 4. Supervivencia del 100 %

Por D-032 el jugador nunca muere. En batalla cae, lo capturan y pierde lo que lleva. Las heridas y enfermedades «siguen su curso» (`Salud.Morir` devuelve `false` para el jugador), y la mortalidad anual lo excluye (`EsJugador`). La métrica es una tautología. Lo que sí mide riesgo son las caídas: 2 de 31 peleas en el soldado y 2 por perfil en mercader y reserva. Los mercaderes evitan casi todo, porque el bot siempre sigue, paga o huye.

**Propuesta P10.** Cambiar la métrica por caídas, capturas, heridas permanentes y dinero perdido al caer (va en T-024). Si quieres que la muerte del protagonista exista, es una decisión de diseño aparte (revisar D-032).

## Qué decidir antes de M9-E3

1. **P1 + P2** (mayordomo y tropa que se cansa): son las que más cambian el resultado del pueblo, y M9-E3 se apoya en pueblos que sobrevivan.
2. **P4 + P5** (aviso de nómina y salida de la ruina).
3. **P7 + P8** (soldado al frente y defensa de la plaza).
4. Que T-024 (M7 v2) mida con estos perfiles mejores antes de tocar números.

Ninguna toca parámetros todavía. Cada una es un cambio de sistema que se puede medir con M7 antes y después.

## Después de los arreglos (D-163, 16-dic)

[PR 100](https://github.com/HerrKlicova/mundo-vivo/pull/100). Son 20 semillas × 5 perfiles, 10 años. Las dos pasadas dan el mismo resultado.

| | Antes (D-161) | Ahora |
|---|---|---|
| Pueblos de fundador con gente | 0/20 | 20/20 (14 aldeas; unas 52 personas: 3 colonos, 1 niño, 48 vecinos) |
| Pueblos de acogida con adultos | 11/20 | 20/20 (16 aldeas; 11 colonos, 3 niños, 46 vecinos) |
| Mixtos arruinados | 20/20 | 1/20 (dinero medio 174) |
| Soldados que nunca pelean | 12/20 | 5/20 (las 5 semillas sin guerra de su bando) |

**Qué se arregló en el bot.** Contesta todas las visitas. El mixto ficha solo con capital, y el arruinado se alista. El constructor pide los materiales que esperan sus obras y sigue haciendo casas. Antes, el taller y la casa se quedaban diez años sin herramientas ni tablones.

**Qué se arregló en el juego.**
- **P7.** «Pedir el frente».
- **P8.** Vives los asaltos a plazas con tu ejército o de guardia.
- **P4.** Aviso de nómina.
- **P2.** La tropa de castigo se cansa.
- **P3.** Llegan familias al campamento.

La causa de P3 es una pescadilla que se muerde la cola. Los vecinos solo llegaban a una aldea, y la aldea pide 12 personas. Sin acoger, el pueblo no pasaba de campamento. Los partos funcionan: una pareja joven tiene un hijo cada tres o cuatro años (`prob_hijo` 0,3).

**Pendiente de decidir.** Con los ritmos de llegada a la aldea de antes, un pueblo llega a unos 48 vecinos en diez años; puede ser mucho. P5, P6 y P9 no se tocaron.
