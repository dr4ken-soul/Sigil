# Sigil Demo Video: Storyboard and Production Plan

## Intent

- Purpose: prove that Sigil explains a signing request, exposes risk and records a human decision.
- Audience: hackathon judges and self-custody users who already know wallet signing screens.
- Promise: after watching, the viewer will understand the request-to-verdict loop and which integrations are real.
- Mode: `evidence-demo` owns structure. `product-ui-film` supplies interface language.
- Dimension: deterministic 2D motion graphics over real product captures. No generated interface and no decorative 3D.
- Runtime: 105.068 seconds, derived from the recorded narration with 0.35-second scene gaps.
- Output: 1280 x 720, 30 fps, H.264 video and AAC stereo audio.

## Visual System

- Ground: `#0a0d0b`. Panels: `#151b17`. Primary text: `#e9f4ee`.
- Accent: phosphor `#4dff9e`. Risk: amber `#ffb454`. No red and no second accent family.
- Display: Space Grotesk for human sentences. IBM Plex Mono for facts, labels and telemetry.
- Product captures use the real G2 app, the live companion ledger and live API responses. Captures are brightened for legibility without changing their content.
- Persistent furniture: `SIGIL // TESTNET` at top left, scene number at top right, a hairline progress rule. It identifies the film without competing with evidence.
- Composition: full-width statements or strict two-column grids. Text never enters the evidence column. Important captures are shown at 1.5x native G2 size or larger.
- Motion: 120 to 280 ms ease-out snaps, 2 to 6 frame staggers, small vertical travel. The verdict stamp uses the product's scale and rotation values. No linear organic movement and no repeated transition gimmick.

## Audio System

- Voice: one British speaker, Piper `en_GB-cori-high`, generated locally. The spoken form `Sij-il` is used only as TTS input because Whisper verification showed it produces the intended product name.
- Music: `Chronos` by Kevin MacLeod, CC0, cut to the final runtime. The edit keeps rhythmic development and ends with a deliberate fade.
- Mix: narration leads. Music is ducked under speech and rises in the short gaps. Stamp and decision moments get one restrained mechanical effect.
- Verification: narration is transcribed after generation and checked against the script. The final mix is measured for peak and loudness.

## Scene Plan

### 1. The Blind Signature, 0.000 to 6.837 seconds

- Purpose: establish the problem without inventing a loss story.
- Composition: raw calldata occupies the left half. A plain-English transaction sentence resolves on the right.
- Animation: calldata lines step upward, then stop. The plain sentence snaps into place. No camera move.
- Typography: mono calldata, display sentence. One phosphor phrase only.
- Voice-over: "A wallet can show you a hash and still hide the consequence. Sigil makes that consequence readable before you sign."
- Audio: low music entry, one short transition tick when the sentence resolves.
- Transition: the resolved sentence becomes the G2 statement in the next scene.

### 2. Sigil on G2, 6.837 to 15.242 seconds

- Purpose: introduce the product and its surface.
- Composition: a bright G2 verdict card centred at 1.5x size, with the SIGIL wordmark above and four source labels below.
- Animation: wordmark, card and source labels enter in three short staggers.
- Typography: `READ BEFORE YOU SIGN` as the only headline.
- Voice-over: "It runs on Even G2 smart glasses. One request appears as one plain-English sentence, with a risk verdict you can read at a glance."
- Transition: the card pulls back into the decode pipeline.

### 3. Deterministic Read, 15.242 to 27.487 seconds

- Purpose: explain the technical difference.
- Composition: three columns: decoded request, deterministic pipeline, verdict card. Arrows are thin and static after entry.
- Animation: each stage enters left to right, followed by the sentence `same request, same words`.
- Typography: three labels maximum: `DECODE`, `SIMULATE`, `SCORE`.
- Voice-over: "The backend decodes the call, simulates its effect and scores explicit facts. Fixed templates build the sentence, so the same request always produces the same words. No model writes the verdict."
- Transition: the score column fills with the unlimited-approval evidence.

### 4. The Danger Loop, 27.487 to 41.219 seconds

