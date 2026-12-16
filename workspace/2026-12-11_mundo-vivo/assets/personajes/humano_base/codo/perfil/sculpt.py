from pathlib import Path
src=Path('../neutro/ArmIntegratedTrial.cs').read_text().replace('ArmIntegratedTrial','ArmProfileTrial')
def change(old,new):
 global src
 assert src.count(old)==1,old
 src=src.replace(old,new)
change('static void Fit(', 'static bool sculpt;\n static void Fit(')
change('+"xr.bin"', '+(sculpt&&!tool?"shape.bin":"xr.bin")')
change('if(x<-.164f)continue;', 'if(x< (sculpt?-.207f:-.164f))continue;')
change('V shaped=wrist', '''if(sculpt){
     float sweep=S(-.207f,-.155f,x)*(1-S(-.151f,-.020f,x));
     float radial=Sin(ang),back=Cos(ang);
     float ridge=Max(0,radial+.19f*back);
     float cord=S(-.119f,-.078f,x)*(1-S(-.068f,-.012f,x));
     v1+=sweep*radial*(.0028f+.0053f*ridge)+.0018f*cord*Pow(Max(0,radial-.18f*back),6);
     // Blend the radial crest by posed distance so it does not dip mid-shaft.
     float station=axial+V.Distance(wrist,id==0?arm.lower.position:otherElbow.position);
     float crest=.037f+.026f*(1-S(.048f,.228f,station));
     float blend=S(.061f,.099f,station)*(1-S(.190f,.237f,station));
     v1+=blend*S(.12f,.88f,radial)*(crest*radial-v1);
     u+=sweep*back*(.0046f+.0013f*radial);
    }
    V shaped=wrist''')
change('ResetFore(all[1].mesh,r0);','for(int variant=0;variant<2;variant++){sculpt=variant==1;ResetFore(all[1].mesh,r0);')
change('if(selected==190){','if(sculpt&&selected==190){')
change('view<(selected==190?6:3);view++){','view<9;view++){if((!sculpt && view<6)||(selected<190 && view>2 && view!=6 && view!=7)||(view>=6 && selected==190 && f!=16))continue;')
change('cam.transform.position=target+eye;', '''if(view>=6){
        target=arm.hand.position+palm*new V(.057f,-.017f,.012f);
        eye=palm*(view==6?new V(-.42f,-1,.21f):view==7?new V(-.88f,-.36f,.84f):new V(-.45f,1,.18f));
        cam.orthographicSize=.108f;cam.nearClipPlane=eye.magnitude-.158f;
        sun.transform.rotation=Q.LookRotation(-(palm*new V(-.42f,-.65f,.87f)),palm*V.right);
       }
       cam.transform.position=target+eye;''')
change('if(view==2)cam.transform.rotation','if(view>=6)cam.transform.rotation=Q.LookRotation(-eye,palm*V.forward);\n       if(view==2)cam.transform.rotation')
change('folder,selected<190?', 'folder,(!sculpt?"prev":"")+(selected<190?')
change('full{view}_{f:000}.png"),img','full{view}_{f:000}.png")),img')
change('sun.transform.rotation=savedSun;', 'sun.transform.rotation=savedSun;}')
Path('ArmProfileTrial.cs').write_text(src)
