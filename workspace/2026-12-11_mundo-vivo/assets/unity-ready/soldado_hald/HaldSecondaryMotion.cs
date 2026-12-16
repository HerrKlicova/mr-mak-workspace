using UnityEngine;
using System.Collections.Generic;

[DefaultExecutionOrder(500), DisallowMultipleComponent]
public sealed class HaldSecondaryMotion : MonoBehaviour
{
    [Range(0,2)] public float inertia = 1;
    [Range(.5f,2)] public float stiffness = 1;
    class Link {
        public Transform bone;
        public Quaternion bind;
        public Vector3 axis, tip, velocity, last;
        public float limit, frequency, length;
        public bool collide;
        public float radius;
    }
    readonly List<Link> links = new List<Link>();
    readonly List<Transform[]> legs = new List<Transform[]>();
    void OnEnable() => Bind();
    void OnDisable() {
        foreach(var l in links) if(l.bone) l.bone.localRotation=l.bind;
        links.Clear();
    }
    public void Bind() {
        OnDisable();
        legs.Clear();
        var bones=new Dictionary<string,Transform>();
        foreach(var b in GetComponentsInChildren<Transform>(true)) bones[b.name]=b;
        foreach(var side in new[]{"_L","_R"})
            if(bones.TryGetValue("UpperLeg"+side,out var a) && bones.TryGetValue("LowerLeg"+side,out var b) && bones.TryGetValue("Foot"+side,out var c))
                legs.Add(new[]{a,b,c});
        foreach(var b in GetComponentsInChildren<Transform>(true)) {
            if(!b.name.StartsWith("DYN_")) continue;
            bool light=b.name=="DYN_Farol", scarf=b.name=="DYN_Bufanda", cloth=b.name.StartsWith("DYN_Tabardo");
            var dir=scarf ? transform.forward*.78f-transform.up*.55f : -transform.up;
            if(light) dir+=transform.forward*.18f+transform.right*.16f;
            float len=light?.31f:cloth?.2f:scarf?.15f:.115f;
            float clearance=.115f;
            foreach(var leg in legs) for(int j=0;j<2;j++) {
                Vector3 a=leg[j].position, line=leg[j+1].position-a;
                Vector3 offset=b.position+dir.normalized*len-a;
                clearance=Mathf.Min(clearance,(offset-line*Mathf.Clamp01(Vector3.Dot(offset,line)/Mathf.Max(line.sqrMagnitude,.00001f))).magnitude*.96f);
            }
            links.Add(new Link {bone=b,bind=b.localRotation,axis=b.InverseTransformDirection(dir.normalized),
                radius=clearance,length=len,tip=b.position+dir.normalized*len,last=b.position,
                limit=light?26:cloth?22:scarf?7:10,frequency=light?8:cloth?14:scarf?24:19,collide=!scarf});
        }
    }
    void LateUpdate() => Step(Time.deltaTime);
    public void Step(float dt) {
        if(dt<=0) return;
        int steps=Mathf.Clamp(Mathf.CeilToInt(dt*120),1,12);
        float h=Mathf.Min(dt,.1f)/steps;
        foreach(var l in links) {
            var b=l.bone;
            b.localRotation=l.bind;
            Vector3 p=b.position, axis=b.TransformDirection(l.axis), delta=p-l.last;
            if(dt>.15f || delta.sqrMagnitude>.36f) {
                l.tip=p+axis*l.length;l.velocity=Vector3.zero;delta=Vector3.zero;
            }
            l.tip+=delta*(1-inertia);
            l.last=p;
            float w=l.frequency*stiffness;
            for(int i=0;i<steps;i++) {
                l.velocity+=((p+axis*l.length-l.tip)*(w*w)-1.15f*w*l.velocity)*h;
                l.tip+=l.velocity*h;
                if(l.collide) foreach(var leg in legs) for(int j=0;j<2;j++) {
                    var a=leg[j].position;
                    var line=leg[j+1].position-a;
                    var near=a+line*Mathf.Clamp01(Vector3.Dot(l.tip-a,line)/Mathf.Max(line.sqrMagnitude,.00001f));
                    var diff=l.tip-near;
                    float radius=Mathf.Min(l.radius,j==0?.115f:.1f);
                    if(diff.sqrMagnitude<radius*radius) l.tip=near+diff.normalized*radius;
                }
                var direction=Vector3.RotateTowards(axis,(l.tip-p).normalized,l.limit*Mathf.Deg2Rad,0);
                l.tip=p+direction*l.length;
                l.velocity=Vector3.ProjectOnPlane(l.velocity,direction);
            }
            b.rotation=Quaternion.FromToRotation(axis,l.tip-p)*b.rotation;
        }
    }
}
