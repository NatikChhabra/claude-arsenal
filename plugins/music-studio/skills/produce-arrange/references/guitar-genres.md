# Genre recipes from one guitar

How a genre that is normally made on a machine maps onto one acoustic or electric guitar: every drum, bass and hook
played by the owner, each recorded as its own short part to the click and stacked (record-once loops: guitar-capture,
`loop_assemble.py`). Use with §1 (energy map) and §3 (build). Numbers come from the sources named; rules marked
INFERRED are ours.

## Phonk (Dec 2026, first song in the style)
Sources: Soundtrap "What is jumpstyle music", Gunther Sound "Brazilian phonk guide 2026", Arvion "What is phonk" (all
read 20 Dec 2026; the last two are vendor blogs, so their numbers are soft).
- Sub-styles and tempo: drift phonk 140-160 BPM with a cowbell hook; Brazilian phonk about 130 BPM with syncopated
  funk drums; jumpstyle 140-150 BPM with a four-on-the-floor kick and bass that bounces against it.
- Hits run about 1:30-2:30, built for 15-60 s edits: the hook in the first seconds, a short break, a final drop.
- Riffs are 1-2 bars so they loop; energy comes from the kick's punch and the bounce, not from speed.

| Machine part | From the guitar |
|---|---|
| Kick, every beat | side of the fist on the top, below the strings near the bridge; fretting hand flat on the strings |
| Clap or snare, 2 and 4 | flat fingers slapping muted strings over the soundhole |
| Off-beat hats | one nail flicking the three thin muted strings on every "and" |
| Trap hat roll | four fingers fanned across the muted thin strings in quick order |
| Jumpstyle bass | thumb on the open low string on every "and" only, palm-muted right after: the kick owns the beat |
| 808 slide | hit fret 3 on the low string and slide to fret 1 without plucking again |
| Cowbell | palm-muted single notes around fret 5 on the B string, picked hard near the bridge |
| Filter sweep / wah build | pick over the soundhole (dark) and drift toward the bridge (bright) across 2 bars; or the player's own auto-wah |
| Hype lead (rock-anthem style) | two notes trading on two strings, climbing each bar, then a held full bend and half a bar of silence before the drop |

Lessons from the owner (20 Dec 2026):
- **A flat 2nd reads as Middle Eastern.** A drift-phonk draft in E Phrygian (F over E in the cowbell line and bass)
  was rejected at once: "feels like I'm going to Abu Dhabi", at least the intro. For his taste, stay in natural minor
  and use the blues note (flat 5th) for the dark colour. Offer Phrygian only if he asks for that sound.
- **Ask for references before writing the first draft**, even when the request says "it's all up to you". His
  references (a 1980s rock intro riff, a jumpstyle intro, a rock-anthem solo, a Bollywood funk groove) changed the
  key, tempo, beat and form of the whole song; the first draft written without them was thrown away.
- **A singer who says he can't sing:** chant hook sung low, in the range of a song he already sings (measure it,
  or ask for that song), with talked verses one line per 2 bars. His own hook words stay in even if a blind reader
  calls them generic; mark every line Claude typed as a suggestion until he keeps it.
- No barre chords on the part he plays most; the groove uses two-finger open shapes (Em7, A7).

Lessons from the phonk writing stage ("Quiet Money", 20 Dec 2026; the song was later scrapped, see below):
- **Payoff in the first 3 seconds.** A 2-bar riff intro, then the kick. A version that made listeners wait for the
  drop was called generic. Build inside the first drop instead: kick, bass and riff for 4 bars, then slap and hats.
- **A non-shouter's hook sits on one note.** He sings low but struggles with constant note changes: the hook stays
  on one note with one step up and one step down at the end (three close notes). Give a plucked "voice notes" track
  at a slow and a full tempo, so he copies the notes instead of reading them.
- **Tie the hook to a body hit.** "Knock twice" lands on the fist kicks on 1 and 2, so the words and the beat are
  one move the listener can copy. A blind judge scored it 8.3 against 5.5 for a hook of stock struggle phrases.
- **Signature fills once per section.** A rasgueado every 4th bar at 140 BPM (every 7 s) turns into wallpaper; on
  the last bar of each section it marks the change.
- **Solo at most a quarter of the song**, with the main riff back under its peak, so the track keeps its identity.
- **Titles:** two-word phrases with a loose rhyme in the hook landed; literal lines, numbers as concepts, and
  "X in a Y" shapes that echo a reference were rejected as AI-sounding or a copy.
- **Outside reviews:** a second model family (Codex on the owner's PC) caught the arrangement issues the same-family
  judges missed. Use it before calling a song final.

Why the build of "Quiet Money" failed (20 Dec 2026, scrapped after 9 full versions and 6 clips). Read before building
any beat-driven track around the owner's takes:
- **Never build blind.** Eight full versions went out judged only by numbers and an audio model. The owner heard faults
  in seconds that no check caught: a fumbled bar, a held wrong note, harsh distortion. Send a 20-second clip of the
  core (his riff, drums, bass) first, get a yes, then grow it in short clips. Never send a full song he has not
  approved piece by piece.
- **The audio judge is not an ear.** Gemini flash scores swung 2 to 9 on the same mix, gave timestamps past the end of
  the song and called a real guitar MIDI. Only same-prompt A/B in both orders was stable. Use it for A/B only.
- **Synthesized instruments sound like a video game.** Hand-made sine 808s, cowbell leads and supersaws were rejected
  at once. Use real recorded one-shots (a royalty-free 808 pack) and list them.
- **Do not stretch his takes more than a few percent.** Slow takes sped up 1.3x, or rebuilt note by note, were heard as
  a MIDI or bell synth. If he cannot play at the song tempo, set the song tempo to his (a 5-8% whole-take speed-up
  stayed clean) and make the drums follow his tracked, smoothed beats.
- **Denoise first, then never add treble a PC-jack pickup does not have.** His takes had nothing above about 2 kHz
  except hiss (playing only 2 dB over the noise). EQ boosts and exciters there read as hollow and harsh. Profile the
  noise from a silent stretch (noisereduce, stationary) before any processing.
- **No saturation and no hard limiting on his guitar.** His pick attacks sit about 4 dB over the rest; driving them into
  a master limiter (5-10 dB of gain reduction) sounded "like screaming into a mic". Use a fast smooth compressor
  on the guitar first and keep the limiter under 3-4 dB, even if the master ends near -13 LUFS.
- **Pick only his clean bars.** Score each beat against the same riff position one and two loops away (chroma) and
  keep the best run; his first bars were a fumble that went out twice.
- **Layers come from his playing.** What he liked best was his own guitar pitched an octave down and up, with the 808
  following his tracked notes at his tuning. Sample-pack vocal chops and pads read as "random background noise".
