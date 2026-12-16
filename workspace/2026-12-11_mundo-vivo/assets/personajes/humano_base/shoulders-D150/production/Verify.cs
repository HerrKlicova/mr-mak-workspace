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
class Verify {
 static Camera cam;static Light key;static Texture2D pic;static RenderTexture rt;
 static float S(float a,float b,float x)=>SmoothStep(0,1,InverseLerp(a,b,x));
 static void Shot(string name,float yaw,float height,float size,float pitch=0){
  V dir=Q.Euler(-pitch,yaw,0)*V.forward;
  cam.transform.position=new V(0,height,0)+dir*4;cam.transform.forward=-dir;cam.orthographicSize=size;
  key.transform.rotation=Q.Euler(32,yaw+150,0);
  GameObject.Find("Rim").transform.rotation=Q.Euler(12,yaw+245,0);cam.Render();RenderTexture.active=rt;pic.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);pic.Apply();RenderTexture.active=null;
  File.WriteAllBytes("verify/"+name+".png",pic.EncodeToPNG());
 }
 public static void Run(){
  cam=new GameObject().AddComponent<Camera>();cam.orthographic=true;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.32f,.38f,.43f);
  rt=new RenderTexture(720,900,24);cam.targetTexture=rt;pic=new Texture2D(720,900,TextureFormat.RGB24,false);
  key=new GameObject().AddComponent<Light>();key.type=LightType.Directional;key.intensity=1.25f;
  var fill=new GameObject("Rim").AddComponent<Light>();fill.type=LightType.Directional;fill.transform.rotation=Q.Euler(15,270,0);fill.intensity=.52f;
  var settings=AssetDatabase.LoadAssetAtPath<MV.Mundo.AjustesPueblo>("Assets/_MV/Mundo/Pueblo/AjustesPueblo.asset");
  foreach(string id in new[]{"M","H","F"}){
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
   pose.FitBody();
   Debug.Log("ACTIVE "+id+" "+string.Join(",",skins.Select(x=>x.sharedMesh.name).Where(n=>n.Contains("D153"))));
   if(hammer){temp.SetActive(false);jp.enabled=true;jp.manual=true;gear.SendMessage("Awake");}
   else foreach(var sk in skins)sk.enabled=false;
   string state=hammer?"Martillear":"Normal";
   void Sample(float phase){pose.left.ResetPlacement();pose.right.ResetPlacement();an.Rebind();an.SetFloat("Velocidad",.83f);an.SetFloat("Ritmo",settings.velocidadAndar/.83f);an.Play(state,0,phase);an.Update(0);}
   Sample(0);var clip=an.GetCurrentAnimatorClipInfo(0).OrderByDescending(x=>x.weight).First().clip;
   float seconds=clip.length*(hammer?1:.83f/settings.velocidadAndar);int count=RoundToInt(seconds*30);
   Debug.Log($"MOV {id} {g.name} {clip.name} seconds={seconds} frames={count} loop={clip.isLooping}");
   var refs=new Dictionary<string,MeshFilter>();var peak=0f;var angle=0f;var offset=V.zero;var rotation=Q.identity;
   for(int f=0;f<count;f++){
    float phase=(float)f/count;Sample(phase);
    string num=f.ToString("D3");
    MeshFilter hd=null,ts=null;
    if(hammer){
     gear.Apply(2,phase);pose.Apply();if(!jp.Sample(clip,phase))throw new System.Exception("missing clip");
     var parts=g.GetComponentsInChildren<MeshFilter>().Where(x=>x.name=="Joint surface").ToArray();
     if(f==0){Debug.Log("CACHE "+string.Join(",",parts.Select(p=>p.sharedMesh.vertexCount)));foreach(var k in names)refs[k]=parts.Single(x=>x.sharedMesh.vertexCount==rest[k].Length);}
     var hand=parts[parts.Length-2].transform;var tool=gear.props[2].transform;
     var pos=hand.InverseTransformPoint(tool.position);var rot=Q.Inverse(hand.rotation)*tool.rotation;
     if(f==0){offset=pos;rotation=rot;}peak=Max(peak,V.Distance(offset,pos));angle=Max(angle,Q.Angle(rot,rotation));
     hd=parts.Single(ob=>ob.sharedMesh.vertexCount==hv.Length);ts=refs[torsoName];
    }else{
     pose.ApplyLocomotion();pose.Apply();Bake();hd=mf[headName];ts=mf[torsoName];
    }
    var vh=hd.sharedMesh.vertices;var vt=ts.sharedMesh.vertices;
    var nh=hd.sharedMesh.normals;var nt=ts.sharedMesh.normals;float gap=0,tilt=0;
    foreach(var kv in seam){
     gap=Max(gap,V.Distance(hd.transform.TransformPoint(vh[kv.Value]),ts.transform.TransformPoint(vt[kv.Key])));
     tilt=Max(tilt,V.Angle(hd.transform.TransformDirection(nh[kv.Value]),ts.transform.TransformDirection(nt[kv.Key])));
    }
    Debug.Log($"CONTACT {id} {f} {gap:F8} {tilt:F3}");
    if(f==0)Shot("warm",0,.92f,1.04f);
    Shot(id+"newa"+num,hammer?34:0,hammer?1.17f:.92f,hammer?.925f:1.04f);
    Shot(id+"newc"+num,hammer?117:121,1.29f,hammer?.85f:.67f,5);
    Shot(id+"newb"+num,hammer?87:84,hammer?1.29f:.92f,hammer?.91f:1.04f);
    Shot(id+"neck"+num,hammer?141:125,1.505f,.27f,4);
   }
   Debug.Log($"RESULT {id} grip_m={peak:F6} angle={angle:F4}");
   if(hammer){jp.Restore();typeof(JointPlayback).GetField("parts",System.Reflection.BindingFlags.NonPublic|System.Reflection.BindingFlags.Instance).SetValue(jp,null);}
   O.DestroyImmediate(g);O.DestroyImmediate(temp);
  }
 }

 public static void All(){
  AssetDatabase.ImportAsset("Assets/unity-ready/soldado_hald/SK_Hald_TPose.fbx",ImportAssetOptions.ForceUpdate);
  Run();Soldier();
 }
 public static void Soldier(){
  var prefab=AssetDatabase.LoadAssetAtPath<GameObject>("Assets/unity-ready/soldado_hald/Hald_Physics.prefab");
  var g=O.Instantiate(prefab);var an=g.GetComponent<Animator>();
  an.runtimeAnimatorController=AssetDatabase.LoadAssetAtPath<RuntimeAnimatorController>("Assets/_MV/Juego/Animacion/Hald_Locomocion.controller");
  an.applyRootMotion=false;an.cullingMode=AnimatorCullingMode.AlwaysAnimate;an.fireEvents=false;
  var secondary=g.GetComponent<HaldSecondaryMotion>();secondary.Bind();
  var skins=g.GetComponentsInChildren<SkinnedMeshRenderer>().Where(s=>s.enabled).ToArray();
  var arms=skins.Single(s=>s.name.Contains("Brazos"));
  Debug.Log("SLEEVES "+string.Join(",",arms.bones.Where(x=>x.name.Contains("Sleeve")).Select(x=>x.name+" "+x.parent.name+" "+Q.Angle(x.parent.rotation,x.parent.parent.rotation))));
  var objs=skins.Select(sk=>{var ob=new GameObject(sk.name);ob.transform.SetPositionAndRotation(sk.transform.position,sk.transform.rotation);var mf=ob.AddComponent<MeshFilter>();mf.sharedMesh=new Mesh();ob.AddComponent<MeshRenderer>().sharedMaterials=sk.sharedMaterials;sk.enabled=false;return mf;}).ToArray();
  foreach(int state in new[]{0,1,2}){
   void Pose(float phase){
    an.Rebind();an.SetFloat("Velocidad",state==0?.83f:3.05f);an.SetFloat("Ritmo",1);an.Play(state==2?"ReposoGuardia":"Normal",0,phase);an.Update(0);g.GetComponent<HaldSleeves>().Fit();
    for(int i=0;i<skins.Length;i++){var sk=skins[i];objs[i].transform.SetPositionAndRotation(sk.transform.position,sk.transform.rotation);sk.BakeMesh(objs[i].sharedMesh,true);}
   }
   Pose(0);
   var clip=an.GetCurrentAnimatorClipInfo(0).OrderByDescending(x=>x.weight).First().clip;
   int count=RoundToInt(30*clip.length);Debug.Log("SOLD "+state+" "+clip.name+" "+count);
   var arm=an.GetBoneTransform(HumanBodyBones.RightUpperArm);var elbow=an.GetBoneTransform(HumanBodyBones.RightLowerArm);var hand=an.GetBoneTransform(HumanBodyBones.RightHand);
   for(int f=0;f<count;f++){
    Pose((float)f/count);var helper=elbow.Find("Sleeve_R");
    Debug.Log($"FLEX {state} {f} {V.Angle(elbow.position-arm.position,hand.position-elbow.position):F1} {Q.Angle(arm.rotation,helper.rotation):F2} {Q.Angle(elbow.rotation,helper.rotation):F2}");
    Shot("S"+state+"a"+f.ToString("D3"),30,1.05f,1.01f);
    Shot("S"+state+"b"+f.ToString("D3"),93,1.21f,.714f);
   }
  }
 }
}
