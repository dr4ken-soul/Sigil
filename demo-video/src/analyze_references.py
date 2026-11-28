#!/usr/bin/env python3
"""Extract complete reference coverage: one frame every two seconds, audio, transcript, contact sheets."""
from pathlib import Path
import subprocess, json, math, os
from PIL import Image, ImageDraw, ImageFont
from faster_whisper import WhisperModel
import wave
import numpy as np

SRC = Path('/root/hackathon-demo')
OUT = Path('/root/Sigil/demo-video/analysis')
(OUT/'frames').mkdir(parents=True, exist_ok=True)
(OUT/'audio').mkdir(parents=True, exist_ok=True)
FONT = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)

def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

videos = sorted(SRC.glob('*.mp4'))
model = WhisperModel('base', device='cpu', compute_type='int8')
manifest=[]
for vi, vid in enumerate(videos, 1):
    slug=f'{vi:02d}-'+vid.stem[:42].replace(' ','_')
    dest=OUT/'frames'/slug
    dest.mkdir(parents=True, exist_ok=True)
    probe=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_format','-show_streams','-of','json',str(vid)]))
    dur=float(probe['format']['duration'])
    vs=next(s for s in probe['streams'] if s['codec_type']=='video')
    print(f'[{vi}/{len(videos)}] {slug} {dur:.1f}s', flush=True)
    run(['ffmpeg','-y','-i',str(vid),'-vf','fps=1/2,scale=640:-2','-q:v','4',str(dest/'%04d.jpg')])
    wav=OUT/'audio'/f'{slug}.wav'
    run(['ffmpeg','-y','-i',str(vid),'-vn','-ac','1','-ar','16000',str(wav)])
    with wave.open(str(wav), 'rb') as wf:
        audio = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    segments, info = model.transcribe(audio, vad_filter=True, beam_size=1)
    lines=[]
    for s in segments:
        lines.append(f'[{s.start:7.2f} -> {s.end:7.2f}] {s.text.strip()}')
    (OUT/f'{slug}.transcript.txt').write_text('\n'.join(lines)+'\n')

    frames=sorted(dest.glob('*.jpg'))
    sheets=[]
    per=20; cols=4; thumbw=320; thumbh=180; labelh=24
    for si in range(0,len(frames),per):
        batch=frames[si:si+per]
        rows=math.ceil(len(batch)/cols)
        sheet=Image.new('RGB',(cols*thumbw,rows*(thumbh+labelh)),(12,12,13))
        draw=ImageDraw.Draw(sheet)
        for j,fp in enumerate(batch):
            im=Image.open(fp).convert('RGB')
            im.thumbnail((thumbw,thumbh))
            x=(j%cols)*thumbw; y=(j//cols)*(thumbh+labelh)
            sheet.paste(im,(x,y))
            sec=(si+j)*2
            draw.text((x+6,y+thumbh+3),f'{sec//60:02d}:{sec%60:02d}',font=FONT,fill=(230,230,225))
        sp=OUT/f'{slug}.sheet-{si//per+1:02d}.jpg'
        sheet.save(sp,quality=88)
        sheets.append(str(sp))
    manifest.append({'video':str(vid),'slug':slug,'duration':dur,'width':vs['width'],'height':vs['height'],
                     'fps':vs['r_frame_rate'],'frames':len(frames),'sheets':sheets,
                     'transcript':str(OUT/f'{slug}.transcript.txt')})
    print(f'  {len(frames)} frames, {len(sheets)} sheets, {len(lines)} transcript lines', flush=True)

(OUT/'manifest.json').write_text(json.dumps(manifest,indent=2))
print('manifest complete')
