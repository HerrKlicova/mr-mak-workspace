#if UNITY_EDITOR
using System;
using System.IO;
using System.Linq;
using UnityEngine;
using UnityEditor;
using UnityEditor.Animations;
using UnityEditor.SceneManagement;
using MV.Personajes;
using MV.Visual;
using MV.Personajes.EditorTools;
using Object=UnityEngine.Object;

[InitializeOnLoad]
public static class D084Run
{
    const string Flag="D084.Play";
    const string PathG=BakeJointSamples.Output;
    static D084Run(){EditorApplication.playModeStateChanged+=OnState;}
    public static void Begin()
    {
        if(!Application.isBatchMode)throw new Exception("Batch only");
        EditorSceneManager.NewScene(NewSceneSetup.EmptyScene,NewSceneMode.Single);
        var prefab=AssetDatabase.LoadAssetAtPath<GameObject>(PathG+"PF_Humano_D084.prefab");
        var lib=prefab.GetComponent<JointPlayback>().library;
        var path=AssetDatabase.GenerateUniqueAssetPath(PathG+"PlaybackTest.controller");
        var controller=AnimatorController.CreateAnimatorControllerAtPath(path);
        foreach(var item in lib)controller.AddMotion(item.clip);
        AssetDatabase.SaveAssetIfDirty(controller);
        SessionState.SetString(Flag,path);
        EditorApplication.delayCall += EditorApplication.EnterPlaymode;
    }
    static void OnState(PlayModeStateChange state)
    {
        var path=SessionState.GetString(Flag,"");
        if(path.Length==0)return;
        if(state==PlayModeStateChange.EnteredPlayMode){
            SessionState.EraseString(Flag);
            try{
                var root=Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(PathG+"PF_Humano_D084.prefab"));
                var animator=root.GetComponent<Animator>();
                animator.runtimeAnimatorController=AssetDatabase.LoadAssetAtPath<AnimatorController>(path);
                animator.applyRootMotion=false;animator.cullingMode=AnimatorCullingMode.AlwaysAnimate;animator.speed=0;
                var cam=new GameObject("Review").AddComponent<Camera>();cam.orthographic=true;
                var sun=new GameObject("Sun").AddComponent<Light>();sun.type=LightType.Directional;
                var dv=new GameObject("Look").AddComponent<DirectorVisual>();
                dv.ajustes=Object.Instantiate(AssetDatabase.LoadAssetAtPath<AjustesVisuales>("Assets/_MV/Visual/AjustesVisuales.asset"));
                dv.sol=sun;dv.camara=cam;dv.Aplicar();cam.enabled=false;
                cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.18f,.21f,.24f);
                root.AddComponent<D084Probe>().Begin(cam);
            }catch(Exception e){Debug.LogException(e);EditorApplication.Exit(4);}
        }
    }
}
#endif
