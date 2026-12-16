const $=id=>document.getElementById(id)
function elegir(id,fn,ini=0){
 const bs=[...$(id).querySelectorAll('button')]
 bs.forEach((b,i)=>b.onclick=()=>{bs.forEach(x=>x.setAttribute('aria-pressed',x===b));fn(i)})
 bs[ini].click()
}
elegir('puertas',i=>$('relato').textContent=[
 'El trigo vuelve a molerse. La cuenta se rompe y con ella se pierde el testimonio. El molinero te ofrece harina y una cama cada invierno.',
 'Iria consume la huella con un rito de investigación. El último eje lleva el sello de la casa que hoy te vende el agua. Conservas la prueba del fraude, pero el molino tendrá que esperar a las lluvias.',
 'La casa mercante paga el sueldo atrasado de tu compañía. Al volver al valle encuentras una aduana nueva. El contrato que firmaste incluía el derecho a decidir cuándo abrir el cauce.'
][i])
elegir('deuda',i=>$('saldo').textContent=[
 'Gastas una vetalita refinada y cargas seis. Dos ayudantes te acompañan. Tras el coro quedan dos cargas y la enfermería cancela su pedido de amuletos. La boticaria sabe quién lo ordenó.',
 'El filón tiene cuatro unidades. Sacas cuatro, gastas las cuatro y pasas de cero a cuatro marcas. Empiezas a toser. El pulso arruina el bancal de la explotación. Dos ayudantes cruzan contigo sin sufrir exposición.',
 'Conservas el mineral y evitas la exposición. El grupo gasta una noche de víveres en la loma. La caravana con la que ibas a comerciar sigue su ruta.'
][i])
function botones(id,items){$(id).innerHTML=items.map(x=>'<button>'+x+'</button>').join('')}
const artes=[...new Set(libro.map(f=>f.arte))]
botones('artes',artes)
function mostrar(f){
 const cierre=f.tipo==='Cierre'
 const otros=libro.filter(x=>cierre?x.tipo!=='Cierre'&&f.admite.split('/').includes(x.huella):x.admite.split('/').includes(f.huella))
 const unidades={marcha:'%',frenar:'%',merma:'%',ahorro:'%',cubrir:'%',ocultar:'%',alcance:' m',paso:' m',revelar:' m',empujar:' m',moral:' de moral',dano:' de daño'}
 $('ficha').innerHTML='<small>'+f.tipo+' · '+f.signo+'</small><h3>'+f.nombre+'</h3><p>'+f.efecto+'.</p><div class="linea">'+(10*f.cargas)+' de maná · '+f.ticks/10+' s de trazo · '+f.radio_m+' m de radio'+(unidades[f.op]?' · '+f.valor+unidades[f.op]:'')+'</div><p><b>Al mando</b> · '+f.grupo+'.<br><b>Defensa</b> · '+f.defensa+'</p><small>'+(cierre?'Consume '+f.admite.split('/').join(', ')+' · ejemplos':'Deja '+f.huella+' · cierres posibles')+'</small><div class="choices" id="enlaces"></div>'
 const lista=cierre?otros.filter(x=>x.tipo==='Dominio'):otros
 botones('enlaces',lista.map(x=>x.nombre))
 Array.from($('enlaces').children).forEach((b,i)=>b.onclick=()=>{const destino=lista[i];$('artes').children[artes.indexOf(destino.arte)].click();$('indice').children[Number(destino.id[2])-1].click();$('ficha').scrollIntoView({block:'nearest'})})
}
elegir('artes',i=>{const grupo=libro.filter(x=>x.arte===artes[i]);botones('indice',grupo.map(x=>x.nombre));elegir('indice',j=>mostrar(grupo[j]),1)},1)
const pueblos=[
 ['Hald','del dintel','Se fija a una puerta. El anillo resiste un barrido si la puerta sigue cerrada.'],
 ['Marenza','de la lonja','Se fija a una caja sellada. El portador puede entregarla, pero abrir la caja disipa el velo.'],
 ['Ysmar','de la estela','Sigue a la sección a paso de marcha. Se pierde al correr.'],
 ['Kharuun','de los cascos','Se despliega en la última parada de la cabalgada. Solo en suelo abierto.'],
 ['Teodra','del silencio','Se ata a un manantial. Revela otra extracción dentro del velo y señala al guardián.'],
 ['Brennoc','de los juncos','Oculta las pisadas en barro. En suelo seco necesita un odre.'],
 ['Corvane','del lindero','Une dos árboles cercanos. Si se pierde uno, cae el velo.'],
 ['Aunari','del aljibe','Se guarda hasta abrir la cisterna. Requiere una medida de agua.']]