- Purpose: prove the core safety behaviour.
- Composition: full-width real G2 danger card, then its detail flag, then the denied stamp. No side text over the card.
- Animation: card to detail is a direct state swap. The denied stamp enters at scale 1.45 to 1, rotation -7 to -3 degrees, then settles.
- Typography: only the real product text plus a small scene label.
- Voice-over: "An unlimited approval is the classic example. Sigil names the spender, flags the unlimited allowance and marks it dangerous. A ring hold denies it, and the stamp records the decision, the route and the time."
- Audio: one mechanical stamp impact, music dips for the decision.
- Transition: the stamp's timestamp becomes the Telegram mirror timestamp.

### 5. Telegram Mirror, 41.219 to 53.786 seconds

- Purpose: show the request channel and reflect-only mirror.
- Composition: Telegram request panel on the left, G2 decision in the centre, mirrored verdict on the right. Each panel is independently legible.
- Animation: request travels left to right, then the verdict returns right to left. The path explains causality.
- Typography: real request and verdict strings, no extra slogans.
- Voice-over: "The same loop works from Telegram. Forward a request to the bot, decide on the glasses, and the verdict returns to the originating chat. The buttons reflect that decision. They do not approve anything."
- Transition: the source label changes from Telegram to EVM and TON.

### 6. Testnet Evidence, 53.786 to 70.789 seconds

- Purpose: show what is live and state the Hyperliquid limitation accurately.
- Composition: three evidence cards in sequence: EVM `eth_call`, TON state and fee preview, Hyperliquid read-only response. The Hyperliquid card carries a plain limitation note.
- Animation: cards replace one another with a horizontal state change. Values brighten as narration names them.
- Typography: real response values, small mono labels.
- Voice-over: "EVM requests use eth_call and, where the RPC supports it, a balance-diff trace. TON transfers include testnet state and fee previews. Hyperliquid reads are live too. Order placement is blocked by an upstream testnet deposit bug, so this demo does not claim it."
- Transition: the API panel closes into the voice strip.

### 7. Voice and Link Loss, 70.789 to 85.031 seconds

- Purpose: show input redundancy and the offline safety rule.
- Composition: real voice overlay, then the offline G2 state. A fixed intent list sits below, never over the evidence.
- Animation: voice bars animate briefly, then stop. Offline replaces voice with a hard state change.
- Typography: `approve`, `deny`, `details`, `explain`, `next` in mono.
- Voice-over: "You can say approve, deny, details, explain or next. Speech is transcribed, then matched against a fixed intent list. If the link drops, Sigil blocks the verdict instead of pretending it recorded one."
- Transition: the offline panel yields to the recorded ledger.

### 8. The Audit Trail, 85.031 to 97.854 seconds

- Purpose: prove persistence and user control.
- Composition: live companion ledger full width, then the settings invariant and controls.
- Animation: a slow push into one real ledger row, followed by the settings panel. No fake rows.
- Typography: real ledger text. The only overlaid line is `SIGIL NEVER AUTO-APPROVES`.
- Voice-over: "Every decision lands in the companion ledger with its facts and route. Settings control the timeout, thresholds and trusted recipients. One rule stays fixed. Sigil never auto-approves."
- Transition: the ledger dims to the endcard ground.

### 9. Endcard, 97.854 to 105.068 seconds

- Purpose: close on the product's value and scope.
- Composition: SIGIL wordmark, `READ BEFORE YOU SIGN`, repository URL, three scope labels.
- Animation: wordmark resolves after the scope labels, then holds. The logo arrives last.
- Typography: `TESTNET ONLY`, `NO CUSTODY`, `NO AUTO-APPROVAL`.
- Voice-over: "Testnet only. No custody, no financial advice and no mainnet. Sigil. Read before you sign."
- Audio: music resolves with a deliberate fade, no abrupt cut.

## Production Rules

- Do not change application source, build configuration or package files.
- Capture assets are copied into `demo-video/assets/` with provenance records.
- Any reconstructed Telegram panel is labelled as a mirror visual and uses the exact bot strings. It is not presented as a screenshot of a phone.
- No Hyperliquid order receipt is shown. No real microphone claim is made beyond the verified STT route and the G2 voice interface.
- All scene text is audited for overlap at full resolution. The final MP4 is inspected across the whole runtime before delivery.
