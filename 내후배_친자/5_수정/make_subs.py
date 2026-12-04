import json,re
W=json.load(open('w3.json'))
S=[
["혼자 늙어 가는 기분이 어떠냐, 서연아?","우리 도현이는 네 살배기 손주 재롱까지 보는데."],
["선배님, 오늘 코스가 1인당 이십만 원이에요.","많이 드세요."],
["어머니 칠순인데 이 정도는 해 드려야지.","공기업 과장 월급이 어디 가겠어요."],
["이십 년 동안 제가 차려 드린 생신상은 한 상에 오만 원이었는데,","오늘은 1인당 이십만 원이네요."],
["도현 씨, 어머님 결과는 생신 지나고 따로 드리기로 했죠.","오늘 이렇게 불러 주셨으니, 선물로 오늘 드릴게요."],
["어머님이 제 손에 쥐여 주신 거예요.","도현 씨가 아이 아빠가 맞는지, 아무도 모르게 알아봐 달라고요."],
["엄마? 무슨 소리야?","그, 그건 우리 둘이서만 하기로 했잖니…"],
["제가 읽는 것보다, 전문가가 읽는 게 낫겠죠."],
["유전자 감정원 최민수입니다.","3주 전 맡기신 검체 결과입니다."],
["강도현 씨와 아이의 친자 확률, 영 퍼센트입니다.","친자가 아닙니다."],
["뭐라고요? 지금 뭐라고…","거짓말이에요! 서류 조작이에요, 오빠!"],
["머리카락 뿌리째 채취해서 두 번 대조했습니다.","이의가 있으시면 재검사 가능합니다."],
["네 빚 이천만 원, 내가 갚았어.","아이한테 들인 돈이 일억이 넘는데…","오빠가 맨날 눈치만 보고 무능하니까 외로워서 그랬잖아!"],
["이십 년 제 눈치는 그렇게 잘 보시더니, 정작 자기 집 눈치는 못 보셨네요.","설마 했다… 설마 했는데, 내 손주가…"],
["내가 눈이 멀었다. 네가 복덩이였는데.","한 번만 용서해 주라.","서연아, 내가 미쳤었어. 다시 시작하자."],
["나 아직 공기업 과장이야.","너 하나는 먹여 살려."],
["이혼 서류에 도장 찍던 날, 어머님이 그러셨죠.","남자가 바람 한 번쯤은 누구나 한다고.","그 한 번이, 알고 보니 네 해나 이어졌네요."],
["사람 귀한 줄 모르는 집엔 복이 오래 안 머물러요."],
["공기업 과장 월급으로, 채린 씨 빚 이천만 원을 한 달 만에 갚았죠.","그 돈, 어디서 났는지 말해 볼까요?"],
["협력업체에서 받은 돈이죠.","3년 전엔 아이 아빠로 사는 사람이라 눈감았어요."],
["이젠 남이니까요. 오늘 아침에 접수했어요."],
["너… 그걸 어떻게…"],
["강도현 과장님, 공기업 감사실입니다.","협력업체 리베이트 수수 건으로 내일 아침 아홉 시까지 출석하십시오.","형사 고발도 함께 진행…"],
["도현아… 이게 무슨 소리냐…","월급이 끊기면 우리 애는 누가 키워요!"],
["네 빚 갚다 이렇게 된 거야!"],
["누가 갚으래요!"],
["어머님, 생신 축하드려요.","그 복, 이제 두 번 다시 안 와요."],
]
assert len(S)==len(W),(len(S),len(W))
def greedy(t,n):
    ws=t.split(' ');L=[];c=''
    for w in ws:
        if c and len(c)+1+len(w)>n: L.append(c);c=w
        else: c=(c+' '+w) if c else w
    L.append(c);return L
def pieces(t):
    import math
    k=math.ceil(len(t)/26);P=greedy(t,math.ceil(len(t)/k)+3)
    out=[]
    for p in P:
        if len(p)<=13: out.append([p]);continue
        best=None
        ws=p.split(' ')
        for i in range(1,len(ws)):
            a=' '.join(ws[:i]);b=' '.join(ws[i:])
            sc=abs(len(a)-len(b))
            if best is None or sc<best[0]: best=(sc,[a,b])
        out.append(best[1] if best else [p])
    return out
def ts(x):
    h=int(x//3600);m=int(x%3600//60);s=x%60
    return f"{h}:{m:02d}:{s:05.2f}"
ev=[]
for seg,sents in zip(W,S):
    a=seg['w'][0][1]; b=seg['w'][-1][2]
    a=max(a-0.1,0)
    tot=sum(len(re.sub(r'\s','',s)) for s in sents)
    t=a
    for s in sents:
        d=(b-a)*len(re.sub(r'\s','',s))/tot
        chunks=pieces(s)
        wt=[len(c) for c in [''.join(x) for x in chunks]]
        tt=t
        for ch,wv in zip(chunks,wt):
            dd=d*wv/sum(wt)
            ev.append((tt,tt+dd+0.15,'\\N'.join(ch)))
            tt+=dd
        t+=d
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Default,WenQuanYi Zen Hei,96,&H00FFFFFF,&H000000FF,&H00000000,&H80000000,-1,0,0,0,100,100,0,0,1,7,2,2,50,50,540,1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
# avoid overlap
out=[]
for i,(s,e,t) in enumerate(ev):
    if i+1<len(ev): e=min(e,ev[i+1][0]-0.02)
    out.append(f"Dialogue: 0,{ts(s)},{ts(e)},Default,,0,0,0,,{t}")
open('sub.ass','w').write(hdr+'\n'.join(out)+'\n')
print(len(out));print('\n'.join(out[:6]))
