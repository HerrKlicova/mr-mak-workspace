from pathlib import Path
src=Path('first/helpers.txt').read_text(encoding='utf-8-sig')
src=src.replace('if(x<-.062f)continue;', 'if(x<(id==0?-.164f:-.062f))continue;')
src=src.replace('   q.z*=1-.385f',Path('contour.txt').read_text()+'   q.z*=1-.385f').replace('   var k=S(-.062f,-.003f,x);','   }\n   var k=S(-.062f,-.003f,x);')
src=src.replace('S(.762f,.822f,Abs(bind[i].x))*.75f','S(id==0?.66f:.762f,.80f,Abs(bind[i].x))*.82f')
Path('helpers.txt').write_text(src)
src=Path('first/neutral.py').read_text(encoding='utf-8-sig')
src=src.replace("Path('ArmIntegratedTrial.cs').write_text(src)",'''src=src.replace("for(selected=f==5?", "for(selected=f==16?").replace("Q.LookRotation(-eye,palm*V.right)","Q.LookRotation(-eye,-palm*V.right)").replace("new V(.58f,-1,.30f)","new V(.78f,-1,.34f)").replace("cam.orthographicSize=.143f","cam.orthographicSize=.175f")
src=src.replace("  handsUpdate();\\n  V fore=", "  handsUpdate();\\n  V fore=")
src=src.replace("      if(pass!=2)continue;", """      if(pass!=2)continue;
      hands.left.upper.rotation=Q.AngleAxis(72,V.forward)*Q.AngleAxis(7,V.up)*leftUpper;
      hands.left.lower.rotation=Q.AngleAxis(-21,V.right)*Q.AngleAxis(72,V.forward)*leftLower;
      hands.left.hand.rotation=Q.AngleAxis(-21,V.right)*Q.AngleAxis(72,V.forward)*leftPalm;
      hands.Apply();""").replace("static Q leftLower,leftPalm;", "static Q leftLower,leftPalm,leftUpper;").replace("ls=arm.upper.position;","leftUpper=arm.upper.rotation;ls=arm.upper.position;")
src=src.replace("if(view==4){target=new V(.29f,1.2f,.345f);eye=new V(.4f,3,.32f);cam.orthographicSize=.47f;}","if(view==4){target=(arm.lower.position+arm.hand.position)*.5f+palm*V.right*.05f;eye=new V(.4f,3,.32f);cam.orthographicSize=.315f;}")
Path('ArmIntegratedTrial.cs').write_text(src)''')
Path('neutral.py').write_text(src)
