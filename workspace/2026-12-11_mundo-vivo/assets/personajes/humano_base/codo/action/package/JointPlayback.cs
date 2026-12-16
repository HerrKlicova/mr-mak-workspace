using System.Collections.Generic;
using UnityEngine;

namespace MV.Personajes
{
    // Opt in on the male work prefab. Animator, navigation, events and gameplay remain authoritative.
    [DefaultExecutionOrder(540)]
    [RequireComponent(typeof(Animator), typeof(WorkEquipment))]
    [DisallowMultipleComponent]
    public sealed class JointPlayback : MonoBehaviour
    {
        public JointSamples[] library;
        public bool manual;
#if UNITY_EDITOR
        public double LastSampleMs { get; private set; }
#endif
        public AnimationClip ActiveClip => current ? current.clip : null;

        private readonly List<AnimatorClipInfo> playing = new List<AnimatorClipInfo>(4);
        private SkinnedMeshRenderer[] original;
        private bool[] visibility;
        private Animator animator;
        private WorkEquipment gear;
        private JointSamples current;
        private Vector3 cycleTravel;
        private bool restingOnGround;
        private Part[] parts;
        private Transform held;
        private Vector3 savedPosition;
        private Quaternion savedRotation;

        private sealed class Part
        {
            public Transform node;
            public MeshFilter filter;
            public MeshRenderer renderer;
            public Mesh mesh;
            public Vector3[] positions, normals;
        }

        private void Awake()
        {
            animator = GetComponent<Animator>();
            gear = GetComponent<WorkEquipment>();
            var owned = new List<SkinnedMeshRenderer>();
            foreach (var skin in GetComponentsInChildren<SkinnedMeshRenderer>(true))
                if (skin.name.StartsWith("Humano_", System.StringComparison.Ordinal)) owned.Add(skin);
            original = owned.ToArray();
            visibility = new bool[original.Length];
        }

        private void LateUpdate()
        {
            if (manual) return;
            if (!animator.isActiveAndEnabled || !animator.runtimeAnimatorController ||
                animator.layerCount != 1 || animator.IsInTransition(0))
            {
                Restore();
                return;
            }
            animator.GetCurrentAnimatorClipInfo(0, playing);
            if (playing.Count != 1 || playing[0].weight < .999f) { Restore(); return; }
#if UNITY_EDITOR
            long start = System.Diagnostics.Stopwatch.GetTimestamp();
#endif
            Sample(playing[0].clip, animator.GetCurrentAnimatorStateInfo(0).normalizedTime);
#if UNITY_EDITOR
            LastSampleMs = (System.Diagnostics.Stopwatch.GetTimestamp() - start) * 1000.0 /
                System.Diagnostics.Stopwatch.Frequency;
#endif
        }

