from pathlib import Path
src=Path('../body/BodyTrial.cs').read_text()
s=src[:src.index('  var neutral=bones')].replace('BodyTrial','ActionTrial')
s=s.replace('int size=840','int size=quick?540:900').replace(' public static void Run()', ' static bool quick=Environment.GetEnvironmentVariable("MV_QUICK")=="1";\n public static void Run()')
s=s.replace('id==0?"right"+selected:id==1?"left"', 'id==0?"right"+selected:id==1?(leftGrip>2?"right"+leftGrip:"left")').replace(' static int selected=190;', ' static int leftGrip=2; static int selected=190;')
s=s.replace('  var maskNeck=', '  var maskNeck=')
s=s.replace('  foreach(var g in seams){\n   V v=points',Path('collar.txt').read_text()+'\n  foreach(var g in seams){\n   V v=points')
s=s.replace('    V outer=rot*V.up,thumb=sign*V.Cross(axis,outer).normalized;', '''    V handAxis=rot*(sign*V.right);
    Q frameRot=Q.FromToRotation(handAxis,axis)*rot;
    V outer=frameRot*V.up,thumb=frameRot*V.forward;''')
s=s.replace('    V shaped=wrist+axis*axial+outer*u+thumb*v1;', '''    V shaped=wrist+axis*axial+outer*u+thumb*v1;
    // Carry the final ring with the palm and fade the bend up the forearm.
    var section=Q.Slerp(frameRot,rot,S(-.070f,-.002f,x));
    shaped=wrist+section*new V(sign*axial,u,v1);''')
s=s.replace('  var mask=points.Select', '  var mask=points.Select')
s+=Path('actions.txt').read_text()
s+=src[src.index('   Matrix4x4 Delta('):src.index('   selected=2;sculpt=true;')]
s+=Path('views.txt').read_text()
s=s.replace(' static void Join(',''' static Dictionary<Vector3Int,List<(int m,int i)>> nodeCache;
 static Dictionary<(int,int),HashSet<(int,int)>> adjCache;
 static void Join(''').replace('var nodes=new Dictionary<Vector3Int,List<(int m,int i)>>();','var nodes=nodeCache??new Dictionary<Vector3Int,List<(int m,int i)>>();').replace('   var k=Vector3Int.RoundToInt(rest[m][i]*100000);','   if(nodeCache!=null)continue;var k=Vector3Int.RoundToInt(rest[m][i]*100000);').replace('  var maskNeck=', '  nodeCache=nodes;var maskNeck=')
s=s.replace('var adj=new Dictionary<(int,int),HashSet<(int,int)>>();','var adj=adjCache??new Dictionary<(int,int),HashSet<(int,int)>>();if(adjCache==null)').replace('  // Fair the collar','  adjCache=adj;  // Fair the collar')
Path('ActionTrial.cs').write_text(s)
