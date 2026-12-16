import make
from pathlib import Path
src=Path('ArmIntegratedTrial.cs').read_text()
a=src.index('  var sh=arm.upper.position;',src.index('static void Solve('))
b=src.index(' static void Join(',a)
src=src[:a]+Path('solve.txt').read_text()+' }\n'+src[b:]
src=src.replace(' static Q relative0;', ' static Q relative0,baseUpper;').replace('var restU=arm.upper.rotation;', 'var restU=arm.upper.rotation;baseUpper=restU;')
src=src.replace('for(selected=f==5?2:190;', 'for(selected=f==5 && Environment.GetEnvironmentVariable("MV_QUICK")!="1"?2:190;')
src=src.replace('if(V.Dot(delta,axis)>.20f && V.ProjectOnPlane(delta,axis).magnitude>.024f)q=origin+Q.AngleAxis(66.3f,axis)*delta;', '// Preserve the FBX head in the same orientation as the grip.')
src=src.replace('.022f*t','.012f*t').replace('1-.385f*t','1-.36f*t').replace('1-.21f*t','1-.18f*t')
src=src.replace('new V(.155f,1.26f,.335f)','new V(.12f,1.27f,.32f)').replace('new V(3,.52f,1.50f)','new V(3,.55f,1.8f)').replace('cam.orthographicSize=.607f','cam.orthographicSize=.65f')
src=src.replace('new V(.30f,1.33f,.41f)','new V(.255f,1.255f,.36f)').replace('new V(3,.88f,.58f)','new V(3,.75f,.15f)').replace('cam.orthographicSize=.457f','cam.orthographicSize=.505f')
src=src.replace('new V(.65f,-1,.26f)','new V(.58f,-1,.30f)').replace('palm*V.right);','palm*V.right);')
src=src.replace('new V(.13f,1.25f,.30f)','new V(.12f,1.24f,.30f)').replace('new V(-1.6f,1.4f,3.8f)','new V(-2.2f,1.65f,3.8f)').replace('cam.orthographicSize=.54f','cam.orthographicSize=.63f')
src=src.replace('new V(.32f,1.34f,.315f)','new V(.29f,1.2f,.345f)').replace('new V(3,.66f,-.9f)','new V(.4f,3,.32f)').replace('cam.orthographicSize=.39f','cam.orthographicSize=.47f')
src=src.replace('      vis[2].enabled=', '''      if(selected==190){
       using var outFile=new BinaryWriter(File.Create(Path.Combine(folder,$"final{f}.bin")));
       foreach(var mesh in new[]{all[0].mesh,all[1].mesh,xr[0],xr[2]}){
        outFile.Write(mesh.vertexCount);foreach(var v in mesh.vertices){outFile.Write(v.x);outFile.Write(v.y);outFile.Write(v.z);}
        outFile.Write(mesh.triangles.Length);foreach(var n in mesh.triangles)outFile.Write(n);
       }
       foreach(var v in new[]{arm.upper.position,arm.lower.position,arm.hand.position,palm*V.right,palm*V.up,palm*V.forward}){outFile.Write(v.x);outFile.Write(v.y);outFile.Write(v.z);}
       foreach(var v in all[1].rest)outFile.Write(v.x);
      }
      vis[2].enabled=''')
Path('ArmIntegratedTrial.cs').write_text(src)
