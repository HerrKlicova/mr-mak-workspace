using System.Collections.Generic;
using static UnityEngine.Mathf;
using V=UnityEngine.Vector3;
using UnityEngine;
using System.Linq;
class Form {
 class Point{
 public V pos,normal,delta;
 public float w; public V bind;
 public HashSet<Point> adj=new HashSet<Point>();
 }
 static float S(float a,float b,float x)=>SmoothStep(0,1,InverseLerp(a,b,x));
 static float G(float a,float b)=>Exp(-a*a/(b*b));
 public static void Shape(GameObject root,bool female,int variant,Dictionary<string,V[]> rest){
 var dict=new Dictionary<Vector3Int,Point>();
 var table=new Dictionary<MeshFilter,Point[]>();
 foreach(var mf in root.GetComponentsInChildren<MeshFilter>()){
 if(!mf.name.Contains("_Torso")&&!mf.name.Contains("_Arm_"))continue;
 var mesh=mf.sharedMesh;var vs=mesh.vertices;
 var nodes=table[mf]=new Point[vs.Length];
 for(int i=0;i<vs.Length;i++){
 var p=mf.transform.TransformPoint(vs[i]);var key=Vector3Int.RoundToInt(p*50000);
 if(!dict.TryGetValue(key,out var node)){
 node=dict[key]=new Point();float x=Abs(p.x),y=p.y,s=Sign(p.x);
 float zone=S(.087f,.21f,x)*S(1.14f,1.35f,y)*(1-S(1.5f,1.56f,y));
 float outer=S(female?.135f:.16f,female?.265f:.295f,x);
 float cap=S(1.31f,1.46f,y);
 float pit=G(y-1.383f,.068f)*G(x-(female?.183f:.20f),.045f);
 float strength=1f;
 node.w=zone;
 p.y-=strength*zone*((female?.025f:.017f)*cap*(.35f+.65f*outer)+(female?.046f:.038f)*pit);
 p.x-=s*strength*zone*((female?.004f:.006f)*outer*cap+.005f*pit);
  float k=female?.25f:.31f;
 float back=S(.015f,.088f,-p.z)*S(.13f,.24f,x);
 p.z+=back*zone*(female?.036f:.018f);
 p.x+=s*.005f*outer*zone*G(y-1.37f,.066f);
 float cx=female?.189f:.213f;
 float cy=female?1.378f:1.393f;
 float rx=female?.071f:.084f;
 float ry=female?.095f:.10f;
 var dir=new V((Abs(p.x)-cx)/rx,(p.y-cy)/ry,(p.z+.004f)/(rx*1.14f));
 float mask=S(cx-.038f,cx+.015f,Abs(p.x))*S(1.285f,1.392f,p.y);
 if(dir.magnitude>.3f){
 var round=dir.normalized;
 p=V.Lerp(p,new V(s*(cx+rx*round.x),cy+ry*round.y,rx*1.14f*round.z-.004f),k*mask);
 }
  float factor=.62f;
 float upper=S(1.19f,1.34f,y)*(1-S(1.40f,1.48f,y));
 float edge=S(female?.127f:.16f,female?.185f:.215f,x);
 float arm=S(female?.16f:.19f,female?.213f:.24f,x);
 float near=S(.002f,.056f,p.z);
 p.z-=factor*edge*near*upper*(female?.042f:.018f)*(1-.68f*arm);
 p.x+=s*arm*upper*(female?.009f:.008f);
 p.y+=S(.13f,.19f,x)*cap*(1-outer)*.012f;
  float blend=.33f;
 float u=Abs(p.x);
 float pad=G(u-(female?.218f:.243f),.052f)*G(p.y-1.383f,.081f);
 float forward=S(-.045f,.025f,p.z);
 p.z+=blend*pad*forward*(female?.058f:.032f);
 p.x-=s*blend*G(u-(female?.19f:.21f),.048f)*G(p.y-1.35f,.078f)*forward*(female?.022f:.011f);
  var r=rest[mf.name][i];float rx0=Abs(r.x);
 float h=variant==10?.6f:variant==11?1.25f:.94f;
 float axilla=S(.145f,.229f,rx0)*(1-S(.235f,.352f,rx0))*S(1.29f,1.35f,r.y)*(1-S(1.39f,1.49f,r.y));
 float fold=G(rx0-.236f,.058f)*G(r.y-1.397f,.051f)*S(-.02f,.028f,r.z);
 p.x-=s*h*(female?.037f:.021f)*axilla;
 p.y-=h*(female?.024f:.014f)*axilla;
 p.z+=h*(female?.024f:.016f)*fold;
 node.pos=p;node.bind=r;
 }
 nodes[i]=node;
 }
 var t=mesh.triangles;
 for(int i=0;i<t.Length;i+=3)for(int j=0;j<3;j++){
 var l=nodes[t[i+j]];var r=nodes[t[i+(j+1)%3]];l.adj.Add(r);r.adj.Add(l);}
 }
 for(int pass=0;pass<(7);pass++){
 foreach(var q in dict.Values)if(q.w>0 && q.adj.Count>0){
 V sum=V.zero;float total=0;
 foreach(var v in q.adj){var d=v.pos-q.pos;float a=1/Max(.004f,d.magnitude);sum+=a*d;total+=a;}
 q.delta=.46f*q.w*sum/total;}
 foreach(var q in dict.Values)q.pos+=q.delta;
 }

 foreach(var q in dict.Values){
 var p=q.pos;var r=q.bind;
 float d=Abs(r.x);
 float backWeight=S(.023f,female?-.047f:-.058f,r.z);
 float range=S(.235f,.315f,d)*(1-S(.475f,.566f,d));
 float y=p.y;
 float belly=G(y-1.276f,.099f);
 float strength=variant==9?0:variant==13?.8f:variant==15?1.18f:1;
 float push=(female?.0295f:.039f)*belly*range*backWeight*strength;
 q.pos.z-=push;
 if(strength>0) q.w=Max(q.w,range*backWeight);
 }
 foreach(var part in table.Where(k=>k.Key.name.EndsWith("Arm_R"))){
 using(var f=new System.IO.StreamWriter((female?"F":"M")+variant+"tri.txt")){
 foreach(var q in part.Value)f.WriteLine(System.FormattableString.Invariant($"{q.pos.x} {q.pos.y} {q.pos.z}"));
 foreach(var i in part.Key.sharedMesh.triangles)f.WriteLine(i);
 }}
 foreach(var pair in table){
 var m=pair.Key.sharedMesh;var tr=pair.Key.transform;
 m.vertices=pair.Value.Select(q=>tr.InverseTransformPoint(q.pos)).ToArray();
 var old=m.normals;m.RecalculateNormals();var normals=m.normals;m.normals=old;
 for(int i=0;i<normals.Length;i++)pair.Value[i].normal+=tr.TransformDirection(normals[i]);
 }
  for(int i=0;i<5;i++){
 foreach(var q in dict.Values)if(q.w>0 && q.adj.Count>0){
 V sum=V.zero;foreach(var v in q.adj)sum+=v.normal.normalized;
 q.delta=V.Lerp(q.normal.normalized,sum.normalized,.65f*q.w).normalized;}
 foreach(var q in dict.Values)if(q.w>0)q.normal=q.delta;
 }
 foreach(var pair in table){
 var m=pair.Key.sharedMesh;var tr=pair.Key.transform;var ns=m.normals;
 for(int i=0;i<ns.Length;i++){var q=pair.Value[i];ns[i]=V.Lerp(ns[i],tr.InverseTransformDirection(q.normal.normalized),Min(1,q.w*1.6f)).normalized;}
 m.normals=ns;m.RecalculateBounds();m.RecalculateTangents();
 }
  var torso=table.First(k=>k.Key.name.Contains("Torso")).Value.ToHashSet();
 foreach(var arm in table.Where(k=>k.Key.name.Contains("Arm_"))){
 var shared=arm.Value.Distinct().Where(torso.Contains).ToList();
 Debug.Log("SEAM "+arm.Key.name+" "+shared.Count);
 }
 Debug.Log("FORM "+table.Count+" meshes "+dict.Count+" nodes");
 }
}





