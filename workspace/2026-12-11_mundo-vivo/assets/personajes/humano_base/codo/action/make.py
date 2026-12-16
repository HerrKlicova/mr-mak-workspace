from pathlib import Path
src=Path('ActionTrial.cs').read_text()
def seg(a,b):return src[src.index(a):src.index(b,src.index(a))]
s=seg('using UnityEngine;', ' static V LoadOffset').replace('public static class ActionTrial{','namespace MV.Personajes.EditorTools {\npublic static class BakeJointSamples{').replace(' static string folder=Environment.GetEnvironmentVariable("ARM_OUT");',''' public const string Base="Assets/unity-ready/humano_base/Articulaciones/";
 public const string Output=Base+"Generated/";
 const string folder=Base+"Editor/Data/";
 static readonly List<GameObject> temporary=new List<GameObject>();
 static GameObject Temp(string name){var go=new GameObject(name);temporary.Add(go);return go;}
 static readonly Dictionary<string,MeshRenderer> samples=new Dictionary<string,MeshRenderer>();''')
s+=seg(' static bool sculpt;', ' // Blend into a one-sided extension')
s+=seg(' static void ShapeV3',' static V Wrist(')
s+=' static bool version4=true,reference=false,rollStudy=false;\n static Texture2D skinMap;\n'
s+=seg(' static Dictionary<Vector3Int,List<(int m,int i)>> nodeCache;', ' static bool quick=')
s=s.replace('new GameObject("Integrated")','Temp("Integrated")').replace('new GameObject("Trial")','Temp("Trial")')
s=s.replace('  using var reader=new BinaryReader'+seg('  using var reader=new BinaryReader','  int count=reader').split('new BinaryReader')[1], '''  int choice=id==0?selected:leftGrip;
  using var reader=new BinaryReader(File.OpenRead(folder+(id==1&&choice==2?"left":"right"+choice)+".bytes"));
''')
s=s.replace(seg('   if(tool){','   points.Add(Map(q))'),'').replace(seg('  if(tool){\n   m.vertices=', '  var fv=fore.vertices;'),'')
s=s.replace('if(id==2)','if(id==2)').replace('bool tool=id==2;', 'const bool tool=false;')
s=s.replace('  Debug.Log(FormattableString.Invariant($"XRJOIN '+seg('  Debug.Log(FormattableString.Invariant($"XRJOIN ','\n }').split('XRJOIN ')[1],'  if(gap>.00001f)throw new Exception("Wrist separation");')
s+=Path('setup.txt').read_text()
s+=seg('  var root=O.Instantiate','  var cleaned=originals.Select').replace('  var hands=root','  temporary.Add(root);var hands=root').replace('new GameObject(sk.name+" sample")','Temp(sk.name+" sample")').replace('   tmp.transform.SetParent','   samples.Add(sk.name,tmp.GetComponent<MeshRenderer>());tmp.transform.SetParent').replace('GameObject.Find(x.sk.name+" sample").GetComponent<MeshRenderer>()','samples[x.sk.name]').replace('Assets/unity-ready/humano_base/Editor/ArmWristSkin.shader','Assets/unity-ready/humano_base/Articulaciones/JointSkin.shader')
s+=seg('  var bones=skins.SelectMany','  var bind=bones.Values')
s+=seg('  foreach(var prop in gear.props)','  var start=int.Parse')
s+=Path('prepare.txt').read_text()
s+=seg('   Matrix4x4 Delta(string key)','   float Check(V[] v').replace('if(!neckOnly)','if(true)').replace('!neckOnly&&','').replace('150+2*RoundToInt(11*arm.strength)','150+2*RoundToInt(7*arm.strength)')
s+=Path('store.txt').read_text()
for n in ['o.sk.name','z.sk.name','leftParts[2].skin.name']:
 s=s.replace('GameObject.Find('+n+'+" sample").GetComponent<MeshRenderer>()','samples['+n+']')
s=s.replace('using MV.Visual;','').replace('if(true){','{')
s='\n'.join(l for l in s.splitlines() if not l.strip().startswith('Debug.Log('))
Path('package/Editor/BakeJointSamples.cs').write_text(s+'\n')
