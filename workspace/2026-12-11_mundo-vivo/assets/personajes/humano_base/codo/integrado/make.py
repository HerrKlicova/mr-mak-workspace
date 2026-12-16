from pathlib import Path
src=Path('../quinta/ArmV5Trial.cs').read_text(encoding='utf-8-sig').replace('ArmV5Trial','ArmIntegratedTrial')
a,b=src.index(' static void ShapeV3'),src.index(' static V Wrist')
s=src[a:b].replace('r=rest-shoulder0;','r=rest-shoulder0;r.x*=sideSign;').replace('float s=t.x','float s=sideSign*t.x').replace('V.right','(sideSign*V.right)').replace('rest.x-elbow0.x','sideSign*(rest.x-elbow0.x)').replace('float s=offset.x','float s=sideSign*offset.x')
src=src[:a]+s+src[b:]
src=src.replace(' static Piece[] pieces;',Path('helpers.txt').read_text()+'\n static Piece[] pieces;')
src=src.replace('  var others=skins','''  arm=hands.left;ls=arm.upper.position;le=arm.lower.position;lw=arm.hand.position;leftLower=arm.lower.rotation;leftPalm=arm.hand.rotation;
  leftParts=new[]{"Arm_L","Forearm_L","Hand_L","Torso"}.Select(n=>new Piece(skins.Single(k=>k.name.EndsWith("_"+n)),n=="Arm_L")).ToArray();
  arm=hands.right;
  var others=skins''')
src=src.replace('int size=640;', 'int size=1000;').replace('if(pass==2)Join(f,others);','if(pass==2){Left(hands,others);Join(f,others);}')
src=src.replace('if(fast)continue;', 'if(pass!=2)continue;')
a,b=src.index('      for(int view=pass'),src.index('     }\n     if(saveProp)')
src=src[:a]+'''
      var foreL=others.First(z=>z.sk==leftParts[1].skin);
      all[2].rend.enabled=false;
      GameObject.Find(leftParts[2].skin.name+" sample").GetComponent<MeshRenderer>().enabled=false;
      var palm=arm.hand.rotation*Q.Inverse(hand0);
      var mr=saveProp.GetComponentInChildren<MeshRenderer>(true);mr.enabled=false;
      var r0=O.Instantiate(all[1].mesh);var l0=O.Instantiate(foreL.geo);
      void ResetFore(Mesh mesh,Mesh srcMesh){
       mesh.vertices=srcMesh.vertices;mesh.normals=srcMesh.normals;var uvData=new List<Vector4>();srcMesh.GetUVs(1,uvData);mesh.SetUVs(1,uvData);
      }
      for(selected=f==5?2:190;selected<=190;selected+=2){
      ResetFore(all[1].mesh,r0);ResetFore(foreL.geo,l0);
      Fit(0,all[1].mesh,all[1].rest,null,arm.hand.position,palm,copy,null,f);
      Fit(1,foreL.geo,leftParts[1].rest,foreL.sk.transform,hands.left.hand.position,hands.left.hand.rotation*Q.Inverse(leftPalm),copy,null,f);
      Fit(2,null,null,null,arm.hand.position,palm,copy,mr.sharedMaterials,f);
      vis[2].enabled=selected>102;
      Debug.Log("INTEGRATED "+f+" "+string.Join(",",mr.sharedMaterials.Select(x=>x.name)));
      for(int view=0;view<(selected==190?5:3);view++){
       target=new V(.155f,1.26f,.335f);var eye=new V(3,.52f,1.50f);cam.orthographicSize=.607f;
       if(view==1){target=new V(.30f,1.33f,.41f);eye=new V(3,.88f,.58f);cam.orthographicSize=.457f;}
       if(view==2){target=arm.hand.position+palm*new V(.075f,-.015f,0);eye=palm*new V(.65f,-1,.26f);cam.orthographicSize=.143f;cam.nearClipPlane=eye.magnitude-.094f;}
       if(view==3){target=new V(.13f,1.25f,.30f);eye=new V(-1.6f,1.4f,3.8f);cam.orthographicSize=.54f;}
       if(view==4){target=new V(.32f,1.34f,.315f);eye=new V(3,.66f,-.9f);cam.orthographicSize=.39f;}
       if(view!=2)cam.nearClipPlane=.1f;
       cam.transform.position=target+eye;cam.transform.LookAt(target);
       if(view==2)cam.transform.rotation=Q.LookRotation(-eye,palm*V.right);
       if(f==0){cam.Render();cam.Render();}cam.Render();RenderTexture.active=rt;img.ReadPixels(new Rect(0,0,size,size),0,0);img.Apply();
       File.WriteAllBytes(Path.Combine(folder,selected<190?$"intro{view}_{selected/2:000}.png":$"full{view}_{f:000}.png"),img.EncodeToPNG());
      }
      }
''' +src[b:]
Path('ArmIntegratedTrial.cs').write_text(src)


