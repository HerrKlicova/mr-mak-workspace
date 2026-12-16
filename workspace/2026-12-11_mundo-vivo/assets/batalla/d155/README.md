# D-155 · Los soldados de la IA con los clips de T-008 y T-009

[Claude] 15-dic · integración en [PR 92](https://github.com/HerrKlicova/mundo-vivo/pull/92) (fusionado en `main`, 7f5bb7d) · decisión D-156.

Los once clips de Codex salen solos en las batallas. No hace falta F8 ni ninguna llamada forzada: cada soldado elige su gesto por lo que hace en el motor.

## Vídeo de la batalla

La batalla de prueba enfrenta a 136 soldados en el banco. Un grupo forma muro por orden, como lo haría el jugador.

- [De cerca, con Animator](soldados_ia_cerca.mp4). Dura 47 s a 15 fps.
- [Con solo 10 figuras con Animator](soldados_ia_lejos.mp4). El resto se pinta con la multitud horneada.

| Tiradores tensando y soltando | Muro de escudos |
| --- | --- |
| ![](s02_arqueros.jpg) | ![](s03_muro.jpg) |
| **Huida y fila de los de enfrente** | **Vítores del bando que gana** |
| ![](s06_huir.jpg) | ![](s08_fin.jpg) |

[Hoja de contactos, un fotograma cada 2 s](hoja_cerca.png).

## Lo observado

Viene de la prueba automática del ejecutable (`BancoBatalla.exe -mvPruebaSoldados`) y de mirar las capturas y el vídeo. Informes: [de cerca](soldados_batalla.md) y [de lejos](soldados_batalla_lejos.md).

| Gesto | Cuándo sale | Observado |
| --- | --- | --- |
| ArcoTensar, ArcoApuntar | El tirador formado y quieto, con un enemigo a tiro, antes de que acabe su recarga | 40 tiradores. Con la cadencia de 1,4 s el tensado va acelerado hasta ×1,6 y empieza adelantado en el clip |
| ArcoSoltar | En el fotograma del disparo del motor, desde el instante en que la mano suelta (4/30 s) | 1064 disparos, ninguno mal pintado y ninguno sin disparo. El 64 % llega con la cuerda tensa |
| BallestaRecargar | Tras cada tiro de una tropa con ballesta | 318 recargas para 318 disparos. Hoy ninguna tropa lleva ballesta, así que la prueba se la pone a los tiradores |
| FilaA, FilaB, FilaC | Formado y quieto, sin arco ni muro | 112 soldados esperando con 3 variantes y 88 poses distintas: no se mueven al unísono |
| MuroEntrar, MuroMantener | El grupo en formación de muro, con escudo y quieto | Lo alzan 24 de 24 y lo mantienen en 7389 muestras sin fallo. Tras encajar vuelven a mantenerlo |
| Huir | Mientras el soldado huye | Todas las muestras correctas, a su velocidad |
| Vitorear | Los de enfrente quietos cuando rompe un grupo cercano, y el vencedor al acabar | 47 soldados al acabar |

- En el cuerpo a cuerpo no aparece ningún gesto encima de los golpes; la prueba vio 62 golpes.
- De lejos, la multitud horneada pinta los once gestos.
- Al soltar la cuerda, la figura con Animator y la horneada cambian igual.

## Arreglado de paso

Cuando una flecha acertaba, el tirador lanzaba un tajo de cuerpo a cuerpo. Venía de antes de esta integración: el motor da un «golpe» del tirador al blanco. Ahora un golpe a más de 4 m solo anima a quien lo encaja.

## Coste

Medido en el banco con 1000 soldados por bando, 36 de ellos con Animator. Con `-mvBancoSinGestos` se mide sin los gestos:

| | Por fotograma | Motor y acciones |
| --- | --- | --- |
| Con gestos | 3,91 ms | 0,11 ms |
| Sin gestos | 3,89 ms | 0,07 ms |

Datos: [con gestos](coste_con_gestos.csv) · [sin gestos](coste_sin_gestos.csv).

## Sin probar o pendiente

- **Arco en la mano de la multitud.** Los soldados de la IA no llevan el arco ni la ballesta. Los de `HaldGestures` son demasiado pesados para tantos, así que de lejos y de cerca tiran con las manos vacías. Queda pedido a Codex.
- **Ballesta.** Ninguna tropa de `Datos/batalla` la lleva todavía; solo se ha visto con la que pone la prueba.
- **Vítores a mitad de batalla.** Esta batalla no los mostró, porque los grupos cercanos al que rompió seguían avanzando y quien avanza no se para a vitorear. Los del final sí se ven.
- **Partida del mapa.** No se ha mirado en una escaramuza de una partida, solo en el banco y en la prueba del Mundo. La prueba del Mundo dice que en su escaramuza hay 1 tirando.
