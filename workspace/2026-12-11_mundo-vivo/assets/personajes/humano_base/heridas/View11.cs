using UnityEngine;
using UnityEditor;
using System.IO;
using System.Linq;
using UnityEngine.Rendering;
using UnityEditor.SceneManagement;
using MV.Personajes;
public static class View11{
 public static void Run(){
  CheckWounds.Check();
  EditorSceneManager.NewScene(NewSceneSetup.EmptyScene);
  var cam=new GameObject("Camera").AddComponent<Camera>();cam.orthographic=true;cam.clearFlags=CameraClearFlags.SolidColor;cam.backgroundColor=new Color(.18f,.22f,.28f);
  var sun=new GameObject("Sun").AddComponent<Light>();sun.type=LightType.Directional;sun.intensity=1.6f;sun.transform.rotation=Quaternion.Euler(38,155,0);
  RenderSettings.sun=sun;RenderSettings.ambientMode=AmbientMode.Flat;RenderSettings.ambientLight=Color.gray;
  foreach(string tag in new[]{"Humano","Humana"}){
   var root=Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/unity-ready/humano_base/Trabajos/PF_"+tag+"_Trabajos.prefab"));
   var anim=root.GetComponent<Animator>();anim.Rebind();
   var nodes=root.GetComponentsInChildren<Transform>(true).Where(t=>t.name.StartsWith(tag+"_")).ToDictionary(t=>t.name.Substring(7),t=>t.gameObject);
   void Toggle(string name,string variant){nodes[name].SetActive(false);nodes[name+"_"+variant].SetActive(true);}
   void Shot(string name,Vector3 center,float size,Vector3 dir){
    var rt=new RenderTexture(720,540,24);cam.targetTexture=rt;cam.orthographicSize=size;cam.transform.position=center+dir*3;cam.transform.LookAt(center);cam.Render();RenderTexture.active=rt;
    var tex=new Texture2D(720,540,TextureFormat.RGB24,false);tex.ReadPixels(new Rect(0,0,720,540),0,0);tex.Apply();File.WriteAllBytes(tag+name+".png",tex.EncodeToPNG());cam.targetTexture=null;RenderTexture.active=null;rt.Release();
   }
   Shot("Normal",new Vector3(0,1.66f,0),.16f,Vector3.forward);
   Toggle("Ojo_I","Parche");Toggle("Ojo_D","Munon");Toggle("Brazo_I","Munon");nodes["Mano_I"].SetActive(false);
   nodes["Forearm_R"].SetActive(false);nodes["Short_D"].SetActive(true);Toggle("Mano_D","Garfio");Toggle("Pierna_I","Vendada");nodes["Pie_I"].SetActive(false);Toggle("Pie_D","Munon");
   foreach(var r in root.GetComponentsInChildren<SkinnedMeshRenderer>())if(r.sharedMaterial.HasProperty("_Cicatrices"))r.material.SetFloat("_Cicatrices",1);
   Shot("Face",new Vector3(0,1.66f,0),.16f,Vector3.forward);
   Shot("Recovery",new Vector3(0,.95f,0),.93f,new Vector3(-.25f,.2f,1));
   var hand=root.GetComponent<HumanWorkPose>().right;
   nodes["Mano_D_Garfio"].SetActive(false);nodes["Mano_D_Munon"].SetActive(true);
   sun.transform.rotation=Quaternion.LookRotation(new Vector3(-1,-.5f,-.5f));
   Shot("Carpus",hand.hand.position,.153f,new Vector3(1,.35f,1));
   sun.transform.rotation=Quaternion.Euler(38,155,0);
   nodes["Mano_D_Munon"].SetActive(false);nodes["Mano_D_Garfio"].SetActive(true);
   Shot("Hook",hand.hand.position+.075f*(hand.hand.position-hand.lower.position).normalized,.128f,new Vector3(.3f,1,1));
   nodes["Forearm_R"].SetActive(true);nodes["Short_D"].SetActive(false);nodes["Mano_D_Garfio"].SetActive(false);nodes["Mano_D_ManoRunica"].SetActive(true);
   Shot("Rune",hand.hand.position+.075f*(hand.hand.position-hand.lower.position).normalized,.128f,new Vector3(.3f,1,1));
   nodes["Mano_D_ManoRunica"].SetActive(false);nodes["Mano_D_ManoLaton"].SetActive(true);
   Shot("Brass",hand.hand.position+.075f*(hand.hand.position-hand.lower.position).normalized,.128f,new Vector3(.3f,1,1));
   anim.runtimeAnimatorController=AssetDatabase.LoadAssetAtPath<RuntimeAnimatorController>(MV.EditorTools.ColonosTrabajos.RutaControlador);
   anim.Rebind();anim.Play("Martillear",0,.25f);anim.Update(.001f);root.GetComponent<WorkEquipment>().Apply(2,.25f);root.GetComponent<HumanWorkPose>().Apply();
   foreach(var sk in root.GetComponentsInChildren<SkinnedMeshRenderer>()){
     var mesh=new Mesh();sk.BakeMesh(mesh);sk.enabled=false;
     var tmp=new GameObject("Sample");tmp.transform.SetParent(sk.transform,false);
     tmp.AddComponent<MeshFilter>().sharedMesh=mesh;tmp.AddComponent<MeshRenderer>().sharedMaterials=sk.sharedMaterials;
   }
   Shot("Pose",hand.hand.position,.44f,new Vector3(1,.15f,1));
   Object.DestroyImmediate(root);
  }
 }
}
