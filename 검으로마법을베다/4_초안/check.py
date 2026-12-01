import sys,subprocess,os,json
from faster_whisper import WhisperModel
S=sys.argv[1]; files=sys.argv[2:]
m=WhisperModel("small",device="cpu",compute_type="int8")
for f in files:
    n=os.path.basename(f)[:-4]
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
    k=max(1,int(d//2))
    subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-vf',f'fps=1/2,scale=320:-1,tile=3x{(k+2)//3}',
                    '-frames:v','1',f'{S}/fr/{n}.jpg'])
    import numpy as np
    raw=subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'])
    a=np.frombuffer(raw,np.int16).astype(np.float32)/32768
    segs,_=m.transcribe(a,language='ko',vad_filter=True)
    print(n, ' | '.join(f"{s.start:.1f}:{s.text.strip()}" for s in segs),flush=True)
