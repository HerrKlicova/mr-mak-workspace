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
public static class ArmTrial{
 static string folder=Environment.GetEnvironmentVariable("ARM_OUT");
 static T Load<T>(string p) where T:O=>AssetDatabase.LoadAssetAtPath<T>(p);
 static float S(float a,float b,float x)=>SmoothStep(0,1,InverseLerp(a,b,x));
 static float G(float x,float w)=>Exp(-x*x/(w*w));
 static HumanWorkPose.Arm arm;
 class Piece {
  public SkinnedMeshRenderer skin;
  public Mesh mesh;
  public MeshRenderer rend;
  public V[] pos; public bool upper; public V[] initial,originalN;public float[] mix;
  public Piece(SkinnedMeshRenderer sk,bool up){
   skin=sk;upper=up;
   var o=new GameObject("Trial");rend=o.AddComponent<MeshRenderer>();rend.sharedMaterials=sk.sharedMaterials;
   mesh=new Mesh();o.AddComponent<MeshFilter>().sharedMesh=mesh;
   var src=sk.sharedMesh;var bind=src.bindposes;var bones=sk.bones;
   int k=Array.IndexOf(bones,up?arm.upper:arm.lower);
   Debug.Log($"TRIAL {sk.name} {src.vertexCount} bone {k} {sk.transform.lossyScale}"); 
   var matrix=bind[k];initial=src.vertices.Select(v=>matrix.MultiplyPoint3x4(v)).ToArray();
  }
  public void Bake(){
   skin.BakeMesh(mesh);pos=mesh.vertices;originalN=mesh.normals;mix=new float[pos.Length];
   for(int i=0;i<pos.Length;i++){pos[i]=skin.transform.TransformPoint(pos[i]);originalN[i]=skin.transform.TransformDirection(originalN[i]);}mesh.normals=originalN;
  }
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
 public static void Run(){
  var root=O.Instantiate(Load<GameObject>("Assets/unity-ready/humano_base/Trabajos/PF_Humano_Trabajos.prefab"));
  var hands=root.GetComponent<HumanWorkPose>();arm=hands.right;var gear=root.GetComponent<WorkEquipment>();
  var skins=root.GetComponentsInChildren<SkinnedMeshRenderer>();
  Debug.Log("TRIAL "+string.Join(",",skins.Select(k=>k.name)));
  pieces=new[]{"Arm_R","Forearm_R"}.Select(n=>new Piece(skins.Single(k=>k.name.EndsWith("_"+n)),n=="Arm_R")).ToArray();
  var others=skins.Where(k=>!pieces.Any(o=>o.skin==k)).Select(sk=>{
    var tmp=new GameObject(sk.name+" sample");var geo=new Mesh();tmp.AddComponent<MeshFilter>().sharedMesh=geo;
    tmp.AddComponent<MeshRenderer>().sharedMaterials=sk.sharedMaterials;
    tmp.transform.SetParent(sk.transform,false);sk.enabled=false;return (sk,geo);}).ToArray();
  var restU=arm.upper.rotation;var restL=arm.lower.rotation;var restH=arm.hand.rotation;
  var refDir=(arm.lower.position-arm.upper.position).normalized;
  var cam=new GameObject("Camera").AddComponent<Camera>();cam.orthographic=true;
  var sun=new GameObject("Sun").AddComponent<Light>();sun.type=LightType.Directional;
  var dv=new GameObject("Look").AddComponent<DirectorVisual>();dv.ajustes=O.Instantiate(Load<AjustesVisuales>("Assets/_MV/Visual/AjustesVisuales.asset"));dv.sol=sun;dv.camara=cam;dv.Aplicar();
  cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.18f,.21f,.24f);
  int size=640;
  var rt=new RenderTexture(size,size,24);cam.targetTexture=rt;
  var img=new Texture2D(size,size,TextureFormat.RGB24,false);
  File.WriteAllText(Path.Combine(folder,"motion.csv"),"clip,frame,flexion,elbow_mm,wrist_mm\n");AnimationMode.StartAnimationMode();
  try{
   for(int j=1;j<4;j++){
    var clip=gear.clips[j==3?1:j];int total=j==3?120:RoundToInt(clip.length*30);
    for(int f=0;f<=total;f++){
     float phase=(float)f/total;float delta=0,shift=0;
     AnimationMode.BeginSampling();AnimationMode.SampleAnimationClip(root,clip,j==3?0:phase*clip.length);AnimationMode.EndSampling();
     gear.Apply(j==3?-1:j,phase);hands.Apply();
     if(j==3){
      float[] levels={0,45,90,120,145,145,120,90,45,0,0};
      int idx=Min(9,f/12);
      float bend=SmoothStep(levels[idx],levels[idx+1],(f%12)/12f);
      var down=new V(.15f,-1,.045f).normalized;
      var align=Q.AngleAxis(-32,down)*Q.FromToRotation(refDir,down);
      var lower=Q.AngleAxis(-bend,V.Cross(V.forward,down).normalized)*align;
      arm.upper.rotation=align*restU;arm.lower.rotation=lower*restL;arm.hand.rotation=lower*restH;
      hands.Apply();
     }

     foreach(var piece in pieces){piece.skin.enabled=false;piece.rend.enabled=true;}

     foreach(var piece in pieces)piece.Bake();
     var angle=V.Angle(arm.lower.position-arm.upper.position,arm.hand.position-arm.lower.position);
     var e=arm.lower.position;
     if(f==0)Debug.Log($"TRIAL {j} {f} angle={angle:F1} S={arm.upper.position:F3} E={e:F3} W={arm.hand.position:F3} dist={V.Distance(pieces[0].pos[0],e)}");
     V target=j==3?e+V.up*.04f+V.forward*.10f:(j==1?new V(.30f,1.14f,.22f):new V(.35f,1.27f,.32f));
     cam.orthographicSize=j==3?.375f:.43f;cam.transform.position=target+new V(3,.3f,j==3?.2f:j==1?1.6f:2.9f);cam.transform.LookAt(target);
     sun.transform.rotation=Q.LookRotation(new V(-1,-1,-.55f));sun.intensity=1.15f;
     if(j==1 && f==0)foreach(var other in others)other.sk.BakeMesh(other.geo);
     for(int i=0;i<2;i++){
      if(i==1 && j!=3){
       var wrist=arm.hand.position;var rot=arm.hand.rotation;
       var line=(wrist-arm.upper.position).normalized;
       var lever=V.ProjectOnPlane(e-arm.upper.position,line);
       var desired=V.ProjectOnPlane(new V(.10f,-1,-.28f),line);
       float adjust=Clamp(V.SignedAngle(lever,desired,line),-28,28)*(j==1?.36f:.79f);
       arm.upper.rotation=Q.AngleAxis(adjust,line)*arm.upper.rotation;
       arm.hand.rotation=rot;hands.Apply();
       delta=V.Distance(wrist,arm.hand.position);shift=V.Distance(e,arm.lower.position);if(delta>.0001f)throw new Exception("Wrist drift");
      }
      foreach(var other in others)other.sk.BakeMesh(other.geo);
      if(i==0){foreach(var p in pieces){p.Bake();p.mesh.vertices=p.pos;p.mesh.RecalculateBounds();}}else Apply();
      if(j==3){
       using(var writer=new BinaryWriter(File.Create(Path.Combine(folder,$"arm_{f:000}_{i}.bin")))){
        foreach(var p in pieces){
         writer.Write(p.mesh.vertexCount);foreach(var v in p.mesh.vertices){writer.Write(v.x);writer.Write(v.z);writer.Write(v.y);}
         var tri=p.mesh.triangles;writer.Write(tri.Length);foreach(var k in tri)writer.Write(k);
        }
       }
      }
      if(f==0){cam.Render();cam.Render();}cam.Render();RenderTexture.active=rt;img.ReadPixels(new Rect(0,0,size,size),0,0);img.Apply();
      File.WriteAllBytes(Path.Combine(folder,$"{j}_{f:000}_{i}.png"),img.EncodeToPNG());
     }
     File.AppendAllText(Path.Combine(folder,"motion.csv"),FormattableString.Invariant($"{j},{f},{angle:F3},{shift*1000:F4},{delta*1000:F6}\n"));
    }
   }
  }finally{AnimationMode.StopAnimationMode();}
 }
}

