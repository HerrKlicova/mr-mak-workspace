// Copia local para abrir sin servidor. Fuente editable en hechizos.csv.
const filas=`id,arte,huella,defensa,signo,tipo,nombre,efecto,op,valor,grupo,cargas,ticks,radio_m,duracion_t,admite
m11,Ascua,calor,Apaga con agua o separa la carga.,Tres dientes de brasa,Gesto,Pabilo,Prende un foco y delata a quien lo lleva,iluminar,1,Faro para una sección,1,4,1,20,-
m12,Ascua,calor,Apaga con agua o separa la carga.,Tres dientes de brasa,Dominio,Lengua de horno,Barre el frente con una llamarada breve,dano,18,Desgasta la primera fila,2,10,5,50,-
m13,Ascua,calor,Apaga con agua o separa la carga.,Tres dientes de brasa,Oficio,Pan de invierno,Calienta el horno con la última brasa y ahorra combustible,ahorro,20,Reduce consumo en el rancho,1,30,3,600,-
m14,Ascua,calor,Apaga con agua o separa la carga.,Tres dientes de brasa,Coro,Sol de escoria,Levanta un arco de fuego sobre suelo marcado,dano,36,Cierra un paso con calor,4,40,12,100,-
m15,Ascua,calor,Apaga con agua o separa la carga.,Tres dientes de brasa,Cierre,Ceniza blanca,Apaga el calor y deja una pantalla opaca,ocultar,35,Cubre la retirada,0,5,4,30,calor/agua/luz
m21,Marea,agua,Busca altura o drena la marca.,Dos ondas entrelazadas,Gesto,Aguja de sal,Lanza hielo que entumece al primer rival,frenar,20,Retrasa la vanguardia,1,4,1,20,-
m22,Marea,agua,Busca altura o drena la marca.,Dos ondas entrelazadas,Dominio,Boca de niebla,Alza vaho que ciega a ambos lados,ocultar,45,Reduce visión del sector,2,10,5,50,-
m23,Marea,agua,Busca altura o drena la marca.,Dos ondas entrelazadas,Oficio,Sed del aljibe,Recoge condensación y reduce la merma de agua,ahorro,20,Conserva las reservas,1,30,3,600,-
m24,Marea,agua,Busca altura o drena la marca.,Dos ondas entrelazadas,Coro,La presa de un latido,Sostiene una crecida en un paso preparado,bloquear,1,Suspende la corriente del vado,4,40,12,100,-
m25,Marea,agua,Busca altura o drena la marca.,Dos ondas entrelazadas,Cierre,Desagüe,Suelta la presión hacia una salida señalada,empujar,3,Desplaza el centro del grupo,0,5,4,30,agua/presión
m31,Peso,presión,Abandona el círculo antes de que cierre.,Piedras en órbita baja,Gesto,Nudillo,Un golpe de aire aparta a un perseguidor,empujar,2,Abre hueco en la primera línea,1,4,1,20,-
m32,Peso,presión,Abandona el círculo antes de que cierre.,Piedras en órbita baja,Dominio,Yunque,Clava las sombras al suelo y frena la carrera,frenar,50,Rompe el ritmo de la carga,2,10,5,50,-
m33,Peso,presión,Abandona el círculo antes de que cierre.,Piedras en órbita baja,Oficio,Espalda de mula,Aligera un carro sin ampliar su capacidad,marcha,15,Acelera el tren de bagajes,1,30,3,600,-
m34,Peso,presión,Abandona el círculo antes de que cierre.,Piedras en órbita baja,Coro,Bóveda de Hald,Dobla la caída de escombros sobre un patio,cubrir,40,Ampara una formación quieta,4,40,12,100,-
m35,Peso,presión,Abandona el círculo antes de que cierre.,Piedras en órbita baja,Cierre,Contrapeso,Vuelve la presión hacia el suelo y fija los pies,anclar,1,Evita un desplazamiento,0,5,4,30,presión/viento/agua
m41,Aliento,viento,Rompe la línea con un obstáculo sólido.,Espiral de cintas,Gesto,Silbo,Envía una orden que atraviesa el barullo,alcance,20,Amplía el radio de mando,1,4,1,20,-
m42,Aliento,viento,Rompe la línea con un obstáculo sólido.,Espiral de cintas,Dominio,Costado de vendaval,Empuja de lado a quienes cruzan el abanico,empujar,3,Desvía la marcha de una sección,2,10,5,50,-
m43,Aliento,viento,Rompe la línea con un obstáculo sólido.,Espiral de cintas,Oficio,Vela de secano,Un viento bajo acompaña la caravana,marcha,12,Agiliza una columna,1,30,3,600,-
m44,Aliento,viento,Rompe la línea con un obstáculo sólido.,Espiral de cintas,Coro,Campana muda,Vacía de sonido una plaza y corta el canto coral,silencio,1,Suspende órdenes vocales y coros nuevos,4,40,12,100,-
m45,Aliento,viento,Rompe la línea con un obstáculo sólido.,Espiral de cintas,Cierre,Soplo de vuelta,Abre un claro en cualquier niebla o humo,disipar,1,Limpia el sector,0,5,4,30,viento/agua/calor
m51,Savia,vida,Corta el vínculo saliendo de su radio.,Nervadura de hoja,Gesto,Punto de lino,Estabiliza una herida abierta sin recuperar tejido,estabilizar,1,Detiene una baja pendiente,1,4,1,20,-
m52,Savia,vida,Corta el vínculo saliendo de su radio.,Nervadura de hoja,Dominio,Manos de raíz,Traba los tobillos en tierra viva,frenar,40,Demora el avance,2,10,5,50,-
m53,Savia,vida,Corta el vínculo saliendo de su radio.,Nervadura de hoja,Oficio,Injerto,Salva parte de la siembra dañada con semilla real,merma,25,Reduce pérdidas en huertos,1,30,3,600,-
m54,Savia,vida,Corta el vínculo saliendo de su radio.,Nervadura de hoja,Coro,El ciervo de juncos,Traza una senda segura sobre barro conocido,marcha,30,Guía al grupo por terreno difícil,4,40,12,100,-
m55,Savia,vida,Corta el vínculo saliendo de su radio.,Nervadura de hoja,Cierre,Segunda piel,Convierte la huella en una costra protectora,cubrir,20,Amortigua el próximo impacto,0,5,4,30,vida/presión
m61,Espejo,luz,Acércate y comprueba la silueta por contacto.,Rombo partido,Gesto,Ojo prestado,Mira desde tu última marca visible,revelar,6,Explora alrededor de la señal,1,4,1,20,-
m62,Espejo,luz,Acércate y comprueba la silueta por contacto.,Rombo partido,Dominio,Gemelo de polvo,Proyecta un doble que imita tu última carrera,senuelo,1,Sugiere una columna falsa,2,10,5,50,-
m63,Espejo,luz,Acércate y comprueba la silueta por contacto.,Rombo partido,Oficio,Vidrio de escribano,Revela la firma de un objeto alterado,leer,1,Verifica sellos de suministros,1,30,3,600,-
m64,Espejo,luz,Acércate y comprueba la silueta por contacto.,Rombo partido,Coro,La calle ausente,Oculta la entrada a un callejón mientras nadie lo cruce,ocultar,65,Vela una reserva inmóvil,4,40,12,100,-
m65,Espejo,luz,Acércate y comprueba la silueta por contacto.,Rombo partido,Cierre,Mediodía,Quema una ilusión y muestra quién la firmó,disipar,1,Desmiente un contacto falso,0,5,4,30,luz/memoria
m71,Luto,memoria,Borra el rastro con un cierre antes de la lectura.,Hilos verticales,Gesto,Última pisada,Repite la dirección del último paso registrado,leer,1,Descubre rumbo de una columna,1,4,1,20,-
m72,Luto,memoria,Borra el rastro con un cierre antes de la lectura.,Hilos verticales,Dominio,Coro de ausentes,Devuelve los gritos guardados en el terreno,moral,-12,Desordena al grupo que los reconoce,2,10,5,50,-
m73,Luto,memoria,Borra el rastro con un cierre antes de la lectura.,Hilos verticales,Oficio,Acta de barro,Reconstruye el último intercambio presenciado por un sello,leer,1,Audita el reparto del convoy,1,30,3,600,-
m74,Luto,memoria,Borra el rastro con un cierre antes de la lectura.,Hilos verticales,Coro,Lista de los vivos,Las voces de compañeros presentes llaman a los dispersos,moral,20,Reagrupa a quienes aún oyen,4,40,12,100,-
m75,Luto,memoria,Borra el rastro con un cierre antes de la lectura.,Hilos verticales,Cierre,Duelo,Deja descansar la voz y devuelve calma,moral,8,Repara parte de la cohesión,0,5,4,30,memoria/vida
m81,Umbral,distancia,Ocupa el destino o corta la línea de visión.,Dos jambas de luz,Gesto,Paso de aguja,Salta a suelo visible y transitable sin cruzar muros,paso,3,Adelanta la orden de marcha,1,4,1,20,-
m82,Umbral,distancia,Ocupa el destino o corta la línea de visión.,Dos jambas de luz,Dominio,Puerta torcida,Desvía el primer cruce a un lado libre,empujar,2,Desvía la cabeza de columna,2,10,5,50,-
m83,Umbral,distancia,Ocupa el destino o corta la línea de visión.,Dos jambas de luz,Oficio,Cerrojo de huésped,Señala una entrada y avisa del primer cruce,alarma,1,Vigila el perímetro,1,30,3,600,-
m84,Umbral,distancia,Ocupa el destino o corta la línea de visión.,Dos jambas de luz,Coro,Camino doblado,Acorta la marcha entre dos hitos ya visitados,marcha,35,Acelera una reserva por ruta válida,4,40,12,100,-
m85,Umbral,distancia,Ocupa el destino o corta la línea de visión.,Dos jambas de luz,Cierre,Echar la llave,Cierra la huella y corta nuevos saltos,bloquear,1,Anula un atajo,0,5,4,30,distancia/luz`.split('\n').map(s=>s.split(','))
const campos=filas.shift()
const libro=filas.map(f=>Object.fromEntries(campos.map((k,i)=>[k,f[i]])))
