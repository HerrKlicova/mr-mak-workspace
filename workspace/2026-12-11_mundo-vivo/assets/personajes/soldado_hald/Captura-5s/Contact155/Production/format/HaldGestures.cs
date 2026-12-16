using System.Collections.Generic;
using System.Linq;
using UnityEngine;

// [Codex] D-155. Visual attachments for the full player only. No changes to the avatar.
[DefaultExecutionOrder(505)]
public sealed class HaldGestures : MonoBehaviour
{
    Animator owner;
    Transform lh, rh, chest, socket, bow, cross, pack;
    HaldShield shield;
    Transform[] lines;
    SkinnedMeshRenderer[] skins;
    Mesh[] draws;
    MeshRenderer[] visible;
    List<Vector3>[] vertices;
    int[][] mask;
    bool[] wasEnabled;
    bool altered, showing, socketOn, shieldOn;
    readonly Dictionary<Color, Material> materials = new Dictionary<Color, Material>();
    static readonly Vector3 U = Vector3.up, X = Vector3.right, F = Vector3.forward;
    static readonly string[] Names = { "A_Humano_ArcoTensar", "A_Humano_ArcoApuntar", "A_Humano_ArcoSoltar", "A_Humano_BallestaRecargar" };

    public static bool Active(Animator anim)
    {
        var state = State(anim);
        return state.IsTag("HaldGesto") || state.IsTag("HaldMuro");
    }
    static AnimatorStateInfo State(Animator anim) => anim.IsInTransition(0) ? anim.GetNextAnimatorStateInfo(0) : anim.GetCurrentAnimatorStateInfo(0);
    public void Bind(Animator a, Transform s, HaldShield sh)
    {
        owner = a;
        socket = s;
        shield = sh;
        lh = a.GetBoneTransform(HumanBodyBones.LeftHand);
        rh = a.GetBoneTransform(HumanBodyBones.RightHand);
        chest = a.GetBoneTransform(HumanBodyBones.Chest);
    }
    void CreateVisuals()
    {
        skins = GetComponentsInChildren<SkinnedMeshRenderer>().Where(s => s.name == "SK_Hald_Brazos_color" || s.name == "SK_Hald_Cuerpo_color").ToArray();
        draws = new Mesh[skins.Length];
        visible = new MeshRenderer[skins.Length];
        mask = new int[skins.Length][];
        vertices = new List<Vector3>[skins.Length];
        wasEnabled = new bool[skins.Length];
        for (int i = 0; i < skins.Length; i++)
        {
            var go = new GameObject("Hald_GlovePose");
            go.transform.SetParent(skins[i].transform, false);
            var mesh = draws[i] = new Mesh { name = "Hald_GlovePose" };
            mesh.MarkDynamic();
            vertices[i] = new List<Vector3>(skins[i].sharedMesh.vertexCount);
            go.AddComponent<MeshFilter>().sharedMesh = mesh;
            var renderer = visible[i] = go.AddComponent<MeshRenderer>();
            renderer.sharedMaterials = skins[i].sharedMaterials;
            renderer.enabled = false;
        }
        Transform Prop(string n)
        {
            var t = new GameObject(n).transform;
            t.SetParent(transform, false);
            return t;
        }
        bow = Prop("Hald_Arco");
        cross = Prop("Hald_Ballesta");
        pack = Prop("Hald_Carcaj");
        Color wood = new Color(.55f, .26f, .09f), gold = new Color(.9f, .62f, .26f), dark = new Color(.21f, .1f, .07f);
        Transform Stroke(Transform p, Vector3 a, Vector3 b, float w, Color color)
        {
            var o = GameObject.CreatePrimitive(PrimitiveType.Cylinder);
            o.GetComponent<Collider>().enabled = false;
            var t = o.transform;
            t.SetParent(p, false);
            t.localPosition = (a + b) * .5f;
            t.localRotation = Quaternion.FromToRotation(Vector3.up, b - a);
            t.localScale = new Vector3(w, (a - b).magnitude * .51f, w);
            if (!materials.TryGetValue(color, out var mat))
            {
                mat = new Material(Shader.Find("MV/Toon"));
                mat.SetColor("_BaseColor", color);
                materials.Add(color, mat);
            }
            o.GetComponent<Renderer>().sharedMaterial = mat;
            return t;
        }

        foreach (var p in new[] { bow, cross })
        {
            bool wide = p == cross;
            Vector3 Point(float t) => (wide ? X * .41f : U * .64f) * t + (wide ? F * .32f : Vector3.zero) - (wide ? F : X) * (.16f * t * t);
            for (int j = -12; j < 12; j++)
                Stroke(p, Point(j / 12f), Point((j + 1) / 12f), .032f - .012f * Mathf.Abs(j) / 12f, Mathf.Abs(j) < 2 ? dark : Mathf.Abs(j) == 10 ? gold : wood);
            if (wide)
                Stroke(p, Point(-1), Point(1), .005f, Color.gray);
        }
        Stroke(cross, -F * .47f, F * .39f, .046f, dark);
        Stroke(cross, F * .30f, F * .33f, .081f, gold);
        Stroke(pack, -U * .25f, U * .19f, .15f, dark);
        Stroke(pack, U * .16f, U * .19f, .16f, gold);
        for (int j = -2; j <= 2; j++)
            Stroke(pack, U * .18f + X * j * .024f, U * (.34f - .01f * j) + X * j * .032f, .018f, wood);
        lines = new[] { Stroke(bow, U, U + X, .005f, new Color(.86f, .77f, .56f)), Stroke(bow, U, U + X, .005f, new Color(.86f, .77f, .56f)) };
    }
    void SetGloves(bool on)
    {
        if (altered == on)
            return;
        altered = on;
        for (int i = 0; i < skins.Length; i++)
        {
            if (!skins[i])
                continue;
            if (on)
                wasEnabled[i] = skins[i].enabled;
            visible[i].enabled = on && wasEnabled[i];
            skins[i].enabled = !on && wasEnabled[i];
        }
    }
    void OnDisable()
    {
        if (!showing)
            return;
        showing = false;
        SetGloves(false);
        if (bow)
        {
            bow.gameObject.SetActive(false);
            pack.gameObject.SetActive(false);
            cross.gameObject.SetActive(false);
        }
        if (socket)
            socket.gameObject.SetActive(socketOn);
        if (shield)
            shield.gameObject.SetActive(shieldOn);
    }
    void OnDestroy()
    {
        foreach (var m in materials.Values)
            Destroy(m);
        if (draws != null)
        foreach (var m in draws)
            Destroy(m);
        if (visible != null)
        foreach (var r in visible)
        if (r)
            Destroy(r.gameObject);
        if (bow)
            Destroy(bow.gameObject);
        if (cross)
            Destroy(cross.gameObject);
        if (pack)
            Destroy(pack.gameObject);
    }
    void LateUpdate()
    {
        if (!owner || !owner.isInitialized || !owner.runtimeAnimatorController || !Active(owner))
        {
            OnDisable();
            return;
        }
        var state = State(owner);
        if (!showing)
        {
            showing = true;
            socketOn = socket && socket.gameObject.activeSelf;
            shieldOn = shield && shield.gameObject.activeSelf;
            if (socket)
                socket.gameObject.SetActive(false);
        }
        if (shield)
            shield.gameObject.SetActive(shieldOn && state.IsTag("HaldMuro"));
        int k = 0;
        while (k < Names.Length && !state.IsName(Names[k]))
            k++;
        bool equipped = k < Names.Length;
        if (equipped && !bow)
            CreateVisuals();
        if (!bow)
            return;
        SetGloves(equipped);
        bow.gameObject.SetActive(k < 3);
        pack.gameObject.SetActive(k < 3);
        cross.gameObject.SetActive(k == 3);
        if (!equipped)
            return;
        pack.SetPositionAndRotation(chest.position + transform.TransformDirection(new Vector3(.14f, .12f, -.21f)), transform.rotation * Quaternion.Euler(0, 0, -24));
        Fit(Names[k], Mathf.Clamp01(state.normalizedTime) * state.length * 30f);
    }
    float Ramp(float v, float a, float b) => Mathf.SmoothStep(0, 1, Mathf.InverseLerp(a, b, v));
    Vector3 L, R;
    void Fit(string n, float i)
    {
        bool a = n.Contains("Arco");
        float t = n.Contains("Apuntar") ? 64 : n.Contains("Soltar") ? 92 + i : i;
        float w = a ? Ramp(t, 18, 32) * (1 - Ramp(t, 96, 108)) : Ramp(i, 11, 27) * (1 - Ramp(i, 43, 58)) + Ramp(i, 85, 97) * (1 - Ramp(i, 126, 142));
        Vector3 Flat(Vector3 v, Vector3 norm) => Vector3.ProjectOnPlane(v, norm).normalized;
        var lr = Quaternion.FromToRotation(-lh.right, Flat(U, lh.up));
        var rr = Quaternion.FromToRotation(rh.right, Flat(U, rh.up));
        var ql = a ? lr : Quaternion.identity;
        var qr = a ? Quaternion.Slerp(Quaternion.identity, rr, w) : Quaternion.identity;
        L = lh.position + ql * lh.TransformDirection(new Vector3(0, .071f, -.056f));
        R = rh.position + qr * rh.TransformDirection(new Vector3(0, .071f, -.056f));
        var dir = Vector3.Slerp(transform.TransformDirection(new Vector3(-.96f, .04f, -.30f).normalized), (L - R).normalized, w);
        if (!a)
        {
            // Orient the visual along the two glove anchors. Keep the approved bones unchanged.
            for (int it = 0; it < 8; it++)
            {
                ql = Quaternion.FromToRotation(lh.right, -dir);
                qr = Quaternion.Slerp(Quaternion.identity, Quaternion.FromToRotation(rh.right, dir), w);
                L = lh.position + ql * lh.TransformDirection(new Vector3(0, .071f, -.062f));
                R = rh.position + qr * rh.TransformDirection(new Vector3(0, .071f, -.062f));
                dir = Vector3.Slerp(transform.TransformDirection(new Vector3(-.96f, .04f, -.30f).normalized), (L - R).normalized, w);
            }
        }

        if (a)
        {
            var axis = ql * (-lh.right);
            bow.SetPositionAndRotation(L, Quaternion.LookRotation(Vector3.Cross(Flat(lh.up, axis), axis), axis));
            var v = Vector3.Lerp(-X * .16f, bow.InverseTransformPoint(R), Ramp(t, 22, 32) * (1 - Ramp(t, 96, 101)));
            for (int j = 0; j < 2; j++)
            {
                var tip = U * (j == 0 ? .64f : -.64f) - X * .16f;
                var h = lines[j];
                h.localPosition = (tip + v) * .5f;
                h.localRotation = Quaternion.FromToRotation(U, tip - v);
                h.localScale = new Vector3(.005f, (tip - v).magnitude * .5f, .005f);
            }
        }
        else
            cross.SetPositionAndRotation(L, Quaternion.LookRotation(dir, U));
        for (int j = 0; j < skins.Length; j++)
        {
            bool inner = skins[j].name.Contains("Cuerpo");
            if (!inner && !skins[j].name.Contains("Brazos"))
                continue;
            var tr = skins[j].transform;
            skins[j].BakeMesh(draws[j]);
            var vs = vertices[j];
            draws[j].GetVertices(vs);
            bool first = mask[j] == null;
            if (first)
                mask[j] = new int[vs.Count];
            for (int k = 0; k < vs.Count; k++)
            {
                var wp = tr.TransformPoint(vs[k]);
                if (first)
                {
                    bool IsHand(Transform t)
                    {
                        var pt = t.InverseTransformPoint(wp);
                        return pt.y > -.11f && pt.y < .19f && Mathf.Abs(pt.x) < .11f && Mathf.Abs(pt.z) < .105f;
                    }
                    mask[j][k] = IsHand(lh) ? 1 : IsHand(rh) ? 2 : 0;
                }
                if (mask[j][k] == 0)
                    continue;
                bool left = mask[j][k] == 1;
                var hand = left ? lh : rh;
                var q = left ? ql : qr;
                float amount = left ? 1 : w;
                var p = hand.InverseTransformPoint(wp);
                float x = left ? p.x : -p.x;
                float z = a ? .056f : .062f;
                float r = a ? .016f : .023f;
                float roll = Ramp(p.y, -.087f, .022f);
                if (inner)
                    p = Vector3.Lerp(p, new Vector3(p.x * .61f, p.y * .67f, -.020f), Ramp(p.y, -.034f, .028f));
                var orig = p;
                float thumb = 1 - Ramp(x, -.065f, -.046f);
                float s = p.y - .071f;
                if (s > 0)
                {
                    float theta = Mathf.Min(3.12f, s / (r + .012f));
                    float radius = Mathf.Max(r + .0004f, z + p.z + .33f * s);
                    p.y = .071f + radius * Mathf.Sin(theta);
                    p.z = -z + radius * Mathf.Cos(theta);
                }
                if (thumb > 0)
                {
                    var v = orig;
                    v.y -= .024f * Ramp(v.y, .005f, .076f);
                    v.z -= .022f * Ramp(v.y, .002f, .049f);
                    v.x *= 1 - .29f * Ramp(v.y, 0, .052f);
                    p = Vector3.Lerp(p, v, thumb);
                }
                var radial = new Vector2(p.y - .071f, p.z + z);
                if (radial.magnitude < r && p.y > .033f)
                {
                    radial = radial.normalized * r;
                    p.y = .071f + radial.x;
                    p.z = radial.y - z;
                }
                var final = Quaternion.Slerp(Quaternion.identity, q, roll) * hand.TransformDirection(Vector3.Lerp(orig, p, amount));
                vs[k] = tr.InverseTransformPoint(hand.position + final);
            }
            draws[j].SetVertices(vs);
            draws[j].RecalculateNormals();
            draws[j].RecalculateBounds();
        }

    }
}
