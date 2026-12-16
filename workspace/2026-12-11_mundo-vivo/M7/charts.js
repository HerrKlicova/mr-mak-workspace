const raw=DATASET, [columns,...rows]=raw.trim().split(/\r?\n/).map(x=>x.split(','));
const by=id=>document.getElementById(id), seeds=Array.from({length:20},(_,i)=>i+1);
const names=['Mercader','Soldado','Fundador','Mixto','Acogida','Reserva'];
const colors=['#27a58e','#d98439','#c15f67','#a47bde','#338ac1','#309987'];
const data=names.map(()=>({}));
for(const r of rows){
 const role=names.indexOf(r[1]=='Guerrero'?'Soldado':r[1]);
 (data[role][r[0]]??=[]).push(Object.fromEntries(columns.map((c,i)=>[c,+r[i]])));
}
const months=Array.from({length:121},(_,i)=>i),fmt=n=>n.toLocaleString('es-ES',{maximumFractionDigits:2});
function series(i,key,count=false){
 return months.map(m=>{
  let v=seeds.map(s=>data[i][s][m][key]).sort((a,b)=>a-b);
  return count?v.filter(x=>x>0).length:(v[9]+v[10])/2;
 });
}
function plot(id,title,ids,values,marker=null){
 let el=by(id),wide=el.clientWidth>500,w=wide?720:360,h=wide?200:195,left=44;
 const max=Math.max(1,...values.flat()),x=i=>left+i*(w-left-12)/120,y=n=>h-26-n*(h-42)/max;
 el.className='chart';
 let svg='<svg role="img" aria-label="'+title+'" viewBox="0 0 '+w+' '+h+'">';
 for(let j=0;j<=4;j++){
  let v=max*j/4;
  svg+='<path stroke="currentColor" opacity=".17" d="M'+left+' '+y(v)+'H'+(w-12)+'"/><text fill="currentColor" x="37" y="'+(y(v)+4)+'" font-size="11" text-anchor="end">'+fmt(v>=10?Math.round(v):v)+'</text>';
 }
 for(let i=0;i<=10;i+=2)svg+='<text x="'+x(i*12)+'" y="'+(h-5)+'" text-anchor="middle" fill="currentColor" font-size="12">'+i+'</text>';
 ids.forEach((role,j)=>svg+='<polyline fill="none" stroke="'+colors[role]+'" stroke-width="2.6" stroke-linejoin="round" points="'+values[j].map((v,i)=>x(i)+','+y(v)).join(' ')+'"/>');
 if(marker!==null)svg+='<path stroke="currentColor" stroke-dasharray="4 3" d="M'+x(marker)+' 10V'+(h-26)+'"/><circle r="4" fill="currentColor" cx="'+x(marker)+'" cy="'+y(values[0][marker])+'"/>';
 el.innerHTML='<h3>'+title+'</h3><div class="legend">'+ids.map(i=>'<span><i style="background:'+colors[i]+'"></i>'+names[i]+'</span>').join('')+'<span>· Años →</span></div>'+svg+'</svg>';
}
function charts(){
 for(const [id,title,roles,k,count] of [
 ['home','Pueblos con habitantes al cierre de cada mes · de 20',[2,4],'poblacion',true],
 ['pop','Habitantes por pueblo',[2,4],'poblacion'],
 ['food','Meses de comida disponible',[2,4],'comida_meses'],
 ['cash','Saldo personal · monedas',[0,1,3],'dinero'],
 ['mix','Saldo según el momento de contratar',[3,5],'dinero'],
 ['crew','Partidas con banda · de 20',[3,5],'banda',true],
 ['wars','Guerras nuevas · mediana',[0,1,2,3],'guerras_nuevas'],
 ['dead','Muertes registradas · mediana',[0,1,2,3],'muertes_mundo']
 ])plot(id,title,roles,roles.map(i=>series(i,k,count)));
 const v=seeds.map(s=>data[1][s][120].peleas);
 by('fight').innerHTML='<h3>Combates por semilla · soldado</h3><svg style="width:100%" viewBox="0 0 620 145">'+v.map((n,i)=>'<rect x="'+(31*i+5)+'" y="'+(116-9*n)+'" width="21" height="'+Math.max(1,9*n)+'" fill="#d98439"/><text font-weight="bold" text-anchor="middle" fill="currentColor" font-size="13" x="'+(31*i+15)+'" y="'+(110-9*n)+'">'+n+'</text><text text-anchor="middle" fill="currentColor" font-size="12" x="'+(31*i+15)+'" y="136">'+(i+1)+'</text>').join('')+'</svg>';
}
by('results').innerHTML=seeds.map(s=>'<tr><td>'+s+'</td>'+[0,1,3,5,2,4,1].map((r,i)=>'<td>'+Math.round(data[r][s][120][i<4?'dinero':i==6?'peleas':'poblacion'])+'</td>').join('')+'</tr>').join('');
const labels=['Día','Vivo (1 = sí)','Dinero','Carga en kg','Banda','Habitantes','Edificios','Guerras activas','Guerras nuevas','Muertes del mundo','Compras comerciales','Ventas','Viajes','Reclutas','Combates','Victorias','Caídas','Encargos','Contador de hambre','Contador de impago','Meses de comida','Valor base de la carga','Colonos adultos','Grupos acogidos','Salidas de adultos','Muertes al salir','Avisos de asalto'];
function show(){
 const r=+by('role').value,s=+by('seed').value,m=+by('time').value,j=+by('field').value,logs=data[r][s];
 by('when').textContent='Mes '+m+' de 120 · '+labels[j]+' · '+fmt(logs[m][columns[j+3]]);
 plot('detail',labels[j]+' · semilla '+s,[r],[logs.map(row=>row[columns[j+3]])],m);
 by('snap').innerHTML='<table>'+labels.map((text,i)=>'<tr><td>'+text+'</td><td>'+fmt(logs[m][columns[i+3]])+'</td></tr>').join('')+'</table>';
}
for(const [id,list] of [['seed',seeds],['role',names],['field',labels]])by(id).innerHTML=list.map((v,i)=>'<option value="'+(id=='seed'?v:i)+'">'+v+'</option>').join('');
by('field').value=5;by('role').value=4;by('seed').value=10;
for(const k of ['field','seed','role','time'])by(k).oninput=show;
function redraw(){charts();show()}
window.onresize=redraw;window.onbeforeprint=redraw;redraw();
