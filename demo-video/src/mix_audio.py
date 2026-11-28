#!/usr/bin/env python3
"""Build the licensed music edit, processed narration, original SFX and final ducked mix."""
from pathlib import Path
import json, subprocess, wave, math, struct

ROOT=Path('/root/Sigil/demo-video')
TIMINGS=json.loads((ROOT/'voice/timings.json').read_text())
TOTAL=float(TIMINGS['total'])
OUT=ROOT/'out'
OUT.mkdir(exist_ok=True)

def run(cmd):
    print(' '.join(str(x) for x in cmd),flush=True)
    subprocess.run([str(x) for x in cmd],check=True)

# Preserve the composed opening and the original ending, joined by a one-second crossfade.
source_end=129.253878
body=97.0
tail=TOTAL-body+1.0
tail_start=source_end-tail
music_edit=ROOT/'music/Chronos-edit.wav'
run(['ffmpeg','-y','-loglevel','error','-i',ROOT/'music/Chronos.mp3','-filter_complex',
     f'[0:a]atrim=0:{body},asetpts=PTS-STARTPTS[a];[0:a]atrim=start={tail_start},asetpts=PTS-STARTPTS[b];[a][b]acrossfade=d=1.0:c1=tri:c2=tri[m]',
     '-map','[m]','-ar','48000','-ac','2',music_edit])

# Original mechanical stamp sound, no third-party sample.
sfx=ROOT/'sfx/stamp.wav'
sr=48000
samples=[]
for i in range(int(sr*0.32)):
    t=i/sr
    low=0.48*math.exp(-t*20)*math.sin(2*math.pi*(72-28*t)*t)
    click=0.16*math.exp(-t*65)*math.sin(2*math.pi*1700*t)
    samples.append(int(max(-1,min(1,low+click))*32767))
with wave.open(str(sfx),'wb') as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr)
    w.writeframes(b''.join(struct.pack('<h',s) for s in samples))

# Narration alone, normalised without music.
narration=ROOT/'voice/narration-processed.wav'
run(['ffmpeg','-y','-loglevel','error','-i',ROOT/'voice/narration-final.wav',
     '-af','loudnorm=I=-17:TP=-1.5:LRA=9','-ar','48000','-ac','1',narration])

# Duck the music against the narration, then add only the meaningful stamp accents.
stamps=[27.487+9.0,41.219+3.0,70.789+6.0]
inputs=['-i',narration,'-i',music_edit]
for _ in stamps:
    inputs+=['-i',sfx]
filter_parts=[
    '[1:a]volume=0.22[music]',
    '[music][0:a]sidechaincompress=threshold=0.018:ratio=7:attack=15:release=420[ducked]',
]
mix_inputs=['[0:a]','[ducked]']
for i,t in enumerate(stamps,2):
    filter_parts.append(f'[{i}:a]adelay={int(t*1000)}|{int(t*1000)},volume=0.35[s{i}]')
    mix_inputs.append(f'[s{i}]')
filter_parts.append(''.join(mix_inputs)+f'amix=inputs={len(mix_inputs)}:normalize=0[mix]')
filter_parts.append('[mix]loudnorm=I=-16:TP=-1.5:LRA=10[out]')
run(['ffmpeg','-y','-loglevel','error',*inputs,'-filter_complex',';'.join(filter_parts),'-map','[out]',
     '-ar','48000','-ac','2',OUT/'final-mix.wav'])

(ROOT/'music/EDIT.txt').write_text(
    f'Source: Chronos.mp3\nOpening: 0 to {body} seconds\nEnding: {tail_start} to {source_end} seconds\nCrossfade: 1 second\nFinal duration target: {TOTAL} seconds\n')
print('final mix ready',OUT/'final-mix.wav')
