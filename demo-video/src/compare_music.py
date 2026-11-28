#!/usr/bin/env python3
"""Compare music candidates by tempo, structure, dynamics and ending."""
from pathlib import Path
import librosa, numpy as np
import matplotlib.pyplot as plt

root=Path('/root/Sigil/demo-video/music')
for path in sorted(root.glob('*.mp3')):
    y,sr=librosa.load(path,sr=22050,mono=True)
    dur=len(y)/sr
    hop=512
    onset=librosa.onset.onset_strength(y=y,sr=sr,hop_length=hop)
    tempo=float(librosa.feature.tempo(onset_envelope=onset,sr=sr,hop_length=hop)[0])
    rms=librosa.feature.rms(y=y,hop_length=hop)[0]
    times=librosa.frames_to_time(np.arange(len(rms)),sr=sr,hop_length=hop)
    chroma=librosa.feature.chroma_cqt(y=y,sr=sr,hop_length=hop)
    centroid=librosa.feature.spectral_centroid(y=y,sr=sr,hop_length=hop)[0]
    mid=rms[(times>dur*0.25)&(times<dur*0.75)].mean()
    end=rms[times>dur-5].mean()
    onset_rate=float((onset>np.percentile(onset,90)).sum()/(len(onset)*hop/sr))
    fig,axs=plt.subplots(3,1,figsize=(12,7),sharex=True)
    axs[0].plot(times,rms); axs[0].set_title(f'{path.stem}: RMS, tempo {tempo:.1f} BPM')
    axs[1].imshow(chroma,aspect='auto',origin='lower',extent=[0,dur,0,12]); axs[1].set_ylabel('chroma')
    axs[2].plot(times,onset); axs[2].set_title('onset strength'); axs[2].set_xlabel('seconds')
    fig.tight_layout()
    fig.savefig(root/f'{path.stem}-analysis.png',dpi=130)
    plt.close(fig)
    print(f'{path.stem}: {dur:.2f}s, tempo {tempo:.1f}, mean RMS {rms.mean():.4f}, end/mid {end/mid:.3f}, onset rate {onset_rate:.2f}/s, centroid {centroid.mean():.0f}Hz')
