---
name: fashion-3d
description: SUPERSEDED for 3D reels and Shorts since 25/11/2026 (use the polyghost skill). Build 3D animated videos for Jacopo's channel and Inverso entirely in code (three.js, rendered by HyperFrames): vertical 3D Shorts in the atelier world, animated 3D explainers (the "Autogrill" format), metaphor worlds, a 3D garment that turns, and Jacopo's own 3D mascot. Use for any request about a 3D Short, a 3D scene, a 3D garment, "mondo 3D", mascotte, or realism of a 3D render. NOT for cutting camera footage, grading, plates on a talking head (that is youtube-edit).
---

# fashion-3d: 3D films in code

> **Dal 25/11/2026 i reel e gli Short 3D si fanno con la skill `polyghost` (comando `/polyghost`, che dal 01/12/2026 sostituisce `director`), non con questa.** Decisione di Jacopo dopo il test completo (prova T1MLINE): «sul 3D non c'è proprio metro di paragone». Niente fusione tra le due skill. Questa resta come archivio dei metodi e per lavori 3D che non sono reel (oggetti, GLB da Tripo da alleggerire, scene singole).

*Born 16/11/2026 as a split from `youtube-edit` (which keeps editing, motion plates, grading, sound). This skill owns everything about generating 3D.*

## Where things are

| Need | File |
|---|---|
| Make a vertical 3D Short (steps, voice, sound, review, render, publish) | `references/short-3d-sop.md` |
| Make a 3D explainer (one cartoon world the camera flies through) + product/scenery kit | `references/explainer-3d-sop.md`, `formats/explainer3d/` |
| Jacopo's verdicts and taste on 3D (read BEFORE building) | `references/taste-3d.md` |
| What the 8 fps study of the reference reels taught us (continuous camera, never still, metaphor worlds) | `references/inspo-8fps-2026-11-16.md` |
| Critic loop (fresh judge compares a frame with a real target, rubric 0-10) | `references/critic-loop.md` |
| Hybrid shot: Blender layout + keyframes (Gemini) + image-to-video (Seedance on ElevenLabs) + lip-sync | `references/hybrid-blender-ai-sop.md` |
| Metaphor-world Short (new format) | `references/metaphor-world-sop.md` |
| Research 23/11: tools and skills for a top-level Blender (lip sync, mocap, camera, toy look, agent skills) | `references/research-blender-pro-2026-11-23.md` |
| Twin shot 23/11: the hybrid AI clip rebuilt in Blender only (Rhubarb replacement mouths, brow bones, IK gestures, Shakify, EEVEE look) | `references/twin-shot-blender-sop.md` |
| Blender test plan (next session) | `references/blender-test-plan.md` |
| 8 fps review tools | `scripts/review8.py` (`sheets`, `still`, `seek`) |
| Third-party Blender skills installed (materials, lighting, cameras, rendering, export, modeling, fit loop) | `references/third-party-blender-skills.md` |
| Realism upgrade plan and the tools researched (Blender, Hunyuan3D, UniRig, dream-loop) | `references/realism-plan.md` |
| Engine code | `engine/world3d.py` (Python side) and `engine/vendor/` (three.js r170 + `world3d.js` + `atelier-*.js` + add-ons GLTFLoader, RoundedBoxGeometry, RoomEnvironment). `youtube-edit/formats/world3d.py` is only a shim so old imports keep working. Moved 16/11/2026, verified pixel-identical on 6 frames of Short #2. |
| Sound, voice, mix | same method as `youtube-edit/references/sound.md`; the Short/explainer SOPs say which parts apply |

## Rules that always apply (from Jacopo's notes and the 8 fps study)

1. **Every frame is a pure function of time.** No clocks, no random, no state between frames (the render jumps around).
2. **Never still for more than 0.8 s.** Between words there is always an object move or a camera move; check it on an 8 fps contact sheet before every render. (Measured on our Shorts: 1.5 s holds with only a caption on screen.)
3. **The camera glides continuously and follows the object that acts**, with depth of field always on in the metaphor/diorama look. Whips are 3 frames with real motion blur, not the main move.
4. **The hero object gets the modelling hours** (garment with waistband, loops, welt pockets, seams, real fabric surface); the room comes second.
5. **A character who reacts** gives life to the empty moments: Jacopo's own 3D mascot (a small stylised Jacopo, built from `personale/style_jacopo` memory: fitted/wide silhouette, Texan boots, selvage denim, black + indigo + olive), never a spool or a generic thing. The channel is a personal brand.
6. **Open on the logo / a vivid first frame; the hook is TRUE in frame 1.**
7. **No venetian-blind light** (Jacopo: it reads as a render error). A real window with a real cross is fine.
8. **Review at 8 fps** (contact sheets of 24 frames = 3 s) before any 4K render. Time estimate to Jacopo before long renders.
9. **Show before you spend:** stills, then a draft, then the final. `videos/` is local only (outside git); renders go to iCloud › Video 3D moda with the version in the file name.

## Engine features added 16/11/2026 (all opt-in, old Shorts identical)
`w.room(env=0.22, grade=True)` or `w.room(...).photo()` (reflections + one grade) · `w.glb(id, file, fit=height_m)` (3D models, e.g. from Blender) · `w.solid(id, "rbox", ..., radius=)` (bevelled box) · `w.mascot(id, walk=[(t0,t1)], wave=[...], hop=[t...])` (Jacopino) · `w.prop("dotgrid", ...)` and `w.prop("ctaplate", ..., text="Scrivi *PANTALONE*")` (data as objects, call to action in the scene). Afternoon 16/11: `w.soft()` (soft shadows + sky occlusion), `prop("window", ..., view="day"|"dusk"|"night")` (Rome outside), `w.glb(..., fabric=True)` (engine twill on Blender garments). **Hero trouser = Blender**: `scripts/blender_trouser.py` (run in Blender via the MCP, ~80 s incl. cloth sim) exports `trouser.glb`.

## Status
- Phases 1, 2, 3, 5 (v1) and 6 (partly): done 16/11/2026. Next: phase 4, the Blender garment test, in a NEW session (`references/blender-test-plan.md`); then Jacopino v2, a first metaphor-world Short, the critic loop with an image API. Plan and results: `references/realism-plan.md`.
