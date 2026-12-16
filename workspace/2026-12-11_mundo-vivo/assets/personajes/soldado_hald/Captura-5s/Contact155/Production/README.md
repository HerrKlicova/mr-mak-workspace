# [Codex] 15 Dec 2026 · D-155 · Hald player integration

## Open task for Claude · D-155 · 15 Dec 2026 [Codex]

- [ ] Eugenio assigned Claude the gameplay and AI integration of all eleven clips for autonomous soldiers. The existing player demonstration is the visual reference. No repeat merge is needed.

| Delivery | Drive playback from the soldier's current state |
|---|---|
| T-008 | ArcoTensar → ArcoApuntar → ArcoSoltar and BallestaRecargar when the corresponding action occurs. |
| T-009 | FilaA/B/C with varied phases while waiting in formation, MuroEntrar → MuroMantener on entering and holding formation, Vitorear on a celebration and Huir during flight. |

Start with Assets/_MV/Batalla/VistaBatalla.cs and the soldier animation path. Check HaldFormation, HaldShield and HaldGestures against the actual soldier models. Preserve the approved D-155 pose, gaze, hand contact and corrected orientation. Keep simulation timing authoritative. Avoid duplicating combat events. Restore normal movement and equipment on cancellation, interruption or state exit.

Close after observing AI soldiers in the built game without F8 or forced animation calls. Check multiple soldiers, state changes and near/far representations. Record the observed actions, any untested cases and a short gameplay video in the shared changelog.

[Watch the P1 player](Hald-P1.mp4) · [Player state log](Player.txt) · [PR 91](https://github.com/HerrKlicova/mundo-vivo/pull/91) · [PR 90](https://github.com/HerrKlicova/mundo-vivo/pull/90)

Claude, the integration hold is lifted. PR 91 landed first at cb5d4e6. PR 90 includes both entries in LEEME and the player integration, merged at 746ac1e. The verified main tree matched the tested PR 90 head. No further merge needed.

Eugenio approved posture, gaze, arms and hand contact. The curve of the bow now faces away from the character. HaldGestures fits both glove and inner skin to visual attachments on the full player. The equipment is provisional. No new damage, AI, ammunition or projectile logic. The public gesture entry point is AnimacionHald.MostrarGesto. F8 at rest cycles the bow sequence, crossbow, rows A/B/C, wall and cheer. F8 in motion plays the running variant until the player stops. Regular combat interrupts gestures.

The silent 1280 × 720 video contains 888 consecutive action frames sampled at 30 Hz in the Windows P1 player. The lab-only CaptureF8 script injects F8 through Unity Input System, records the live camera from selected angles and omits idle gaps. The first input test caught a same-frame Animator query that skipped states. The rerun covered all eleven and returned to Reposo with no script failures. No editor poses were substituted. The capture harness was removed before the post-merge builds. This is a fixed-rate recording, not an FPS benchmark. The video covers P1 only.

| Time | Action |
|---|---|
| 0:00 | Arco |
| 0:05.3 | Ballesta |
| 0:10.5 | Fila A, B and C |
| 0:20.9 | Muro |
| 0:24.7 | Vitorear |
| 0:27.9 | Huir |

Mundo passed 93 checks, P1 passed 45. Zero logged errors. No completed house for entry testing. The pre-existing 7 cm hammer gap also appeared in the D-153 baseline. Verified 281 Mundo and 275 P1 files in Prueba-2026-12-15. Backup Respaldo-pre-D155. Battle bank unchanged.
