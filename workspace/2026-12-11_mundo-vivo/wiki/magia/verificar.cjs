// Run node verificar.cjs from the design folder. No network or Unity dependencies.
const assert=require('node:assert/strict')
const fs=require('node:fs')
const vm=require('node:vm')
const root=__dirname
const src=['fichas.js','motor.js'].map(x=>fs.readFileSync(root+'/'+x,'utf8')).join('\n')
vm.runInNewContext(src+'\n;('+function suite(){
 const unique=a=>new Set(a).size===a.length
 assert.equal(raices.length,22)
 assert.equal(catalogo.length,172)
 assert.equal(catalogo.filter(x=>x.id.startsWith('m')).length,40)
 assert(unique(catalogo.map(f=>f.id))&&unique(catalogo.map(f=>f.nombre)))
 for(const f of catalogo){
  if(f.requiere!=='-')for(const req of f.requiere.split('/')){
   assert(porId[req]&&porId[req].disciplina===f.disciplina&&+porId[req].rango<=+f.rango)
  }
  assert(f.mana>=0&&f.mana<=100&&f.trazo_t>=0&&f.duracion_t>=0)
  if(f.huella!=='-')assert(catalogo.some(c=>c.escala==='cierre'&&permite(c.insumo,f.huella)),f.id)
 }
 for(const r of raices)assert.equal(catalogo.filter(f=>f.disciplina===r.disciplina&&f.id.startsWith('d')).length,6)
 const bases=catalogo.filter(compone),used=new Set(),rused=new Set()
 let valid=0,invalid=0
 for(const f of bases){
  const rs=compatibles(f).map(x=>x.id)
  const sets=[[],...rs.map(r=>[r]),...rs.flatMap((r,i)=>rs.slice(i+1).map(s=>[r,s]))]
  for(const sec of ['',...cruces(f).map(x=>x.raiz)])for(const forma of formas(f))for(const ids of sets)for(let k=0;k<4;k++){
   let x
   try{x=crear(f.id,sec,ids,k,forma)}catch(err){assert(/excluyen|original|presupuesto/.test(err.message),err.message);invalid++;continue}
   assert(x.mana>=5&&x.mana<=100&&x.ticks>=3&&x.valores.every(Number.isFinite),JSON.stringify(x))
   assert.equal(x.clave,crear(f.id,sec,[...ids].reverse(),k,forma).clave)
   assert(x.insumos.includes(f.insumo)||f.insumo==='-')
   if(sec)used.add(sec)
   ids.forEach(r=>rused.add(r));valid++
  }
 }
 assert.equal(used.size,22);assert.equal(rused.size,12)
 assert.throws(()=>crear('d095'))
 assert.throws(()=>crear('d010','d010'))
 assert.throws(()=>crear('d010','',['eco','eco']))
 assert.equal(crear('d010','d020',['eco']).valores.join(','),'10,10,10')
 assert.equal(crear('d010','d020').valores[0],30)
 assert.equal(crear('d010').mana,20)
 assert.equal(pago({mana:20,coste:30}).causa,'Falta maná')
 assert.equal(pago({mana:20,coste:20}).mana,0)
 assert.equal(pago({mana:0,coste:14,cargas:2}).cargas,0)
 assert.equal(pago({sangre:15,vida:15}).causa,'Falta vitalidad')
 for(const n of [0,10,48,85]){
  const a=pago({coste:70,limite:60,cuerpos:n})
  assert.equal(a.mana,n?30:100);assert.equal(a.alzados,Math.min(n,60))
  assert.equal(a.cuerpos+a.alzados,n)
  if(n)assert.equal(pago({...a,cuerpos:60,coste:70,limite:60,cargas:6}).causa,'Falta maná')
  const b=pago({coste:70,limite:60,cuerpos:n,cancelar:true})
  assert.equal(b.cuerpos,n);assert.equal(b.mana,100)
 }
 let historias=0,cat=0,pactos=0
 for(let seed=0;seed<300;seed++)for(const f of bases){
  const h=historia(seed,f.id)
  assert.equal(JSON.stringify(h),JSON.stringify(historia(seed,f.id)))
  assert(!h.pacto||h.crisis);assert(!h.perdida||h.pacto&&!h.fuga)
  assert.notEqual(h.sede,h.vecino)
  assert.equal(h.eventos.at(-1)[0],300)
  for(let i=1;i<h.eventos.length;i++)assert(h.eventos[i-1][0]<h.eventos[i][0])
  historias++;cat+=+h.crisis;pactos+=+h.pacto
 }
 for(const modo of ['paz','exilio','archivo','perdida']){
  const h=historia(117,'d060',modo)
  assert.equal(h.pacto,modo!=='paz');assert.equal(h.fuga,modo==='exilio');assert.equal(h.perdida,modo==='perdida')
  assert.equal(h.formula.clave,historia(117,'d060').formula.clave)
 }
 for(const politica of ['publica','aprendiz','secreto'])for(const evento of ['incendio','normal','confiscacion','exilio']){
  const x=legado(crear('d010'),politica,evento,'Licencia local')
  assert.equal(x.estado==='Perdida',evento==='incendio'&&politica!=='publica')
  assert.equal(x.estado==='Bajo custodia',evento==='confiscacion'&&politica==='secreto')
 }
 assert.equal(crear('d010','d020',['eco','poso']).diferido,10)
 assert.throws(()=>crear('d014','d020',['corta','paz'],1,'pulso'))
 const a={inicio:28,ticks:5,actor:2,orden:0,visible:true,id:'m35'}
 const b={...a,inicio:30,actor:3,id:'m45'}
 const resolver=(xs,t=10)=>resolverHuella(t,1,['m35','m45'],xs)
 assert.equal(resolver([a,b]),3) // Ally cannot start at 28 if trace appeared at 10.
 assert.equal(resolver([{...a,actor:1},b]),1)
 assert.equal(resolver([{...a,inicio:30},b]),2)
 assert.equal(resolver([b,{...a,inicio:30}]),2)
 assert.equal(resolver([{...a,inicio:65}]),null)
 assert.equal(resolver([{...a,inicio:64}]),2)
 assert.equal(resolver([{...a,inicio:30,cancelado:true},{...b,visible:false}]),null)
 assert.equal(bajas([{muerto:true},{muerto:false},{muerto:true,gastado:true},{muerto:true,alzado:true},{muerto:true,reservado:true}]),1)
 console.log(JSON.stringify({bases:bases.length,valid,invalid,historias,cat,pactos,example:historia(117,'d060').formula.clave}))
}.toString()+')()', {assert,console})
