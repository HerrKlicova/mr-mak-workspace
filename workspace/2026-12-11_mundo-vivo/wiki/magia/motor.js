// Prototype only. Integer arithmetic and stable identifiers, with no clock or global random stream.
const {catalogo, rangos, runas, tecnicas, artefactos, leyes}=fichas
const porId=Object.fromEntries(catalogo.map(f=>[f.id,f]))
const raices=catalogo.filter(f=>f.rama==='Raíz')
const permite=(lista,id)=>lista.split('/').includes(id)
const idEscuela=f=>raices.find(x=>x.disciplina===f.disciplina).id.slice(1,3)
function suerte(seed,key,n){
 let x=(Number(seed)^2166136261)>>>0
 for(const c of key)x=Math.imul(x^c.charCodeAt(0),16777619)>>>0
 x=Math.imul(x^(x>>>16),2246822507)>>>0
 return ((x^(x>>>13))>>>0)%n
}
const compone=f=>f.id.startsWith('d')&&+f.rango<=5&&+f.mana>0&&f.op!=='animar'
const cruces=f=>tecnicas.filter(t=>permite(t.admite,f.op)&&porId[t.raiz].disciplina!==f.disciplina&&!(f.op==='moral'&&+f.valor<0))
function compatibles(f){
 return runas.filter(r=>r.id!=='poso'||+f.valor>=20).filter(r=>r.admite==='general'||permite(r.admite,f.op)||
 (r.admite==='duracion'&&+f.duracion_t>0)||
 (r.admite==='campo'&&['dano','frenar','atraer','empujar'].includes(f.op)))
}
const leyOrden=['ordinaria','vigilada','licencia','catástrofe']
function formas(f){
 return ['original',...(['dano','frenar','curar'].includes(f.op)?['abanico','sello','pulso']:[])]
}
function crear(base,sec='',ids=[],acento=0,forma='original'){
 const f=porId[base]
 if(!f||!compone(f)||![0,1,2,3].includes(acento))throw Error('Base o tradición inválida')
 if(!formas(f).includes(forma))throw Error('Forma incompatible')
 const t=sec?cruces(f).find(y=>y.raiz===sec):null
 if(sec&&!t)throw Error('Las técnicas no comparten un blanco compatible')
 if(ids.length>2||new Set(ids).size!==ids.length)throw Error('Hasta dos runas distintas')
 const piezas=[...ids].sort().map(id=>compatibles(f).find(x=>x.id===id))
 if(piezas.includes(undefined))throw Error('Runa incompatible')
 const tag=k=>piezas.some(z=>z.regla===k)
 if(tag('split')&&tag('bounce')||tag('fast')&&tag('cheap'))throw Error('Estas dos runas se excluyen')
 let v=+f.valor, coste=+f.mana+(t?15:0)+[0,5,-5,0][acento], ticks=+f.trazo_t+(t?3:0)+[0,-2,3,1][acento]
 let dur=+f.duracion_t
 for(const r of piezas){coste+=+r.mana;ticks+=+r.ticks}
 if(tag('dot')&&+f.valor<20)throw Error('Persistencia requiere al menos 20 de daño base')
 if(tag('anchor')&&['abanico','pulso'].includes(forma))throw Error('Ancla y una forma móvil se excluyen')
 if(forma==='abanico'){coste+=10;ticks+=3;v=Math.trunc(v*0.6)}
 if(forma==='sello'){coste+=5;ticks+=5}
 if(forma==='pulso'){coste+=15;ticks+=4;v=Math.trunc(v*0.7)}
 if(coste>100)throw Error('Supera el presupuesto de 100 de maná')
 if(tag('power'))v=Math.floor(v*12/10)
 if(tag('duration'))dur=Math.floor(dur*5/4)
 const dot=tag('dot')?Math.min(10,Math.floor(v/2)):0
 v-=dot
 if(tag('split')&&forma!=='original'||tag('bounce')&&forma!=='original')throw Error('Elige el trazo original para dividir o rebotar')
 const valores=tag('split')?Array(3).fill(Math.floor(v/3)):tag('bounce')?[v-Math.floor(v/3),Math.floor(v/3)]:[v]
 const nivel=Math.max(+f.rango,ids.length===2?6:sec?4:3)
 const ley=leyOrden[Math.max(leyOrden.indexOf(f.ley),t?leyOrden.indexOf(porId[t.raiz].ley):0)]
 return {version:1,forma,clave:[base,sec||'-',forma,acento,...piezas.map(x=>x.id)].join('.'),base,sec,runas:piezas.map(x=>x.id),acento,nivel,ley,
  mana:Math.max(5,coste),ticks:Math.max(3,ticks),duracion:dur,op:f.op,valores,diferido:dot,
  adicional:t?{op:t.op,valor:+t.valor,efecto:t.efecto}:null,
  insumos:[f.insumo,t?.insumo].filter(x=>x&&x!=='-'),
  demora:tag('delay')?20:0,alcance:12+(acento===3?2:0)+(tag('anchor')?2:0),
  excluyeAliados:tag('ally'),reintegro:tag('refund')?5:0,testimonio:tag('audit'),
  dias:1+ +f.rango+(sec?2:0)+ids.length,materiales:1+ids.length+(sec?1:0)}
}
function inventar(seed,base){
 const f=porId[base],elige=(a,k)=>a[suerte(seed,base+k,a.length)]
 const sec=cruces(f),rs=compatibles(f)
 return crear(base,sec.length?elige(sec,'partner').raiz:'',[elige(rs,'rune').id],1+suerte(seed,base+'accent',3))
}
function pago({mana=100,max=100,coste=20,cargas=0,cuerpos=0,limite=0,vida=100,sangre=0,cancelar=false}={}){
 const reserva=Math.max(0,Math.ceil((coste-mana)/10))
 const causa=limite&&cuerpos<=0?'Sin cuerpos':vida<=sangre?'Falta vitalidad':coste>max||reserva>cargas?'Falta maná':cancelar?'Interrumpido':'Resuelto'
 if(causa!=='Resuelto')return {causa,mana,max,cargas,cuerpos,vida,alzados:0}
 const alzados=Math.min(limite,cuerpos)
 const techo=limite===60?40:max
 return {causa,mana:Math.min(techo,Math.max(0,mana-coste)),max:techo,cargas:cargas-reserva,cuerpos:cuerpos-alzados,vida:vida-sangre,alzados}
}
function permisoReceta(formula,local){
 const restringida=permite(local.restringe,idEscuela(porId[formula.base]))||formula.sec&&permite(local.restringe,idEscuela(porId[formula.sec]))
 return restringida||formula.ley==='licencia'?'Licencia local':formula.ley==='vigilada'?'Enseñanza vigilada':'Enseñanza abierta'
}
function historia(seed,base,modo='semilla'){
 const azar=(k,n)=>suerte(seed,k,n)
 const sede=azar('casa',8),vecino=(sede+1+azar('otro',7))%8
 const local=leyes[sede],destino=leyes[vecino]
 const nombre=raices.find(r=>r.disciplina===porId[base].disciplina).disciplina
 const formula=inventar(seed,base)
 const fundador=['Iria','Sarel','Uro','Alda','Tarev','Ina','Oren','Maela'][azar('nombre',8)]
 const crisis=modo==='semilla'?azar('crisis',6)===0:modo!=='paz'
 const guerra=crisis||azar('guerra',3)===0
 const pacto=crisis&&(modo!=='semilla'||azar('votos',4)!==0)
 const fuga=pacto&&(modo==='exilio'||modo==='semilla'&&azar('fuga',2)===1)
 const perdida=pacto&&!fuga&&(modo==='perdida'||modo==='semilla'&&azar('perdida',3)===0)
 const fund=12+azar('fund',30),desc=fund+14+azar('desc',25),conf=110+azar('guerra_fecha',38)
 let eventos=[],anota=(y,s)=>eventos.push([y,s])
 anota(fund,foundText())
 function foundText(){return fundador+' funda una escuela de '+nombre.toLowerCase()+' en '+local.cultura+'. Su primer mecenas es el gremio de '+local.oficio.toLowerCase()+'.'}
 anota(desc,'Tras formar a dos discípulos, '+fundador+' registra la variante de '+porId[base].nombre+' que ves en el taller. La matriz cuesta '+formula.materiales+' de cobre y el ensayo dura '+formula.dias+' días.')
 anota(desc+24,'Una discípula hereda la cátedra y conserva una copia del invento. La familia recibe el edificio.')
 if(guerra)anota(conf,'Estalla una guerra por el control de una explotación. La escuela traslada el archivo a la capital.')
 else anota(conf,'Un tratado de comercio abre intercambios con '+destino.cultura+'. Los copistas viajan con las caravanas.')
 if(crisis){
  anota(conf+7,'Un geomante formado en la región fuerza una falla bajo la capital. La evacuación fracasa y la ciudad queda en ruinas.')
  anota(conf+9,'Los aliados derrotan al geomante. Los supervivientes identifican dos archivos que enseñaban la técnica.')
  anota(conf+13,pacto?'Tres reinos firman el pacto y retiran la enseñanza de técnicas de destrucción urbana. Las fórmulas menores quedan a salvo.':'Los reinos rechazan el pacto. Unos exigen licencias y otros vuelven a abrir las aulas.')
  if(pacto)anota(conf+14,fuga?'Una copista salva el tratado de la falla y se refugia en '+destino.cultura+'.':perdida?'El último maestro muere sin sucesor. Ambas copias se destruyen. Solo queda el título en el censo.':'El último tratado de la falla se guarda en un archivo bajo tres sellos.')
 }
 anota(210,fuga?'Los exiliados fundan una orden fuera del pacto y preservan la técnica de la falla.':'Un nuevo consejo renueva el registro de los maestros y la enseñanza de oficios.')
 const acceso=perdida?'Redescubrirla mediante investigación':fuga?'Buscar a los exiliados en '+destino.cultura:pacto?'Solicitar acceso al archivo sellado':'Buscar una cátedra de geomancia avanzada'
 anota(300,'Tu llegada. '+acceso+' para estudiar La ciudad partida. '+(pacto?'Ejecutarla aquí rompería el pacto.':'Se aplica la ley local.'))
 return {seed,base,sede,vecino,formula,local,destino,crisis,guerra,pacto,fuga,perdida,acceso,autor:fundador,
 permiso:permisoReceta(formula,local),eventos}
}
// Separate the existence of knowledge from its legal availability.
function legado(receta,politica,incidente,leyLocal){
 const tienda=politica==='publica',clase=politica==='aprendiz'
 const licencia=leyLocal==='Licencia local'
 const retirada=incidente==='confiscacion'
 const alumnos=tienda?2:clase?1:0
 const libros=tienda?2:1
 let sede=retirada?0:1,fuera=libros-1,aprendices=alumnos
 if(incidente==='incendio'){sede=0;aprendices=clase?0:Math.min(alumnos,1)}
 if(incidente==='exilio'){fuera+=sede;sede=0}
 const conocidas=sede+fuera+aprendices
 const estado=!conocidas?(retirada?'Bajo custodia':'Perdida'):sede?'Archivo local':fuera?'Copia fuera del reino':'Transmisión oral'
 const leccion=!conocidas?(retirada?'Solicita acceso al depósito judicial.':'Solo queda el título. Debes redescubrirla.'):aprendices?(retirada||incidente==='exilio'?'Busca a los discípulos en el exilio.':licencia?'Un maestro la conserva. Necesitas licencia para la lección.':'Hay un maestro que puede enseñarla.'):sede?'Reconstruye la técnica con el cuaderno local.':'Localiza la copia que cruzó la frontera.'
 return {clave:receta.clave,estado,leccion,sede,fuera,aprendices,custodia:Number(retirada)}
}
function resolverHuella(t0,autor,acepta,intentos){
 const fin=t0+60
 return intentos.filter(x=>x.inicio>=t0&&x.inicio+x.ticks<fin&&x.ticks>0&&
  (x.actor===autor||x.inicio>=t0+20)&&!x.cancelado&&x.visible&&acepta.includes(x.id))
  .sort((a,b)=>(a.inicio+a.ticks)-(b.inicio+b.ticks)||a.actor-b.actor||a.orden-b.orden)[0]?.actor??null
}
function bajas(grupo){
 return grupo.filter(x=>x.muerto&&!x.gastado&&!x.alzado&&!x.reservado).length
}
