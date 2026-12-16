using System;
using System.IO;
using System.Linq;
using UnityEngine;
using UnityEditor;
using MV.Visual;
using MV.EditorTools;
using MV.Arquitectura;
using V=UnityEngine.Vector3;

public static class TimberReview
{
    const string dir="Assets/unity-ready/arquitectura_hald/";
    public static void Check()
    {
        BuildHaldKit.Build();
        GaleriaEstructuras.BuscarKitMenu();
        var cam=new GameObject("Review").AddComponent<Camera>();
        cam.orthographic=true;
        var sun=new GameObject("Sun").AddComponent<Light>();
        sun.type=LightType.Directional;
        var look=new GameObject("Look").AddComponent<DirectorVisual>();
        look.ajustes=UnityEngine.Object.Instantiate(AssetDatabase.LoadAssetAtPath<AjustesVisuales>("Assets/_MV/Visual/AjustesVisuales.asset"));
        look.sol=sun;look.camara=cam;look.Aplicar();
        sun.transform.rotation=Quaternion.LookRotation(new V(.42f,-.5f,.88f));sun.intensity=2.2f;
        RenderSettings.sun=sun;
        cam.backgroundColor=new Color(.38f,.405f,.45f);
        cam.clearFlags=CameraClearFlags.SolidColor;
        var rt=new RenderTexture(1920,880,24);cam.targetTexture=rt;
        var img=new Texture2D(rt.width,rt.height,TextureFormat.RGB24,false);
        PostigosHald hinges=null;
        int i=0;
        foreach(var n in new[]{"Pared","ParedVentana","ParedPuerta","MediaPared"})
        {
            var o=UnityEngine.Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(dir+"ARQ_Hald_"+n+"_Entramado.prefab"));
            var box=new Bounds(new V(1,1,0),V.zero);
            foreach(var r in o.GetComponentsInChildren<Renderer>())box.Encapsulate(r.bounds);
            int triangles=o.GetComponentsInChildren<MeshFilter>().Sum(x=>x.sharedMesh.triangles.Length/3);
            Debug.Log($"TIMBER {n} {box.min:F4} {box.max:F4} {triangles} {o.GetComponents<Collider>().Length}");
            if((box.size-new V(2,i==3?1.5f:3,.30f)).magnitude>.003f)throw new Exception(n);
            if(i==1)hinges=o.GetComponent<PostigosHald>();
            o.transform.position=V.right*(i++*2.15f-4.225f);
        }
        var a=hinges.izquierda.position;var b=hinges.derecha.position;
        for(int j=0;j<=180;j++){
            hinges.Fijar(j/180f);
            var left=hinges.izquierda.GetComponent<Renderer>().bounds;
            var right=hinges.derecha.GetComponent<Renderer>().bounds;
            if(hinges.izquierda.position!=a||hinges.derecha.position!=b||left.max.z>-.06f||right.max.z>-.06f||Mathf.Abs(left.max.x-right.min.x)>.002f&&j==0)throw new Exception("Shutter "+j);
            if(j%90!=0)continue;
            var goal=new V(0,1.5f,0);cam.orthographicSize=2.14f;
            cam.transform.position=goal+new V(j==90?-3:0,j==90?2.3f:0,-11);cam.transform.LookAt(goal);
            cam.Render();cam.Render();RenderTexture.active=rt;img.ReadPixels(new Rect(0,0,rt.width,rt.height),0,0);img.Apply();RenderTexture.active=null;
            File.WriteAllBytes("C:/Dev/MV-T016/L2-"+j+".png",img.EncodeToPNG());
        }
        Debug.Log("TIMBER PASS 181");
        GaleriaEstructuras.ConstruirYCapturar();
    }
}

