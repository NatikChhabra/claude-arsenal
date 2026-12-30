# Changelog

## Unreleased
- design (30 Dec 2026): new `references/use-walk.md` and `tools/taste/press.mjs`. The gates judged pictures of an app, so one
  that passed them still failed in use. The walk does five jobs as a stranger, then breaks them (Stop, Undo, offline, closing,
  coming back); the press test finds controls that do nothing, answer late, are covered, or change the app for good.
- music-studio (30 Dec 2026): new `tools/tone_match.py` ranks TONE3000 captures against a record's separated guitar by
  measurement (gain, fizz, compression, top end) using the record's own melody; guitar-capture 4a now says measure before
  favouriting, put guitar switch settings with the maker's chart in the slot list, and corrects the worked example
  (the genre-guessed JCM800 LEAD ranked last of 12; EDGE ranked first).
- music-studio guitar-capture 4a (30 Dec 2026): song tones on a NAM hardware amp. TONE3000 has no song presets, so a
  slot = one full-rig capture from the record's documented gear + post-FX; how to pick captures and load them through
  TONE3000 favourites when Claude cannot reach the phone; worked example for three songs.
- workflow (26 Dec 2026): the most repeated PC and wording rules are now code, after Anthropic's "Rethinking Claude Code
  best practices" (claude.dev, 16 Dec 2026: a rule that must hold belongs in a hook, not a prompt). `secret_guard` blocks
  commands that open a window on Windows and takes opt-in lists (drives kept free, blocked commands, repos without AI
  co-author lines); new `reply_guard` Stop hook sends banned wording back once. Settings can live in `~/.claude/workflow.json`
  for every project, and a cloned repo cannot switch them off. working-rules 19b: keep the always-loaded file short.
  Self-test 48 to 125 checks.
- registry (23 Dec 2026): new section on agent setup, skills, memory and handover: nine outside projects and papers read,
  none installed, each with the idea worth borrowing and a recheck date.
- workflow (22 Dec 2026): working-rules U4 and session-start updated for Opus 5.6 and Sonnet 5.6: which model for which
  job, aliases instead of pinned names, effort set explicitly (the new default is medium), minimum Claude Code version,
  no "drop grammar" style rules. Everything else was checked against the 5.6 guide and stays as it was.
- music-studio produce-arrange: guitar-genres.md records why the phonk build was scrapped (blind full versions, noisy audio judge, synth sounds, big stretches, boosting hiss, limiter squash, fumbled bars) and what worked (20 s clips, denoise first, drums on his beats, octave layers from his guitar).
- music-studio produce-arrange: guitar-genres.md gains lessons from the finished phonk (3-second payoff, one-note hook for a non-shouter, hook tied to a body hit, fills once per section, solo share, titles, outside reviews).

- music-studio (20 Dec 2026): mix-master: the owner now allows natural pitch correction (only clearly off notes, partial
  strength, slow glide, never snapped or retimed, before/after with the raw take winning by default).
- music-studio (20 Dec 2026): produce-arrange gains `references/guitar-genres.md`: phonk and jumpstyle from one guitar
  (fist kick, slap, nail hats, off-beat thumb bass, pick-position wah), sourced tempos and lengths, and the owner's
  lessons (a flat 2nd read as Middle Eastern, ask for references first, low chant hooks for a non-singer).
- music-studio (12 Dec 2026): owner rejected the tuned one-mic cover ("does not sound like me"): never pitch-correct
  his voice; tone work stays light.
- music-studio (12 Dec 2026): mix-master adds the split, tune-to-the-guitar and stem remix route for one-mic
  voice and guitar takes (Demucs + Praat PSOLA, measured 25.5 -> 8.4 cents).
- music-studio (12 Dec 2026): mix-master notes how to mix a one-mic voice-and-guitar take as one bus (no
  pitch fixes, the EQ that worked, sends for width, expander for gaps, limiter target that passed).
- design (10 Dec 2026): `ref_compare.py` measures harsh transients (2-6 kHz jump over a 1 s running median, max,
  p99 and where) and flags them against the references, plus any true peak over -1 dBTP. A film that passed every
  other sound row gave the owner a headache on studio headphones; launch-film.md has the numbers and the fix order.
- design (10 Dec 2026): new `references/first-impression.md` from a pre-launch site and film round: blind 5-second
  first-impression test plus a dead-startup audit, a micro-detail checklist (favicon, title, selection, focus, tabular
  figures, quotes, widows, autofill, states, print, 404, confirmation email, OG, alt), a real-speed scroll recording and
  4 to 6x CPU-throttle perf budgets, a waitlist-vs-login form check, the mark-plus-wordmark logo rule and a review cap
  (one top-model review plus one blind review). `launch-film.md` gains three film rules (copy one reference shot by
  shot, never music-only, model scores never gate). Wired into SKILL.md, process.md, pages.md and systems.md.

