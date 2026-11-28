# Asset Provenance

## Product Captures

Directory: `captures/`

- `g2-*.png`: captured from the real Sigil G2 application with Playwright at 2x resolution. The application source and build configuration were not modified. These are application harness captures, not generated interface art.
- `companion-ledger.png`, `companion-ledger-expanded.png`, `companion-settings.png`: captured from the real companion application with live Railway backend data.
- `companion-ledger-crop.png` and `companion-settings-crop.png`: crops of those real captures, used only to improve legibility. No values were changed.

## Live API Evidence

Directory: `api/`

- `evm-approve.json`: response from `POST /requests` on the production testnet backend for an unlimited EVM approval. The response was DANGER with the `unlimited allowance` flag.
- `ton-transfer.json`: response from `POST /requests` for a TON testnet transfer.
- `ton-read-only.json`: live TON testnet state read.
- `ton-settlement.json`: live TON testnet settlement preview with a fee of 66,896 nanotons.
- `hyperliquid-read-only.json`: live Hyperliquid testnet metadata response. It confirms 213 markets, first coin SOL, and that no order was placed and no agent key was used.

The two POST calls created new pending testnet ledger rows, which expire to denial. No funds moved and no mainnet endpoint was used.

## Fonts

Directory: `fonts/`

- Space Grotesk, copied from the existing Sigil G2 bundle. Licence: SIL Open Font License, recorded in `SpaceGrotesk-OFL.txt`.
- IBM Plex Mono, copied from the existing Sigil G2 bundle. Licence: SIL Open Font License, recorded in `IBMPlex-OFL.txt`.

The fonts are redistributed with their licence texts.

## Music and Sound

- `../music/Chronos.mp3`: Kevin MacLeod, CC0. Full source and licence record in `../music/LICENSES.md`.
- `../music/Chronos-edit.wav`: an edit of that CC0 track, preserving its opening and original ending.
- `../sfx/stamp.wav`: original sound synthesised for this production. No third-party sample.

## Voice Model

`../voice/en_GB-cori-high.onnx` and its JSON config are downloaded from the Rhasspy Piper Voices repository on Hugging Face. The model is required for local regeneration but is not committed because of its size. Download instructions are in `README.md`.

## No Other Assets

No stock photography, generated people, proprietary logos or third-party interface images were used. The reference videos were analysed for principles only and are not included in the film.
