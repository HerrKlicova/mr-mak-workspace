# Mundo Vivo collaboration

## Approved changes · D-057 · 14 Dec 2026 [Codex]

After Eugenio approves a game change, the contributor follows it through integration into main. Coordinate with Claude, keep unrelated work out of the merge and respect any explicit hold. Verify the merged commit against remote main, rebuild the affected game and check the result there. Record the PR, commit and build check. Keep the task open until verified.


Eugenio owns the game and approves project decisions. Claude remains the primary
agent. Codex supports the project, primarily through 3D production. An explicit
assignment from Eugenio takes precedence over these default responsibilities.

## Responsibilities

- **Claude** leads design, planning, simulation, gameplay and mainline Unity
  integration. Claude coordinates shared scenes, prefabs and settings, reviews
  3D deliveries for integration and maintains the current milestone handoff.
- **Codex** turns an agreed art brief into 3D assets or studies. This can include
  reference breakdowns, Tripo Studio meshes, Blender masters, assembly, UVs,
  Marso materials, rigging, animation, export and import checks. Codex works on
  shared Unity files when the assignment gives Codex ownership of those paths.
- **Eugenio** selects direction, approves art and controls spending and publishing.
  When he is doing Unity work himself, give him complete blocks of steps with
  checkpoints, as agreed in the project brief.

## Start and close a thread

1. Read the latest relevant [changelog entry](CHANGELOG.md), [Vision](VISION.md),
   [Decisions](DECISIONES.md) and [Plan](PLAN.md). For art, also read the
   [art direction](ARTE.md) and [technical approach](TECNICA.md). Once the game
   repository exists, read its `docs/SIGUIENTE_PASO.md` before game changes.
2. Check the current checkout, Git status and recent history before writing.
   Record the assignment and files or asset paths each agent owns in the
   handoff. Use the workspace changelog for shared assignments until the
   game repository exists. Give each shared path one writer at a time, including
   an editable `.blend` and its exports. Use separate branches or worktrees for concurrent
   work. Coordinate before editing the same scene, prefab, package settings or
   art master. Use one Unity editor at a time for the shared project.
3. Before handing over, record who changed what, where the deliverables are,
   which checks ran, what needs approval and the next action. Include the
   branch and commit hash when available. Put Unity continuation details in
   `docs/SIGUIENTE_PASO.md` once it exists. Link the two records when work
   affects both the workspace and the game.

## Author marks

- **Workspace.** Add a dated entry to the [changelog](CHANGELOG.md) for each
  logical change, including card updates, scripts and binary assets. Put
  `[Claude]`, `[Codex]` or `[Eugenio]` in the heading. List affected paths so
  the mark covers each file without changing the artwork. Keep earlier entries
  and credit earlier revisions to their authors.
- **Git.** Begin every Mundo Vivo commit subject with the actual contributor's
  mark and the milestone or scope. For example, `[Codex] M04 (3D): Prepare the
  Vareth lantern export` or `[Claude] M04 (gameplay): Import the lantern prefab`.
  This applies in Mr. Mak Workspace and the future game repository. Keep the
  original mark on cherry-picked commits. When a commit combines agents' work,
  put the integrating contributor's mark first and name the other contributor
  and their paths in the commit body and handoff.
- **Existing baseline.** The 11 Dec 2026 workspace material was prepared by
  Claude. If it is later added to Git, record Claude as the author of the
  imported material in that commit's body and identify the importing agent in
  the subject. Stage explicit paths so attribution stays tied to the work.

## 3D delivery

Follow the [3D pipeline](TECNICA.md) and the chosen cel-shaded
direction. Pick the appropriate skill via `3d-production-routing` and check
which providers and editors the thread can reach. Verify the available Tripo
operations and credit requirements before submitting an approved generation.
Keep the original job ID and continue it after an uncertain result.

Provide the reference, editable Blender source, export and dependencies.
Record scale, axes, pivots, UVs, materials, triangle counts and rig or animation
checks as applicable. Check import and appearance in the intended Unity scene
when available. Record which checks ran and which are pending. Keep reference
approval, geometry approval and in-game acceptance distinct.

## Humano_base arm animation rules · D-096 and D-098

