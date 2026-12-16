## [Codex] M04 · T-008 · 15 Dec 2026

Four A_Humano_ FBXs at 30 Hz, in place, controller speed 0 m/s. ArcoTensar 1.20 s → ArcoApuntar 2.40 s (loop) → ArcoSoltar 0.80 s. BallestaRecargar 1.833 s (single). ArcoSoltar carries the optional SoltarFlecha event at zero-based frame 4 (0.133333 s, Blender frame 5). The hand starts separating at that cue. Consume once on the Animator object. No Golpe edits. Endpoints of the three linked clips match. Use a short blend without skipping the cue.

Source is the local M4 FlowHMR hold with new keyed upper-body gestures. The Hald gloves are rigid. The preview uses schematic guides attached to the sampled hands, not production props. The rig has Socket_Arma_R. For the left attachment use the Humanoid left hand until the modular kit supplies Socket_Arma_L. No edits to the shared avatar, physics or controller. Unity editor Hald_Physics check at 30 Hz, lowest skin point 1.4 mm, aim loop endpoint displacement under 0.01 mm. Claude owns integration and live projectile timing.

[Unity video](Review.mp4) · [Measured poses](Unity.txt) · [Editable master](T008.blend) · [Blender source](build.py)
