# Production Summary

## Creative Direction

Sigil is presented as a forensic instrument, not a lifestyle product. The film is an `evidence-demo` with `product-ui-film` interface language. Its argument is simple: a wallet shows fields, Sigil shows their consequence, then records the human decision.

The visual system uses the product's own ground, phosphor and amber. Space Grotesk carries human sentences. IBM Plex Mono carries machine facts. The verdict card is the recurring motif. The stamp is the only dramatic motion accent.

The main lessons taken from the reference library are:

- claim, evidence and verdict should form separate reading moments
- rejection is a credible product outcome, not a failure to hide
- simulation and execution must be visually distinguished
- deterministic boundaries should be stated beside the feature they protect
- the ending should limit the claim rather than inflate it

## Reference Coverage

All eight videos in `dr4ken-soul/hackathon-demo` were analysed. The set runs for about 18.5 minutes. Every video was sampled one frame every two seconds and fully transcribed, producing 579 frames and 33 contact sheets.

The written reports are:

- `analysis/references-01-02.md`
- `analysis/references-03-04.md`
- `analysis/references-05-06.md`
- `analysis/references-07-08.md`

These reports cover the full runtime of every reference, including openings, progression, typography, UI proof, transitions, pacing, narration and endings.

## Narrative

The film runs for 105.068 seconds in nine scenes:

1. Raw approval calldata becomes a readable consequence.
2. Sigil appears on the real G2 verdict card.
3. Decode, simulation and scoring are separated from the fixed sentence template.
4. An unlimited approval is flagged, inspected and denied.
5. A Telegram request is denied on glasses and mirrored back without a second approval surface.
6. EVM, TON and Hyperliquid evidence is shown, including the upstream order-placement limitation.
7. Voice intents and offline behaviour are shown.
8. The real companion ledger and settings prove persistence and control.
9. The endcard closes on testnet scope, no custody and no auto-approval.

The exact spoken script and timings are in `NARRATION.md`.

## Motion Techniques

- Deterministic time-based animation, never wall-clock-dependent playback
- Ease-out entry curves and short staggered groups
- Strict columns and full-width evidence scenes, so headlines never cover product details
- Real G2 state changes for decoding, detail, voice, denial and offline
- A scale and rotation accent on the denied moment
- A restrained push into the live ledger
- Caption and source-label timing driven by the recorded narration
- No decorative 3D, no generated product UI and no glow used as a substitute for content

## Product Evidence

- G2 captures were recorded from the real application at 2x resolution.
- The denied stamp is a real application state, not a composited label.
- Companion screens were captured with real Railway-backed ledger data and settings.
- API evidence includes a live EVM unlimited-approval request scored DANGER, TON testnet transfer data, TON state and settlement previews, and Hyperliquid read-only traffic.
- The Telegram panel uses the exact bot request and mirror strings. It is a labelled mirror visual, not a claim that a phone screenshot was captured.
- No Hyperliquid order receipt is shown.
- No real G2 microphone result is claimed. The voice scene shows the actual interface and the verified deterministic intent design.

## Music

The selected track is `Chronos` by Kevin MacLeod, from FreePD's CC0 catalogue, mirrored by SoundSafari. The source, licence deed and local CC0 text are in `music/LICENSES.md` and `music/SoundSafari-LICENSE.txt`.

Six candidates were compared by tempo, RMS, chroma and onset structure. Three AERIS tracks were rejected for being too loop-like. `Chronos` was chosen for its development and clear close. The edit preserves its opening and original ending with a one-second crossfade.

No human audio playback device exists in this environment. Music review and narration checks used decoded audio, spectrograms, transcription and signal measurements rather than a claimed human listening session.

## Voice

One British speaker was generated locally with Piper `en_GB-cori-high`. No voice API key was used. Nine scene WAVs were generated, assembled with 0.35-second gaps, then normalised. The spoken form `Sij-il` is used only as TTS input because it produced the intended product name more reliably in transcription checks.

## Audio Mix

- Narration is the lead signal.
- Music is reduced and sidechain-compressed against the narration.
- Three stamp accents are placed at meaningful decisions.
- The music edit has a deliberate close.
- Final measured integrated loudness: -16.1 LUFS.
- Final measured true peak: -4.4 dBFS.
- Narration was transcribed again from the final mixed MP4 and checked against the script.

## Tools

- Deterministic HTML scene source
- Playwright Chromium for frame rendering
- FFmpeg for encoding, audio processing and verification
- Piper for local British narration
- faster-whisper for narration verification and reference transcription
- librosa and matplotlib for music comparison

Exact versions and render commands are in `README.md`.

## Verification

- Full MP4 decode completed without error.
- The output is 105.068 seconds, 1280 x 720, 30 fps, H.264 video and AAC stereo audio.
- 53 encoded frames were inspected across the full runtime.
- Full-resolution preview frames were inspected for text overlap, clipping and evidence brightness.
- The denied stamp is consistent with the danger evidence underneath it.
- Black-frame detection returned no matches.
- Final loudness and true peak were measured.
- Intermediate frames, caches, rejected music and reference downloads were removed after review.

## Remaining Limitations

- Hyperliquid order placement is blocked by an upstream testnet deposit bug. The film says so and does not show an order receipt.
- Raw microphone audio from physical G2 hardware remains unverified because no glasses were available. The film does not claim a hardware microphone test.
- The Telegram panel is a reconstruction from exact bot strings, not a phone screenshot.
- The final voice was checked by transcription and signal analysis, not by a human listening session.
