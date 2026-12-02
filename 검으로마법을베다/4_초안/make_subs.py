# subs.json + 손으로 고친 시각 → 화별·1편 SRT와 ASS, 자막 입힌 영상
import json,subprocess,sys
S={int(k):v for k,v in json.load(open('subs.json')).items()}
FIX={  # 받아쓰기로 다시 확인한 시각 (초, 클립 안 기준)
18:[[0.3,3.0,'30일이다. 잊지 마라.'],[7.1,11.0,'오늘 밤 기숙사에서 보자, 마력 0.']],
21:[[0.3,2.8,'짐 싸는 거 도와주러 왔다.'],[2.9,5.8,'어차피 30일 뒤면 나갈 거잖아.'],[6.0,8.4,'네 지팡이부터 고치는 게 어떠냐.'],[8.6,11.5,'이 자식이! 가둬!']],
22:[[3.1,6.9,'레온! 결계 안은 숨이 막혀! 당장 풀어!'],[8.0,10.5,'마력 0이 결계를 어떻게 깨겠어.'],[10.7,12.6,'밤새 거기 있어라.']],
24:[[0.3,3.2,'결계를… 목검으로?'],[3.4,6.0,'짐은 네가 다시 들여놔라.']],
29:[[0.5,4.8,'좋아. 대련제 전에 퇴교 심사부터 받게 해 주지.'],[4.9,6.4,'내일 아침이다.'],[8.1,11.8,'퇴교 심사는 떨어지면 그 자리에서 쫓겨나!'],[12.2,14.8,'그럼 떨어지지 않으면 되겠군.']],
35:[[5.0,8.6,'내 지팡이… 또…!'],[9.4,12.0,'퇴교 심사, 통과.']],
36:[[4.7,7.8,'카엘! 통과야!'],[8.5,12.8,'골렘을 반으로라. 마력도 없이.']],
9:[[2.0,6.4,'카엘! 지난달에도 레온한테 당하고|한 번도 맞선 적 없잖아. 그냥 항복해!'],[6.5,10.0,'한 번도… 맞선 적이 없다고.'],[10.6,13.9,'이 몸의 주인은 참 많이도 참았군.']],
20:[[0.3,3.6,'1년 내내. 넌 한 번도 화를 안 냈어.'],[3.7,6.5,'그냥 웃으면서 주워 담았지.'],[7.4,11.5,'바보 같은 놈. 이 몸으로 1년이나 참았군.'],[12.3,14.9,'카엘… 너 오늘 좀 이상해.']],
}
for k,v in FIX.items(): S[k]['subs']=v
def wrap(t):
    if '|' in t: return t.split('|')
    if len(t)<=22: return [t]
    sp=[i for i,c in enumerate(t) if c==' ']
    i=min(sp,key=lambda x:abs(x-len(t)/2)) if sp else len(t)//2
    return [t[:i].strip(),t[i:].strip()]
def ts(x,ass=False):
    x=max(0,x); h=int(x//3600); m=int(x%3600//60); s=x%60
    return f"{h}:{m:02d}:{s:05.2f}" if ass else f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s%1)*1000))%1000:03d}"
EP={'1화':range(1,17),'2화':range(17,28),'3화':range(28,38),'1편':range(1,38)}
HEAD="""[Script Info]
ScriptType: v4.00+
PlayResX: 854
PlayResY: 480
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,NanumSquare,28,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,2.6,1.2,2,30,30,26,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
for name,rng in EP.items():
    off=0; srt=[]; ass=[]
    for i in rng:
        for a,b,t in S[i]['subs']:
            L=wrap(t)
            srt.append(f"{len(srt)+1}\n{ts(off+a)} --> {ts(off+b)}\n"+"\n".join(L)+"\n")
            ass.append(f"Dialogue: 0,{ts(off+a,1)},{ts(off+b,1)},Default,,0,0,0,,"+r"\N".join(L))
        off+=S[i]['dur']
    open(f'검으로마법을베다_{name}_자막_v01.srt','w').write("\n".join(srt))
    open(f'{name}.ass','w').write(HEAD+"\n".join(ass)+"\n")
    print(name,len(srt),'lines',round(off,1))
