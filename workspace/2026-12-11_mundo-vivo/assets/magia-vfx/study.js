const $=s=>document.querySelector(s),cv=$('canvas'),tau=Math.PI*2,{sin,cos,pow,exp,abs,sqrt}=Math
let c=cv.getContext('2d'),school=0,time=0,running=true,slow=false,closing=true,off=false,day=false,wide=false,X=1020,T=0,seed=10
const rnd=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296),cl=x=>Math.max(0,Math.min(x,1)),ease=x=>1-(1-cl(x))**3
const palette=[['#ff4a14','#ffa119','#fff7ad'],['#177bdd','#39e4ff','#eaffff'],['#24a78c','#7affc9','#f2ffe2']]
function path(p,f,s,w=2){let q=new Path2D(p);if(f){c.fillStyle=f;c.fill(q)}if(s){c.lineWidth=w;c.strokeStyle=s;c.stroke(q)}}
function oval(x,y,r,h,f,s,w=1){c.beginPath();c.ellipse(x,y,Math.max(.01,r),Math.max(.01,h),0,0,tau);if(f){c.fillStyle=f;c.fill()}if(s){c.strokeStyle=s;c.lineWidth=w;c.stroke()}}
function local(x,y,a,k,fn){c.save();c.translate(x,y);c.rotate(a);c.scale(k,k);fn();c.restore()}
function alpha(v,fn){c.save();c.globalAlpha*=cl(v);fn();c.restore()}
function glow(x,y,r,col,a=1,h=1){if(r<1)return;c.save();c.translate(x,y);c.scale(1,h);c.globalCompositeOperation='lighter';let g=c.createRadialGradient(0,0,0,0,0,r);g.addColorStop(0,col);g.addColorStop(.38,col+'66');g.addColorStop(1,col+'00');alpha(a,()=>oval(0,0,r,r,g));c.restore()}
function rect(x,y,w,h,f){c.fillStyle=f;c.fillRect(x,y,w,h)}
function grad(y,z,...colors){let g=c.createLinearGradient(0,y,0,z);colors.forEach((v,i)=>g.addColorStop(i/(colors.length-1),v));return g}
function star(x,y,r,f){local(x,y,0,r,()=>path('M0 -1Q.04 -.06 1 0Q.06 .04 0 1Q-.04 .06 -1 0Q-.06 -.04 0 -1',f))}
const bg=document.createElement('canvas');bg.width=1960;bg.height=1000
function landscape(){
 c=bg.getContext('2d');seed=15;c.save();c.translate(260,140)
 rect(-260,-140,1960,1000,day?grad(-140,430,'#4081a1','#c4dfce','#ffe8b1'):grad(-130,440,'#101d37','#485271','#dc8867','#ffd993'))
 for(let i=0;i<190;i++)oval(rnd()*1900-200,rnd()*275-90,rnd()*1.7,.85,'#fffae5aa')
 glow(800,235,290,'#ff7745',.58);oval(800,235,64,64,'#ffe6af')
 for(let i=0;i<28;i++){let x=rnd()*1900-240,y=rnd()*270-50;local(x,y,0,rnd()*1.5,()=>path('M-235 4L-100 -1L-63 -15L-24 -12L-11 -24L32 -27L93 -10L70 -7L230 0L42 6','#ffce962f'))}
 for(let j=0;j<4;j++){let p='M-260 650';for(let i=-260;i<1800;i+=24){let y=228+j*61+56*sin(i*.009+j)+35*cos(i*.021)+rnd()*22;p+='L'+i+' '+y}path(p+'L1800 650Z',['#a17173','#755d70','#48485d','#283449'][j])}
 function tower(x,y,k){
 local(x,y,0,k,()=>{rect(-41,0,82,360,'#323141');rect(-40,0,28,360,'#664956');path('M-53 0L-26 -34L0 -123L22 -37L54 0Z','#242938');path('M-52 -1L0 -123L-11 -20Z','#a45940');rect(-1,-160,2,70,'#201e28');path('M0 -157L-37 -152L-61 -160L-44 -148L-65 -140L0 -141Z','#8d3e2e');rect(-46,5,92,6,'#272633');for(let i=0;i<5;i++)for(let j=-1;j<2;j++)rect(j*22-3,26+38*i,6,16,rnd()<.42?'#ffc078':'#202333')})}
 for(let i=0;i<26;i++)tower(50+rnd()*440,260+rnd()*150,.23+rnd()*.52)
 tower(259,121,.92);tower(341,174,.73);tower(155,215,.59)
 for(let i=0;i<330;i++){let x=rnd()*1960-260,y=444+sin(x*.012)*24;local(x,y,0,.24+rnd()*(x>1230?1.7:.6),()=>path('M0 -120L-18 -62L-9 -68L-32 -22L-19 -29L-42 12L-30 70L32 70L38 8L19 -29L30 -20L8 -71L15 -64Z','#182839'))}
 rect(-260,429,1960,85,grad(430,513,'#efaa6d00','#f7a269aa'))
 rect(-260,484,1960,420,grad(485,820,...(day?['#cb9e71','#74615e']:['#795754','#342f3b','#171e2b'])))
 for(let y=490,i=0;y<870;i++){let h=12+i*6;for(let x=-530+rnd()*80;x<1750;){let w=75+rnd()*95+i*15,d=(x-700)*h/450
 path(`M${x} ${y}h${w-3}l${d} ${h-3}h${3-w}Z`,rnd()<.5?'#ffb77611':'#090e2326','#1b192332',2);rect(x,y,w*.66,1.3,'#ffd7a333');x+=w}y+=h}
 for(let i=-3;i<19;i++){let x=i*99;rect(x,451,98,43,'#322e39');rect(x,449,98,5,'#be815e');rect(x,458,98,7,'#191e2a');if(i%3==1){rect(x,409,49,89,'#292632');rect(x-5,403,59,12,'#151c27');rect(x-5,403,59,3,'#edab70');rect(x,416,10,78,'#69423a');oval(x+24,395,9,13,'#ffb456');glow(x+24,395,66,'#ff862b',.7)}}
 for(let i=0;i<2800;i++){let x=rnd()*1950-260,y=rnd()*340+500;rect(x,y,rnd()*8,1+rnd()*2,rnd()<.4?'#ebaf7633':'#100f1b55')}
 c.restore();c=cv.getContext('2d')
}