        public bool Sample(AnimationClip clip, float phase)
        {
            if (!isActiveAndEnabled || !clip || library == null || !float.IsFinite(phase)) { Restore(); return false; }
            if (!current || current.clip != clip)
            {
                Restore();
                foreach (var item in library)
                    if (item && item.clip == clip) { current = item; break; }
                if (!current) return false;
                // SampleAnimationClip includes authored travel. Remove it once in the
                // actor-local visual so navigation or the Animator owns the real motion.
                cycleTravel = clip == gear.clips[3] ? clip.averageSpeed * (clip.length * animator.humanScale) : Vector3.zero;
                restingOnGround = clip == gear.clips[6] || clip.name.StartsWith("A_Humano_Muerte", System.StringComparison.Ordinal);
                for (int i = 0; i < original.Length; i++)
                {
                    visibility[i] = original[i].enabled;
                    original[i].enabled = false;
                }
                if (parts == null) parts = new Part[current.surfaces.Length];
                for (int i = 0; i < parts.Length; i++)
                {
                    var p = parts[i];
                    if (p == null)
                    {
                        var obj = new GameObject("Joint surface");
                        obj.layer = gameObject.layer;
                        obj.transform.SetParent(transform, false);
                        p = parts[i] = new Part { node = obj.transform, filter = obj.AddComponent<MeshFilter>(),
                            renderer = obj.AddComponent<MeshRenderer>() };
                    }
                    var surface = current.surfaces[i];
                    if (p.mesh) Destroy(p.mesh);
                    p.mesh = Instantiate(surface.template);
                    p.mesh.MarkDynamic();
                    p.positions = p.mesh.vertices;
                    p.normals = p.mesh.normals;
                    p.filter.sharedMesh = p.mesh;
                    p.renderer.sharedMaterial = surface.material;
                    p.renderer.enabled = true;
                }
                if (current.tool >= 0)
                {
                    held = gear.props[current.tool].transform;
                    savedPosition = held.localPosition;
                    savedRotation = held.localRotation;
                }
            }

            float time = clip.isLooping ? Mathf.Repeat(phase, 1) * current.count :
                Mathf.Clamp01(phase) * (current.count - 1);
            int a = Mathf.Min(Mathf.FloorToInt(time), current.count - 1);
            int b = a + 1 == current.count ? (clip.isLooping ? 0 : a) : a + 1;
            float t = time - a;
            for (int i = 0; i < parts.Length; i++)
            {
                var s = current.surfaces[i];
                var p = parts[i];
                // Compensate each endpoint before interpolation, including the wrap to zero.
                var offset = cycleTravel * (Mathf.Lerp(a, b, t) / current.count);
                p.node.SetLocalPositionAndRotation(Vector3.Lerp(s.origins[a],s.origins[b],t) - offset,
                    Quaternion.Slerp(s.rotations[a],s.rotations[b],t));
                int stride = s.indices.Length * 9;
                int u = a * stride, v = b * stride;
                foreach (int k in s.indices)
                {
                    p.positions[k] = Vector3.Lerp(Position(s.samples,u),Position(s.samples,v),t);
                    p.normals[k] = Vector3.Lerp(Normal(s.samples,u),Normal(s.samples,v),t).normalized;
                    u += 9;
                    v += 9;
                }
                p.mesh.vertices = p.positions;
                p.mesh.normals = p.normals;
            }
            // The final support on a fall can be a shoulder or a hand. Limit
            // penetration only, preserving airborne phases and actor motion.
            if (restingOnGround)
            {
                float lowest = 0;
                foreach (var part in parts)
                {
                    Vector3 up = Quaternion.Inverse(part.node.localRotation) * Vector3.up;
                    float y = part.node.localPosition.y;
                    foreach (var vertex in part.positions)
                        lowest = Mathf.Min(lowest, y + Vector3.Dot(up,vertex));
                }
                if (lowest < 0)
                    foreach (var part in parts) part.node.localPosition -= lowest * Vector3.up;
            }
            if (held)
            {
                held.SetPositionAndRotation(transform.TransformPoint(Vector3.Lerp(current.gripPositions[a], current.gripPositions[b], t)),
                    transform.rotation * Quaternion.Slerp(current.gripRotations[a],current.gripRotations[b],t));
            }
            return true;
        }

        private static Vector3 Position(byte[] x, int i) => new Vector3(
            (short)(x[i] | x[i+1]<<8), (short)(x[i+2] | x[i+3]<<8), (short)(x[i+4] | x[i+5]<<8)) * .0001f;
        private static Vector3 Normal(byte[] x, int i) => new Vector3(x[i+6]-127, x[i+7]-127, x[i+8]-127);

        public void Restore()
        {
            if (!current) return;
            if (held) held.SetLocalPositionAndRotation(savedPosition, savedRotation);
            held = null;
            foreach (var p in parts) if (p != null && p.renderer) p.renderer.enabled = false;
            for (int i=0; i<original.Length; i++) if (original[i]) original[i].enabled = visibility[i];
            current = null;
        }
        private void OnDisable() => Restore();
        private void OnDestroy()
        {
            if (parts == null) return;
            foreach (var p in parts) if (p != null)
            {
                if (p.mesh) Destroy(p.mesh);
                if (p.node) Destroy(p.node.gameObject);
            }
        }
    }
}
