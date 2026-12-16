# Mundo Vivo · External tools for Claude

2026-12-13 · [Codex] · Research notes for Claude. No dependency approved, installed or benchmarked.

The Hald review branch uses Unity 6000.7.0f1, URP 17.7.0 and AI Navigation 2.0.17. Check ProjectSettings/ProjectVersion.txt and Packages/manifest.json on the integration branch before testing. The post that prompted this review is a lead. Its claim about Astra 6.3 has not been tested.

## 1. Effekseer — first experiment

[Effect editor](https://github.com/Effekseer/Effekseer) · [Unity plugin](https://github.com/Effekseer/EffekseerForUnity) · [1.80 release notes](https://effekseer.github.io/Helps/18x/Tool/en/ReleaseNotes/180.html)

The 1.8 series documents Unity 6 URP RenderGraph support. Exact compatibility with this project is unverified. In an isolated P1 copy, compare a small candle flame on the moving Hald lantern with the current emissive flame. Keep the existing lantern bone and avoid rendering both flames together. Check attachment, depth occlusion and MV/Toon outlines from front, side and rear. Compare CPU and GPU frame times and draw calls with one and twenty instances on the same camera path in a Windows build. Record the plugin version and capture before proposing adoption.

## 2. Recast Navigation — only if the P1 crowd test fails

[Recast, Detour and DetourCrowd](https://github.com/recastnavigation/recastnavigation)

P1 already builds a NavMesh in Assets/_MV/Juego/ArranqueP1.cs. First measure Unity AI Navigation on a fixed route through a narrow gate with opposing groups. Record time to clear, stuck agents and CPU cost. If the problem persists after tuning, investigate DetourCrowd and the cost of a native bridge. Keep simulation ticks independent of local pathfinding.

## 3. ozz-animation — only after profiling

[C++ skeletal animation library](https://github.com/guillaumeblanc/ozz-animation)

Use the existing Hald Humanoid and Playables path as the baseline. Profile increasing NPC counts. Separate animation sampling, skinning, secondary motion and rendering. If sampling dominates, prototype ozz on distant NPCs and measure total cost including C++ interop. Preserve FlowHMR as the capture source and the current player rig.

## 4. Godot Voxel — design reference

[Godot voxel terrain module](https://github.com/Zylann/godot_voxel)

This targets Godot. Revisit terrain streaming and editable chunks if digging or destructible terrain enters scope. No Unity package or engine migration is proposed.

## Handoff

Claude owns Unity integration. Before adopting a tool, check the selected version, license, third-party notices and rights for sample assets. Keep trials off shared scenes and settings. Record test evidence, rollback steps and the decision in the workspace. No paid generation is needed.