$('culturas').innerHTML=pueblos.map(([p,n,t])=>'<p><b>'+p+'</b> · Niebla '+n+'. '+t+'</p>').join('')
$('pueblo').innerHTML=pueblos.map(([p])=>'<option>'+p+'</option>').join('')
function variante(){
 const s=Number($('seed').value),c=$('pueblo').selectedIndex,h=$('hecho').selectedIndex
 if(!$('seed').value||!Number.isInteger(s)||s<0||s>2147483647){$('variante').textContent='Escribe un entero entre 0 y 2147483647.';return}
 const [p,n,t]=pueblos[c]
 const k=((Math.imul(s,1664525)+1013904223+97*c+31*h)>>>0)%3
 const [r,d,a]=[[6,40,10],[4,60,10],[5,40,7]][k]
 $('variante').innerHTML='<h3>Niebla '+n+['',' · de aguas altas',' · errante'][h]+'</h3>'+t+'<p>'+['La enseña el gremio local.','La transmite quien salvó el registro de la crecida.','Solo la conserva una familia desplazada.'][h]+'</p><b>'+r+' m de radio · '+d/10+' s de velo · '+a/10+' s de trazo</b><br>20 de maná · −45 % de visión · '+p
}
for(const id of ['seed','pueblo','hecho'])$(id).oninput=variante
$('otra').onclick=()=>{$('seed').value=(Number($('seed').value)+1)&2147483647;variante()}
variante()
let fase=0
function batalla(accion){
 const cantidad=[10,48,85][fase], disponibles=[10,48,0][fase]
 const n=Math.min(60,disponibles)
 const lanzado=accion==='lanzar'&&n>0
 $('invocar').disabled=!n||lanzado
 $('guardar').disabled=lanzado
 $('recuento').innerHTML='<b>'+cantidad+' caídos · '+(lanzado?n+' reanimados':n+' al alcance')+'</b><p>'+(lanzado?'Maná restante 30/40. Durante 90 s tu máximo baja de 100 a 40. La vetalita tampoco permite superar ese límite.':'Maná 100/100. El ritual cuesta 70 y admite hasta 60 cuerpos de un solo sector.')+'</p>'
 $('resultado').textContent=lanzado?['Diez reanimados cubren a los heridos. Tu rival ya sabe dónde estás y no podrás repetir el ritual durante el próximo choque.','Cuarenta y ocho reanimados mantienen el paso mientras se retira tu compañía. Has ganado tiempo, pero te falta maná para un segundo gran conjuro.'][fase]:accion==='guardar'?['Reservas todo tu poder. El rival sigue avanzando hacia el vado.','Conservas el maná y el secreto. Si cede la línea perderás el alcance sobre los caídos.','Conservas la reserva para otra zona. Recuperar la orilla permitiría volver a apuntar aquí.'][fase]:['Puedes salvar a un grupo pequeño ahora o guardar el ritual.','Aún controlas la orilla. Tienes una oportunidad para cubrir la retirada.','Los cuerpos han quedado fuera de alcance. Esperar también cuesta.'][fase]
}
elegir('momento',i=>{fase=i;batalla()})
$('invocar').onclick=()=>batalla('lanzar')
$('guardar').onclick=()=>batalla('guardar')
elegir('pasado',i=>$('tratado').innerHTML=[
 '<b>Año 300 · Academia abierta</b><p>El reino conservó su archivo. Te piden dominar geomancia y conseguir el aval de una maestra. Un aprendiz puede mostrarte dónde está la biblioteca.</p>',
 '<b>Año 117 · El desastre</b><p>Un archimago destruye la capital. En el 119 una alianza lo derrota. Los supervivientes presionan a sus gobernantes. En el 123 tres reinos prohíben enseñar técnicas capaces de destruir ciudades y confiscan los tratados.</p><b>Año 300 · Una pista en el registro</b><p>La cátedra ha desaparecido. Un inventario de confiscaciones identifica el último archivo sellado. Puedes pedir una excepción, salir de los reinos firmantes o investigar la técnica por tu cuenta bajo riesgo de sanción.</p>',
 '<b>Año 123 · El mismo pacto, otro destino</b><p>Una copista cruza la frontera antes de la confiscación. Enseña la fórmula a dos discípulos. Uno funda una orden que selecciona a sus miembros en secreto.</p><b>Año 300 · La pista del exilio</b><p>Un descendiente conserva una carta con el emblema de la orden. Puedes buscar a sus maestros, protegerlos o denunciarlos. La prohibición sigue vigente al regresar.</p>'
][i],1)
let ramaElegida=0,runaElegida=0
function combinar(){
 const base=[50,30,30][ramaElegida],coste=[30,15,25][ramaElegida]+[0,10,5][runaElegida]
 const efecto=[base+' de daño directo', '3 proyectiles de '+Math.floor(base/3)+' de daño cada uno', (base-10)+' de daño al impactar y 10 más si permanece en el fuego'][runaElegida]
 $('formula').innerHTML='<b>Bola de fuego · '+coste+' de maná</b><p>'+efecto+'. '+['Concentras más daño en el impacto.','Gastas menos maná por lanzamiento.','El impacto afecta a un radio de tres metros.'][ramaElegida]+'</p>Sin mejoras gastarías 20 de maná para causar 30 de daño a un objetivo.'
}
elegir('rama',i=>{ramaElegida=i;combinar()})
elegir('runa',i=>{runaElegida=i;combinar()})
