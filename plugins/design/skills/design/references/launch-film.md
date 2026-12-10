# Launch films and product demos

Use when: a product demo, launch film, explainer, trailer, README hero clip or any short video whose job is to make a
stranger understand a product and want it. Packaging (thumbnail, title, cover) is `video.md`; edit feel and QC are
`edit.md`; this file is the bar, the method and the gate for the film itself.

status: beta (built from 4 rejected demo rounds and one proof render, Dec 2026)

## 0. Why our demos failed (read first)

Four rounds of demos passed every checker and every model reviewer (panel rows 9.5-10, blind scores 7) and the owner
rated them 0 to 2 out of 10. The checkers only prove the ABSENCE of mistakes (contrast, overlap, slop words). Nothing
measured the PRESENCE of craft, and model reviewers scored 3 to 6 points above the owner every time. What he named:

- Flat 2D cards on a dark field, small text in a corner of the frame. References are 3D: the real UI on planes in space.
- One text-box animation repeated; odd scale pops; emoji; fonts and colours that change between shots.
- No concept: the film listed features instead of showing the one problem and the one moment it is solved.
- Nothing grand: no reveal, no hit, no camera move worth remembering.
- Sound: clicks and silence. No designed whooshes, risers or hits; no mix.
- Measured on the last rejected cut against two references (`ref_compare.py`): motion 1.85 vs 7.4 (4x too static),
  38% of moments with nothing moving vs 10%, mix -20 LUFS vs -12.5.

## 1. The bar: what the references do

Owner's references: Zelios agency SaaS demos (Teamble AI, iBanFirst/iBanPay), Apple product films, Linear, Raycast,
Warp, Arc launch videos, Neural DSP Quad Cortex mini. Library and per-film notes: `launch-refs.md`.

1. **One concept, one object carried through.** iBanPay carries one $15,500 invoice from email to scan to approval to
   payment. Pick the one artefact the viewer follows (a certificate, a booking, an invoice) and never drop it.
2. **The real product UI on planes in 3D space.** Panels tilted in perspective (yaw 10-35 degrees, pitch 4-12), the
   camera flying between them, push-ins onto the one control that matters, parallax between foreground and
   background planes. Never a flat screenshot floating on black, never a fake mock with lorem text.
3. **Camera language.** Every shot has a move (dolly, orbit, push, pull back to reveal). Moves ease in and settle; the
   settle is where the viewer reads. Depth of field on the plane in focus, blur on the rest.
4. **Kinetic type, large.** Headlines fill the frame (95-235 px glyph height in 1080p) and move with the camera or the
   cut; captions sit in one fixed system. One type system and one palette for the whole film.
5. **Act changes you can feel.** Dark to light stage changes, a colour wash per act, a hard cut on the beat.
6. **A grand moment.** One reveal, hit or transformation the film builds to (a break, a scan, a payment landing).
7. **Sound carries the cut.** Music bed plus designed cues on motion INSIDE shots (whoosh on a camera move, riser into
   the reveal, sub hit on the moment, soft ticks on UI state). Mixed to -12 to -14 LUFS integrated, -1 dBTP.
8. **Pacing.** A new beat every 2.4-3.2 s; hard cuts on meaningful state changes only; the end card holds 2-4 s.

## 2. Method

1. **Concept first, in one sentence**, before any pixel: the problem, the object, the moment it changes. Write the
   anti-generic test: would any AI make this film for any product? If yes, start again.
2. **Beat sheet** against a reference: list the reference's beats with times (`ref_compare.py --at`), then ours beat by
   beat with the same jobs (hook, problem, the object, the turn, the proof, the close).
3. **Real material only**: real CLI output, real app screens captured at native resolution, real numbers and dates.
4. **Build the scene** (section 3), render 4-8 `--at` stills of the risky beats, put them in the side-by-side sheet
   next to the reference beats, fix, repeat. Only then the full render with motion blur.
5. **Sound pass** (section 5) cue by cue against the picture, then the loudness numbers.
6. **The gate** (section 7). Nobody sees a cut that has not held up next to the reference.

## 3. Picture tools (picked Dec 2026, all free)

