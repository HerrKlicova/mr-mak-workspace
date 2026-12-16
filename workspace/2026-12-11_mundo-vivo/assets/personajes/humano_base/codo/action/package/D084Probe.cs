#if UNITY_EDITOR
using System;
using System.IO;
using System.Linq;
using UnityEngine;
using UnityEditor;
using MV.Personajes;

[DefaultExecutionOrder(800)]
public class D084Probe:MonoBehaviour
{
    int j=0,f=0;
    JointPlayback player;
    Animator anim;
    Camera cam;
    Texture2D img;
    string folder;
    StreamWriter log;
    bool started,live;
    int tick,events,blends,settled;
    Vector3 initialWrist;
    float movement;
    Transform wrist;
    int first,last;
    public void Begin(Camera c)
    {
        player=GetComponent<JointPlayback>();anim=GetComponent<Animator>();
        folder=Environment.GetEnvironmentVariable("ARM_OUT");Directory.CreateDirectory(folder);
        cam=c;cam.targetTexture=new RenderTexture(900,900,24);
        img=new Texture2D(900,900,TextureFormat.RGB24,false);
        j=first=int.Parse(Environment.GetEnvironmentVariable("START_CLIP")??"0");
        last=Math.Min(int.Parse(Environment.GetEnvironmentVariable("END_CLIP")??"100"),player.library.Length-1);
        log=new StreamWriter(Path.Combine(folder,"play"+j+".txt"));log.AutoFlush=true;
        live=Environment.GetEnvironmentVariable("D096_LIVE")=="1";
        if(live){
            Time.captureDeltaTime=1f/60;
            GetComponent<WorkEquipment>().Impact+=()=>events++;
            wrist=GetComponent<HumanWorkPose>().right.hand;
            anim.speed=1;
            anim.Play("Base Layer.Trabajo_Labrar",0,0);
        }
        Debug.Log("ENTERED PLAY MODE "+Application.isPlaying+" clips "+player.library.Length);
    }
    void Update(){
        if(!player)return;
        if(live){
            if(tick==50)anim.CrossFadeInFixedTime("Base Layer.Trabajo_Martillear",.10f,0,0);
            started=true;
            return;
        }
        var item=player.library[j];
        float phase=(float)f/(item.clip.isLooping?item.count:item.count-1);
        anim.Play("Base Layer."+item.clip.name,0,phase);
        anim.Update(0);
        started=true;
    }
    void LateUpdate(){
        if(!started||!player)return;
        started=false;
        try{
            if(live){
                if(tick==1)initialWrist=wrist.position;
                if(tick>1)movement=Mathf.Max(movement,Vector3.Distance(initialWrist,wrist.position));
                if(anim.IsInTransition(0)){
                    if(player.ActiveClip)throw new Exception("Blend fallback missing");
                    blends++;
                }
                if(tick>63&&player.ActiveClip==player.library[2].clip)settled++;
                if(++tick==90){
                    Debug.Log($"LIVE frames={tick} impacts={events} blendFrames={blends} resumed={settled} wrist={movement}");
                    if(events!=2||blends<1||settled<15||movement<.05f)throw new Exception("Live timing check failed");
                    enabled=false;log.Dispose();EditorApplication.Exit(0);
                }
                return;
            }
            var item=player.library[j];var clip=item.clip;
            if(player.ActiveClip!=clip)throw new Exception("Wrong clip "+j+" wanted "+clip.name+" got "+player.ActiveClip);
            if(f==0)Debug.Log("PLAYTEST "+j+" "+clip.name+" travel "+(clip.averageSpeed*clip.length*anim.humanScale).ToString("F4"));
            if(!Application.isPlaying)throw new Exception("Outside play mode");
            if(GetComponentsInChildren<SkinnedMeshRenderer>().Any(r=>r.enabled))throw new Exception("Duplicate source skin");
            var parts=GetComponentsInChildren<MeshFilter>().Where(m=>m.name=="Joint surface").ToArray();
            if(parts.Length!=item.surfaces.Length)throw new Exception("Wrong part count");
            float bottom=20;
            foreach(var m in parts){
                if(!m.GetComponent<MeshRenderer>().enabled||!m.sharedMesh)throw new Exception("Missing mesh");
                var mat=m.transform.localToWorldMatrix;foreach(var v in m.sharedMesh.vertices)bottom=Mathf.Min(bottom,mat.MultiplyPoint3x4(v).y);
            }
            var st=anim.GetCurrentAnimatorStateInfo(0);
            log.WriteLine(FormattableString.Invariant($"{j} {f} {st.normalizedTime:F6} {bottom:F6} {parts.Length} {player.LastSampleMs:F5}"));
            for(int view=0;view<2;view++){
                var eye=view==0?new Vector3(.95f,.27f,3):new Vector3(3,.45f,.42f);
                var target=new Vector3(0,.925f,.06f);
                cam.orthographicSize=1.075f;
                if(j<3){target=new Vector3(0,1.08f,.24f);cam.orthographicSize=1.39f;}
                if(j==5){target=new Vector3(0,.78f,.20f);cam.orthographicSize=.88f;}
                if(j==6){target=new Vector3(0,.23f,-.89f);cam.orthographicSize=1.11f;eye=view==0?new Vector3(1,3,.18f):new Vector3(3,1,.28f);}
                if(clip.name.Contains("Muerte")||clip.name.Contains("Caer")||clip.name.Contains("Herido")||clip.name.Contains("Levant")){cam.orthographicSize=1.26f;target.y=.83f;eye=view==0?new Vector3(1,1.2f,3):new Vector3(3,1,.46f);}
                cam.transform.position=target+eye;cam.transform.LookAt(target);
                if(f==0)cam.Render();cam.Render();RenderTexture.active=cam.targetTexture;img.ReadPixels(new Rect(0,0,900,900),0,0);img.Apply();
                File.WriteAllBytes(Path.Combine(folder,$"a{j:00}_{view}_{f:000}.jpg"),img.EncodeToJPG(97));
            }
            f++;
            if(f==item.count){
                j++;f=0;
                if(j>last){
                    if(player.Sample(null,0)||player.ActiveClip)throw new Exception("Unknown clip fallback failed");
                    if(!player.Sample(item.clip,.5f))throw new Exception("Resume failed");
                    log.Dispose();player.enabled=false;
                    if(GetComponentsInChildren<SkinnedMeshRenderer>().Any(r=>!r.enabled))throw new Exception("Restore failed");
                    Debug.Log("PLAYBACK PASSED "+(last-first+1));enabled=false;
                    EditorApplication.Exit(0);
                }
            }
        }catch(Exception e){Debug.LogException(e);enabled=false;EditorApplication.Exit(3);}
    }
}
#endif