function mage(x,y,k,flip,col,act){
 const ink='#11131e',cloth=flip?'#264654':'#733227',rim=flip?'#62a1af':'#e69a54'
 oval(x,y+3,105*k,15*k,'#110f1dbb')
 local(x,y,0,k,()=>{
 c.scale(flip?-1:1,1)
 path('M-29 -98L-39 -25L-54 -5L-28 0L-5 -54L20 -15L21 1L58 0L39 -14L24 -100Z',ink)
 let wind=sin(T*5)*10-act*24
 path(`M15 -192 Q-40 -205 -61 -129 Q-91 -59 ${wind-125} -49 L${wind-87} -45 L${wind-104} -23 Q-67 -38 -40 -18 L-1 -46Z`,cloth,ink,4)
 path(`M-12 -176Q-45 -73 ${wind-103} -51Q-46 -57 -31 -89L-54 -47L5 -72Z`,'#160f20a8')
 path('M-13 -178L31 -158L18 -116L53 -51L4 -34L-47 -50L-26 -115L-40 -156Z','#202432',ink,4)
 path('M-13 -172L14 -125L6 -108L35 -51L12 -49L-8 -111L-32 -151Z',cloth)
 path('M-25 -117L23 -125L24 -112L-24 -106Z','#955332',ink)
 path('M-28 -170L-13 -214L15 -229L38 -194L25 -164L-6 -153Z',cloth,ink,4)
 path('M8 -171L13 -197L33 -201L29 -178L23 -169Z',ink)
 path('M-15 -210L16 -229L38 -194L16 -210L2 -201Z',rim)
 path('M-39 -167L7 -187L30 -165L18 -150L-18 -143Z','#ad6339',ink,3)
 path('M-39 -167L7 -187L30 -165L-1 -171Z','#f3b469')
 path('M-23 -156L-45 -111L-38 -79L-23 -78L-17 -111L-1 -147Z','#161927',ink)
 path('M-44 -108L-24 -112L-26 -89L-40 -84Z',rim)
 local(12,-155,.92-act*1.04,1,()=>{
 path('M-9 -5L44 -15L81 -10L82 4L38 17L-8 9Z','#33303b',ink,4)
 path('M40 -14L75 -16L80 4L44 12Z','#a7623c',ink,3)
 path('M45 -12L75 -16L70 -10L48 -5Z','#fccc83')
 path('M75 -9L92 -18L88 -10L108 -15L102 -6L93 0L78 3Z','#ce8760',ink,2)
 })
 star(24,-190,5,col);star(0,-161,8,col);glow(0,-161,24,col,.43)
 })
}
function ring(x,y,r,col,a,q=.28){
 alpha(a,()=>local(x,y,0,1,()=>{
 c.scale(1,q);oval(0,0,r,r,null,col,3);oval(0,0,r*.86,r*.86,null,col,1.5)
 for(let i=0;i<36;i++)local(0,0,i*tau/36+T*.55,1,()=>{if(i%6===0)path(`M${r*.77} 0l17 -10l14 10l-14 10Z`,null,col,3);else rect(r*.9,-1,6,2,col)})
 }))
}
function blast(x,y,t,col,n,power=1){
 if(t<0)return;seed=125
 for(let i=0;i<n;i++){
 let a=rnd()*tau,v=(.12+rnd()**2)*power,life=.22+rnd()*.97,u=t/life
 if(u>=1)continue
 let dx=cos(a)*v*375,dy=(sin(a)-.58)*v*269,xx=x+dx*ease(u*.61),yy=y+dy*ease(u*.62)+160*t*t
 if(yy>y+45)continue
 alpha(1-u**2,()=>local(xx,yy,Math.atan2(dy+245*t,dx),(.3+rnd())*(1-u*.58),()=>{
 path(`M-3 -2 L${-35*v*(1-u)} 0L0 3L6 0Z`,col[i%3]);if(i%5===0)glow(0,0,12,col[0],.85)
 }))
 }
}
function flame(x,y,r,t,angle=0){
 local(x,y,angle,r,()=>{
 for(let j=0;j<4;j++){
 let scale=[1.09,.94,.71,.42][j],p='M-1 0'
 for(let i=0;i<=68;i++){
 let a=i*tau/68+Math.PI,b=Math.max(0,-sin(a)),f=1+.1*sin(a*8-t*13)+.08*cos(a*13+t*21)
 let u=cos(a)*f+b*.19*sin(t*12+b*8),v=sin(a)*f-b*b*(1.3+.39*sin(a*11+t*13)+.51*sin(21*a-t*18))
 p+='L'+u*scale+' '+v*scale
 }
 path(p+'Z',['#c42d13','#ff6010','#ffbe1f','#fffad1'][j])
 }
 })
}
function fire(x,y,d,b){
 let u=cl((T-1.1)/.83),xx=382+(x-382)*u,yy=383+(y-383)*u-128*sin(u*Math.PI)
 if(d<.38){
 for(let i=21;i>0;i--){
 let v=(T-1.1-i*.019)/.83;if(v<0||v>1)continue
 let px=382+(x-382)*v,py=383+(y-383)*v-128*sin(v*Math.PI),k=1-i/23
 alpha(k,()=>{oval(px,py+7,49*k,43*k,'#8e2718');flame(px,py,33*k,T+i*.065,-1.28+v*.93)})
 }
 if(d<0){glow(xx,yy,225*b,'#ff630b',.96);flame(xx,yy,46*b,T,u? -1.84+.92*u:0);glow(xx,yy,75*b,'#ffd342',.8);star(xx,yy,24*b,'#fff')}
 }
 if(d<0)return
 let k=ease(d*4),a=cl(1.45-d*1.26)
 seed=121
 for(let i=0;i<23;i++){
 let dx=(rnd()-.5)*430*k,r=(32+rnd()*39)*k
 alpha(a*.84,()=>{let py=y-16-rnd()*135*k-d*67;oval(x+dx,py,r,r,'#322333');oval(x+dx,py+14,r*.92,r*.81,'#693137')})
 }
 glow(x,y-48,387,'#ff5216',a)
 for(let i=-6;i<=6;i++){let size=(1-abs(i)/8)*k*a*(73+sin(i*54)*21);flame(x+i*30*k,y-28,size,T+i*.8,i*.132)}
 alpha(cl(1-d*2.7),()=>{star(x,y-30,260,'#fffda8');oval(x,y,320*k,60*k,null,'#ffcf70',7)})
 blast(x,y-40,d,palette[0],260,1.28)
}
function shard(x,y,h,a,w){
 local(x,y,a,1,()=>{
 let p=`M0 ${-h}L${w} ${-h*.21}L0 4L${-w} ${-h*.15}Z`
 path(p,'#1ea2da','#bdffff',2);path(`M0 ${-h}L${w} ${-h*.21}L-3 ${-h*.36}Z`,'#ddffff')
 path(`M0 ${-h}L-3 ${-h*.36}L${-w} ${-h*.15}Z`,'#7bfaff')
 path(`M-3 ${-h*.36}L${w} ${-h*.21}L0 4Z`,'#185cb4')
 })
}
function ice(x,y,d,b){
 let u=cl((T-1.1)/.48),xx=382+(x-382)*u,yy=383+(y-383)*u
 let a=cl(1-d*2.7),ang=Math.atan2(y-383,x-382)
 if(T>1.1)alpha(a,()=>local(382,383,ang,1,()=>{
 let l=Math.hypot(xx-382,yy-383)
 for(let j of [-1,1]){let p='M0 0';for(let i=0;i<l;i+=4)p+='L'+i+' '+j*22*sin(i*.028-T*19)*sin(Math.PI*i/l);path(p,null,'#7cffff',3)}
 path(`M0 0L${l} -9L${l} 9Z`,'#bfffff');glow(l*.65,0,l*.6,'#32cfff',.74,.135)
 }))
 if(d<0){glow(xx,yy,136*b,'#00cbff');shard(xx-55*b,yy,136*b,Math.PI/2+ang,15*b);star(xx+72*b,yy+11,23*b,'#fff');return}
 let k=ease(d*5)*cl((1.68-d)*3)
 glow(x,y,225,'#1facff',k)
 for(let i=-4;i<=4;i++)shard(x+14*i,y+63,k*(74+97*(1-abs(i/5))+31*sin(i*8)),i*.245,k*(13+5*cos(i)))
 blast(x,y,d,palette[1],161,.86)
 alpha(a,()=>{star(x,y,161,'#fff');oval(x,y,160*ease(4*d),160*ease(4*d),null,'#adffff',3)})
}
function ghosts(x,y,d){
 if(d<0)return
 let a=cl((2.44-d)*2)
 glow(x,y-48,345,'#009b87',a*.54)
 for(let i=0;i<5;i++){
 let u=d-.139*[2,0,3,1,4][i];if(u<0)continue
 let h=ease(u*.99)*(220+60*cos(i*3))+45*u,dx=x+(i-2)*88+12*sin(i+T*4)
 alpha(a*ease(u*4)*cl((1.91-u)*1.8),()=>local(dx,y-h,sin(T*4+i)*.09,.84+.18*sin(i),()=>{
 let drift=sin(i*3+T*5)*42
 let p=`M0 ${h} Q${drift-79} ${h*.65} -52 63 Q-73 27 -33 15 Q-19 -47 0 -49 Q29 -45 34 8 Q70 33 47 108 L35 77 Q${drift+35} ${h*.8} 0 ${h}Z`
 path(p,grad(-54,h,'#b0ffdc','#327e76','#0d3a43aa','#57ffd000'),'#76ffce96',2)
 path('M-29 1L0 -32L26 0L14 38L0 49L-20 27Z','#0a2837');path('M-18 2L-3 10L-12 11ZM5 9L20 0L14 11Z','#baffdf')
 oval(0,27,5,12,'#8effdc')
 for(let j of [-1,1]){path(`M${j*31} 33 Q${j*60} 67 ${j*76} -1 L${j*62} 93 L${j*31} 79`,'#75e4c384');path(`M${j*25} 50Q${j*48+drift} 130 0 ${h}`,null,'#caffd794',2)}
 glow(0,-5,85,'#36ffd2',.44)
 }))
 }
 seed=11
 for(let i=0;i<98;i++){let px=x+440*(rnd()-.5),v=(d*.53+rnd())%1;alpha(a*sin(v*Math.PI),()=>{rect(px,y-340*v,1,58,'#77ffda99');star(px,y-340*v,rnd()*9,'#baffdf')})}
 for(let i=0;i<3;i++){let k=cl((d-i*.32)/1.34);if(k>0)alpha((1-k)*a,()=>oval(x,y-100*k,290*k,82*k,null,'#afffe3',3))}
}
function render(){
 T=time;let [base,mid,hi]=palette[school],hit=[1.93,1.58,1.15][school],d=T-hit,b=ease(T*.86),act=ease(T*2.1)*cl((1.8-T)*2),fade=cl((4.55-T)*2),seal=closing?cl((T-3.23)*1.7):0
 c.save();c.translate(720,360);c.scale(wide?.74:1,wide?.74:1);c.translate(-720,-360)
 if(!off&&d>=0&&school!==2)c.translate(7*sin(d*104)*exp(-d*10),9*cos(d*135)*exp(-d*10))
 c.drawImage(bg,-260,-140)
 seed=102
 for(let i=0;i<78;i++){let x=rnd()*1800-200,y=rnd()*430+151;star(x+sin(i+T)*14,y-11*T,1+2*rnd(),'#ffdc8866')}
 let r=school===2?233:144,mark=fade*(1-seal)*ease(d*5)
 if(!off){
 glow(276,570,222,base,act*.62,.3)
 alpha(mark,()=>{oval(X,553,r,33,'#161525bb');ring(X,553,r,mid,1);glow(X,550,r*1.35,base,.73,.32)
 seed=20;for(let i=0;i<17;i++){let a=rnd()*tau;local(X,550,0,1,()=>{c.save();c.scale(1,.26);c.rotate(a);path(`M10 0L${r*.5} 8l17 -12L${r*rnd()+36} 4`,null,mid,2);c.restore()})}})
 if(school===2)ring(X,553,r*ease(T),mid,cl(T)*cl(1-d*2))
 }
 mage(267,570,1.04,false,off?'#dec692':mid,act)
 mage(X,551,.7,true,'#7effff',seal)
 if(!off){
 let charge=b*cl((1.36-T)*4)
 if(charge>0){ring(382,383,91*charge,mid,charge,.96);glow(382,383,146,base,charge);seed=212
 for(let i=0;i<85;i++){let a=rnd()*tau+T*2,h=155*((rnd()+2-T*.87)%1);star(382+cos(a)*h,383+sin(a)*h,1+rnd()*6,hi)}}
 blast(387,382,T-1.1,palette[school],94,.6)
 if(!school)fire(X,530,d,b);else if(school===1)ice(X,484,d,b);else ghosts(X,546,d)
 if(seal>0&&seal<1){let s=sin(seal*Math.PI);glow(X-76,422,125,'#57dfff',s);ring(X,551,r*(1-seal), '#afffff',s);for(let i=-1;i<=1;i++)path(`M${X-76} 422Q${X+i*117} 469 ${X+i*r*(1-seal)} 550`,null,'#91ffff',s*3);star(X-76,422,29*s,'#fff')}
 }
 c.restore()
 $('#seek').value=T*1000;$('#phase').textContent=T<1.1?'Preparación':d<0?'Viaje':d<.78?'Impacto':seal?'Cierre':'Huella'
}
const spells=[...document.querySelectorAll('nav button')]
function play(v){running=v;$('#play').textContent=v?'Pausa':'Continuar'}
function launch(){time=0;play(true);render()}
function select(i){school=i;spells.forEach((s,j)=>s.setAttribute('aria-pressed',j===i));$('#info').textContent=['Concentra calor en la mano y lánzalo al suelo. El golpe deja brasas que la otra mano puede apagar.','Dispara una aguja de hielo. La estela señala la trayectoria y los cristales indican dónde se frena el avance.','Marca el suelo y despierta los gritos que guarda. Las voces se alzan por turnos y desorientan al grupo dentro del círculo.'][i];launch()}
spells.forEach((s,i)=>s.onclick=()=>select(i))
$('#again').onclick=launch;$('#play').onclick=()=>play(!running)
$('#seek').oninput=e=>{play(false);time=e.target.value/1000;render()}
function toggle(id,v,fn){let el=$(id);el.setAttribute('aria-pressed',v);el.onclick=()=>{v=!v;el.setAttribute('aria-pressed',v);fn(v);render()}}
toggle('#day',false,v=>{day=v;landscape()});toggle('#wide',false,v=>wide=v);toggle('#fx',false,v=>off=v);toggle('#slow',false,v=>slow=v);toggle('#closeMark',true,v=>closing=v)
cv.onclick=e=>{X=Math.max(667,Math.min(1195,720+(e.offsetX/cv.clientWidth-.5)*1440/(wide?.74:1)));launch()}
$('#save').onclick=()=>{let a=document.createElement('a');a.href=cv.toDataURL();a.download=['Ascua','Marea','Luto'][school]+'.png';a.click()}
let prev=performance.now()
function tick(now){if(running){time=(time+Math.min(.08,(now-prev)/1000)*(slow?.25:1))%4.6;render()}prev=now;requestAnimationFrame(tick)}
landscape();select(0);requestAnimationFrame(tick)
for(let [n,id] of ['ready','release','peak','trace'].entries())$('#'+id).onclick=()=>{play(false);time=[[.9,1.54,2.2,3.15],[.9,1.34,1.94,3.15],[.9,1.36,2.37,3.15]][school][n];render()}
