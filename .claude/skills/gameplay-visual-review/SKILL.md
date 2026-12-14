---
name: gameplay-visual-review
description: Verify a visual game change using controlled native captures, targeted behavioral checks and a reviewable evidence record. Use for animation, VFX, HUD or scene changes whose appearance must be judged in the actual game.
---

# Gameplay visual review

Read the requested change and its accepted baseline. Choose a short test that
can reveal the difference. Preserve the current scene and unrelated systems;
inspect editor state before taking control, and coordinate if another agent is
already using the same editor. Do not restart an active tool merely for a capture.

## Build a fair comparison

Use the game's actual camera, lighting, materials and normal playback speed.
Keep seed, subjects, route/action and framing comparable for OFF/ON or before/after
captures. Record any unavoidable difference. A slow-motion close-up is useful
diagnostic evidence, but it should not replace normal gameplay zoom.

A review lab should isolate the changed feature while retaining its production
code path. Do not "fix" a comparison with a separate demonstration implementation.
If synthetic input is needed, separate it from physical devices and restore
the prior input settings afterward. Discard transient test orders rather than
saving them into the authored scene.

## Check appearance and behavior separately

For animation, inspect contact, seams, interrupted transitions and responsive
controls. For VFX, inspect contrast, overlap, attachment and cleanup. For UI,
inspect readability, overflow, input blocking and real state. For terrain,
inspect scale, grounding, traversal and the gameplay camera.

Counters, hashes and saved values can prove wiring or unchanged inputs. They do
not prove visual quality. A screenshot does not prove a timed transition, and a
passing browser study does not prove native rendering cost. Measure the relevant
system only, and keep unrelated sound/narration quiet during visual-only checks.

## Leave useful evidence

Record the source revision, saved configuration, exact scenario, capture type,
observations and remaining issues. Label generated art, browser schematics,
isolated engine previews and native gameplay clearly. A successful agent check
does not imply the user accepted the result.

Provide short local loops or videos for motion and stills for detail. Keep the
original capture and a lightweight review copy with provenance. Do not repeatedly
recompress an already compressed delivery. Update the current specification when
behavior changes; put chronological details in the development log.

Example: compare a shield impact OFF/ON on dark and pale ground with identical
gameplay. Deliver the visible comparison plus cancellation and cleanup results;
leave final aesthetic acceptance explicit. Dependencies: native engine access
and a local capture method; a report viewer is optional.

## Verification in production

Compare image hashes at distinct phases when a skinned preview looks frozen.
If transforms change but the renderer stays stale, render a freshly baked mesh
per sample in an isolated test and label the result as a sampled preview.
For performance claims verify visible subjects, output resolution, frame caps
and an actual render in each timed iteration. Treat zero GPU samples as missing.
Report synchronized readback as total frame cost and repeat off/on passes.

Measure deformed soles relative to the physical floor with controller clearance.
Test walking, resting, diagonals and transitions. Keep running flight separate.
During each continuous stance compare both ankles and toes against the signed
controller velocity for each avatar. Report vertical gap and horizontal drift
independently. Compare belt, spine, knee and opposite wrist motion at matched
phases. Distinguish sampled playback from live blended movement.

Compare drawing strengths under matching lighting and poses against an
untreated frame. Check grayscale luminance and the surrounding scene at play
distance before attributing a palette change to brushwork.

For an equipment report, repeat the original camera and load both actual
props with their scene transforms. Compare both wrist axes and centers,
inspect the palms and thumb pads from inside, and check both silhouettes
during transitions. Report visible contact separately from socket alignment.
For shield clipping, compare the posed forearm with the visible triangles
in shield space during entry, hold and exit. Report the worst signed depth
and verify the frame from the front and side.

For kneeling, match the reference supports in profile throughout the hold.
Inspect a floor-level view and measure the gap at both ends of each bearing
edge on the skinned mesh. Check fastenings from an oblique angle.

Restore the gameplay camera orientation before input and movement updates
when movement is camera-relative. Log physical travel per segment, including
during material comparisons. If a walk cycles in place unexpectedly, repeat
at a known frame rate and report any unexplained difference.

Replay short repeated inputs and interrupted blends at multiple frame rates
with equipment fitted. Record input release, physical stop, blend onset and
settling separately. Compare the largest per-frame joint displacement at
each rate and inspect pelvis, neck and ankle alignment in profile.
