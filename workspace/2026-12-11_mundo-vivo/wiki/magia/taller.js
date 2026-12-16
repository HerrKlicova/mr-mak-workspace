const elem=(tag,s)=>{let n=document.createElement(tag);n.textContent=s;return n}
function opt(id,pairs,val){
 const s=$(id)
 s.replaceChildren(...pairs.map(([v,title])=>new Option(title,v)))
 if(pairs.some(x=>x[0]===val))s.value=val
}
function lista(id,rows){
 $(id).replaceChildren(...rows.map(([t,d])=>{let p=elem('p','');p.append(elem('b',t),' · '+d);return p}))
}
const texto={ahorro:'% de ahorro',alarma:'aviso',alcance:'m de mando',anclar:'anclaje',animar:'caídos como máximo',atraer:'m de atracción',bloquear:'bloqueo',copiar:'recetas',cubrir:'% de protección',curar:'de salud',dano:'de daño',disipar:'disipación',empujar:'m de empuje',estabilizar:'pacientes',estructura:'de daño estructural',evacuar:'plazas',extraer:'cargas',fractura:'falla',frenar:'% de ralentización',helada:'puerto',identificar:'identidades',iluminar:'luz',incendio:'depósitos',invocar:'invocación',leer:'lectura',marcha:'% de marcha',mensaje:'mensaje',merma:'% menos de merma',mermaExtra:'% más de merma',moral:'de moral',mover:'pieza',ocultar:'% de ocultación',paso:'m de recorrido',pausa:'objetivos o zonas',revelar:'m de detección',ruta:'ruta',senuelo:'señuelos',silencio:'silencio',tiempo:'% menos de tiempo'}
const nombreEsc=id=>porId['d'+id+'0'].disciplina
const mag=(v,op)=>v+' '+texto[op]
const nomRuna=id=>runas.find(r=>r.id===id).nombre
const coste=(f)=>f.mana+' de maná · '+(+f.trazo_t?f.trazo_t/10+' s de preparación':'preparación regional')+(+f.duracion_t?' · ventana de '+f.duracion_t/10+' s':'')
lista('niveles',rangos.map(r=>[r.rango+' · '+r.nombre+' · '+r.xp+' XP',r.prueba+'. '+r.permite+'.']))
lista('listaRunas',runas.map(r=>[r.nombre+' · '+r.rareza,r.efecto+'. '+r.mana+' de maná adicional. '+r.fuente+'.']))
lista('reliquias',artefactos.map(x=>[x.nombre+' · '+x.lugar,x.condicion+'. '+x.ventaja+'. '+x.limite+'. '+x.riesgo+'.']))
lista('jurisdiccion',leyes.map(x=>[x.cultura,x.doctrina+'. Licencia para '+x.restringe.split('/').map(nombreEsc).join(', ')+'. '+x.respuesta+'.']))
opt('disc',raices.map(f=>[f.id,f.disciplina]))
const normal=s=>s.normalize('NFD').replace(/[\u0300-\u036f]/g,'').trim().toLowerCase()
$('listado').replaceChildren(...catalogo.map(f=>new Option(f.nombre,f.nombre)))
function ver(f){
 $('disc').value=raices.find(r=>r.disciplina===f.disciplina).id
 let g=catalogo.filter(x=>x.disciplina===f.disciplina)
 let padres=f.requiere==='-'?'Una fuente de aprendizaje':f.requiere.split('/').map(x=>porId[x].nombre).join(' + ')
 $('nodos').replaceChildren(...g.map((x,j)=>{
  let b=elem('button',(j<6?x.rama:'Anexo')+' · '+x.nombre)
  b.setAttribute('aria-pressed',String(x.id===f.id));b.onclick=()=>ver(x)
  return b
 }))
 $('detalle').innerHTML='<small>'+f.disciplina+' · '+rangos[f.rango-1].nombre+' · '+f.escala+'</small><h3>'+f.nombre+'</h3><p>'+f.efecto+'.</p><p>'+mag(f.valor,f.op)+' · '+coste(f)+'</p><b>Necesitas</b> · '+padres+(f.insumo==='-'?'':' · '+f.insumo)+'<br><b>Respuesta</b> · '+f.defensa+'<br><b>Régimen base</b> · '+f.ley+(f.huella==='-'?' · Consume una huella':' · Deja '+f.huella)
 $('estudiar').disabled=!compone(f)
 $('estudiar').textContent=compone(f)?'Llevar al taller':'Técnica de fórmula fija'
 $('estudiar').onclick=()=>{setBase(f.id);location.hash='inventar'}
}
$('disc').onchange=()=>{ver(porId[$('disc').value]);$('busca').value='';$('coincidencias').textContent=''}
for(const [id,paso] of [['anterior',-1],['siguiente',1]])$(id).onclick=()=>{$('disc').selectedIndex=($('disc').selectedIndex+paso+22)%22;$('disc').onchange()}
$('busca').oninput=()=>{
 let s=normal($('busca').value),r=catalogo.filter(f=>normal(f.nombre).includes(s))
 $('coincidencias').textContent=s?r.length+' resultados. ':''
 if(!s)return
 if(r.length)ver(r.find(f=>normal(f.nombre)===s)||r[0])
 for(const f of r.slice(0,6)){let b=elem('button',f.nombre);b.onclick=()=>ver(f);$('coincidencias').append(b)}
}
ver(raices[0])
const modos={original:'Original',abanico:'Abanico',sello:'Sello',pulso:'Pulso'}
opt('base',catalogo.filter(compone).map(f=>[f.id,f.disciplina+' · '+f.nombre]))
let modelo,actual
const efectoRuna=id=>runas.find(x=>x.id===id).efecto
function resumenFormula(x){
 return porId[x.base].nombre+' · '+modos[x.forma]+(x.sec?' + '+porId[x.sec].disciplina:'')+' · '+(x.runas.map(nomRuna).join(' + ')||'Sin runas')
}
function calcular(){
 $('avisoReceta').textContent=''
 try{
  const x=crear($('base').value,$('sec').value,[$('r1').value,$('r2').value].filter(Boolean),$('acento').selectedIndex,$('forma').value)
  modelo=x
  const txt=porId[x.base]
  $('creacion').replaceChildren(elem('b',resumenFormula(x)),
   elem('p',txt.efecto+'. '+mag(x.valores.join(' + '),x.op)+(x.diferido?' y '+x.diferido+' de daño diferido en total':'')+'. '+(x.adicional?x.adicional.efecto+'. ':'')),
   elem('p',x.mana+' maná · '+x.ticks/10+' s de trazo · '+(x.forma==='pulso'?3:x.forma==='abanico'?6:x.alcance)+' m'+(x.duracion?' · '+x.duracion/10+' s de efecto':'')+'. '+x.runas.map(efectoRuna).join('. ')),
   elem('p','Rango mínimo de la base para investigar · '+rangos[x.nivel-1].nombre+'. '+x.dias+' días y '+x.materiales+' de cobre. Al lanzar necesitas '+(x.insumos.join(' + ')||'solo maná')+'. Régimen base · '+x.ley+'.'),
   elem('small','Firma de la fórmula · '+x.clave))
  $('grabar').disabled=false
 }catch(e){modelo=null;$('creacion').textContent=e.message;$('grabar').disabled=true}
 if(actual)recordar()
}
function setBase(id,x=null){
 $('base').value=id
 const f=porId[id]
 opt('forma',formas(f).map(v=>[v,modos[v]]),x?.forma)
 opt('sec',[['','Sin técnica añadida'],...cruces(f).map(t=>[t.raiz,porId[t.raiz].disciplina+' · '+t.nombre])],x?.sec)
 for(const [i,r] of ['r1','r2'].entries())opt(r,[['','Sin runa'],...compatibles(f).map(z=>[z.id,z.nombre])],x?.runas[i])
 $('acento').selectedIndex=x?.acento||0
 $('nombre').value=''
 calcular();simular()
}
$('base').onchange=()=>setBase($('base').value)
for(const id of ['forma','sec','r1','r2','acento'])$(id).onchange=calcular
$('quitar').onclick=()=>{$('r1').value=$('r2').value='';calcular()}
$('grabar').onclick=()=>{
 if(!modelo)return
 const doc={nombre:$('nombre').value.trim()||resumenFormula(modelo),...modelo}
 const a=document.createElement('a')
 a.href=URL.createObjectURL(new Blob([JSON.stringify(doc,null,2)],{type:'application/json'}))
 a.download='Vareth-'+modelo.clave+'.json';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),30000)
 $('avisoReceta').textContent='Receta exportada. Conserva el JSON para abrirla de nuevo.'
}
$('cargar').onchange=async e=>{
 const file=e.target.files[0];if(!file)return
 try{
  if(file.size>32768)throw Error()
  const x=JSON.parse(await file.text())
  if(x.version!==1||!Array.isArray(x.runas)||typeof x.nombre!=='string'||typeof x.base!=='string'||typeof x.sec!=='string'||!Object.hasOwn(porId,x.base))throw Error()
  const doc=crear(x.base,x.sec,x.runas,x.acento,x.forma)
  if(doc.clave!==x.clave)throw Error()
  setBase(doc.base,doc);$('nombre').value=x.nombre.slice(0,64)
  recordar();$('avisoReceta').textContent='Receta reconstruida. Los valores se recalculan con las reglas del taller.'
 }catch{$('avisoReceta').textContent='Archivo incompatible. Selecciona una receta de la edición 3.'}
 e.target.value=''
}
function simular(){
 const input=$('mundo'),seed=Number(input.value)
 if(input.value===''||!Number.isInteger(seed)||seed<0||seed>2147483647){$('cronica').textContent='Usa un número entero entre 0 y 2147483647.';$('adoptar').disabled=true;recordar();return}
 $('adoptar').disabled=false
 actual=historia(seed,$('base').value,$('modo').value)
 const x=actual
 recordar()
 $('cronica').replaceChildren(elem('b',x.local.cultura+' · '+x.permiso),elem('p',resumenFormula(x.formula)+' · '+x.formula.mana+' de maná'))
 for(const [y,s] of x.eventos){const p=elem('p','');p.append(elem('b','Año '+y+' · '),s);$('cronica').append(p)}
 if(x.formula.base==='d060'&&x.pacto)$('cronica').append(elem('p','Mano de cantera sigue disponible para mover piedras. El pacto solo restringe la técnica urbana.'))
}
$('mundo').oninput=simular;$('modo').onchange=simular
$('saltar').onclick=()=>{$('mundo').value=(Number($('mundo').value)+1)&2147483647;simular()}
$('adoptar').onclick=()=>{const x=actual;setBase(x.base,x.formula);$('nombre').value=porId[x.base].nombre+' de '+x.autor;recordar();location.hash='inventar'}
setBase('d010',crear('d010','d020',['eco']))
function recordar(){
 if(!modelo||$('adoptar').disabled){$('memoria').textContent='Elige una receta y semilla válidas.';return}
 const ley=permisoReceta(modelo,actual.local)
 const r=legado(modelo,$('politica').value,$('incidente').value,ley)
 $('memoria').replaceChildren(elem('b',($('nombre').value.trim()||resumenFormula(modelo))+' · '+r.estado),
 elem('p','En '+actual.local.cultura+' · '+ley+'. Tras la muerte del fundador quedan '+r.sede+' copias en la sede, '+r.fuera+' en el exterior, '+r.custodia+' bajo custodia y '+r.aprendices+' discípulos capaces de enseñar.'),
 elem('p',r.leccion+' La crónica conserva la firma '+r.clave+'.'))
}
for(const id of ['politica','incidente'])$(id).onchange=recordar
$('nombre').oninput=recordar
recordar()
