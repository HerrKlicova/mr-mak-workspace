using UnityEngine;
using UnityEditor;
using MV.Personajes;
using System.IO;
using System.Linq;
using System.Collections.Generic;
using V=UnityEngine.Vector3;
using Q=UnityEngine.Quaternion;
using O=UnityEngine.Object;
using static UnityEngine.Mathf;
class Forge {
 static Camera cam;static Light key;static Texture2D pic;static RenderTexture rt;
 static float S(float a,float b,float x)=>SmoothStep(0,1,InverseLerp(a,b,x));
 static void Shot(string name,float yaw,float height,float size,float pitch=0){
  V dir=Q.Euler(-pitch,yaw,0)*V.forward;
  cam.transform.position=new V(0,height,0)+dir*4;cam.transform.forward=-dir;cam.orthographicSize=size;
  key.transform.rotation=Q.Euler(32,yaw+150,0);
  GameObject.Find("Rim").transform.rotation=Q.Euler(12,yaw+245,0);cam.Render();RenderTexture.active=rt;pic.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);pic.Apply();RenderTexture.active=null;
  File.WriteAllBytes("audit/"+name+".png",pic.EncodeToPNG());
 }
 class Node{
 public V pos,norm,next;public int count;public float w;
 public HashSet<Node> adj=new HashSet<Node>();
 }
 static bool fixedNeck; static void Finish(Dictionary<string,MeshFilter> refs,string[] names,Dictionary<string,V[]> rest,int frame){
 var map=new Dictionary<Vector3Int,Node>();var sets=new Dictionary<string,Node[]>();
 foreach(var k in names){
 var ob=refs[k];var m=ob.sharedMesh;var vs=m.vertices;var arr=sets[k]=new Node[vs.Length];
 for(int i=0;i<vs.Length;i++){
 var p=ob.transform.TransformPoint(vs[i]);var r=rest[k][i];var key=Vector3Int.RoundToInt(r*50000);
 if(!map.TryGetValue(key,out var q)){
 float x=Abs(r.x);
 map[key]=q=new Node{w=(fixedNeck?S(1.5389f,1.505f,r.y):1)*S(.094f,.187f,x)*S(1.23f,1.34f,r.y)*(1-S(.427f,.553f,x))};
 }
 arr[i]=q;q.count++;q.pos+=p;
 }
 var t=m.triangles;
 for(int i=0;i<t.Length;i+=3)for(int j=0;j<3;j++){var a=arr[t[i+j]];var b=arr[t[i+(j+1)%3]];a.adj.Add(b);b.adj.Add(a);}
 }
 foreach(var q in map.Values)q.pos/=q.count;
 var torso=sets[names.Single(k=>k.EndsWith("Torso"))].ToHashSet();
 foreach(var k in names.Where(k=>k.Contains("_Arm_")))if(sets[k].Distinct().Count(torso.Contains)!=21)throw new System.Exception("Lost seam "+k);
 foreach(var q in map.Values)if(q.adj.Count==0)q.w=0;
 for(int pass=0;pass<4;pass++){
 foreach(var q in map.Values)if(q.w>0){
 V sum=V.zero;float total=0;foreach(var n in q.adj){var d=n.pos-q.pos;float a=1/Max(.004f,d.magnitude);sum+=a*d;total+=a;}
 q.next=q.pos+.39f*q.w*sum/total;}
 foreach(var q in map.Values)if(q.w>0)q.pos=q.next;
 }
 foreach(var k in names){
 var ob=refs[k];var m=ob.sharedMesh;var arr=sets[k];var vs=m.vertices;var old=m.normals;
 for(int i=0;i<vs.Length;i++)if(arr[i].w>0)vs[i]=ob.transform.InverseTransformPoint(arr[i].pos);
 m.vertices=vs;m.RecalculateNormals();var ns=m.normals;
 for(int i=0;i<vs.Length;i++)arr[i].norm+=ob.transform.TransformDirection(ns[i]);
 m.normals=old;
 }
 for(int pass=0;pass<5;pass++){
 foreach(var q in map.Values)if(q.w>0){
 V sum=V.zero;foreach(var n in q.adj)sum+=n.norm.normalized;
 q.next=V.Lerp(q.norm.normalized,sum.normalized,.65f*q.w).normalized;}
 foreach(var q in map.Values)if(q.w>0)q.norm=q.next;
 }
 foreach(var k in names){
 var ob=refs[k];var m=ob.sharedMesh;var arr=sets[k];var ns=m.normals;
 for(int i=0;i<ns.Length;i++)ns[i]=V.Lerp(ns[i],ob.transform.InverseTransformDirection(arr[i].norm),Min(1,1.8f*arr[i].w)).normalized;
 m.normals=ns;m.RecalculateTangents();m.RecalculateBounds();
 }
 }
 public static void Run(){
  cam=new GameObject().AddComponent<Camera>();cam.orthographic=true;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.32f,.38f,.43f);
  rt=new RenderTexture(720,900,24);cam.targetTexture=rt;pic=new Texture2D(720,900,TextureFormat.RGB24,false);
  key=new GameObject().AddComponent<Light>();key.type=LightType.Directional;key.intensity=1.25f;
  var fill=new GameObject("Rim").AddComponent<Light>();fill.type=LightType.Directional;fill.transform.rotation=Q.Euler(15,270,0);fill.intensity=.52f;
  var settings=AssetDatabase.LoadAssetAtPath<MV.Mundo.AjustesPueblo>("Assets/_MV/Mundo/Pueblo/AjustesPueblo.asset");
  foreach(string id in new[]{"M","F"}){
   bool female=id=="F",hammer=id=="H";var g=O.Instantiate(female?settings.cuerpoMujer:settings.cuerpoHombreArticulado);
   var an=g.GetComponentInChildren<Animator>();an.applyRootMotion=false;an.runtimeAnimatorController=settings.animacion;an.cullingMode=AnimatorCullingMode.AlwaysAnimate;an.fireEvents=false;
   var jp=g.GetComponentInChildren<JointPlayback>();var gear=g.GetComponentInChildren<WorkEquipment>();var pose=g.GetComponentInChildren<HumanWorkPose>();
   if(jp)jp.enabled=false;
   var skins=g.GetComponentsInChildren<SkinnedMeshRenderer>().Where(sk=>sk.enabled && (sk.name.StartsWith("Humano_")||sk.name.StartsWith("Humana_"))).ToArray();
   Debug.Log("AUDIT "+id+" "+AssetDatabase.GetAssetPath(female?settings.cuerpoMujer:settings.cuerpoHombreArticulado)+" "+string.Join(",",skins.Select(x=>x.name+"="+x.sharedMesh.vertexCount)));var temp=new GameObject();
   var rest=new Dictionary<string,V[]>();var mf=new Dictionary<string,MeshFilter>();
   foreach(var sk in skins){
    var ob=new GameObject(sk.name);ob.transform.parent=temp.transform;
    var m=new Mesh();mf[sk.name]=ob.AddComponent<MeshFilter>();mf[sk.name].sharedMesh=m;ob.AddComponent<MeshRenderer>().sharedMaterials=sk.sharedMaterials;
    sk.BakeMesh(m,true);rest[sk.name]=m.vertices.Select(v=>sk.transform.rotation*v+sk.transform.position).ToArray();
   }
   void Bake(){foreach(var sk in skins){var m=mf[sk.name].sharedMesh;sk.BakeMesh(m,true);mf[sk.name].transform.SetPositionAndRotation(sk.transform.position,sk.transform.rotation);}}
   var chest=an.GetBoneTransform(HumanBodyBones.Chest);var arms=new[]{pose.left.upper,pose.right.upper};
   void Narrow(Q c){for(int i=0;i<2;i++){var tr=arms[i];float s=i==0?-1:1;
    tr.Rotate(c*V.forward,-s*(female?8:7),Space.World);tr.position+=c*(V.forward*(female?.029f:.012f)-V.right*s*(female?.064f:.05f));}}
   an.Rebind();an.Play("Reposo",0,0);an.Update(0);var c0=chest.rotation;
   var a0=arms.Select(b=>b.rotation).ToArray();pose.Apply();Bake();
   var names=mf.Keys.Where(k=>k.Contains("_Arm_")||k.EndsWith("_Torso")).ToArray();
   Dictionary<string,V[]> Points()=>names.ToDictionary(k=>k,k=>mf[k].sharedMesh.vertices.Select(mf[k].transform.TransformPoint).ToArray());
   var headName=female?"Humana_Head":"Humano_Head";var torsoName=female?"Humana_Torso":"Humano_Torso";
   var seam=new Dictionary<int,int>();
   var hv=rest[headName];var tv=rest[torsoName];
   for(int ti=0;ti<tv.Length;ti++)if(tv[ti].y>1.47f){
    int hi=System.Array.FindIndex(hv,v=>(v-tv[ti]).sqrMagnitude<1e-9f);
    if(hi>=0)seam[ti]=hi;
   }
   Debug.Log("NECK "+id+" count="+seam.Count);
   var raw=Points();Narrow(Q.identity);pose.Apply();Bake();var slim=Points();Form.Shape(temp,female,14,rest);var final=Points();

   var refs=mf;fixedNeck=true;
   foreach(var k in names){
    var ob=refs[k];var m=ob.sharedMesh;var vs=m.vertices;
    for(int i=0;i<vs.Length;i++){
     var r=rest[k][i];float x=Abs(r.x);
     float free=S(1.5389f,1.505f,r.y);
     float w=S(1.38f,1.504f,r.y)*S(.061f,.126f,x)*(1-S(.286f,.39f,x));
     var p=V.Lerp(slim[k][i],final[k][i],free);
     if(!female)p+=V.up*w*free*Lerp(-.009f,.031f,S(.122f,.226f,x));
     vs[i]=ob.transform.InverseTransformPoint(p);
    }
    m.vertices=vs;
   }
   Finish(refs,names,rest,0);
   var form=ScriptableObject.CreateInstance<CitizenForm>();
   form.chestRest=c0; form.adduction=female?8:7;form.rightOffset=new V(female?-.064f:-.05f,0,female?.029f:.012f);
   var files=new List<CitizenForm.Piece>();
   var pieces=names.Concat(new[]{headName}).ToArray();
   var bind=new Dictionary<string,V[]>();var adj=new Dictionary<Vector3Int,HashSet<Vector3Int>>();
   var points=new Dictionary<Vector3Int,V>();var amount=new Dictionary<Vector3Int,float>();
   Vector3Int Key(V v)=>Vector3Int.RoundToInt(v*20000);
   foreach(var k in pieces){
    var ob=mf[k];var vs=ob.sharedMesh.vertices.Select(ob.transform.TransformPoint).ToArray();
    bind[k]=vs;
    for(int i=0;i<vs.Length;i++){
     var r=rest[k][i];var h=Key(r);points[h]=vs[i];
     if(!adj.ContainsKey(h))adj[h]=new HashSet<Vector3Int>();
     amount[h]=S(1.452f,1.526f,r.y)*(1-S(1.541f,1.606f,r.y))*(1-S(.102f,.179f,Abs(r.x)))*(1-S(.025f,.077f,r.z));
    }
    var t=ob.sharedMesh.triangles;
    for(int i=0;i<t.Length;i+=3)for(int j=0;j<3;j++){
     var p=Key(rest[k][t[i+j]]);var b=Key(rest[k][t[i+(j+1)%3]]);adj[p].Add(b);adj[b].Add(p);}
   }
   var neck=amount.Keys.Where(k=>amount[k]>0).ToArray();
   for(int pass=0;pass<8;pass++){
    var buf=new Dictionary<Vector3Int,V>();
    foreach(var key in neck){
     V sum=V.zero;float total=0;foreach(var n in adj[key]){var d=points[n]-points[key];float w=1/Max(.001f,d.magnitude);sum+=w*d;total+=w;}
     if(total>0)buf[key]=points[key]+amount[key]*V.ClampMagnitude(.46f*sum/total,.0028f);}
    foreach(var pair in buf)points[pair.Key]=pair.Value;
   }
   var smooth=new Dictionary<Vector3Int,V>();
   foreach(var k in pieces){
    var v=bind[k];var tri=mf[k].sharedMesh.triangles;
    for(int i=0;i<v.Length;i++){var h=Key(rest[k][i]);if(amount[h]>0)v[i]=points[h];smooth[h]=V.zero;}
   }
   foreach(var k in pieces){
    var v=bind[k];var tri=mf[k].sharedMesh.triangles;
    for(int i=0;i<tri.Length;i+=3){
     int l=tri[i],b=tri[i+1],e=tri[i+2];var n=V.Cross(v[b]-v[l],v[e]-v[l]).normalized;
     for(int j=0;j<3;j++)smooth[Key(rest[k][tri[i+j]])]+=n;}
   }
   for(int pass=0;pass<4;pass++){
    var buf=new Dictionary<Vector3Int,V>();
    foreach(var p in neck){V sum=V.zero;foreach(var n in adj[p])sum+=smooth[n].normalized;buf[p]=V.Lerp(smooth[p].normalized,sum.normalized,.55f*amount[p]);}
    foreach(var pair in buf)smooth[pair.Key]=pair.Value;
   }
   foreach(var k in pieces){
    var sk=skins.Single(x=>x.name==k);var src=sk.sharedMesh;var m=O.Instantiate(src);m.name=k+"_D153";
    var vs=m.vertices;var ns=m.normals;var bw=m.boneWeights;var bp=m.bindposes;var bones=sk.bones;
    var mx=bp.Select((b,i)=>bones[i].localToWorldMatrix*b).ToArray();
    var work=new V[vs.Length];var shape=bind[k];var rendered=mf[k].sharedMesh.normals;
    for(int i=0;i<vs.Length;i++){
     var r=rest[k][i];var key=Key(r);float x=Abs(r.x);
     var b=bw[i];Matrix4x4 mat=Matrix4x4.identity;
     for(int j=0;j<3;j++)mat.SetRow(j,b.weight0*mx[b.boneIndex0].GetRow(j)+b.weight1*mx[b.boneIndex1].GetRow(j)+b.weight2*mx[b.boneIndex2].GetRow(j)+b.weight3*mx[b.boneIndex3].GetRow(j));
     var p=mat.MultiplyPoint3x4(vs[i]);var delta=shape[i]-p;
     if(delta.magnitude>.00001f)vs[i]+=mat.inverse.MultiplyVector(delta);
     float zone=amount[key];
     if(k!=headName)zone=Max(zone,S(.1f,.2f,x)*(1-S(.45f,.55f,x))*S(1.2f,1.36f,r.y));
     if(zone>0){
      V n=V.Slerp(mf[k].transform.TransformDirection(rendered[i]),smooth[key].normalized,amount[key]);
      ns[i]=V.Slerp(ns[i],mat.inverse.MultiplyVector(n).normalized,zone).normalized;
     }
     if(k!=headName){
      float influence=S(.105f,.21f,x)*(1-S(.30f,.526f,x))*S(1.21f,1.35f,r.y);
      work[i]=(shape[i]-slim[k][i]+(slim[k][i]-raw[k][i])*influence)*S(1.535f,1.495f,r.y);
     }
    }
    m.vertices=vs;m.normals=ns;m.RecalculateBounds();m.RecalculateTangents();
    files.Add(new CitizenForm.Piece{part=k,original=src,fitted=m,workOffset=k==headName?new V[0]:work});
   }
   form.pieces=files.ToArray();
   string path="Assets/unity-ready/humano_base/Resources/MVForm/"+(female?"Humana":"Humano")+".asset";
   AssetDatabase.CreateAsset(form,path);
   foreach(var file in files)AssetDatabase.AddObjectToAsset(file.fitted,form);
   EditorUtility.SetDirty(form);AssetDatabase.SaveAssets();
   Debug.Log("FORGED "+path+" neck "+neck.Length+" seam "+seam.Count);
   O.DestroyImmediate(g);O.DestroyImmediate(temp);
  }
 }
}
