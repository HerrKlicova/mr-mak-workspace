import make
from pathlib import Path
src=Path('ArmIntegratedTrial.cs').read_text()
a=src.index('  var sh=arm.upper.position;',src.index('static void Solve('))
b=src.index(' static void Join(',a)
src=src[:a]+Path('solve.txt').read_text()+' }\n'+src[b:]
src=src.replace(' static Q relative0;', ' static Q relative0,baseUpper;').replace('var restU=arm.upper.rotation;', 'var restU=arm.upper.rotation;baseUpper=restU;')
src=src.replace('for(selected=f==16?2:190;', 'for(selected=f==16 && Environment.GetEnvironmentVariable("MV_QUICK")!="1"?2:190;')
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
src=src.replace("for(selected=f==16?", "for(selected=f==16?").replace("Q.LookRotation(-eye,palm*V.right)","Q.LookRotation(-eye,-(palm*V.right))").replace("new V(.58f,-1,.30f)","new V(.78f,-1,.34f)").replace("cam.orthographicSize=.143f","cam.orthographicSize=.175f")
src=src.replace("  handsUpdate();\n  V fore=", "  handsUpdate();\n  V fore=")
src=src.replace("      if(pass!=2)continue;", """      if(pass!=2)continue;
      hands.left.upper.rotation=Q.AngleAxis(72,V.forward)*Q.AngleAxis(7,V.up)*leftUpper;
      hands.left.lower.rotation=Q.AngleAxis(-21,V.right)*Q.AngleAxis(72,V.forward)*leftLower;
      hands.left.hand.rotation=Q.AngleAxis(-21,V.right)*Q.AngleAxis(72,V.forward)*leftPalm;
      hands.Apply();""").replace("static Q leftLower,leftPalm;", "static Q leftLower,leftPalm,leftUpper;").replace("ls=arm.upper.position;","leftUpper=arm.upper.rotation;ls=arm.upper.position;")
src=src.replace("if(view==4){target=new V(.29f,1.2f,.345f);eye=new V(.4f,3,.32f);cam.orthographicSize=.47f;}","if(view==4){target=(arm.lower.position+arm.hand.position)*.5f+palm*V.right*.05f;eye=new V(.4f,3,.32f);cam.orthographicSize=.315f;}")
Path('ArmIntegratedTrial.cs').write_text(src)

src=Path('ArmIntegratedTrial.cs').read_text()
src=src.replace("for(selected=f==5?", "for(selected=f==16?")
src=src.replace('for(int view=0;view<(selected==190?5:3);view++){','var savedSun=sun.transform.rotation;for(int view=0;view<(selected==190?5:3);view++){')
src=src.replace('if(view!=2)cam.nearClipPlane=.1f;',"""if(view!=2)cam.nearClipPlane=.1f;
       sun.transform.rotation=view==2?Q.LookRotation(-(palm*new V(.8f,-.64f,.43f)),palm*V.right):savedSun;
       if(view==2){
        target=arm.hand.position+palm*new V(.086f,-.021f,.037f);
        eye=palm*new V(.76f,-1,.27f);
        cam.orthographicSize=.191f;cam.nearClipPlane=eye.magnitude-.139f;
       }""")
src=src.replace('      }\n      }\n     }\n     if(saveProp)', '      }\n      sun.transform.rotation=savedSun;\n      }\n     }\n     if(saveProp)')
Path('ArmIntegratedTrial.cs').write_text(src)
src=Path('ArmIntegratedTrial.cs').read_text()
src=src.replace('arm=hands.left;leftUpper=', 'arm=hands.left;otherElbow=arm.lower;leftUpper=')
src=src.replace('    p.pos[i]=v;strength[k]=sm;', '''    if((p==all[0]||p==all[1]) && de<.185f){
     float longitudinal=sideSign*(rest.x-elbow0.x);
     V lateralAxis=V.Cross(b,a).normalized;
     float lateral=V.Dot(v-e,lateralAxis);
     float region=G(lateral,.056f);
     float center=V.Dot(v-e,inner);
     float insideMask=S(-.004f,.040f,center)*region;
     float fold=G(longitudinal-.005f,.053f);
     float belly=G(longitudinal-.076f,.068f)*S(.0f,.038f,longitudinal);
     float open=S(12,82,V.Angle(a,b));
     float fill=fold*(.013f+.014f*open)+belly*(.013f-.004f*open);
     v+=inner*insideMask*fill;
     v+=lateralAxis*lateral*.072f*belly;
     v-=b*0.002f*insideMask*belly;
     sm=Max(sm,.42f*insideMask*fold);
    }
    p.pos[i]=v;strength[k]=sm;''')
src=src.replace('new[]{all[0].mesh,all[1].mesh,xr[0],xr[2]}','new[]{all[0].mesh,all[1].mesh,xr[0],xr[2]}')
src=src.replace('foreach(var v in all[1].rest)outFile.Write(v.x);','''foreach(var v in all[1].rest)outFile.Write(v.x);
       foreach(var mesh in new[]{foreL.geo,xr[1]}){
        outFile.Write(mesh.vertexCount);foreach(var vv in mesh.vertices){V v=mesh==foreL.geo?foreL.sk.transform.TransformPoint(vv):vv;outFile.Write(v.x);outFile.Write(v.y);outFile.Write(v.z);}
        outFile.Write(mesh.triangles.Length);foreach(var n in mesh.triangles)outFile.Write(n);
       }''')
src=src.replace('for(selected=f==16?', 'for(selected=f==16 && Environment.GetEnvironmentVariable("MV_QUICK")!="1"?')
src=src.replace('view<(selected==190?5:3)','view<(selected==190?6:3)').replace('       if(view!=2)cam.nearClipPlane', '''       if(view==5){target=hands.left.hand.position;eye=new V(-2,.4f,1.3f);cam.orthographicSize=.235f;}
       if(view!=2)cam.nearClipPlane''')
Path('ArmIntegratedTrial.cs').write_text(src)

