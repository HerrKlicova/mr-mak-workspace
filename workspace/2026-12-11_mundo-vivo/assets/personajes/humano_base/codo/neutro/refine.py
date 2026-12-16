from pathlib import Path
src=Path('prior2/helpers.txt').read_text(encoding="utf-8-sig")
src=src.replace('if(x<(id==0?-.164f:-.062f))','if(x<-.164f)').replace('if(id==0){','{').replace('V axis=(wrist-arm.lower.position).normalized;', 'V axis=(wrist-(id==0?arm.lower.position:otherElbow.position)).normalized;').replace('thumb=V.Cross(axis,outer).normalized','thumb=sign*V.Cross(axis,outer).normalized').replace('static float sideSign=1;', 'static Transform otherElbow; static float sideSign=1;')
src=src[:src.index('   }else{\n   q.z*=1-.385f')]+'   }\n'+src[src.index('   var k=S(-.062f,'):]
src=src.replace('id==0?.66f:.762f','.66f').replace('if(!tool){q.z*=1+.17f*a;q.y*=1+.15f*a;}','if(!tool){q.z*=1+.12f*a;q.y*=1+.125f*a;}')
Path('helpers.txt').write_text(src)
