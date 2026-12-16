using UnityEngine;
using UnityEditor;
using MV.Personajes;
using MV.Visual;
using System;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using static UnityEngine.Mathf;
using V=UnityEngine.Vector3;
using Q=UnityEngine.Quaternion;
using O=UnityEngine.Object;
public static class ActionTrial{
 static string folder=Environment.GetEnvironmentVariable("ARM_OUT");
 static T Load<T>(string p) where T:O=>AssetDatabase.LoadAssetAtPath<T>(p);
 static float S(float a,float b,float x)=>SmoothStep(0,1,InverseLerp(a,b,x));
 static float G(float x,float w)=>Exp(-x*x/(w*w));
 static HumanWorkPose.Arm arm;
 class Piece {
  public SkinnedMeshRenderer skin;
  public Mesh mesh;
  public MeshRenderer rend;
  public V[] pos; public bool upper; public V[] rest,initial,originalN;public float[] mix,insideDepth;
  public Piece(SkinnedMeshRenderer sk,bool up){
   skin=sk;upper=up;
   var o=new GameObject("Trial");rend=o.AddComponent<MeshRenderer>();rend.sharedMaterials=sk.sharedMaterials;
   mesh=new Mesh();o.AddComponent<MeshFilter>().sharedMesh=mesh;
   var src=sk.sharedMesh;var bind=src.bindposes;var bones=sk.bones;
   int k=Array.IndexOf(bones,up?arm.upper:arm.lower);
   Debug.Log($"TRIAL {sk.name} {src.vertexCount} bone {k} {sk.transform.lossyScale}"); 
   var bindWorld=bones[0].localToWorldMatrix*bind[0];rest=src.vertices.Select(v=>bindWorld.MultiplyPoint3x4(v)).ToArray();
   var matrix=bind[Max(k,0)];initial=src.vertices.Select(v=>matrix.MultiplyPoint3x4(v)).ToArray();
  }
  public void Bake(){
   skin.BakeMesh(mesh);pos=mesh.vertices;originalN=mesh.normals;mix=new float[pos.Length];insideDepth=new float[pos.Length];
   for(int i=0;i<pos.Length;i++){pos[i]=skin.transform.TransformPoint(pos[i]);originalN[i]=skin.transform.TransformDirection(originalN[i]);}mesh.normals=originalN;
  }
 }
 static int leftGrip=2; static int selected=190;
 static Transform otherElbow; static float sideSign=1;
 static Piece[] leftParts;
 static Q leftLower,leftPalm,leftUpper;
 static V ls,le,lw;
 static MeshRenderer Create(out Mesh mesh){
  var g=new GameObject("Integrated");mesh=new Mesh();g.AddComponent<MeshFilter>().sharedMesh=mesh;return g.AddComponent<MeshRenderer>();
 }
 static Mesh[] xr=new Mesh[3]; static MeshRenderer[] vis=new MeshRenderer[3];
 static void Left(HumanWorkPose hands,(SkinnedMeshRenderer sk,Mesh geo)[] others){
  var A=all;var P=pieces;var right=arm;var l0=lower0;var h0=hand0;var s0=shoulder0;var e0=elbow0;var w0=wrist0;
  arm=hands.left;sideSign=-1;all=leftParts;pieces=all.Take(2).ToArray();
  shoulder0=ls;elbow0=le;wrist0=lw;lower0=leftLower;hand0=leftPalm;
  var torso=A[3].mesh.vertices;var tn=A[3].mesh.normals;
  foreach(var p in all){p.Bake();p.mesh.vertices=p.pos;p.rend.enabled=false;}
  Apply();Refine(true);
  for(int j=0;j<3;j++){
   var g=others.First(z=>z.sk==all[j].skin);
   var tr=g.sk.transform;
   g.geo.vertices=all[j].mesh.vertices.Select(v=>tr.InverseTransformPoint(v)).ToArray();
   g.geo.normals=all[j].mesh.normals.Select(v=>tr.InverseTransformDirection(v)).ToArray();
  }
  var u=all[3].mesh.vertices;var n=all[3].mesh.normals;
  for(int j=0;j<u.Length;j++)if(all[3].rest[j].x<-.061f){torso[j]=u[j];tn[j]=n[j];}
  A[3].mesh.vertices=torso;A[3].mesh.normals=tn;
  arm=right;all=A;pieces=P;lower0=l0;hand0=h0;shoulder0=s0;elbow0=e0;wrist0=w0;sideSign=1;
 }
 static V LoadOffset(int f){switch(f){case 2:return new V(0.37440002f,-0.72000003f,0.00000000f);case 4:return new V(0.37440002f,-0.72000003f,0.00000000f);case 6:return new V(0.37440002f,-0.72000003f,0.00000000f);case 8:return new V(0.37440002f,-0.72000003f,0.00000000f);case 10:return new V(0.37440002f,-0.72000003f,0.00000000f);case 12:return new V(0.37440002f,-0.72000003f,0.00000000f);case 14:return new V(0.37440002f,-0.72000003f,0.00000000f);case 16:return new V(0.37440002f,-0.72000003f,0.00000000f);case 18:return new V(0.37440002f,-0.72000003f,0.00000000f);case 20:return new V(0.37440002f,-0.72000003f,0.00000000f);case 22:return new V(0.37440002f,-0.72000003f,0.00000000f);case 24:return new V(0.37440002f,-0.72000003f,0.00000000f);case 26:return new V(0.37440002f,-0.72000003f,0.00000000f);case 28:return new V(0.37440002f,-0.72000003f,0.00000000f);case 30:return new V(0.37440002f,-0.72000003f,0.00000000f);case 32:return new V(0.37440002f,-0.72000003f,0.00000000f);case 34:return new V(0.37440002f,-0.72000003f,0.00000000f);case 36:return new V(0.37440002f,-0.72000003f,0.00000000f);case 38:return new V(0.37440002f,-0.72000003f,0.00000000f);case 40:return new V(0.37440002f,-0.72000003f,0.00000000f);case 42:return new V(0.37440002f,-0.72000003f,0.00000000f);case 44:return new V(0.37440002f,-0.72000003f,0.00000000f);case 46:return new V(0.37440002f,-0.72000003f,0.00000000f);case 48:return new V(0.37440002f,-0.72000003f,0.00000000f);case 50:return new V(0.37440002f,-0.72000003f,0.00000000f);case 52:return new V(0.37440002f,-0.72000003f,0.00000000f);case 54:return new V(0.37440002f,-0.72000003f,0.00000000f);case 56:return new V(0.37440002f,-0.72000003f,0.00000000f);case 58:return new V(0.37440002f,-0.72000003f,0.00000000f);case 60:return new V(0.37440002f,-0.72000003f,0.00000000f);case 62:return new V(0.37440002f,-0.72000003f,0.00000000f);case 64:return new V(0.37440002f,-0.72000003f,0.00000000f);case 66:return new V(0.37440002f,-0.72000003f,0.00000000f);case 68:return new V(0.37440002f,-0.72000003f,0.00000000f);case 70:return new V(0.37440002f,-0.72000003f,0.00000000f);case 72:return new V(0.37440002f,-0.72000003f,0.00000000f);case 74:return new V(0.37440002f,-0.72000003f,0.00000000f);case 76:return new V(0.37440002f,-0.72000003f,0.00000000f);case 78:return new V(0.37440002f,-0.72000003f,0.00000000f);case 80:return new V(0.37440002f,-0.72000003f,0.00000000f);case 82:return new V(0.37440002f,-0.72000003f,0.00000000f);case 84:return new V(0.37440002f,-0.72000003f,0.00000000f);case 86:return new V(0.37440002f,-0.72000003f,0.00000000f);case 88:return new V(0.37440002f,-0.72000003f,0.00000000f);case 90:return new V(0.37440002f,-0.72000003f,0.00000000f);case 92:return new V(0.37440002f,-0.72000003f,0.00000000f);case 94:return new V(0.37440002f,-0.72000003f,0.00000000f);case 96:return new V(0.37440002f,-0.72000003f,0.00000000f);case 98:return new V(0.37440002f,-0.72000003f,0.00000000f);case 100:return new V(0.37440002f,-0.72000003f,0.00000000f);case 102:return new V(0.37265086f,-0.71663618f,0.00000000f);case 104:return new V(0.36759496f,-0.70691335f,0.00000000f);case 106:return new V(0.35951984f,-0.69138432f,0.00000000f);case 108:return new V(0.34871328f,-0.67060226f,0.00000000f);case 110:return new V(0.33546233f,-0.64512002f,0.00000000f);case 112:return new V(0.32005513f,-0.61549056f,0.00000000f);case 114:return new V(0.30277872f,-0.58226687f,0.00000000f);case 116:return new V(0.28392100f,-0.54600191f,0.00000000f);case 118:return new V(0.26376939f,-0.50724864f,0.00000000f);case 120:return new V(0.24261117f,-0.46655995f,0.00000000f);case 122:return new V(0.22073424f,-0.42448896f,0.00000000f);case 124:return new V(0.19842601f,-0.38158846f,0.00000000f);case 126:return new V(0.17597401f,-0.33841145f,0.00000000f);case 128:return new V(0.15366566f,-0.29551101f,0.00000000f);case 130:return new V(0.13178873f,-0.25344002f,0.00000000f);case 132:return new V(0.11063075f,-0.21275127f,0.00000000f);case 134:return new V(0.09047902f,-0.17399800f,0.00000000f);case 136:return new V(0.07162118f,-0.13773310f,0.00000000f);case 138:return new V(0.05434489f,-0.10450947f,0.00000000f);case 140:return new V(0.03893757f,-0.07488012f,0.00000000f);case 142:return new V(0.02568686f,-0.04939783f,0.00000000f);case 144:return new V(0.01488012f,-0.02861559f,0.00000000f);case 146:return new V(0.00680506f,-0.01308680f,0.00000000f);case 148:return new V(0.00174916f,-0.00336397f,0.00000000f);default:return V.zero;}}
 static bool sculpt;
 static void Fit(int id,Mesh fore,V[] bind,Transform local,V wrist,Q rot,Material skin,Material[] materials,int frame){
  bool tool=id==2;
  if(!vis[id])vis[id]=Create(out xr[id]);
  var m=xr[id];m.Clear();int sign=id==1?-1:1;
  using var reader=new BinaryReader(File.OpenRead(Path.Combine(folder,(id==0?"right"+selected:id==1?(leftGrip>2?"right"+leftGrip:"left"):"tool"+selected)+(sculpt&&!tool?"shape.bin":"xr.bin"))));
  int count=reader.ReadInt32();
  var points=new List<V>();var cols=new List<Vector4>();var texcoords=new List<Vector2>();
  var tint=new Vector4(.665f,.354f,.183f,1);
  V Map(V v)=>wrist+rot*new V(sign*(v.x-.012f),v.y,v.z);
  for(int i=0;i<count;i++){
   V q=new V(reader.ReadSingle(),reader.ReadSingle(),reader.ReadSingle());
   float a=1-S(.021f,.06f,q.x);
   if(!tool){q.z*=1+.12f*a;q.y*=1+.125f*a;}
   if(tool){
     var axis=new V(.14145f,.06782f,1).normalized;
     var origin=new V(.026f+.97f*.07293f,-.97f*.028625f,0);
     if(selected<150){var dt=LoadOffset(selected);origin+=dt;}
     var delta=q-origin;
     // Preserve the FBX head in the same orientation as the grip.
   }
   points.Add(Map(q));cols.Add(tint);
  }
  int[] Read(int k=1)=>Enumerable.Range(0,k*reader.ReadInt32()).Select(i=>reader.ReadInt32()).ToArray();
  var tri=Read(3);var group=Read();var loop=Read();
  int uvn=reader.ReadInt32();for(int i=0;i<uvn;i++)texcoords.Add(new Vector2(reader.ReadSingle(),reader.ReadSingle()));
  var faces=new List<int>();var iron=new List<int>();
  for(int i=0;i<group.Length;i++){
   var list=tool && group[i]==1?iron:faces;
   for(int j=0;j<3;j++){
    int k=tri[i*3+(sign==1?j:2-j)];list.Add(k);
    if(!tool && group[i]==1)cols[k]=new Vector4(.80f,.475f,.32f,1);
   }
  }
  if(tool){
   m.vertices=points.ToArray();m.uv=texcoords.ToArray();m.subMeshCount=2;m.SetTriangles(faces,0);m.SetTriangles(iron,1);m.RecalculateNormals();m.RecalculateBounds();vis[id].sharedMaterials=materials;return;
  }
  var fv=fore.vertices;var fn=fore.normals;
  var fc=new List<Vector4>();fore.GetUVs(1,fc);
  // Follow the actual cut boundary, including original vertices between cuts.
  var edges=new Dictionary<(int,int),int>();
  for(int j=0;j<tri.Length;j++){
   int u=tri[j],v=tri[j-j%3+(j+1)%3];var edge=(Min(u,v),Max(u,v));
   edges.TryGetValue(edge,out int occurrences);edges[edge]=occurrences+1;
  }
  var rim=loop.ToHashSet();
  foreach(var pair in edges)if(pair.Value==1 && (rim.Contains(pair.Key.Item1)||rim.Contains(pair.Key.Item2))){
   rim.Add(pair.Key.Item1);rim.Add(pair.Key.Item2);
  }
  loop=rim.ToArray();
  var samples=fc.Where((c,i)=>Abs(bind[i].x)>.748f && Abs(bind[i].x)<.808f && c.x>.15f).ToArray();
  float Median(int n)=>samples.Select(v=>v[n]).OrderBy(v=>v).ElementAt(samples.Length/2);
  var tone=new Vector4(Median(0),Median(1),Median(2),1);
  if(frame==5)Debug.Log($"WRIST {id} {loop.Length} {tone:F4}");
  for(int i=0;i<cols.Count;i++)if(cols[i]==tint)cols[i]=tone;
  tint=tone;
  var ring=new Dictionary<Vector3Int,List<int>>();
  for(int i=0;i<fv.Length;i++){
   var x=sign*bind[i].x-.824f;if(x< (sculpt?-.207f:-.164f))continue;
   V world=local?local.TransformPoint(fv[i]):fv[i];
   V q=Q.Inverse(rot)*(world-wrist);
   var t=S(-.062f,0,x);
   {
    V axis=(wrist-(id==0?arm.lower.position:otherElbow.position)).normalized;
    V handAxis=rot*(sign*V.right);
    Q frameRot=Q.FromToRotation(handAxis,axis)*rot;
    V outer=frameRot*V.up,thumb=frameRot*V.forward;
    V offset=world-wrist;
    float along=V.Dot(offset,axis);
    float amount=S(-.164f,-.062f,x);
    float taper=S(-.169f,0,x);
    float yc=.010f*S(-.19f,-.09f,x)*(1-S(-.07f,0,x));
    float zc=-.012f*S(-.175f,-.08f,x)*(1-S(-.070f,0,x));
    float y=V.Dot(offset,outer)-yc,z=V.Dot(offset,thumb)-zc;
    float ang=Atan2(z/.041f,y/.032f);
    float axial=Lerp(along,x,amount*.94f)-.008f*taper;
    float ry=Lerp(.042f,.026f,taper);
    float rz=Lerp(.048f,.037f,taper);
    float fade=1-S(-.155f,0,x);
    float u=Lerp(V.Dot(offset,outer),ry*Cos(ang)+.006f*fade,amount);
    float v1=Lerp(V.Dot(offset,thumb),rz*Sin(ang)-.006f*fade,amount);
    if(sculpt){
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
    V shaped=wrist+axis*axial+outer*u+thumb*v1;
    // Carry the final ring with the palm and fade the bend up the forearm.
    var section=Q.Slerp(frameRot,rot,S(-.070f,-.002f,x));
    shaped=wrist+section*new V(sign*axial,u,v1);
    q=Q.Inverse(rot)*(shaped-wrist);
   }
   var k=S(-.062f,-.003f,x);
   fc[i]=Vector4.Lerp(fc[i],tint,k);
   fc[i]=new Vector4(fc[i].x,fc[i].y,fc[i].z,Max(fc[i].w,k));
   V v=wrist+rot*q;
   fv[i]=local?local.InverseTransformPoint(v):v;
   if(Abs(x)<.0001f){
    var key=Vector3Int.RoundToInt(bind[i]*100000);
    if(!ring.ContainsKey(key))ring[key]=new List<int>();ring[key].Add(i);
   }
  }
  var seam=new Dictionary<int,List<int>>();
  foreach(var pair in ring){
   var i=pair.Value.First();seam.Add(points.Count,pair.Value);
   points.Add(local?local.TransformPoint(fv[i]):fv[i]);cols.Add(tint);texcoords.Add(fore.uv[i]);
  }
  float Angle(int k){var v=Q.Inverse(rot)*(points[k]-wrist);return Atan2(v.z,v.y);}
  var a1=seam.Keys.OrderBy(Angle).ToArray();var b1=loop.OrderBy(Angle).ToArray();
  for(int j=0;j<b1.Length;j++){
   int a=b1[j],b=b1[(j+1)%b1.Length];
   if(!edges.TryGetValue((Min(a,b),Max(a,b)),out int use)||use!=1)throw new Exception("Invalid palm rim");
  }
  int aidx=0,bidx=0;
  while(aidx<a1.Length||bidx<b1.Length){
   int i=a1[aidx%a1.Length],j=b1[bidx%b1.Length];
   float Next(int[] z,int at)=>at>=z.Length?100:at+1==z.Length?Angle(z[0])+2*PI:Angle(z[at+1]);
   int k=Next(a1,aidx)<Next(b1,bidx)?a1[++aidx%a1.Length]:b1[++bidx%b1.Length];
   var outward=V.ProjectOnPlane(points[i]-wrist,rot*V.right);
   if(V.Dot(V.Cross(points[j]-points[i],points[k]-points[i]),outward)<0)(j,k)=(k,j);
   faces.AddRange(new[]{i,j,k});
  }
  m.vertices=points.ToArray();m.uv=texcoords.ToArray();m.triangles=faces.ToArray();m.RecalculateNormals();
  fore.vertices=fv;fore.RecalculateNormals();var fn2=fore.normals;
  var ns=m.normals;float gap=0;
  foreach(var kv in seam){
   V normal=ns[kv.Key];
   foreach(int i in kv.Value)normal+=local?local.TransformDirection(fn2[i]):fn2[i];
   V direct=Q.Inverse(rot)*(points[kv.Key]-wrist);
   ns[kv.Key]=V.Lerp(normal.normalized,rot*new V(.11f*sign,direct.y/.000729f,direct.z/.001681f).normalized,.72f).normalized;
   foreach(int i in kv.Value){
    fn[i]=local?local.InverseTransformDirection(ns[kv.Key]):ns[kv.Key];
    gap=Max(gap,V.Distance(points[kv.Key],local?local.TransformPoint(fv[i]):fv[i]));
   }
  }
  foreach(int i in loop){
   var direct=Q.Inverse(rot)*(points[i]-wrist);
   ns[i]=V.Lerp(ns[i],rot*new V(0,direct.y/.000625f,direct.z/.001521f).normalized,.70f).normalized;
  }
  for(int i=0;i<fn.Length;i++)if(Abs(bind[i].x)<.8239f)fn[i]=V.Slerp(fn[i],fn2[i],S(.66f,.80f,Abs(bind[i].x))*.82f);
  // One continuous normal field across the wrist and the base of the palm.
  V Blend(V pos,V n){
   var d=Q.Inverse(rot)*(pos-wrist);
   float axial=d.x*sign;
   float f=S(-.052f,-.013f,axial)*(1-S(.010f,.042f,axial));
   var radial=new V(0,d.y/.000676f,d.z/.001444f).normalized;
   radial.x=sign*Lerp(.075f,-.14f,S(-.021f,.029f,axial));
   return V.Slerp(n,rot*radial.normalized,f).normalized;
  }
  for(int i=0;i<ns.Length;i++)ns[i]=Blend(points[i],ns[i]);
  for(int i=0;i<fn.Length;i++)if(Abs(bind[i].x)>.74f)
   fn[i]=local?local.InverseTransformDirection(Blend(local.TransformPoint(fv[i]),local.TransformDirection(fn[i]))):Blend(fv[i],fn[i]);
  foreach(var kv in seam)foreach(int i in kv.Value)fn[i]=local?local.InverseTransformDirection(ns[kv.Key]):ns[kv.Key];
  fore.SetUVs(1,fc);fore.normals=fn;fore.RecalculateBounds();m.normals=ns;m.SetUVs(1,cols);m.RecalculateBounds();vis[id].sharedMaterial=skin;
  Debug.Log(FormattableString.Invariant($"XRJOIN {id} {frame} {ring.Count} {gap*1000:F6}"));
 }



 static Piece[] pieces;
 static float Apply(){
  V e=arm.lower.position, a=(e-arm.upper.position).normalized,b=(arm.hand.position-e).normalized;
  V mid=(a+b).normalized,inside=(b-a).normalized;
  if(inside.sqrMagnitude<.5f)inside=V.Cross(a,V.right).normalized;
  V axis=V.Cross(mid,inside).normalized;
  float angle=V.Angle(a,b),half=angle*Deg2Rad*.5f,flex=S(3,110,angle);
  var sums=new Dictionary<Vector3Int,V>();
  foreach(var p in pieces)p.Bake();
  var edges=new Dictionary<V,List<(Piece p,int i)>>();
  foreach(var p in pieces)for(int i=0;i<p.pos.Length;i++){
   var key=p.pos[i];
   if(!edges.TryGetValue(key,out var group))edges.Add(key,group=new List<(Piece,int)>());
   group.Add((p,i));
  }
  foreach(var piece in pieces){
   var t=piece.upper?arm.upper:arm.lower;
   for(int i=0;i<piece.pos.Length;i++){
    V p=t.TransformPoint(piece.initial[i])-e;
    V dir=piece.upper?a:b;
    float s=V.Dot(p,dir),d=Abs(s);
    if(d>.195f)continue;
    V radius=p-s*dir;
    var roll=Q.FromToRotation(dir,mid);
    V spoke=roll*radius;
    float side=piece.upper?-1:1;
    var neutral=arm.support.rotation*Q.Inverse(t.rotation)*radius;
    spoke=V.Lerp(neutral,spoke,S(0,.103f,d));
    float q=V.Dot(spoke,inside),h=V.Dot(spoke,axis);
    piece.insideDepth[i]=q;
    float inward=S(-.014f,.024f,q);
    float narrow=G(s,.055f);
    float bulk=piece.upper?G(d-.117f,.052f):G(d-.086f,.045f);
    float muscle=S(.003f,.044f,q)*bulk;
    float r=q*(1-.155f*narrow+.075f*bulk)+muscle*(piece.upper?.011f:.004f);
    float lat=h*(1-.12f*narrow+.035f*bulk);
    float outX=d*Cos(half)-r*Sin(half*S(0,.053f,d));
    float outY=d*Sin(half)*S(0,.055f,d)+r*Cos(half*S(0,.053f,d));
    outY-=.0055f*G(s,.024f)*G(h,.024f)*S(-.014f,-.04f,q);
    float u=d*Cos(half)-r*Sin(half);
    float inX=Max(d*.044f,u);
    float inY=d*Sin(half)+r*Cos(half)+.030f*S(.0f,.045f,q)*G(s,.063f);
    float x=side*Lerp(outX,inX,inward),y=Lerp(outY,inY,inward);
    V goal=e+mid*x+inside*y+axis*lat;
    float blend=flex*(1-S(.115f,.174f,d))*(.72f+.13f*S(.0f,.038f,-q)-.14f*S(117,145,angle)*inward);piece.mix[i]=blend;
    piece.pos[i]=V.Lerp(piece.pos[i],goal,blend);
   }
  }
  foreach(var group in edges.Values){
   if(group.Count==1)continue;
   V common=V.zero;foreach(var item in group)common+=item.p.pos[item.i];
   common/=group.Count;
   foreach(var item in group)item.p.pos[item.i]=common;
  }
  foreach(var piece in pieces){
   piece.mesh.vertices=piece.pos;piece.mesh.RecalculateNormals();piece.mesh.RecalculateBounds();
   var ns=piece.mesh.normals;
   for(int i=0;i<ns.Length;i++){var key=Vector3Int.RoundToInt(piece.pos[i]*20000);sums.TryGetValue(key,out var v);sums[key]=v+ns[i];}
  }
  foreach(var piece in pieces){
   var ns=piece.mesh.normals;
   for(int i=0;i<ns.Length;i++)ns[i]=V.Lerp(piece.originalN[i],sums[Vector3Int.RoundToInt(piece.pos[i]*20000)].normalized,piece.mix[i]).normalized;
   piece.mesh.normals=ns;
  }
  return angle;
 }
 static Piece[] all;
 static V shoulder0,wrist0,elbow0;
 static Q lower0,hand0;
 static float maxGap,maxFinger;
 // Blend into a one-sided extension stop over the last ten degrees.
 // Split the angular change around the shoulder-wrist ray.
 static void LimitExtension(V plane){
  V u=(arm.lower.position-arm.upper.position).normalized;
  V l=(arm.hand.position-arm.lower.position).normalized;
  float signed=V.SignedAngle(u,l,plane);
  if(signed>=10)return;
  float next=5f+.05f*Pow(Max(0,signed),2);
  float x=V.Distance(arm.upper.position,arm.lower.position);
  float y=V.Distance(arm.lower.position,arm.hand.position);
  float offset(float degrees)=>Atan2(y*Sin(degrees*Deg2Rad),x+y*Cos(degrees*Deg2Rad))*Rad2Deg;
  Q palm=arm.hand.rotation;
  arm.upper.rotation=Q.AngleAxis(offset(signed)-offset(next),plane)*arm.upper.rotation;
  arm.lower.rotation=Q.AngleAxis(next-signed,plane)*arm.lower.rotation;
  arm.hand.rotation=palm;
 }
 static void ShapeV3(Dictionary<Vector3Int,V> values,Dictionary<Vector3Int,HashSet<Vector3Int>> neighbors,Dictionary<Vector3Int,List<(Piece p,int i)>> nodes, Dictionary<Vector3Int,float> strength){
  V shoulder=arm.upper.position,e=arm.lower.position,a=(e-shoulder).normalized,b=(arm.hand.position-e).normalized;
  V inner=(b-a).normalized,mid=(a+b).normalized,axis=V.Cross(mid,inner).normalized;
  float angle=V.Angle(a,b),deep=S(93,143,angle);
  V outward=(shoulder-arm.upper.parent.position).normalized;
  V front=V.ProjectOnPlane(V.forward,outward).normalized;
  var masks=new Dictionary<Vector3Int,float>();
  foreach(var pair in nodes){
   var k=pair.Key;var n=pair.Value[0];V rest=n.p.rest[n.i];V r=rest-shoulder0;r.x*=sideSign;
   V v=values[k];
   if(r.magnitude<.20f){
    // Soft anterior deltoid and fan of the pectoral insertion.
    float fade=1-S(.115f,.192f,r.magnitude);
    float chest=G(r.x+.042f,.086f)*G(r.y+.016f,.059f);
    float face=S(-.026f,.043f,r.z);
    float fold=chest*face;
    float armPad=G(r.x-.025f,.075f)*G(r.y+.044f,.054f)*S(-.02f,.045f,r.z);
    V shoulderLine=V.ProjectOnPlane(v-shoulder,a);
    v+=fade*(fold*(front*.033f+outward*.006f+V.down*.032f)+armPad*(front*.012f-outward*.006f)+.006f*shoulderLine.normalized*G(r.x-.044f,.052f));
    float shelf=G(r.x+.022f,.075f)*G(r.y+.042f,.041f)*S(-.02f,.045f,r.z);
    v+=shelf*(front*.020f+V.down*.014f);
    if(version4){
     float tendon=G(r.x+.039f,.070f)*G(r.y+.012f,.064f)*face;
     v+=fade*(tendon*(.008f*front-.006f*V.up)+.005f*V.ProjectOnPlane(v-shoulder,a).normalized*G(r.x-.024f,.056f));
    }
    masks[k]=fade*(.46f+.47f*face);
   }
   V t=rest-elbow0;
   if(deep>0 && t.magnitude<.158f){
    float s=sideSign*t.x,d=Abs(s);
    float q=V.Dot(v-e,inner),x=V.Dot(v-e,mid),z=V.Dot(v-e,axis);
    float inside=S(.003f,.044f,n.p.insideDepth[n.i]);
    float w=deep*(1-S(.072f,.135f,d))*inside;
    float floor=.081f+.015f*S(.0f,.065f,d)+.022f*S(.067f,.117f,d)-.016f*S(.009f,.048f,Abs(z));
    float goal=Sign(s)*(.002f*S(0,.026f,d)+.003f*S(.072f,.12f,d));
    v+=w*(inner*Clamp(floor-q,-.008f,.021f)+mid*Clamp(goal-x,-.008f,.008f)*.65f);
    masks[k]=w*.69f;
   }
   values[k]=v;
  }
  for(int pass=0;pass<6;pass++){
   var tmp=new Dictionary<Vector3Int,V>(values);
   foreach(var pair in masks){
    var k=pair.Key;float w=pair.Value;if(w<=0)continue;
    V sum=V.zero;float total=0;
    foreach(var l in neighbors[k]){float c=1f/Max(.007f,(values[k]-values[l]).magnitude);sum+=values[l]*c;total+=c;}
    if(total>0)tmp[k]=V.Lerp(values[k],sum/total,w*.43f);
    strength[k]=Max(strength[k],w);
   }
   foreach(var pair in tmp)values[pair.Key]=pair.Value;
  }
 }

 static void Refine(bool v3){
  var nodes=new Dictionary<Vector3Int,List<(Piece p,int i)>>();
  var neighbors=new Dictionary<Vector3Int,HashSet<Vector3Int>>();
  var strength=new Dictionary<Vector3Int,float>();
  V shoulder=arm.upper.position,wrist=arm.hand.position,e=arm.lower.position;
  V a=(e-shoulder).normalized,b=(wrist-e).normalized,inner=(b-a).normalized;
  V clav=(shoulder-arm.upper.parent.position).normalized;
  V cap=(clav-a).normalized;
  float flex=S(15,120,V.Angle(a,b));
  Q rotLo=arm.lower.rotation*Q.Inverse(lower0),rotH=arm.hand.rotation*Q.Inverse(hand0);
  Q aligned=Q.FromToRotation(rotH*(sideSign*V.right),b)*rotH;
  float rollAngle=V.SignedAngle(rotLo*V.up,aligned*V.up,b);
  foreach(var p in all){
   var keys=p.rest.Select(v=>Vector3Int.RoundToInt(v*100000)).ToArray();
   for(int i=0;i<keys.Length;i++){
    var k=keys[i];
    if(!nodes.ContainsKey(k)){nodes[k]=new List<(Piece,int)>();neighbors[k]=new HashSet<Vector3Int>();}
    nodes[k].Add((p,i));
    V v=p.pos[i],rest=p.rest[i],delta=v-shoulder;
    float ds=(rest-shoulder0).magnitude, dw=(rest-wrist0).magnitude,de=(rest-elbow0).magnitude;
    float sm=0;
    if(ds<.165f){
     float influence=1-S(.075f,.165f,ds);
     float radial=S(-.012f,.056f,V.Dot(delta,cap));
     float along=V.Dot(delta,a);
     V n=V.ProjectOnPlane(delta,a).normalized;
     float lift=Clamp01((1-V.Dot(clav,a))*.66f);
     float pad=G(along-.032f,.084f)*S(-.02f,.055f,V.Dot(delta,clav));
     v+=influence*((.010f+.005f*lift)*radial*cap+.007f*pad*n);
     float front=S(.0f,.05f,delta.z)*G(along-.052f,.066f);
     v+=influence*front*.012f*V.forward;
     sm=.66f*influence;
    }
    if(version4 && p==all[1]){
     float along=sideSign*(rest.x-elbow0.x);
     float weight=S(.032f,.255f,along)*(1-S(.12f,.205f,along));
     v=e+Q.AngleAxis(rollAngle*weight,b)*(v-e);
    }
    if(dw<.143f){
     V offset=rest-wrist0;
     float s=sideSign*offset.x;
     float amount=S(-.142f,-.048f,s)*(1-S(.004f,.041f,s));
     float t=S(-.125f,.025f,s);
     Q section=Q.Slerp(rotLo,rotH,t);
     if(version4){
      Q distributed=Q.AngleAxis(rollAngle*S(-.224f,-.004f,s),b)*rotLo;
      section=Q.Slerp(distributed,rotH,S(-.064f,.028f,s));
     }
     V radial=V.ProjectOnPlane(offset,(sideSign*V.right));
     V line=(s<0?rotLo:rotH)*((sideSign*V.right)*s);
     V handDir=(rotH*(sideSign*V.right)).normalized;
     float curve=Clamp01(V.Angle(b,handDir)/78f);
     line+=(handDir-b)*(.005f*G(s,.027f)*curve);
     V surface=wrist+line+section*(radial*(1.045f+.125f*G(s,.041f)));
     float twist=S(35,120,Q.Angle(rotLo,rotH));
     v=V.Lerp(v,surface,(.58f-.27f*twist)*amount);
     V center=wrist+line;
     V outward=v-center;
     float targetRadius=radial.magnitude*(1+.07f*G(s,.04f));
     float pad=Clamp(targetRadius-outward.magnitude,0,.012f);
     v+=outward.normalized*(pad+.0035f*twist)*amount;
     sm=.36f*amount;
    }
    if(version4 && rollStudy && (p==all[1]||p==all[2])){
     float x=sideSign*(rest.x-elbow0.x);
     float mix=S(.025f,.095f,x)*(1-S(.266f,.308f,x));
     Q q=Q.AngleAxis(rollAngle*S(.022f,.252f,x),b)*rotLo;
     v=V.Lerp(v,e+q*(rest-elbow0),mix);
     sm=Max(sm,mix*.19f);
    }
    if(de<.125f){
     float q=V.Dot(v-e,inner);
     float innerBand=S(-.023f,.038f,q);
     float crease=G(sideSign*(rest.x-elbow0.x),.055f)*innerBand*flex;
     v+=inner*crease*(.013f+.016f*S(100,145,V.Angle(a,b)));
     sm=Max(sm,flex*(1-S(.06f,.125f,de))*(.21f+.58f*innerBand));
    }
    if((p==all[0]||p==all[1]) && de<.185f){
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
    p.pos[i]=v;strength[k]=sm;
   }
   var tri=p.mesh.triangles;
   for(int t=0;t<tri.Length;t+=3)for(int j=0;j<3;j++){
    var k=keys[tri[t+j]];var l=keys[tri[t+(j+1)%3]];
    neighbors[k].Add(l);neighbors[l].Add(k);
   }
  }
  var values=new Dictionary<Vector3Int,V>();
  foreach(var entry in nodes){
   V v=V.zero;foreach(var n in entry.Value)v+=n.p.pos[n.i];
   values[entry.Key]=v/entry.Value.Count;
  }
  for(int pass=0;pass<3;pass++){
   var tmp=new Dictionary<Vector3Int,V>(values);
   foreach(var kv in neighbors){
    var k=kv.Key;if(strength[k]<=0)continue;
    V sum=V.zero;float total=0;
    foreach(var l in kv.Value){float w=1f/Max(.006f,(values[k]-values[l]).magnitude);sum+=w*values[l];total+=w;}
    if(total>0)tmp[k]=V.Lerp(values[k],sum/total,strength[k]*(pass==0?.69f:.38f));
   }
   values=tmp;
  }
  if(v3)ShapeV3(values,neighbors,nodes,strength);
  foreach(var kv in nodes)foreach(var n in kv.Value){
   if(n.p==all[2]&&n.p.rest[n.i].x>wrist0.x+.06f)maxFinger=Max(maxFinger,V.Distance(n.p.pos[n.i],values[kv.Key]));
   n.p.pos[n.i]=values[kv.Key];
  }
  var normals=new Dictionary<Piece,V[]>();
  foreach(var p in all){p.mesh.vertices=p.pos;p.mesh.RecalculateBounds();p.mesh.RecalculateNormals();normals[p]=p.mesh.normals;}
  var rawNormals=normals.ToDictionary(x=>x.Key,x=>(V[])x.Value.Clone());
  foreach(var kv in nodes){
   V avg=V.zero;foreach(var n in kv.Value)avg+=normals[n.p][n.i];
   foreach(var n in kv.Value){
    var smoothNormal=avg.normalized;
    maxGap=Max(maxGap,V.Distance(n.p.pos[n.i],kv.Value[0].p.pos[kv.Value[0].i]));
    float amount=Max(n.p.mix[n.i],Min(1,strength[kv.Key]*1.65f));
    if(version4 && reference && (n.p==all[1]||n.p==all[2])){
     float x=n.p.rest[n.i].x;
     amount=Max(amount,S(elbow0.x+.02f,elbow0.x+.10f,x)*(1-S(wrist0.x+.03f,wrist0.x+.07f,x)));
    }
    if(v3){
     float radius=(n.p.rest[n.i]-shoulder0).magnitude;
     if(radius<.17f){
      V neighborsN=V.zero;
      foreach(var other in neighbors[kv.Key]){
       var entry=nodes[other][0];neighborsN+=rawNormals[entry.p][entry.i].normalized;
      }
      smoothNormal=V.Lerp(avg.normalized,neighborsN.normalized,.43f*(1-S(.085f,.17f,radius)));
     }
    }
    normals[n.p][n.i]=V.Lerp(n.p.originalN[n.i],smoothNormal,amount).normalized;
   }
  }
  foreach(var p in all)p.mesh.normals=normals[p];
 }

 static V Wrist(Q palm,V dir)=>Q.Inverse(palm*Q.Inverse(hand0))*dir.normalized;
 static float Bend(V h)=>Asin(Clamp(h.y,-1,1))*Rad2Deg;
 static float Deviation(V h)=>Atan2(h.z,h.x)*Rad2Deg;
 static float Soft(float x,float limit){
  float t=Abs(x);return Sign(x)*(t<limit-5?t:limit-5+5*TanhSafe((t-limit+5)/5));
 }
 static float TanhSafe(float v)=>(float)Math.Tanh(v);
 static float worstGrip,worstTool;
 static void Balance(int job,WorkEquipment gear,V plane){
  V sh=arm.upper.position,el=arm.lower.position,wr=arm.hand.position;
  Q palm=arm.hand.rotation;
  V aim=(wr-el).normalized;
  V h=Wrist(palm,aim);
  if(job>=3){
   float pitch=Soft(Bend(h),16)*Deg2Rad,yaw=Soft(Deviation(h),15)*Deg2Rad;
   V local=new V(Cos(pitch)*Cos(yaw),Sin(pitch),Cos(pitch)*Sin(yaw));
   if(job>=7){
    arm.hand.rotation=Q.FromToRotation(palm*Q.Inverse(hand0)*local,aim)*palm;
    handsUpdate();
    return;
   }
   Q turn=Q.FromToRotation(aim,palm*Q.Inverse(hand0)*local);
   arm.upper.rotation=Q.Slerp(Q.identity,turn,.42f)*arm.upper.rotation;
   arm.lower.rotation=Q.Slerp(Q.identity,turn,.58f)*arm.lower.rotation;
   arm.hand.rotation=palm;
   if(V.Angle(arm.lower.position-sh,arm.hand.position-arm.lower.position)<5f)LimitExtension(plane);
   handsUpdate();
   return;
  }
  Transform prop=gear.props[job].transform;
  V anchor=arm.socket.position,handle=prop.up,tool=prop.position;
  Q toolRotation=prop.rotation;
  float L=(el-sh).magnitude,M=(wr-el).magnitude;
  V pole=V.ProjectOnPlane(el-sh,wr-sh).normalized;
  float best=1e9f,bestRoll=0,bestSwing=0;
  Q bestPalm=palm;V bestEl=el,bestWr=wr;
  void Test(float roll,float swing){
   Q r=Q.AngleAxis(roll,handle);
   V w=anchor+r*(wr-anchor),line=w-sh;
   float len=line.magnitude;
   if(len>=L+M-.0005f || len<=Abs(L-M)+.002f)return;
   line/=len;
   float x=(len*len+L*L-M*M)/(2*len);
   V side=Q.AngleAxis(swing,line)*V.ProjectOnPlane(pole,line).normalized;
   V e=sh+line*x+side*Sqrt(Max(0,L*L-x*x));
   V local=Wrist(r*palm,w-e);
   float p=Abs(Bend(local)),d=Abs(Deviation(local));
   float sq(float v)=>v*v;
   float score=12*sq(Max(0,p-18))+7*sq(Max(0,d-20))+.16f*sq(p)+.1f*sq(d)+.022f*sq(roll)+.22f*sq(swing)+15*sq(Max(0,Abs(swing)-27))+8000*sq(Max(0,.204f-e.x));
   if(score<best){best=score;bestPalm=r*palm;bestEl=e;bestWr=w;bestRoll=roll;bestSwing=swing;}
  }
  for(int r=-100;r<=100;r+=5)for(int t=-50;t<=50;t+=5)Test(r,t);
  for(float step=1;step>.02f;step*=.2f){
   float r=bestRoll,t=bestSwing;
   for(int i=-5;i<=5;i++)for(int k=-5;k<=5;k++)Test(r+step*i,t+step*k);
  }
  arm.upper.rotation=Q.FromToRotation(el-sh,bestEl-sh)*arm.upper.rotation;
  arm.lower.rotation=Q.FromToRotation(arm.hand.position-arm.lower.position,bestWr-bestEl)*arm.lower.rotation;
  arm.hand.rotation=bestPalm;handsUpdate();
  prop.SetPositionAndRotation(tool,toolRotation);
  worstGrip=Max(worstGrip,V.Distance(anchor,arm.socket.position));
  worstTool=Max(worstTool,V.Distance(tool,prop.position));
  if(!fast)Debug.Log(FormattableString.Invariant($"GRIP {job} {bestRoll:F2} {bestSwing:F2}"));
 }
 static void handsUpdate()=>arm.Apply();
 static bool version4,reference,rollStudy;
 static bool fast=false;

 static Texture2D skinMap; static V grip0;
 static Q relative0,baseUpper;
 static void Solve(int f, Transform t){
  V[] a=File.ReadAllLines(Path.Combine(folder,$"target{f}.txt")).Select(line=>{
   var n=line.Split(',').Select(x=>float.Parse(x,System.Globalization.CultureInfo.InvariantCulture)).ToArray();
   return new V(n[0],n[1],n[2]);}).ToArray();
  var sh=arm.upper.position;
  // Same contact phase as V5. Build an orthogonal frame on the flexion plane.
  float drive=f<=5?S(0,5,f):1-S(7,22,f);
  float load=f<=5?S(0,4.6f,f):1-S(6,23,f);
  float shoulder=Lerp(14,32,load);
  float bend=Lerp(109,28,drive);
  float wrist=Lerp(2,-8,drive);
  float yaw=-12;
  V lateral=Q.AngleAxis(yaw,V.up)*V.right;
  V ahead=Q.AngleAxis(yaw,V.up)*V.forward;
  V Aim(float pitch)=>ahead*Cos(pitch*Deg2Rad)+V.up*Sin(pitch*Deg2Rad);
  Q Frame(float pitch)=>Q.LookRotation(V.Cross(Aim(pitch),lateral),lateral);
  float pitch=shoulder-90+bend;
  arm.upper.rotation=Frame(shoulder-90)*baseUpper;
  arm.lower.rotation=Frame(pitch)*lower0;
  Q palm=Frame(pitch+wrist);
  arm.hand.rotation=palm*hand0;
  handsUpdate();
  V fore=(arm.hand.position-arm.lower.position).normalized;
  V flexAxis=V.Cross(fore,arm.lower.position-sh).normalized;
  var palmNormal=-(palm*V.up);
  Debug.Log(FormattableString.Invariant($"NEUTRAL {f} {palmNormal.x:F6} {palmNormal.y:F6} {palmNormal.z:F6} {V.Angle(flexAxis,palm*V.up):F3} {V.Angle(fore,palm*V.right):F3} {V.Angle(arm.lower.position-sh,fore):F3}"));
 }
 static Dictionary<Vector3Int,List<(int m,int i)>> nodeCache;
 static Dictionary<(int,int),HashSet<(int,int)>> adjCache;
 static void Join(int frame,(SkinnedMeshRenderer sk,Mesh geo)[] others){
  var meshes=all.Select(x=>x.mesh).Concat(others.Select(x=>x.geo)).ToArray();
  var names=all.Select(x=>x.skin.name).Concat(others.Select(x=>x.sk.name)).ToArray();
  var points=meshes.Select(x=>x.vertices).ToArray();
  var normal=meshes.Select(x=>x.normals).ToArray();
  var rest=bindAll;
  var nodes=nodeCache??new Dictionary<Vector3Int,List<(int m,int i)>>();
  for(int m=0;m<meshes.Length;m++)for(int i=0;i<points[m].Length;i++){
   if(m>=4){var tr=others[m-4].sk.transform;points[m][i]=tr.TransformPoint(points[m][i]);normal[m][i]=tr.TransformDirection(normal[m][i]);}
   if(nodeCache!=null)continue;var k=Vector3Int.RoundToInt(rest[m][i]*100000);
   if(!nodes.ContainsKey(k))nodes.Add(k,new List<(int,int)>());
   nodes[k].Add((m,i));
  }
  nodeCache=nodes;var maskNeck=new List<(int m,int i,float w)>();
  // Share the neck bend across the collar instead of pivoting the head as a rigid plug.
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
  var seams=nodes.Values.Where(g=>g.Count>1 && (g.Select(n=>n.m).Distinct().Count()>1 || !names[g[0].m].EndsWith("_Head"))).ToList();
  var mask=points.Select(x=>new float[x.Length]).ToArray();
  foreach(var g in seams){
   V avg=V.zero;foreach(var n in g)avg+=points[n.m][n.i];avg/=g.Count;
   foreach(var n in g){points[n.m][n.i]=avg;mask[n.m][n.i]=1;}
  }
  var adj=adjCache??new Dictionary<(int,int),HashSet<(int,int)>>();if(adjCache==null)
  for(int m=0;m<meshes.Length;m++){
   var tri=meshes[m].triangles;
   for(int j=0;j<tri.Length;j++){
    var k=(m,tri[j]);
    if(!adj.ContainsKey(k))adj[k]=new HashSet<(int,int)>();
    for(int q=0;q<3;q++)adj[k].Add((m,tri[j-j%3+q]));
   }
  }
  adjCache=adj;  // Fair the collar as one surface across UV splits and both modular pieces.
  var rim=nodes.Where(k=>{
   var n=k.Value[0];var r=rest[n.m][n.i];
   return (names[n.m].EndsWith("_Head")||names[n.m].EndsWith("_Torso"))&&Abs(r.y-1.539f)<.024f&&Abs(r.x)<.139f&&r.z<-.024f;
  }).ToArray();
  for(int step=0;step<5;step++){
   var targets=new V[rim.Length];
   for(int j=0;j<rim.Length;j++){
    var group=rim[j].Value;var first=group[0];var r=rest[first.m][first.i];V p=points[first.m][first.i];
    V sum=V.zero;float total=0;
    var seen=new HashSet<Vector3Int>();
    foreach(var n in group)if(adj.TryGetValue(n,out var list))foreach(var v in list){
     var key=Vector3Int.RoundToInt(rest[v.Item1][v.Item2]*100000);
     if(!seen.Add(key))continue;
     var diff=points[v.Item1][v.Item2]-p;
     if(diff.sqrMagnitude<1e-10f)continue;
     float weight=1/Max(.004f,diff.magnitude);sum+=diff*weight;total+=weight;
    }
    float maskR=G(r.y-1.539f,.015f)*S(.028f,.065f,Abs(r.x))*(1-S(.106f,.139f,Abs(r.x)));
    targets[j]=p+maskR*V.ClampMagnitude(.64f*sum/Max(.1f,total),.0035f);
   }
   for(int j=0;j<rim.Length;j++)foreach(var n in rim[j].Value)points[n.m][n.i]=targets[j];
  }


  foreach(var g in seams){
   V v=points[g[0].m][g[0].i],avg=V.zero;float total=0;
   foreach(var n in g)foreach(var other in adj[n]){
    V d=points[other.Item1][other.Item2]-v;
    if(d.magnitude<.00001f)continue;
    avg+=d.normalized;total+=1/d.magnitude;
   }
   if(total>0)foreach(var n in g)points[n.m][n.i]=v+V.ClampMagnitude(.46f*avg/total,.002f);
  }
  for(int m=0;m<meshes.Length;m++){
   var tri=meshes[m].triangles;
   for(int step=0;step<2;step++){
    float[] next=(float[])mask[m].Clone();
    for(int k=0;k<tri.Length;k+=3)for(int j=0;j<3;j++)for(int l=0;l<3;l++)
     next[tri[k+j]]=Max(next[tri[k+j]],.54f*mask[m][tri[k+l]]);
    mask[m]=next;
   }
   meshes[m].vertices=points[m];meshes[m].RecalculateNormals();
   var fresh=meshes[m].normals;
   foreach(var z in maskNeck)if(z.m==m)normal[m][z.i]=V.Slerp(normal[m][z.i],fresh[z.i],.53f*z.w);
   for(int i=0;i<fresh.Length;i++)normal[m][i]=V.Lerp(normal[m][i],fresh[i],mask[m][i]).normalized;
  }
  for(int step=0;step<2;step++){
   var tmp=normal.Select(v=>(V[])v.Clone()).ToArray();
   foreach(var kv in adj){
    var (m,i)=kv.Key;
    if(mask[m][i]<=0 || names[m].EndsWith("_Head"))continue;
    V sum=V.zero;foreach(var n in kv.Value)sum+=tmp[n.Item1][n.Item2];
    normal[m][i]=V.Slerp(tmp[m][i],sum.normalized,.52f*mask[m][i]).normalized;
   }
  }
  var colors=meshes.Select((mesh,m)=>mesh.uv.Select((uv,i)=>{
   Color c=skinMap.GetPixelBilinear(uv.x,uv.y,2).linear;
   return new Vector4(c.r,c.g,c.b,mask[m][i]);
  }).ToArray()).ToArray();
  foreach(var g in seams){
   Vector4 sum=Vector4.zero;int count=0;
   foreach(var n in g)if(!names[n.m].EndsWith("_Head")){sum+=colors[n.m][n.i];count++;}
   if(count>0)foreach(var n in g)colors[n.m][n.i]=sum/count;
  }
  for(int m=0;m<meshes.Length;m++)if(names[m].EndsWith("_Head")||names[m].EndsWith("_Torso")){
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
  for(int m=0;m<meshes.Length;m++)meshes[m].SetUVs(1,colors[m].ToList());
  foreach(var entry in seams.GroupBy(g=>string.Join("+",g.Select(n=>names[n.m]).Distinct()))){
   float gap=0,angle=0;
   foreach(var g in entry){
    V avg=V.zero;foreach(var n in g)avg+=normal[n.m][n.i];avg=avg.normalized;
    foreach(var n in g){angle=Max(angle,V.Angle(normal[n.m][n.i],avg));normal[n.m][n.i]=avg;gap=Max(gap,V.Distance(points[n.m][n.i],points[g[0].m][g[0].i]));}
   }
   if(gap>.00001f)throw new Exception("Open seam");if(frame==5)Debug.Log($"JOIN {entry.Key} {entry.Count()} {gap} {angle}");
  }
  for(int m=0;m<meshes.Length;m++){
   if(m>=4){var tr=others[m-4].sk.transform;for(int i=0;i<points[m].Length;i++){points[m][i]=tr.InverseTransformPoint(points[m][i]);normal[m][i]=tr.InverseTransformDirection(normal[m][i]);}}
   meshes[m].vertices=points[m];meshes[m].normals=normal[m];meshes[m].RecalculateBounds();
  }
 }
 
static Matrix4x4 trunk,cervical,skull; static V[][] bindAll;
 static bool quick=Environment.GetEnvironmentVariable("MV_QUICK")=="1";
 public static void Run(){
  var root=O.Instantiate(Load<GameObject>("Assets/unity-ready/humano_base/Trabajos/PF_Humano_Trabajos.prefab"));
  var hands=root.GetComponent<HumanWorkPose>();arm=hands.right;var gear=root.GetComponent<WorkEquipment>();
  var skins=root.GetComponentsInChildren<SkinnedMeshRenderer>();
  Debug.Log("TRIAL "+string.Join(",",skins.Select(k=>k.name)));
  pieces=new[]{"Arm_R","Forearm_R"}.Select(n=>new Piece(skins.Single(k=>k.name.EndsWith("_"+n)),n=="Arm_R")).ToArray();
  all=pieces.Concat(new[]{"Hand_R","Torso"}.Select(n=>new Piece(skins.Single(k=>k.name.EndsWith("_"+n)),false))).ToArray();
  shoulder0=arm.upper.position;wrist0=arm.hand.position;elbow0=arm.lower.position;lower0=arm.lower.rotation;hand0=arm.hand.rotation;
  Debug.Log($"TRIAL bind {shoulder0:F3} {elbow0:F3} {wrist0:F3} "+string.Join(" ",all.Select(p=>p.rest[0].ToString("F3"))));
  arm=hands.left;otherElbow=arm.lower;leftUpper=arm.upper.rotation;ls=arm.upper.position;le=arm.lower.position;lw=arm.hand.position;leftLower=arm.lower.rotation;leftPalm=arm.hand.rotation;
  leftParts=new[]{"Arm_L","Forearm_L","Hand_L","Torso"}.Select(n=>new Piece(skins.Single(k=>k.name.EndsWith("_"+n)),n=="Arm_L")).ToArray();
  arm=hands.right;
  var others=skins.Where(k=>!all.Any(o=>o.skin==k)).Select(sk=>{
    var tmp=new GameObject(sk.name+" sample");var geo=new Mesh();tmp.AddComponent<MeshFilter>().sharedMesh=geo;
    tmp.AddComponent<MeshRenderer>().sharedMaterials=sk.sharedMaterials;
    tmp.transform.SetParent(sk.transform,false);sk.enabled=false;return (sk,geo);}).ToArray();
  bindAll=all.Select(x=>x.rest).Concat(others.Select(x=>{
   var mat=x.sk.bones[0].localToWorldMatrix*x.sk.sharedMesh.bindposes[0];
   return x.sk.sharedMesh.vertices.Select(v=>mat.MultiplyPoint3x4(v)).ToArray();
  })).ToArray();
  var renderers=all.Select(x=>x.rend).Concat(others.Select(x=>x.geo==null?null:GameObject.Find(x.sk.name+" sample").GetComponent<MeshRenderer>())).ToArray();
  var originals=renderers.Select(x=>x.sharedMaterials).ToArray();
  var body=originals.SelectMany(x=>x).First(mat=>mat.name.Contains("Humano_Body"));
  var copy=new Material(body);
  var tex=new Texture2D(2,2,TextureFormat.RGB24,true);
  tex.LoadImage(File.ReadAllBytes(AssetDatabase.GetAssetPath(body.GetTexture("_BaseMap"))));
  int width=tex.width,height=tex.height;
  Color32[] col=tex.GetPixels32(),dest=(Color32[])col.Clone();
  int[] offsets={1,width,width+1,width-1};
  for(int y=4;y<height-4;y++)for(int x=4;x<width-4;x++){
   int idx=y*width+x;
   var c=col[idx];
   if(c.r<86 || c.r<c.b+15)continue;
   float best=0;Color color=c;
   foreach(int offset in offsets){
    int step=offset*3;
    Color32 l=col[idx-step],r=col[idx+step];
    if(Abs(l.r-r.r)>22 || Abs(l.g-r.g)>23 || Abs(l.b-r.b)>24)continue;
    float diff=Abs(l.r+r.r-2*c.r)*.5f+Abs(l.g+r.g-2*c.g)*.5f;
    if(diff>best){best=diff;color=((Color)l+(Color)r)*.5f;}
   }
   dest[idx]=Color.Lerp(c,color,.91f*S(9,36,best));
  }
  tex.SetPixels32(dest);tex.Apply();copy.shader=Load<Shader>("Assets/unity-ready/humano_base/Editor/ArmWristSkin.shader");
  copy.SetTexture("_BaseMap",tex);skinMap=tex;
  var cleaned=originals.Select(ms=>ms.Select(mat=>mat==body?copy:mat).ToArray()).ToArray();
  var restU=arm.upper.rotation;baseUpper=restU;var restL=arm.lower.rotation;var restH=arm.hand.rotation;
  var refDir=(arm.lower.position-arm.upper.position).normalized;
  var cam=new GameObject("Camera").AddComponent<Camera>();cam.orthographic=true;
  var sun=new GameObject("Sun").AddComponent<Light>();sun.type=LightType.Directional;
  var dv=new GameObject("Look").AddComponent<DirectorVisual>();dv.ajustes=O.Instantiate(Load<AjustesVisuales>("Assets/_MV/Visual/AjustesVisuales.asset"));dv.sol=sun;dv.camara=cam;dv.Aplicar();
  cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.18f,.21f,.24f);
  int size=quick?540:900;
  var rt=new RenderTexture(size,size,24);cam.targetTexture=rt;
  var img=new Texture2D(size,size,TextureFormat.RGB24,false);
  var bones=skins.SelectMany(sk=>sk.bones).Distinct().ToDictionary(t=>t.name);
  Debug.Log("BONES "+string.Join(",",bones.Keys));
  var bind=bones.Values.ToDictionary(t=>t,t=>t.localRotation);
  var hips=bones["Hips"];var center=hips.position;
  void Spin(string bone,Q delta){var t=bones[bone];t.rotation=delta*t.rotation;}
  var raw=File.ReadAllLines(Path.Combine(folder,"stride.csv")).Select(line=>line.Split(',').Select(x=>float.Parse(x,System.Globalization.CultureInfo.InvariantCulture)).ToArray()).ToArray();
  foreach(var prop in gear.props)if(prop)prop.gameObject.SetActive(false);
  Debug.Log("ORIGINAL_ACTIVE "+string.Join(",",skins.Where(sk=>sk.enabled).Select(sk=>sk.name)));
  foreach(var sk in skins)sk.enabled=false;
  foreach(var p in all)p.rend.sharedMaterial=copy;
  foreach(var o in others)if(!o.sk.name.EndsWith("_Head"))GameObject.Find(o.sk.name+" sample").GetComponent<MeshRenderer>().sharedMaterial=copy;
  var feet=others.Where(o=>o.sk.name.Contains("_Foot")).ToArray();
  foreach(var z in others)if(z.sk.name.EndsWith("_Head")){
   var mr=GameObject.Find(z.sk.name+" sample").GetComponent<MeshRenderer>();
   mr.sharedMaterials=mr.sharedMaterials.Select(mat=>{
    Debug.Log("FACE "+mat.name);
    var face=new Material(mat);face.shader=copy.shader;return face;
   }).ToArray();
  }
  var initial=bones.ToDictionary(p=>p.Key,p=>p.Value.worldToLocalMatrix);
  var clips=gear.clips.ToList();
  foreach(var path in AssetDatabase.GetAllAssetPaths().Where(path=>path.StartsWith("Assets/")&&(Path.GetFileName(path).StartsWith("A_Humano_")&&path.EndsWith(".fbx")||Path.GetFileName(path).StartsWith("A_Hald_")&&path.EndsWith(".anim"))).OrderBy(x=>x)){
   foreach(var c in AssetDatabase.LoadAllAssetsAtPath(path).OfType<AnimationClip>().Where(c=>!c.name.StartsWith("__preview__")&&c.isHumanMotion))clips.Add(c);
  }
  var start=int.Parse(Environment.GetEnvironmentVariable("MV_FIRST")??"0");
  var last=int.Parse(Environment.GetEnvironmentVariable("MV_LAST")??"999");
  var info=new List<string>();
  for(int j=0;j<clips.Count;j++){
   var c=clips[j];info.Add(FormattableString.Invariant($"{j}|{c.name}|{c.length:F6}|{c.frameRate}|{c.isLooping}|{Max(2,RoundToInt(c.length*30))}|{AssetDatabase.GetAssetPath(c)}|{string.Join(",",c.events.Select(e=>e.functionName+"@"+e.time.ToString(System.Globalization.CultureInfo.InvariantCulture)))}"));
  }
  File.WriteAllLines(Path.Combine(folder,"clips.txt"),info);
  var neckOnly=Environment.GetEnvironmentVariable("MV_NECK")=="1";
  var qa=new StreamWriter(Path.Combine(folder,"measure"+start+".txt"));
  qa.AutoFlush=true;
  if(AnimationMode.InAnimationMode())throw new Exception("Animation preview active");
  AnimationMode.StartAnimationMode();
  try{
  for(int idx=start;idx<=clips.Count&&idx<=last;idx++){
   if(idx!=clips.Count)continue;
   neckOnly=idx==clips.Count;
   int j=neckOnly?0:idx;
   var clip=clips[j];var total=Max(2,RoundToInt(clip.length*30));
   if(neckOnly)total=180;
   Debug.Log("PLAY "+idx+" "+clip.name);
   V[] prevR=null,prevL=null;Q prevQ=Q.identity,prevB=Q.identity;
   foreach(int f in (quick?new[]{0,total/2,total-1}:Enumerable.Range(0,total))){
    float phase=(float)f/total;
    if(!neckOnly){
     AnimationMode.BeginSampling();
     try{AnimationMode.SampleAnimationClip(root,clip,phase*clip.length);}finally{AnimationMode.EndSampling();}
     gear.Apply(j<7?j:-1,phase);
    }else{
     foreach(var kv in bind)kv.Key.localRotation=kv.Value;
     hips.position=center;
     gear.Apply(-1,0);
     float pulse(float k,int a,int b,int c,int d)=>S(a,b,k)-S(c,d,k);
     float look(float k)=>pulse(k,4,22,32,55)-pulse(k,43,65,75,97);
     float nod(float k)=>pulse(k,95,108,112,124)-.72f*pulse(k,121,132,137,148);
     float tilt(float k)=>pulse(k,142,155,162,177);
     Spin("Spine",Q.Euler(1.4f*nod(f-5),4*look(f-6),2*tilt(f-3)));
     Spin("Chest",Q.Euler(2*nod(f-4),9*look(f-4),1.6f*tilt(f-2)));
     Spin("Neck",Q.Euler(9*nod(f-2),20*look(f-2),-3*look(f-2)+9*tilt(f-1)));
     Spin("Head",Q.Euler(15*nod(f),24*look(f),3.7f*look(f)+6*tilt(f)));
     foreach(int side in new[]{1,-1}){
      var a=side==1?hands.right:hands.left;var restUpper=a.upper.rotation;
      a.upper.parent.rotation=Q.AngleAxis(-side*13,V.forward)*a.upper.parent.rotation;
      a.upper.rotation=Q.AngleAxis(-side*79,V.forward)*restUpper;
      a.lower.rotation=Q.AngleAxis(-14,V.right)*a.lower.rotation;
     }
    }
    hands.Apply();
   Matrix4x4 Delta(string key)=>bones[key].localToWorldMatrix*initial[key];
   trunk=Delta("Chest");cervical=Delta("Neck");skull=Delta("Head");
   foreach(var other in others)other.sk.BakeMesh(other.geo);
   foreach(var part in all){part.Bake();part.mesh.vertices=part.pos;part.mesh.RecalculateBounds();}
   version4=true;Apply();Refine(true);Left(hands,others);Join(f,others);
   var foreL=others.First(z=>z.sk==leftParts[1].skin);
   all[2].rend.enabled=false;
   GameObject.Find(leftParts[2].skin.name+" sample").GetComponent<MeshRenderer>().enabled=false;
   sculpt=true;
   selected=2;leftGrip=2;
   if(!neckOnly){
    if(j<3){selected=190;if(j<2)leftGrip=190;}
    if(j==3)selected=leftGrip=166;
    if(j==4)selected=150+2*RoundToInt(7*arm.strength);
    if(j==5){selected=190;leftGrip=164;}
    if(j>=7&&!clip.name.Contains("Reposo")&&!clip.name.Contains("Andar"))selected=leftGrip=184;
   }
   Q Pose(HumanWorkPose.Arm a,Q rest,int sign){
    var q=a.hand.rotation*Q.Inverse(rest);var dir=(a.hand.position-a.lower.position).normalized;
    var align=Q.FromToRotation(q*(sign*V.right),dir)*q;
    return Q.RotateTowards(align,q,38);
   }
   Q palm=Pose(arm,hand0,1),lp=Pose(hands.left,leftPalm,-1);
   V Grip(HumanWorkPose.Arm a,Q q,int sign)=>a.hand.position+q*new V(sign*.06093f,-.028625f,0);
   if(!neckOnly&&j<3){
    Transform prop=gear.props[j].transform;
    var pivot=Grip(arm,palm,1);var y=palm*new V(.14145f,.06782f,1).normalized;
    if(j<2){var to=Grip(hands.left,lp,-1)-pivot;y=(j==0?1:-1)*to.normalized;}
    prop.position=pivot;prop.rotation=Q.FromToRotation(prop.up,y)*prop.rotation;
   }
   Fit(0,all[1].mesh,all[1].rest,null,arm.hand.position,palm,copy,null,f);
   Fit(1,foreL.geo,leftParts[1].rest,foreL.sk.transform,hands.left.hand.position,lp,copy,null,f);
   if(skins.Any(sk=>sk.enabled))throw new Exception("Duplicate source skin");
   float Check(V[] v,ref V[] prior,Q q,V wrist){
    var inv=Q.Inverse(q);float peak=0;
    for(int k=0;k<v.Length;k++){v[k]=inv*(v[k]-wrist);if(prior!=null)peak=Max(peak,V.Distance(v[k],prior[k]));}
    prior=v;return peak*1000;
   }
   float dr=Check(all[1].mesh.vertices,ref prevR,arm.lower.rotation,arm.hand.position);
   float dl=Check(foreL.geo.vertices.Select(v=>foreL.sk.transform.TransformPoint(v)).ToArray(),ref prevL,hands.left.lower.rotation,hands.left.hand.position);
   float delta=f==0?0:Max(Q.Angle(prevQ,Q.Inverse(arm.lower.rotation)*palm),Q.Angle(prevB,Q.Inverse(hands.left.lower.rotation)*lp));
   prevQ=Q.Inverse(arm.lower.rotation)*palm;prevB=Q.Inverse(hands.left.lower.rotation)*lp;
   var soles=feet.Select(o=>o.geo.vertices.Min(v=>o.sk.transform.TransformPoint(v).y)).ToArray();
   qa.WriteLine(FormattableString.Invariant($"{idx} {f} {dr:F4} {dl:F4} {delta:F3} {soles.Min():F5} {soles.Max():F5} {hips.position.x:F4} {hips.position.y:F4} {hips.position.z:F4}"));
   if(neckOnly&&f==70){
    using var file=new BinaryWriter(File.Create(Path.Combine(folder,"neck70.bin")));
    foreach(int m in new[]{3,Array.FindIndex(others,v=>v.sk.name.EndsWith("_Head"))+4}){
     var mesh=m==3?all[m].mesh:others[m-4].geo;
     file.Write(mesh.vertexCount);
     foreach(var a in new[]{bindAll[m],mesh.vertices,mesh.normals})foreach(var v in a){file.Write(v.x);file.Write(v.y);file.Write(v.z);}
     file.Write(mesh.triangles.Length);foreach(int i in mesh.triangles)file.Write(i);
    }
   }
   for(int view=0;view<2;view++){
    var eye=view==0?new V(.95f,.27f,3):new V(3,.45f,.42f);
    var target=new V(0,.925f,.06f);
    cam.orthographicSize=1.075f;
    if(j<3){target=new V(0,1.08f,.24f);cam.orthographicSize=1.39f;}
    if(j==5){target=new V(0,.78f,.20f);cam.orthographicSize=.88f;}
    if(j==6){target=new V(0,.23f,-.89f);cam.orthographicSize=1.11f;eye=view==0?new V(1,3,.18f):new V(3,1,.28f);}
    if(clip.name.Contains("Muerte")||clip.name.Contains("Caer")||clip.name.Contains("Herido")||clip.name.Contains("Levant")){cam.orthographicSize=1.26f;target.y=.83f;eye=view==0?new V(1,1.2f,3):new V(3,1,.46f);}
    if(neckOnly){target=new V(0,1.52f,0);cam.orthographicSize=.386f;eye=view==0?new V(.35f,.2f,3):new V(3,.23f,.58f);}
    cam.transform.position=target+eye;cam.transform.LookAt(target);
    if(f==0&&view==0)cam.Render();cam.Render();RenderTexture.active=rt;img.ReadPixels(new Rect(0,0,size,size),0,0);img.Apply();
    string key=neckOnly?"neck":$"a{j:00}";
    File.WriteAllBytes(Path.Combine(folder,$"{key}_{view}_{f:000}.png"),img.EncodeToPNG());
   }
  }
  }
  }finally{qa.Dispose();AnimationMode.StopAnimationMode();}
 }
}
