using System;
using UnityEngine;

namespace MV.Personajes
{
    // Geometry is baked in actor space. Rigid regions (face and fingers) move as units.
    [PreferBinarySerialization]
    public sealed class JointSamples : ScriptableObject
    {
        [Serializable] public sealed class Surface
        {
            public Mesh template;
            public Material material;
            public int[] indices;
            public byte[] samples;
            public Vector3[] origins;
            public Quaternion[] rotations;
        }

        public AnimationClip clip;
        public int count;
        public Surface[] surfaces;
        public int tool = -1;
        public Vector3[] gripPositions;
        public Quaternion[] gripRotations;
    }
}
