# Sigil Demo Video Production

This directory contains a complete, reproducible demo production for Sigil. It is separate from the application code. The application was not modified.

## Deliverables

- Final film: `out/sigil-demo.mp4`
- Storyboard: `STORYBOARD.md`
- Narration with scene timings: `NARRATION.md` and `narration.json`
- Raw scene voice files: `voice/raw/`
- Assembled narration: `voice/narration-final.wav`
- Processed narration: `voice/narration-processed.wav`
- Music and licence record: `music/`
- Original stamp effect: `sfx/stamp.wav`
- Real product captures: `assets/captures/`
- Live API evidence: `assets/api/`
- Fonts and OFL licences: `assets/fonts/`
- Reference analysis: `analysis/references-01-02.md` through `references-07-08.md`
- Production summary: `PRODUCTION_SUMMARY.md`

## Output Specification

- Duration: 105.068 seconds
- Frame size: 1280 x 720
- Frame rate: 30 fps
- Video: H.264, `yuv420p`, CRF 18
- Audio: AAC stereo, 48 kHz, 192 kbps
- Mix target: -16 LUFS integrated, true peak below -1.5 dBFS

## Tool Versions Used

- Node.js `26.13.1`
- npm `11.20.0`
- FFmpeg and ffprobe `7.1.5`
- Python `3.13.18`
- Playwright Chromium, from the existing Sigil project
- `faster-whisper 1.2.1`
- `piper-tts 1.8.0`
- `ctranslate2 4.9.1`
- `onnxruntime 1.32.0`
- `pillow 13.0.0`
- `librosa 1.0.1`
- `matplotlib 3.11.2`
- Even Hub CLI `0.2.0` and simulator `0.9.5` were present for the existing product workflow

No Remotion or Blender installation was needed. The film is deterministic HTML rendered to frames with Playwright, then encoded with FFmpeg.

## Recreate the Environment

Run from this directory:

```bash
python3 -m venv .venv
.venv/bin/pip install faster-whisper==1.2.1 piper-tts==1.8.0 pillow==13.0.0 librosa==1.0.1 matplotlib==3.11.2
```

The Piper model is not committed because it is larger than GitHub's file limit. Download it with:

```bash
curl -L -o voice/en_GB-cori-high.onnx \
  https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_GB/cori/high/en_GB-cori-high.onnx
curl -L -o voice/en_GB-cori-high.onnx.json \
  https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_GB/cori/high/en_GB-cori-high.onnx.json
```

The music is included. Its CC0 source and licence are recorded in `music/LICENSES.md`.

## Render Again

With the committed captures and the Piper model downloaded:

```bash
bash render.sh
```

The script checks for at least 2 GB of free disk, renders every frame, rebuilds the music edit and audio mix, encodes the MP4 and writes `out/ffprobe.json`.

For a fast visual preview instead of the full frame sequence:

```bash
node src/render.mjs --preview
```

Preview images are written to `out/preview/` and are not committed.

## Regenerate Narration

```bash
.venv/bin/python src/generate_voice.py
```

This uses one British speaker for every scene. The `tts` strings in `narration.json` contain only pronunciation adjustments. The public script uses the normal product spelling.

## Rebuild Audio Only

```bash
.venv/bin/python src/mix_audio.py
```

This creates the `Chronos` edit, normalises the narration, synthesises the original stamp effect and mixes the music under the voice.

## Recapture Product Assets

`src/capture_assets.mjs` records the real G2 states and companion screens. It expects the local G2 static server on port 5173, local backend on 8080 and companion on 3100. The committed captures are sufficient for a normal render. Do not run recapture against production unless you intend to create new testnet ledger rows.

## Reference Analysis

`src/analyze_references.py` extracts one frame every two seconds, audio and transcripts for the reference videos, then builds contact sheets. `src/compare_music.py` performs the candidate music analysis. Reference frames and audio are intentionally not committed; the four written analysis reports are.

## Verification

- Full MP4 decode with FFmpeg
- 53 encoded frames inspected across the whole runtime
- Full-resolution preview frames inspected for clipping, overlap and evidence brightness
- Narration transcribed from the final mixed video and compared with the script
- Loudness and true peak measured with `ebur128`
- Black-frame scan completed with no detections

See `PRODUCTION_SUMMARY.md` for the creative and technical record, including the limits that remain.