| Job | Tool | Verdict |
|---|---|---|
| UI on 3D planes, camera, DOF, grain, kinetic type | One HTML page, CSS 3D (`perspective` + an orbit camera on a `preserve-3d` world), `window.render(t)` only, rendered by `tools/scene_frames.mjs` | ADOPT: proof render Dec 2026, real text stays crisp, runs headless in the cloud and on the PC |
| Motion blur | `scene_frames.mjs --blur 4 --shutter 0.5` (sub-frames averaged, 180 degree shutter) | ADOPT |
| WebGL extras (particles, volumetric light, shader grounds, glTF objects) | three.js r17x behind the CSS planes in the same page, driven by `t` | ADOPT when the shot needs real geometry; three.js modules need the page served over http, not file:// |
| A React project that wants the same | Remotion + `@remotion/three` (R3F) | TRIAL: free for individuals and teams up to 3 people (terms checked 10 Dec 2026) |
| Physical products, hardware, photoreal | Blender (Cycles on the owner's GPU), scripted renders | ADOPT for hardware; overkill for UI |
| Keyframe timelines | GSAP timeline paused and seeked with `tl.seek(t)` (GSAP and its plugins are free) | ADOPT when a scene has more than ~15 tweens |
| Terminal GIFs for a README | VHS (charmbracelet) `.tape` files | TRIAL: run on the PC; cloud binary download was blocked |
| Continuous-camera launch skill | onetake | SKIP: PolyForm Noncommercial; ideas used (motion blur, what carries across a cut) |

Scene rules that make CSS 3D look like film, not a slideshow:
- Orbit camera = `translateZ(-dist) rotateX(-pitch) rotateY(-yaw) translate3d(-target)`; keyframe target, dist, yaw,
  pitch through a Catmull-Rom spline, plus a slow sine drift (about 10 px, 1 degree). Never ease in-out per key:
  the camera stops at every key and the gate reads it as dead air (proof v2: 35% still moments; spline: 6%). Ease
  only the first and last key. Never animate more than two of them hard at once.
- Light acts: start dark, cut to a lit warm-white stage for the explanation, flood the accent colour on the hit.
  One dark-only palette measured colourfulness 12 vs 34 in the refs; the three acts measured 59.
- Depth of field: per plane, `blur(k * |depth - focus| / depth)`; depth from `DOMMatrix(view).transformPoint()`.
- Light: a moving specular sheen (linear-gradient band, screen blend) when a plane turns; a soft coloured glow plane
  far behind the subject; `-webkit-box-reflect` for a floor; a radial vignette; animated grain (feTurbulence seed per
  frame, 6-8% overlay). Never glow on text.
- Text inside planes at 28 px or more so it survives the camera; key words 70 px or more.

## 4. VFX checklist (each one earns its place or goes)

Depth of field, motion blur, light sweep, glow on the one hero element at the hit, camera shake decaying in 0.3 s on
an impact, a colour flash on the hit (screen blend, under 0.4 s), grain, vignette, parallax. Never: lens flares on UI,
chromatic aberration on text, glitch transitions as decoration, particles with no job.

## 5. Sound

- Sources: the owner's SFX bank (Sonniss GDC bundles: royalty-free, commercial use, no credit, no ML training), CC0
  freesound, Pixabay sound effects. BBC Sound Effects is personal and educational only: SKIP for products. Music:
  CC BY (credit line where posted) or the owner's own playing.
- Design, not decoration: a reversed boom or swell is the riser into the moment; sub hit + slam + a short glitch is
  the break; whoosh only on a camera move fast enough to deserve one; ticks on UI state at -25 dB under the bed.
- Hierarchy: the grand moment is the loudest point of the film (`ref_compare.py` prints `loudest_at`). Typing or UI
  ticks louder than the hit = remix.
- Mix: `loudnorm` to -14 LUFS (social) or -16 (YouTube), true peak -1.5 dBTP; check the encoded file again.

### Sound numbers that matter (measured Dec 2026, `ref_compare.py` rows `onsets_min`, `sfx_lift`, `harsh_*`)

- Teamble 41 sound events a minute, iBanPay 70, both sitting +3 to +4 dB over the bed (p90 about +8). A cut the
  owner called "too loud, bad SFX" ran 168 a minute at +7 dB (p90 +14): every keystroke, line and card had a sound.
- iBanPay's events lock to the music's 100 BPM grid. Put cues on the beat grid of the bed, not on every UI change.
- Reference cues are airy (spectral centroid 2-2.7 kHz); stacked sub hits and booms read as trailer stock.
- Harshness (rows `harsh_max`, `harsh_p99`, `harsh_at`): how far the 2-6 kHz band jumps over its own 1 s running
  median. iBanPay +11.5 max / +7.8 p99, Teamble +10.9 / +7.8. A cut that passed loudness and onsets still gave the
  owner a headache on studio headphones: one bed snare/crash at +12.4, p99 +10.3. Fix order: lower that cue or the
  bed's snare/crash, then a gentle 2-6 kHz bus limiter (about 0.5 dB over its slow envelope). Gate flags above the
  reference median +1, and any true peak over -1 dBTP. Listen to `harsh_at` on headphones before anyone else does.

### Story tropes that read as AI (owner, Dec 2026)

- "Something breaks" told with a red stamp, a snapping link, a red flash and a shake. Every launch film tells the
  break; find the product's own angle (what it makes quiet, what it makes possible) and tell that instead.
- Whooshes on every camera move, impacts on every reveal, risers into every turn.
- One flat accent on near-black with no value range. On a dark-only brand, use light as the material: deep blacks,
  lit surfaces, light sources, the brand colour as light rather than a fill, real weight contrast in type.

### Film rules added Dec 2026 (owner rejected v9 and v10 on these)

- **Copy one reference's structure, shot by shot.** Pick the single best-fitting launch film, write its shot log (time, what is on screen, why it works), and build ours beat for beat against it. Show the plan to the owner before building. Blending three references gives a film that is none of them.
- **Never ship music-only.** Every film has a produced beat bed plus designed SFX on the motion inside shots (section 5). A guitar or pad alone reads as "zero"; the owner rejected it. Check the bed has a pulse and the SFX count per minute is within the references' range.
- **Model scores never gate.** Blind model scores sat about 6 points above the owner's. The gate is the side-by-side sheet against the references (section 7) and the owner's look.

## 6. Copy in the film

Plain, specific, under 9 words a line, the product's real nouns and dates. Run `tools/taste/copy-lint.mjs` on the
script and the end card; 0 FAIL. Banned: "meet X", "introducing", "the future of", "seamless", "effortless",
"supercharge", "game-changer", "say goodbye to".

## 7. The gate (replaces numeric model scores for films)

```
python tools/ref_compare.py --ours cut.mp4 --old last_rejected.mp4 \
  --ref Teamble=refs/teamble.mp4 --ref iBanPay=refs/ibanpay.mp4 --out cmp/
```

1. `cmp/REPORT.md` lists measured gaps against the references (motion, still moments, mix level, silence,
   colourfulness). Every gap is fixed or written down with a reason.
2. `cmp/sheet.jpg` puts OURS, OLD and each reference side by side at matched beats. The reviewer (a person, or a model
   told to compare and never to score) answers, row by row: is OURS showing a real product surface as large, lit and
   composed as the reference at the same beat? Any "no" is a fix.
3. OURS must visibly beat OLD on every row. If it does not, it is not an improvement, whatever any score says.
4. **The tell list (permanent, Dec 2026).** A separate model that has not seen the brief, the script or any earlier
   cut gets only the frames (contact sheet plus the key stills) and the audio stems. It lists every shot, camera move,
   transition, sound and colour or type choice that "any AI demo would do". Each item it names is replaced with a
   different idea, not tuned. A shorter list after tuning is not a pass; an empty list on a fresh model is.
5. **A real ear on the sound.** Claude cannot hear. A model that takes audio natively (Gemini through the owner's
   free lane or agy) listens blind to our mix and the reference mixes at matched beats and says which sounds feel
   cheap, stock or too loud. Iterate until it prefers ours or cannot tell them apart. When sound is the open
   question, give the owner 2-3 ten-second sound directions to pick from by ear.
6. Only then does the owner see it, with the sheet beside it.

Numbers alone never pass a film: the measured gaps catch omissions, the tell list and the listening catch the
generic.

Model 1-10 scores may still be collected as notes; they never gate a film.
