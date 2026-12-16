# [Codex] 15 Dec 2026 · D-155 · Hand contact

Historical comparison. Superseded by [D-155 player integration](Production/README.md). Both PRs merged on 15 Dec 2026. Details below describe the earlier preview.

[Comparison at 30 Hz](Contact.mp4) · [Bow](76.jpg) · [Crossbow](188.jpg) · [Second pose](264.jpg) · [Measurements](metrics.txt)

Top row uses the previously approved arms with their original preview props. Bottom uses the same clips with the glove and inner body deformed together in hand space, and adjusted visual attachments. Hald has no separate finger tracks. The shell curl, thumb, prop silhouette and contact timing are estimates. Equipment is temporary. Do not treat this as proof of penetration-free contact or a runtime test.

Use Unity 6000.7.0f1 in the MV-Axilas lab with Arms153 clips and PR 91 scripts. Copy ContactReview.cs.txt to Assets/Editor/ContactReview.cs. Run ContactReview.Run with PASS=GloveBase then GloveFinal and matching log names. checkFinal.py compares the recorded arm, pose and clip data. compare.py makes the four-view comparison. The 312 matching records include clip endpoints. The 114 secondary contact samples measure only anchor alignment during full contact. These are not mesh distances. 308 unique playback frames per pass exclude duplicated endpoints.

After approval, coordinate with Claude before porting the sampled mesh changes to the game. Use a reusable glove deformation and attachment component with clean state restoration. Retest with final art, transitions, other costumes and live cameras. The review script bakes meshes for inspection and must stay outside the player.