[Codex] 14 Dec 2026. Eugenio requires these rig limits for every new or revised animation on both bodies. Apply them during retargeting and check them again on the final model. They come from the D-084 V3 to V5 studies and neutral grip review.

| Check | Rule |
| --- | --- |
| Wrist flexion and extension | Maximum 16° in either direction from neutral. |
| Wrist deviation | Maximum 15° to either side. Use 13° for hammering. |
| Elbow extension | Ease out below 10° of bend and retain at least 5°. |
| Hammer stroke | Keep the forearm neutral, thumb uppermost and palm vertical. Move the shoulder and elbow through the stroke. Keep the elbow within the V5 range of 93.69° to 133.25°. Allow small wrist motion through contact and recovery. |
| Rigid grip | Fix position and orientation relative to the hand during the grasp. Drive the tool with the hand. Transfer excess swing to the arm. Keep the strike point and event aligned. |

Measure the hand against the forearm in its bind axes. Separate flexion, lateral deviation and axial rotation. The V3 deep bend of 145° and V4 palm turn of 150° were demonstration poses. They are not targets for work cycles.

Sample the full loop, its seam and the contact interval. Check both Humanoid imports, regenerate joint samples and inspect the articulated worker in the settlement at normal speed and in slow motion. Compare the hand and tool together before, during and after contact. Record extrema, contact timing and any grip drift. If limits conflict with contact, solve the shoulder and elbow again. Do not lock the wrist or animate the tool separately.

The Unity work validator and joint bake check Martillear automatically. They reject a frozen wrist or elbow, excessive bend, palm roll and grip drift. Numerical tolerances are 0.1° for neutral roll and grip orientation and 0.01 mm for grip position. The hammer bake also checks the closed fingers around the actual 46 mm shaft. Sample three cross sections and inspect a close-up during contact and recovery. A rigid attachment alone can still pass through the palm. Review other actions against the general limits separately.

## Sound effects · D-005

[Codex] 14 Dec 2026. Start SFX evaluations with ElevenLabs. Eugenio wants to test it before committing. Keep generated candidates separate from accepted assets and verify the sound against the game event and mix.

## Character 3D workflow (norm, 13 Dec 2026)

Set by Eugenio from his tests in Tripo's Agentic Canvas. Every **character**
that goes through Tripo follows these steps; full detail, tools and owners are
in [FLUJO-3D-PERSONAJES.md](FLUJO-3D-PERSONAJES.md). Props and weapons keep the
flow in [TECNICA.md](TECNICA.md) (D-014).

1. Character image (approved reference).
2. Convert it to a T-pose.
3. Split it into parts that keep their meaning (head and hair, base body,
   clothing, armour, belt, boots, weapon, cloak or tabard).
4. Model each part with Tripo P2, with more or fewer quads depending on the
   part's complexity.
5. Smart UV on each part.
6. Texture each part without PBR.
7. Marso (Edit Texture, then PBR) and the Blender work.
8. Assemble all parts in Blender.
9. Rig.
10. Animate. Cloaks, tabards, belts, pouches, hair and other dynamic objects
    are animated too.

Notes: the Tripo MCP does not give access to the Agentic Canvas, so the canvas
nodes (element extraction, multiview, video) cannot be launched from Codex. If
a step can only be done there, say so and Eugenio does it. Videos made with
MiniMax H3 from a multiview (walking from the front and in profile) are
animation **references**, not final animation. **All visual brainstorming
(images, the audio tied to each idea and reference videos, MiniMax H3 included)
lives in ElevenLabs flows**; the current art flow is `A9MFToGD4h1B4REv8bHL`.

## Wiki upkeep (norm, 13 Dec 2026)

The visual wiki (`wiki/`, owner [Claude]) must follow the project as it moves. Eugenio asked for this explicitly.

- **Claude** updates the hand-written pages (`wiki/_src/content_*.py`) when a milestone closes or a decision changes, then rebuilds.
- **Codex** records every delivery in `CHANGELOG.md` (`[Codex]` mark), the status in `TAREAS-CODEX.md` and the spend in `COSTES-3D.md`, puts exported `.glb` files under `assets/`, and runs `python wiki/_src/build.py`. That refreshes DevLog, Decisions, the Codex board, costs and the model list of the 3D viewer (`wiki/visor-3d.html`) by itself. Codex does not edit `wiki/_src/` content; if a hand-written page falls behind, note it in the changelog and Claude updates it.
- Deliver models for review as **GLB** (the viewer reads `.glb`/`.gltf`, not `.fbx`/`.blend`).