- Launch films (10 Dec 2026): the gate gains the tell list (a separate model with no brief lists every "any AI demo
  would do" choice; each one is replaced) and a real ear (a native-audio model listens blind against the references).
  `ref_compare.py` now measures sound events per minute and how far they jump over the bed, and flags both. Sound
  numbers from Teamble and iBanPay, and the story tropes the owner rejected, are written into `launch-film.md`.

- Foundation check (10 Dec 2026): new `FOUNDATION.md` lists what the arsenal holds per area (rules and memory, review,
  testing, security, Go, release and CI, CLI, launch and copy, design, research), what is installed alongside, what was
  checked and left out, and the next review date (10 Mar 2027).
- workflow: three new skills, each run on a real Go CLI before launch: `diff-review` (gate integrity, spec vs
  standards, breaking surface, the safety fact proven by running code), `cli-design` (14 checks), `oss-release-gate`
  (counted tests, linters and govulncheck in CI, hardened CI, GoReleaser with signatures, docs match --help, time to
  first success, open-sourcing checklist).
- workflow: working-rules 7b red command first and 7c simplest change that meets the bar; session-end dated hand-off
  with read/ran/assumed tags and a reversed list; research-claims bar before results; arsenal-update learning filter;
  tool-change test value bar and gate-integrity check. Ideas from gstack, mattpocock/skills, cursor pstack, Trail of
  Bits and karpathy/autoresearch (UPGRADES.md).
- registry: 9 rows (gstack, mattpocock, cursor plugins, samber Go skills, cxuu, Trail of Bits, Anthropic official review
  plugins, devmarketing-skills, karpathy).

- design: Film mode for product demos and launch films. New `references/launch-film.md` (why four demo rounds that
  passed every checker were rated 0-2 by the owner, the bar from his references, 3D UI planes in HTML, VFX, sound
  design, the reference gate) and `references/launch-refs.md` (12 launch films and the dev-tool sites to beat).
- design: new `tools/ref_compare.py`, the film gate: a side-by-side sheet of our cut, the old cut and the references at
  matched beats, plus measured motion, still moments, brightness, colour, cut rate and loudness gaps. Films no longer
  ship on a model score (they ran 3-6 points above the owner).
- design: `scene_frames.mjs --blur N [--shutter 0.5]`: real motion blur from averaged sub-frames.
- design: `tools/taste/copy-lint.mjs` from taste-skill 2.5.1 (MIT) for model-copy tells in pages, posts, READMEs and
  film scripts; tools.md says how to install the 2.5 page kit pinned and run its gate for sites.
- registry: launch films, demos and sites section (13 rows).

- design: `preflight.mjs` now skips a line carrying `design-ignore` (or `taste-skill-ignore`), as references/tools.md
  already promised; before this a stated exception still counted as a hard violation.
- workflow app-release-gate: step 13, web and AI-backed apps: a realistic fake (real reply time, voice, mic, errors,
  storage that survives reload), close-and-reopen and talk-while-thinking rehearsals, a seeded random-action run with
  invariants, and an adversarial second review of the patches. From a tutor app whose instant-reply tests passed while
  real use was slow, forgot progress on reload and dropped answers.
- music-studio studio-setup: chain A notes the amp-sim input treble fix for mic jacks, used as a track effect so the bare pickup is still recorded.
- music-studio: new skill `song-cycle` (start here): a song every two weeks as a 14-day plan, with whose hands each
  step is in (the owner writes, plays and sings everything; Claude sets up, teaches, measures and assembles his own
  takes), the skill, tool and gate per stage, overlap to keep the pace, and what to do when a song stalls.
- music-studio: new skill `studio-setup`: the acoustic pickup chain and a USB practice amp chain (the Blackstar
  ID:Core V4 manual's four USB channels: stereo amp sound, preamp, dry DI; reamp mode), DAW tracks and template,
  monitoring through the amp with no delay, levels, a song folder layout, and a 1-minute rig check.
- music-studio: new tool `take_check.py` (selftest in CI): checks a raw take right after recording (format, dead
  channel, peak, clipping and flat tops, noise floor gap, mains hum, DC offset) and says what to change. On real
  takes it flagged 16-bit Windows recorder files and hot peaks.
- music-studio: the tone is the owner's. After a real single he said only the guitar tone processing felt wrong, so
  song-cycle, guitar-capture, studio-setup and mix-master now say: he picks the tone on his amp or amp-sim, Claude
  only cleans up after the take, and any character change is a level-matched A/B he approves. Guitar only (beats from
  the guitar body), and two weeks is a rough plan, never a deadline.
- music-studio: `vocal-route` records the owner's default, his own voice (route F), with the other routes only on
  his request; `SONG.md` gains a `## Cycle` block; `guitar-capture`, `produce-arrange` and `mix-master` move to beta
  after a real single.
- music-studio: `guitar-capture` 0a, lessons from the audition retries: a room that only hears him (voice call)
  makes visual tricks worthless, so the wow is a known song plus the soft-build-silence-explode shape; pick the song
  from his own listening history (he did not know the famous pick); move riffs to an easier string over an open drone.
- design: two checker fixes from a real build. motion.mjs crashed on any page with a scroll-driven animation
  (`animation-timeline: view()` or `scroll()`): the clock shim set a time on it, which Chrome refuses. The shim now
  leaves those to the scroll position. lint.mjs reported `box-shadow: none` and `text-shadow: none` as shadows: the
  space before `none` let the pattern backtrack past its own exception, so a rule that removes a shadow failed the gate.
- registry: MiniMax H3 / H3-Image open weights (WATCH: 33B DiT, does not fit a 16 GB AMD card on Windows).
- registry: superpowers (ADOPT, owner request, with the note to skip its subagent skill when usage is tight).
- registry: openfilm (TRIAL) under Video, an HTML-frames film format for overlays.
- marketing-studio: skill reddit-browser (draft): manage Reddit through the signed-in browser with a yes per post, since
  Reddit closed new API apps. Registry row for the Reddit MCP servers (SKIP for writes).
- registry: cli-printing-press (WATCH: printed CLIs exist for youtube, producthunt, discord; gh covers GitHub).
- registry: pluginval (ADOPT, passed on a real amp plugin), code-review-graph (SKIP on C++), context-mode, clangd-lsp
  and pedalboard (WATCH/TRIAL), five duplicate-of-what-we-have tools (SKIP).
- registry: codegraph (SKIP for now: no clear token saving in a real lookup, telemetry on by default), Claude Code on a
  local Ollama model (SKIP: failed a one-line edit), Aider on a local model (ADOPT as the offline edit fallback).
- registry: linkedin-mcp-server (TRIAL) under Marketing, with a pinned install line, the sign-in step and the
  account-ban warning from its own README.
- design: inspect.mjs walks a page to its end. It photographed the first 12 screens and stopped scrolling there, so on
  a long phone page the reveals further down never fired and the measure reported an empty stretch that no visitor
  sees. experience.md sound section gains the before and after player (one element per version, place carried across,
  shape from real peaks) and the rule to test seeking on a server that answers Range requests.
- design: experience.md 3D section gains "A product model in the first screen of a flat page", from rebuilding a hero
  pedal as a three.js model: neutral tone mapping for brand colours, a blurred-outline shade instead of a shadow map,
  printed faces from a canvas that reprints when the font arrives, a still that matches the live canvas, scroll read
  inside the render loop. lint.mjs no longer fails the word "shadow" in comment prose or `light.shadow` in scene code
  (a class string still fails). motion.mjs leaves scroll and view timelines alone while it steps the clock.
- workflow: app-release-gate gains steps 11-12 from an app's next release, after its owner found the settings window
  left him at the driver's default 24 ms while setup tuned to the lowest clean delay, pages cut off at the right edge
  on wide windows, and a now-playing strip covering a page's button: every road to the same state ends tuned, a
  fallback says why in plain words, and snapshots cover every window shape with every bar showing.
- design: systems.md says how to answer "the logo looks AI-made": 3-4 marks with a maker's trace each, SVG with the
  product's own fonts and turbulence filters, rendered at 16-512 px, the owner picks.
- workflow: new skill `app-release-gate` (beta), from a real app release that passed every unit and screenshot test and
  still crashed at the end of its own setup and froze on the first real computers. Ten steps: list the real flows,
  rehearse each one's end (and prove the rehearsal fails on the old bug), start the installed build in CI and check
  the window answers, pretend hardware with asserted retry budgets, bounded retries off the change callback, a local
  diary with a freeze watch and crash note for bug reports, a memory checker, testers a day early, one-click publish.
- design: every checker run end to end on a test page and a real cover (11 Nov). Two fixes: `inspect.mjs` and
  `motion.mjs` would not start Chrome as root on Linux (cloud containers), now `--no-sandbox` is added there only;
  `motion.mjs` let CSS animations run on the real clock during page load, so a 300 ms entrance had already finished
  by frame 0 and the sheet showed no motion (a check that lied), now each animation is held from its first frame.
  Sheet labels show 2 decimals above 10 fps. tools.md: hallmark `--render` needs `puppeteer-core`
  (`HALLMARK_PUPPETEER`) and silently skips the render tier without it, plus the cloud wrapper for Chrome.
- design: hallmark v2 (MIT) registered as a TRIAL companion for Persuade pages and site redesigns (theme and
  page-shape dealer, credited open photos, `sloplint --before/--kept` redesign check); tools.md says how it runs under
  the house rules, with its paid image key and edit hook off.
- registry: new Video section with five repos read and tested 10 Nov: raea (TRIAL, GPU React/3D renderer), earshot
  (TRIAL; `find` measured, `realness` too noisy for a gate), huashu-art-motion (TRIAL), argo (TRIAL, web-app demo
  videos), Director (SKIP, paid hosted index). video-edit README: "The full engine" says to call the owner's existing
  PC video tools before building new ones.
- marketing-studio: release-rollout platforms.md gains a hands-on RouteNote upload section from a real Free-plan
  release: FLAC or MP3 at exactly 44.1 kHz only (no WAV, 48 kHz refused) with a tested ffmpeg route, the 14-day
  earliest date, required fields, YouTube Content ID ticked by default, audio locked after Distribute, and the Claude
  in Chrome limits (10 MB upload cap, date-picker refs that hit "Clear Date").
- registry: Rune IDE (SKIP: no Windows build, no C++ tier, own agent instead of Claude Code) and Meta's Astryx
  React design system (WATCH: MIT and agent-readable CLI, but no current build has a React front end).
- music-studio: `guitar-capture` gains section 0a, a piece to play live that is easy but makes the room go "wow"
  (audition): recognisable one-string riff played left hand only while the right hand drums on the body, a 1-minute
  show shape, a speed ladder with three practice tempos, softer picked opening (left-hand notes are quieter), riffs
  checked against two published tabs (a remembered version was wrong), one arrangement file for sheet and audio.
  Guide synth note: the Karplus-Strong averaging filter adds half a sample (tune to N + 0.5, was 5-10 cents flat).
- advocate: cell-rep lessons from a second live rep (helper mixed up client and officer on one mic stream, repeated one
  demand about 30 times, called a correct total wrong): speaker cues plus the advocate's typed notes kept as a sticky
  speaker note, one addressee per answer, a stage model with a no-repeat rule, and a script mode. New reference
  live-scripts.md: station bail, bail hearing and bench trial scripts, a run sheet for the whole rep, and an argument
  bank that words each defence point for the officer, the judge and the client.
- advocate: law freshness check in cell-rep (compare the published "last amended" line, diff the code row by row
  with normalised hashes, swap changed rows in by title so the helper holds one version, ask for the order when told a
  whole act is suspended); trial-prep takes statute text from the live code. A stale local copy had made a
  no-stacking argument that the newer text contradicts.
- music-studio: mix-master step 4.5, embed covers phone players actually show (about 1400 px baseline 4:2:0 JPEG under
  1 MB, front-cover type, album tags); a 3000 px 3.5 MB cover with no album tag showed as a blank square.
- music-studio: lessons from the final check of a guitar-only instrumental. guitar-capture: the square-law exciter
  needs a peak-held envelope and an air tamer (a 10 ms envelope made 144 air ticks, now 0), a tail gate relative to
  the part's own level, and a small third-harmonic layer above 10 kHz so a loved part keeps its top; humanised parts
  share one push-and-pull curve, held notes rotate only through long takes, variants are level-matched. mix-master:
  diff the build that ships against the tested one (a sed edit commented out a level match), append events when a
  random stream draws per event, and verify copies by decoded audio when a folder adds a provenance tag. The owner
  called the master built this way "perfect".
- music-studio: lessons from the final rework of a guitar-only instrumental, after the owner called the choruses
  "crunchy, gives me a headache" and the opening "a little fizzy". guitar-capture: re-take and score chorus strums by
  between-harmonic noise instead of EQing a rattle, fit free-time phrases to the beat with one whole-phrase stretch
  anchored on beat 2, slot-by-slot phrase rules so no chorus copies another, a player's feel for hit-by-hit parts
  (drift, spread, lilt, accents, rotating repeated notes), finger-tap hats in place of chuck cracks, and a harmonic
  exciter (square law over the band's envelope, steep 6 kHz high-pass) in place of `tanh + abs`, which made
  noise-like air heard as fizz. mix-master: keep untouched sections bit-identical with a fixed master gain and peak
  reference, ramp hit gates (a one-sample gate re-open was the song's worst click), check balance per section, and
  run independent lens-by-lens checks before calling a master final.
- music-studio: lessons from the final master of a guitar-only instrumental. New `tools/lookahead_limit.py`: a
  forward-only look-ahead limiter (gain falls at most 2 x look before a peak, exponential release) with a per-10 s
  gain-reduction report; the old centred-hold design dipped 60-70 ms before every hit and pumped the last chorus at a
  median 8.8 dB, this one 0 dB. mix-master: check loudness against the liked passage before tone (a "painful" chorus
  was 1.2 LU louder, not brighter), count onsets per bar to find a sleepy middle, O(N) moving averages, the limiter
  check step. produce-arrange: never repeat one build into every chorus, gate the whole silent drop bar, make a
  second chorus differ in its first second. guitar-capture: hiss gates chatter on long rings (heard as buzzing
  strings), no time-map stretch on bells, check each hit's tuning, and a drum kit built from the player's own body
  thumps, string slaps and chucks, played with swing and drift so it never sounds machine-made.
- design: video.md §7.4a, after three rejected single covers, show four finished directions side by side (he picked
  one at once), plus the line-print silhouette recipe that won: bent lines over the figure, face tone blurred hard so
  no features show at 180 px, and a knock-out title on one cream path line instead of a pasted-on box.
- design: video.md §7.4a, a cover from the artist's own phone photo. Ask for the original file (a chat-app copy
  carries baked HDR that caps blind scores at 5-6), use a warm matte grade with no sharpening after the upscale, and
  set the title in upright tracked caps rather than a hairline italic that misreads at 180 px.
- music-studio: lessons from the second master of a guitar-only instrumental, after the owner said the first was
  "very good but too crunchy, pinching in the ear" at 2:00 to 2:30 and the lifts into the choruses were
  "underwhelming". guitar-capture: the pinch was grit (sharp sample-step spikes from a rectified exciter and the
  chucks, over 300 per 10 s at the exact spot he named), not overall brightness; how to keep the crunch at half the
  grit and how to count the spikes. mix-master: a harshness gate (spikes per 10 s and band levels against the passage
  he likes best), a de-harsh threshold that must sit above the band's running level (below it, it cut 2 to 6 kHz by
  3 to 4 dB all the time), a chuck limiter in place of a clipper, and lift rules with measured jumps (build under the
  chorus, half-beat silence, swell tucked under the hit, thump on the downbeat).
- design: new `video.md` §7 on single and album covers, learned on a guitar-only instrumental where two code-drawn
  covers (a photoreal render and a three-ink screen-print look) both scored 5/10 with fresh blind readers. It covers
  the store rules (3000x3000, words match metadata, no handles or logos), why a real photo of the artist's own thing
  beats a scanned hand-made mark and both beat code, a five-minute phone shot list (a ringing string draws its own
  wave through rolling shutter), the waveform cliché, title type that reads at 180 px, and the blind prompt. New
  `tools/song_shape.py` (numpy + ffmpeg, selftest in CI) writes a track's loudness shape and inner silences as JSON,
  with the silences held flat and eased so a drawn line never zig-zags at a drop bar. §7.5 covers a cover built from the
  artist's own game-character screenshots: a whole scene over a cut-out, a crop to subject and light, making a
  practical lamp actually light the face, swapping a weak exterior through blinds, gentle sharpening, and telling the
  blind reader the game look is on purpose.
- music-studio: guitar-capture "record once" learns from the first real takes, which ignored the click (free tempo,
  one file per part). The parts are re-played hit by hit from his own take, each note and strum placed on the grid,
  with Rubber Band only for slices that end too soon. Also: strum boundaries, note substitution from other bars,
  left/right doubles and a chuck percussion stem from his own hits, and how to fix a dark soundhole pickup (hiss
  above 5 kHz, presence EQ, exciter, spline the clipped chucks). mix-master targets: the ffmpeg AAC spike also
  appears on 48 kHz / 24-bit sources, at limiter flat tops.
- music-studio: guitar-capture "record once, loop the rest" for a player who wants to play each part one time. New
  `tools/loop_assemble.py` (numpy + soundfile, selftest in CI) finds every part in one take recorded to a click track
  (shared offset for the whole take, then each part and each bar to the millisecond), places the bars on the song
  grid with a 25 ms pre-downbeat crossfade, keeps the recorded ring at a part's end, layers a melody part over a
  chorus, and fails on a weak match, more than 0.5% drift from the click, clipping or a quiet take. First use: 7
  four-bar parts (28 bars played) built a 77-bar song; tested before recording on a plucked-string render of the
  record track with human timing (every bar within 18 ms of the grid, no gaps at loop joins, the drop bar silent).
  A 25-case stress run plus 30 random takes then found and fixed an eighth-note slip on players 0.4% off tempo and
  a roll bar locking onto a later string, and added checks for click in the mic, missing or wrong parts, missed
  notes and a bar over 70 ms off. mix-master targets: ffmpeg AAC encode-check spikes on 44.1 kHz float input.
- music-studio: `gear-pick` lessons from finishing the same purchase: ask whether he wants preset saving and app
  control (it beat a cheaper amp with the same USB recording), name the computer cable (micro-B vs USB-C, in the box
  or not), add a "how it connects" line because a beginner thought the amp's line-in jack sends the guitar to the PC
  (and call the 1/4" cable "the guitar cable", since "1/4 inch" alone read as an adapter to buy), spend the shared
  hourly web-fetch budget on finalists only, and Bajaao's "Used Gear" links are a separate used marketplace.
- advocate: new `cell-rep` skill (beta). Built while a public defender was live in a station: speed rules first (one short
  reply in under a minute, at most one question, trust what the user sees in game over a wiki that missed a real station),
  the in-cell card (intro, what to get, element and stacking checks, bail and plea options, the court's own clocks,
  AI-filing guard), and how to keep a live-answer helper permanently in cell-rep mode (saved cases labelled background,
  since an "active case" label leaked one case's facts into unrelated reps; one-shortcut launch; restart only the helper).
- advocate: `trial-prep` learns from the second round on the same case. The playbook is organised by job (how we win,
  their points and our answers, one page per witness with that witness's objections beside our questions, the closing
  as a full speech, exact words for each verdict), and a blind review runs before delivery (it caught a misstated
  co-defendant sentence, leading questions on our own witness and closing lines that contradicted our own cross).
- marketing-studio: `social-copy` gets a LinkedIn row (first two lines carry the result with a number, short
  paragraphs instead of emoji bullets, zero emoji, 3 hashtags at most). Learned when the owner rejected a launch post
  that read as AI because of emoji bullets and a "What I learned" list; the rewrite passed `copy_lint` and a blind read.
- design: new "Spreadsheets, ledgers and record books" section in `apps.md` (blank-safe running balance, money at the
  right edge, frozen header block with totals, brand at ~3%, dropdowns and amber mistake flags, SUMIF links between
  tabs, Google Sheets "Replace spreadsheet" import that keeps the share link). Learned rebuilding a business
  transaction sheet whose first balance cell read the header (`#VALUE!`) and whose filler formulas showed 0 down every
  empty row.
- music-studio: guitar-capture §0, measure the player before writing his part. A guessed beginner part was called
  "sub par"; asking 9 level questions and measuring a minute of songs he already plays fixed it. New
  `tools/guitar_level.py` reads tuning (cents), clipping, notes per second, steadiness, picked vs strummed, range and
  hesitations per stretch of playing (selftest in CI; on a real 73 s take it found a 30 s clean run at 5.2 notes/s and
  a guitar 6-12 cents flat). §0 also lists moves that sound big on open shapes (harmonics, hammer-on tune, thumb on
  every beat, chucks, a silent drop, slap + chuck groove), a relative-major ending for a lift, and the one-sheet format.
- music-studio: a vocal route for an owner who wants his own real voice on the record. New Route F in
  vocal-route (melody written into his measured range, talk-sung verses, close dry recording, comp for feel, light
  pitch correction, doubles; a listener who hears tuning fails it like one who hears AI). New `tools/voice_range.py`
  measures a voice from any take (pYIN), estimates the comfortable range from speech or measures it from a sung take,
  fits a melody to it with a capo or the shapes a fourth lower, and flags clipped takes (selftest in CI). First use: a
  song's chorus peak moved 3 semitones down from a spoken take before any guide was recorded. song-from-idea §4 step 0:
  when the owner brings his own lyrics, keep his sentences and fill gaps only with his answers (a polished rewrite with
  invented details read as AI to him). mix-master §1: check raw takes for a dead channel and low input level
  before processing. Route F steps 8-9: never tune a melody-less chant (it read as a robot), and build the hook as a
  short tune on his own title line, taught with a looped hook track first. Route D: offer "talk it" as a real choice to a non-singer. produce-arrange:
  the stitched-backing stopgap for loose takes, and why a played-through take is the next ask.
- music-studio: a demo that passed every gate was rated -1 ("missing everything"), so gates now cover the arrangement.
  music-review: an "Arrangement built" gate (every energy-map layer present; chorus 2+ dB over verse, last chorus
  loudest, bridge 3+ dB under) and a click scan, plus the rule that gates never mean "good". New `tools/vocal_comp.py`
  (no AI): `double` lines up another take of the same line with the lead (DTW + Praat PSOLA; onset correlation 0.2 ->
  0.5-0.85 on a real untrained voice) and `nudge` moves only sustained notes toward the chord, capped at 1 semitone
  (selftest in CI). vocal-route Route F steps 10-11: doubles and nudges from the takes already on disk, and a declined
  AI voice stays declined. produce-arrange: a no-DAW band from CC0 sample libraries (VSCO 2 CE, Swirly Drums) with
  pitch-label checks, grid placement of free-time vocal lines, and the low-mid and click fixes found in the mix.
  guitar-capture: a play-along with his own voice in it, and beginner parts to ask for (play-through, one-finger riff,
  body taps as the drums).
- advocate (new plugin): `trial-prep` skill (beta, first used 2026-11-08 as defense second chair on a 20-count
  felony case). Builds a prep pack from the case file and the court's own law: deadlines from the judge's order first,
  charges and elements (including whether accomplice liability reaches attempts), timeline, weak points per count,
  evidence and discovery list, theory, cross banks, objections, chair duties. Records two traps from that case: court
  forums need the user's signed-in browser (read long DOM text in ~900-character slices), and the judge must come from
  the docket, not from a prior case with the same parties. Ethics guard: preparation only, never AI-written filings.
- music-studio: new `gear-pick` skill (beta) for buying an instrument or gear setup: questions once, his real
  listening history instead of a typed song list, the whole-setup budget (an electric needs an amp or an ASIO interface
  plus a cable), prices read on product pages (store search cards show stale prices), and one pick, never tiers. New
  `tools/listening_taste.py` reads the songs he plays from a Feishin player cache (play-queue JSON plus the Snappy and
  V8 query cache; LevelDB .log records rejoined across blocks and .ldb tables decoded, so the queue survives a
  compaction; Latin-1 and UTF-16 strings read as stored; stdlib only, selftest in CI). On a real cache it listed 54
  songs with play counts. Registry: Guitar Rig 7 Player (TRIAL). From a real purchase where two tiered answers were
  sent back with "give me one guitar", and where a strap and cable added at the end flipped the pick.
- research: `author-ownership` gains a one-sitting version (Introduction, Limitations, Conclusion and contribution
  statement, three questions each), "fix the reason, keep the point" with numbers read from result files, and a rule
  never to write an author's overclaimed contribution: check it against the git history, the paper's disclosure and
  what venues were told. From a real session where the author's first answer overclaimed and three venues already
  knew the AI's role.
- design + video-edit: the spoken launch ad. New `ads.md` section 9 (one scene per spoken claim, the problem as an object,
  a signed quote to prove a boast, the number built in step with the voice, and nine craft rules each taken from a blind
  reviewer's note: visible motion, no hard zooms, ghost-then-fill numbers, one caption baseline and plate, offer
  margins, badge placement). New `tools/scene_frames.mjs` renders a page with `render(t)` plus a cue file to exact
  frames and an mp4. New `video-edit/tools/vo_bestof.py` builds one VO from the best take of each line with word times
  for captions (selftest in CI; reproduced the real launch-ad cut to the millisecond). `pages.md`: a price calculator
  that shows the discounted deposit, shared plan terms said once, gallery reveals after decode, and tap-to-copy contact
  with no app hand-off. Over three blind rounds the ad went from about 7.2 to 7.6-8.4 and the site from 7.8 to 8.0.
- design: ads that pass every meter can still "feel AI". New `ads.md` section 8 (build the poster as a physical sheet,
  cut the client's assets from their old piece, break symmetry, one light and a lifted corner, handwriting that never
  repeats a glyph, pressed stamps, the stranger "which parts look AI" read) and a sample-watermark rule: owner name
  tiled over the whole piece, drifting per frame in loops, metadata, clean master kept apart. New `tools/paper_kit.py`
  (sheet, tape, stamp ink mask, tiled watermark; deterministic; selftest in CI). On the BBQ hiring poster the blind 2x2
  picked the business's old GIF as the amateur one, and still_check scored the new piece 8.9.
- design: after a BBQ hiring poster was sent back as "low effort AI", the design skill now covers ads properly.
  New `references/ads.md` (business inventory first, one vernacular from the business's world, one line and one
  subject, real over generated, one motion the place owns then a long hold, in-game placement, a 5-step review) and an
  "Ads, posters and animated loops" block in `tells.md`. The skill's description and mode table now name posters,
  hiring and business ads, in-game/RP signs and GIF loops, so it loads for them. New `tools/still_check.py`: the pixel
  gate for any finished still or loop at its real viewing size (thumbnail, ad, ingame, cover, story profiles): headline
  size, fine print, word wall, glyph contrast, one subject, clutter, AI gloss and palette, AI provenance, sameness,
  faked platform UI; animations add WCAG flashes, particle fields, whole-frame motion, the loop seam and the upload
  budget. Generalised from the owner's proven thumbnail gate (calibrated on 290 real cards). On the rejected poster it
  scored 4.9: a 58-word wall FAIL, plus particle field, fine print, no subject, text on text and AI provenance WARNs.
  creator `thumbnail` gates now run it instead of "if the project has a checker".
- video-edit: new `tools/watch.py` (the watch pack: a whole render as one time-aligned text timeline with DEAD,
  OVERLOAD, STEP, UNCUED, FLASH, FROZEN, SILENCE and, with a beat map, OFFBEAT flags, plus contact sheets for the worst
  windows) wired into roughcut gates, creator final-review and music-studio music-video; new `scripts/lut.py` (our own
  film LUTs), referenced from design edit.md and music-video. Both rebuilt from the owner's working edit pipeline as
  standalone tools.
- CI also runs the still_check, watch and beatmap selftests (closes the beatmap gap noted below).
- workflow: new `android-adb-drive` skill (beta, used for real on 2026-11-03) with `scripts/adb_drive.py`: taps only when the
  app owns the screen and no notification banner is down (two real mis-taps started a call and opened an SMS), saves and
  restores the settings it changes, lists the screen as tappable labels. Stdlib; `--selftest` runs without a phone.
- `scripts/validate.py` now runs the `--selftest` of every stdlib script in `plugins/*/scripts/` (adb_drive,
  redact, skill_lint), so CI covers new scripts without a workflow-file edit. `music-studio/tools/beatmap.py` has a
  selftest that no CI step runs yet (it needs numpy, librosa and soundfile): add it to the ffmpeg step when convenient.
- workflow: new `pre-report-secrets-scan` skill (draft, the owner's own) with `scripts/redact.py`, a stdlib first pass that
  reuses `secret_guard`'s key patterns, adds report-only shapes, never prints a value and rescans its own output. CI runs
  its selftest.
- music-studio and marketing-studio rebuilt to the arsenal's bar: all 10 skills rewritten as full workflows with gates,
  references and review rubrics, from 3 new research files (182 sourced, tagged claims: vocal tools 2026, production
  and video, release marketing). New tested tools: `lyric_lint.py`, `loudness.py` (with the phone-speaker vocal check),
  `beatmap.py` (beats, bars, sections, cuts on grid), `rollout.py` (release calendar), `copy_lint.py`; `templates/SONG.md`.
  Registry music section rewritten (38 rows, new Distribution section). CI now also runs skill_lint, the hook tests and
  the stdlib tool selftests, as CLAUDE.md already said it did.
- New `research` plugin (beta, from one real paper release): `paper-release` (Zenodo software and preprint DOIs,
  ORCID incl. DataCite auto-update, Google Scholar, LinkedIn, arXiv endorsement, under-18 consent and CS review-paper
  rule), `research-outreach` (researchers, venues, press, with follow-up rules) and `author-ownership` (building the
  author's own understanding and contribution when an AI agent did much of the work). workflow gotchas: a
  "Connectors" section on the Gmail connector rewriting draft links and how to fix and verify them.
- design: `tools/taste/motion.mjs`, a zero-dependency motion film. It plays a page on a virtual clock (timers, rAF, CSS and
  Web Animations driven together), photographs it at a fixed frame rate with keys or scripted moves on cue, and writes
  time-stamped contact sheets plus an old-TV view (`--tv`). Documented in tools.md and motion.md §14.
- design: rules proved on a TV launcher built with the skill: the cut-edge rule for cut-out characters (SKILL.md), web
  launchers on TV sticks, canvas particles on weak devices, impacts that reach small speakers, the user as the cause of
  the biggest moment (experience.md), per-keyframe easing for scheduled effects (motion.md), briefing sub-agents and
  valid review packs (process.md §8b), clean cut-outs from video (video.md §1.11b).
- creator: reference-study's yt-dlp download carries the EJS flags YouTube now needs. registry: rembg + BiRefNet, yt-dlp EJS.
- Merged the design, creator, video-edit, personal-edits, study and workflow plugins. design replaces design-studio
  (its brief, brand kit, sizes and HTML-to-PNG method folded into design references); workflow absorbs arsenal-core
  (`arsenal-update` skill, tool verdicts in `tool-change`). Versions dropped, `status:` on every skill; the validator also
  checks dashes, long descriptions and banned names in more file types; CI also runs skill_lint and the hook tests.
- Groundwork: marketplace manifest, four plugins (arsenal-core, music-studio, design-studio, marketing-studio) with draft
  skills, tool registry, research notes (vocals for non-singers, music tool landscape, design and marketing skills,
  patterns to reuse), skill template, structure validator and CI.
