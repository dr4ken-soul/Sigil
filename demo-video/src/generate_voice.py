#!/usr/bin/env python3
"""Generate scene narration with one local British Piper voice, then assemble and time it."""
from pathlib import Path
import json, subprocess, wave, shutil

ROOT=Path('/root/Sigil/demo-video')
MODEL=ROOT/'voice/en_GB-cori-high.onnx'
CONFIG=ROOT/'voice/en_GB-cori-high.onnx.json'
PIPER=ROOT/'.venv/bin/piper'
RAW=ROOT/'voice/raw'
RAW.mkdir(parents=True,exist_ok=True)
scenes=json.loads((ROOT/'narration.json').read_text())

def duration(path):
    with wave.open(str(path),'rb') as w:
        return w.getnframes()/w.getframerate()

parts=[]
for i,scene in enumerate(scenes,1):
    out=RAW/f'{i:02d}-{scene["id"]}.wav'
    proc=subprocess.run([str(PIPER),'-m',str(MODEL),'-c',str(CONFIG),'-f',str(out),
                         '--sentence-silence','0.16','--length-scale','1.0'],
                        input=scene['tts'],text=True,capture_output=True)
    if proc.returncode:
        raise RuntimeError(proc.stderr)
    out48=RAW/f'{i:02d}-{scene["id"]}-48k.wav'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',str(out),'-ar','48000','-ac','1',str(out48)],check=True)
    scene['voice_seconds']=round(duration(out48),3)
    scene['file']=str(out48.relative_to(ROOT))
    print(f'{i:02d} {scene["voice_seconds"]:6.3f}s  {scene["id"]}',flush=True)
    parts.append(out48)

# Assemble with 0.35s scene gaps at 48 kHz mono PCM16.
gap=0.35
final=ROOT/'voice/narration-final.wav'
with wave.open(str(final),'wb') as dst:
    dst.setnchannels(1); dst.setsampwidth(2); dst.setframerate(48000)
    cursor=0.0
    for i,(scene,path) in enumerate(zip(scenes,parts)):
        scene['start']=round(cursor,3)
        with wave.open(str(path),'rb') as src:
            assert src.getframerate()==48000 and src.getnchannels()==1
            frames=src.readframes(src.getnframes())
            dst.writeframes(frames)
            actual=src.getnframes()/48000
        scene['end']=round(cursor+actual,3)
        cursor+=actual
        if i<len(parts)-1:
            dst.writeframes(b'\x00\x00'*int(48000*gap))
            cursor+=gap

(ROOT/'voice/timings.json').write_text(json.dumps({'gap':gap,'total':round(cursor,3),'scenes':scenes},indent=2))
print('TOTAL',round(cursor,3),'seconds')
