# 대본 대사를 클립 음성 시각에 맞춰 SRT/ASS 자막을 만든다
import json,re,subprocess,difflib,numpy as np
from faster_whisper import WhisperModel
C=json.load(open('plan.json'))
m=WhisperModel("small",device="cpu",compute_type="int8")
H=lambda s:re.sub(r'[^가-힣0-9]','',s)
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
out={}
for c in C:
    i=c['index']; f=f'norm/c{i:02d}.mp4'
    lines=re.findall(r'"([^"]+)"',c['prompt'])
    d=dur(f)
    if not lines: out[i]={'dur':d,'subs':[]}; continue
    raw=subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'])
    a=np.frombuffer(raw,np.int16).astype(np.float32)/32768
    segs,_=m.transcribe(a,language='ko',vad_filter=True,word_timestamps=True,initial_prompt=' '.join(lines))
    chars=[];times=[]
    for s in segs:
        for w in s.words:
            t=H(w.word)
            for k,ch in enumerate(t):
                chars.append(ch); times.append(w.start+(w.end-w.start)*k/max(1,len(t)))
    ws=''.join(chars)
    # 대본 전체 글자열과 받아쓴 글자열을 맞춰 각 대사의 시작·끝을 찾는다
    script=''; owner=[]
    for n,l in enumerate(lines):
        h=H(l); script+=h; owner+= [n]*len(h)
    sm=difflib.SequenceMatcher(None,script,ws,autojunk=False)
    hit={}
    for b in sm.get_matching_blocks():
        for k in range(b.size): hit.setdefault(owner[b.a+k],[]).append(times[b.b+k])
    res=[]
    for n,l in enumerate(lines):
        if n in hit and len(hit[n])>=2: res.append([min(hit[n]),max(hit[n])+0.45,l])
        else: res.append([None,None,l])
    # 못 찾은 대사는 앞뒤 사이에 고르게
    for n,r in enumerate(res):
        if r[0] is None:
            prev=res[n-1][1] if n>0 and res[n-1][1] else 0.2
            nxt=next((x[0] for x in res[n+1:] if x[0]),d-0.3)
            r[0]=prev+0.05; r[1]=max(r[0]+1.2,nxt-0.1)
    for n,r in enumerate(res):
        r[1]=max(r[1],r[0]+0.9+0.08*len(H(r[2])))  # 읽을 시간 확보
        if n+1<len(res): r[1]=min(r[1],res[n+1][0]-0.05)
        r[1]=min(r[1],d-0.05)
    out[i]={'dur':d,'subs':res,'heard':ws}
    print(i,[(round(r[0],1),round(r[1],1),r[2]) for r in res],flush=True)
json.dump(out,open('subs.json','w'),ensure_ascii=False,indent=1)
