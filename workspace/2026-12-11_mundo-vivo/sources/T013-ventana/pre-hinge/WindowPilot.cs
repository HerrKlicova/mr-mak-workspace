using System;
using System.IO;
using System.Linq;
using UnityEngine;
using UnityEditor;
using MV.Arquitectura;
using MV.Visual;
public static class WindowPilot {
 const string kit="Assets/unity-ready/arquitectura_hald/", dir=kit+"VentanaPiloto/";
 const string wall="ARQ_Hald_ParedVentana_Entramado";
 static T Load<T>(string p) where T:UnityEngine.Object => AssetDatabase.LoadAssetAtPath<T>(p);
 public static void Build(){
   var root=new GameObject(wall);
   var m=Load<Material>(dir+"M_Ventana.mat");
   if(!m){m=new Material(Shader.Find("MV/Toon"));AssetDatabase.CreateAsset(m,dir+"M_Ventana.mat");}
   m.SetTexture("_BaseMap",Load<Texture2D>(dir+"T_Ventana.jpg"));m.SetFloat("_Rejilla",0);m.SetFloat("_Cull",0);EditorUtility.SetDirty(m);
   var p=root.AddComponent<PostigosHald>();
   var original=Load<GameObject>(kit+wall+".prefab");
   foreach(var c in original.GetComponents<BoxCollider>()){var n=root.AddComponent<BoxCollider>();n.center=c.center;n.size=c.size;}
   foreach(var file in new[]{"Pared","ARQ_Hald_Ventana_Madera"}){
    var a=UnityEngine.Object.Instantiate(Load<GameObject>(dir+file+".fbx"));
    foreach(var r in a.GetComponentsInChildren<MeshRenderer>()){
     var mesh=r.GetComponent<MeshFilter>().sharedMesh;
     Debug.Log($"PILOT {r.name} {mesh.name} {r.bounds.min:F4} {r.bounds.max:F4} {r.transform.position:F4} rot {r.transform.eulerAngles} scale {r.transform.lossyScale}");
     var o=new GameObject(mesh.name);o.transform.SetParent(root.transform,false);
     o.AddComponent<MeshFilter>().sharedMesh=mesh;
     o.AddComponent<MeshRenderer>().sharedMaterial=file=="Pared"?Load<Material>(kit+"M_Hald_Kit.mat"):m;
     o.transform.localPosition=new Vector3(1,0,0);
     if(mesh.name.Contains("Postigo")){
      bool left=mesh.name.Contains("_L");
      o.transform.localPosition=new Vector3(left?.545f:1.455f,1.525f,-.151f);
      if(left)p.izquierda=o.transform;else p.derecha=o.transform;
     }
     if(file=="Pared")o.transform.localPosition=Vector3.zero;
    }
    UnityEngine.Object.DestroyImmediate(a);
   }
   p.Fijar(0);
   var bounds=new Bounds(new Vector3(1,1.5f,0),Vector3.zero);
   foreach(var r in root.GetComponentsInChildren<Renderer>()){bounds.Encapsulate(r.bounds);Debug.Log($"PILOT final {r.name} {r.bounds.min:F4} {r.bounds.max:F4}");}
   if((bounds.size-new Vector3(2,3,.3f)).magnitude>.003)throw new Exception("bounds "+bounds);
   PrefabUtility.SaveAsPrefabAsset(root,dir+wall+".prefab");AssetDatabase.SaveAssets();
   var cam=new GameObject("Camera").AddComponent<Camera>();cam.orthographic=true;cam.orthographicSize=.94f;cam.transform.position=new Vector3(1,1.525f,-5);
   var sun=new GameObject("Sun").AddComponent<Light>();sun.type=LightType.Directional;
   var dv=new GameObject("Look").AddComponent<DirectorVisual>();dv.ajustes=UnityEngine.Object.Instantiate(Load<AjustesVisuales>("Assets/_MV/Visual/AjustesVisuales.asset"));dv.sol=sun;dv.camara=cam;dv.Aplicar();
   sun.transform.rotation=Quaternion.Euler(35,25,0);
   cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.18f,.21f,.24f);
   var rt=new RenderTexture(720,640,24);cam.targetTexture=rt;
   var img=new Texture2D(720,640,TextureFormat.RGB24,false);
   var folder=Environment.GetEnvironmentVariable("HALD_CAPTURE");
   var before=UnityEngine.Object.Instantiate(original);
   for(int i=-1;i<=180;i++){
    root.SetActive(i!=-1);before.SetActive(i==-1);p.Fijar(Mathf.Max(0,i)/180f);
    if(i>=0 && i<180 && (p.izquierda.GetComponent<Renderer>().bounds.max.z>-.06f || p.derecha.GetComponent<Renderer>().bounds.max.z>-.06f))throw new Exception("inward swing");
    if(i!=-1&&i!=0&&i!=90&&i!=180)continue;
    cam.transform.position=new Vector3(i==90?-1:1, i==90?2.45f:1.525f,-5);cam.transform.LookAt(new Vector3(1,1.525f,0));
    cam.Render();RenderTexture.active=rt;img.ReadPixels(new Rect(0,0,720,640),0,0);img.Apply();File.WriteAllBytes(Path.Combine(folder,"Unity"+i+".png"),img.EncodeToPNG());
   }
   if(!m.GetTexture("_BaseMap")) throw new Exception("Missing texture");
   cam.transform.position=new Vector3(-.75f,2.1f,-6);
   cam.transform.LookAt(new Vector3(1,1.525f,0));cam.orthographicSize=1.1f;
   Directory.CreateDirectory(Path.Combine(folder,"Frames"));
   for(int f=0;f<=120;f++){
     p.Fijar(Mathf.Clamp01(Mathf.Min(f-15,105-f)/39f));
     cam.Render();RenderTexture.active=rt;img.ReadPixels(new Rect(0,0,720,640),0,0);img.Apply();
     File.WriteAllBytes(Path.Combine(folder,"Frames",f.ToString("D3")+".png"),img.EncodeToPNG());
   }
   p.Fijar(0);Debug.Log("PILOT PASS");
 }
}

