from pathlib import Path
w=Path('../wrist/ArmWristTrial.cs').read_text()
a=Path('../neutro/AnatomyTrial.cs').read_text()
s=w[:w.index(' public static void Run()')]+a[a.index(' public static void Run()'):a.index('  int run=Environment')]
s=s.replace('ArmWristTrial','BodyTrial').replace('ArmV5Skin','ArmWristSkin').replace('int size=760','int size=840')
s=s.replace('if(frame==5)Debug.Log($"JOIN','if(gap>.00001f)throw new Exception("Open seam");if(frame==5)Debug.Log($"JOIN')
s=s.replace('  var seams=nodes', '''  // Share the neck bend across the collar instead of pivoting the head as a rigid plug.
  for(int m=0;m<meshes.Length;m++)if(names[m].EndsWith("_Head")||names[m].EndsWith("_Torso")){
   for(int i=0;i<points[m].Length;i++){
    var r=rest[m][i];float y=r.y;
    if(y<1.38f||y>1.63f)continue;
    float influence=(1-S(.075f,.164f,Abs(r.x)))*S(1.38f,1.455f,y)*(1-S(1.55f,1.625f,y));
    float collar=G(y-1.539f,.026f)*S(.065f,.104f,Abs(r.x));
    r.x*=1-.109f*collar;
    var low=trunk.MultiplyPoint3x4(r);var mid=cervical.MultiplyPoint3x4(r);var high=skull.MultiplyPoint3x4(r);
    var flow=V.Lerp(V.Lerp(low,mid,S(1.405f,1.51f,y)),high,S(1.48f,1.57f,y));
    points[m][i]=V.Lerp(points[m][i],flow,.82f*influence);
    maskNeck.Add((m,i,influence));
   }
  }
  var seams=nodes''').replace('  // Share the neck','  var maskNeck=new List<(int m,int i,float w)>();\n  // Share the neck')
s=s.replace('  foreach(var g in seams){\n   V v=points','  foreach(var g in seams){\n   V v=points')
s=s.replace('var fresh=meshes[m].normals;', '''var fresh=meshes[m].normals;
   foreach(var z in maskNeck)if(z.m==m)normal[m][z.i]=V.Slerp(normal[m][z.i],fresh[z.i],.53f*z.w);''')
s=s.replace('static V[][] bindAll;', 'static Matrix4x4 trunk,cervical,skull; static V[][] bindAll;')
s=s.replace('  for(int m=0;m<meshes.Length;m++)meshes[m].SetUVs', '''  for(int m=0;m<meshes.Length;m++)if(names[m].EndsWith("_Head")||names[m].EndsWith("_Torso")){
   bool face=names[m].EndsWith("_Head");
   for(int i=0;i<points[m].Length;i++){
    var r=rest[m][i];var factor=face?1-S(1.549f,1.571f,r.y):S(1.472f,1.520f,r.y);
    if(face)colors[m][i]=Vector4.zero;
    if(factor<=0)continue;
    var tone=new Vector4(.475f,.248f,.135f,1);
    colors[m][i]=face?new Vector4(tone.x,tone.y,tone.z,factor):Vector4.Lerp(colors[m][i],tone,factor);
    var radial=skull.MultiplyVector(new V(r.x,.014f,r.z+.042f).normalized);
    normal[m][i]=V.Slerp(normal[m][i],radial,.81f*factor*(1-S(.068f,.114f,Abs(r.x)))).normalized;
   }
  }
  for(int m=0;m<meshes.Length;m++)meshes[m].SetUVs''')
s+=Path('motion.txt').read_text()
s+=a[a.index('   foreach(var other in others)other.sk.BakeMesh'):a.index('   for(int view=0;view<2;view++){')].replace('selected=2;', 'selected=2;sculpt=true;')
s+=Path('capture.txt').read_text()
Path('BodyTrial.cs').write_text(s)
