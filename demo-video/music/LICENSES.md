# Music Licence and Selection Record

## Selected Track

- Track: `Chronos`
- Composer: Kevin MacLeod
- Source collection: FreePD, mirrored by SoundSafari's `CC0-1.0-Music` repository
- Source file: https://github.com/SoundSafari/CC0-1.0-Music/blob/main/freepd.com/Chronos.mp3
- Downloaded file: https://raw.githubusercontent.com/SoundSafari/CC0-1.0-Music/main/freepd.com/Chronos.mp3
- Licence: Creative Commons CC0 1.0 Universal, public domain dedication
- Licence deed: https://creativecommons.org/publicdomain/zero/1.0/
- Local licence text: `SoundSafari-LICENSE.txt`
- Usage: editing, public hackathon submission, public sharing and commercial use are permitted. Attribution is not required, but composer and source are credited here for provenance.

## Verification Signals

1. The mirrored repository is named and licensed `CC0-1.0-Music` and includes the full CC0 legal code.
2. FreePD's electronic collection describes its tracks as CC0 or public domain, usable in personal and commercial work without royalties or required attribution. Search result recorded at https://en.freepd.cn/music/electronic

## Candidate Review

Candidates were decoded and compared with librosa for tempo, RMS, chroma and onset structure. The comparison source is `../src/compare_music.py`.

| Candidate | Result | Reason |
|---|---|---|
| Chronos, Kevin MacLeod | Selected | Measured 117.5 BPM, clear development and a strong final fade. The ending supports a deliberate close. |
| Apex, Kevin MacLeod | Rejected | Usable structure, but 317 seconds long and more editing would be needed. |
| Circuit, Kevin MacLeod | Rejected | Good electronic texture, but Chronos has a cleaner close for this film. |
| Signal Lost, AERIS MUSIC | Rejected | Repetitive pulse with little large-scale development and no clear ending. |
| Beneath, AERIS MUSIC | Rejected | Same structural limitation. |
| Ash, AERIS MUSIC | Rejected | Faster pulse, but limited harmonic and dynamic development. |
| Techno Twang, spinmeister | Not used | CC0 verified through the ccMixter API, but the rough-mix structure did not fit the direction. |
| Intergalactic Journey, spinmeister | Not used | CC0 verified through the ccMixter API. The track has a real progression, but the source download was blocked from this sandbox. |
| blackSnow, airtone | Not used | CC BY 3.0 rather than CC0. Chronos avoids the attribution requirement. |

## Listening and Analysis Limitation

No human audio playback device exists in this environment. Candidate review used decoded audio, spectrograms, chroma, onset strength, RMS and source metadata rather than a claimed human listening session. The selected track and final mix are checked again after editing for duration, peaks, loudness and the ending.