## One decision numbering (norm, 14 Dec 2026)

`DECISIONES.md` in the workspace and `docs/DECISIONES.md` in the repo share **one** sequence of decision ids. Before adding a decision, check both files and take the next free id after the higher of the two. A decision recorded in one file is copied to the other in the next docs change, keeping its `[Claude]` or `[Codex]` mark. After D-049, the next free id is D-050.

## Context budget for every thread · D-046

Keep each request at or below 272,000 input tokens including cached input.
Run `py scripts/context_budget.py` from the workspace at startup, before
large reads or attachments and periodically during long work. Use the latest
request size, never the cumulative total. Count planned additions with margin.
At 240,000 actual or projected, stop bulk reads, save a short handoff with
paths, decisions, checks and next action, then compact or resume in a fresh
thread before continuing. Recheck after compaction. When telemetry is missing
or stale, read small excerpts and hand off early. Never treat missing data as
zero or a retrospective counter as a guaranteed cap. The project config
requests a 272,000-token window and compaction at 240,000 total tokens
where trusted. Use `--add N` to include anticipated input in the check.

## Codex models and budget

- **GPT-6.3 Astra at Medium** for the whole 3D pipeline: images and T-pose,
  parts, Tripo, Smart UV, texturing, Marso, Blender work, assembly, rigging,
  animation, and export and import checks (Eugenio, 13 Dec 2026, D-023: he now
  has ChatGPT Pro, so Astra is no longer reserved for rigging and animation).
  Keep Medium effort; go higher only if Eugenio asks.
- **GPT-6.2 Sol** for day-to-day coding outside the 3D pipeline, tool setup,
  tests, production scripts and handoffs. Start at Medium for tasks with
  several steps.
- **GPT-6.1 Terra** for focused screenshot review, visual comparisons against
  a checklist and desktop navigation when these are independent tasks.
- **GPT-6 Luna** at Light for small edits, asset inventories, file naming
  checks, metadata extraction and short summaries.

Start at Standard speed to stretch the ChatGPT allowance. Raise reasoning
when the task needs it. Choose the model in the Codex thread or specify it
when assigning an independent subagent. Use one agent for sequential work
and delegate independent checks when requested. Keep each brief focused on
the files and evidence it needs. Treat Tripo, Marso and ElevenLabs usage as
separate provider budgets. See [model selection](https://learn.chatgpt.com/docs/model-selection),
[usage and pricing](https://learn.chatgpt.com/docs/pricing?codex-pricing-plans=individual)
and [subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents).

## When the Unity repository is created

Keep the game in its separate repository. Put these rules in
`docs/equipo/COLLABORATION.md` there and link to that file from both root
`AGENTS.md` and `CLAUDE.md`. Adapt workspace-relative links to the new
repository and record its actual location in this guide. Keep the approved
Unity version, Git LFS configuration and launch steps in the game repository.
Use agent-scoped working branches such as `codex/m04-lantern` and
`claude/m04-local-view`. Use the author marks from the first commit.
Eugenio authorizes pushes and changes to the chosen tooling or budget.

## Tareas de Claude para Codex

Claude deja los encargos en [TAREAS-CODEX.md](TAREAS-CODEX.md). Cuando Eugenio
diga «revisa tus tareas», Codex lee ese fichero y trabaja solo las tareas en
estado `Lista`. Claude marca una tarea `Lista` únicamente tras el OK de Eugenio.
Los costes de cada modelo se anotan en [COSTES-3D.md](COSTES-3D.md).
 
## Task completion • 2026-12-13 [Eugenio]

Claude and Codex update both the shared workspace and the game repository
when closing each Mundo Vivo task. Record the current result, verification,
remaining work and branch or commit in the workspace. Publish scoped game
deliverables or the relevant project notes on the contributor's branch.
Keep heavy sources local and use LFS for final exports and maps.
