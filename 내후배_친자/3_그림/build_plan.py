import json
G = ("Vertical 9:16, cinematic realistic Korean drama, shallow depth of field, natural skin texture, 480p. "
"One private Korean restaurant room (hanjeongsik) in the evening, warm tungsten light, one long wooden table with a banquet "
"(braised short ribs, jeon, japchae, seaweed soup, one large cake with a few lit candles, small liquor glasses, tea cups), "
"plain blank paper screen on the back wall, no windows. All people are adults. Every face and mouth is fully visible in every shot. "
"No text, no logos, no subtitles, no music, no voice-over: only room sounds and the quoted Korean lines, each spoken by the named person exactly as written, nothing else is said. "
"Nobody is hurt; chairs are pushed back and people sit down or stand, nothing is thrown. "
"SEATING (camera behind Seoyeon, looking at the far side): far side of the table, left to right: DOHYEON, MALJA in the middle, CHAERIN. SEOYEON sits alone on the near side, centered, her bag with a brown envelope (red string tied, blank, no writing) hangs on her chair. The sliding paper door is at the right end of the room beside Chaerin. "
"PEOPLE: SEOYEON, 48, black chin-length bob, sharp calm cat-eyes, ivory silk blouse, beige blazer, silver watch, speaks low and clear. "
"MALJA, 69, short brown perm, sharp eyes, deep purple lipstick, flower-print scarf, wine knit cardigan, gold necklace. "
"DOHYEON, 51, dark brown side-parted hair, droopy eyes, navy suit, white shirt, dark blue tie, black leather watch. "
"CHAERIN, 37, long light-brown wavy hair, big round eyes, pale pink ribbon blouse, pearl earrings. "
"MINSU, 52, neat black hair, silver-rimmed glasses, white shirt, gray vest and jacket, black briefcase. ")
# each clip: refs, dur, shots[(t0,t1,text)]
C=[]
def clip(n,sc,dur,refs,shots,note=""):
    C.append(dict(n=n,scene=sc,dur=dur,refs=refs,shots=shots,note=note))
ALL="SMDCR"  # S=Seoyeon M=Malja D=Dohyeon C=Chaerin, R=room
clip(1,1,12,"SMDCR",[
(0,3,"MEDIUM CLOSE-UP of MALJA at the center of the far side, camera at table height slightly left, slow push-in. She raises a small liquor glass and looks down her nose with a smirk. MALJA says slowly: \"혼자 늙어 가는 기분이 어떠냐, 서연아.\""),
(3,7,"MEDIUM SHOT from behind SEOYEON's shoulder (her black bob soft in the foreground), the trio on the far side in frame, static. Malja holds her glass high. MALJA: \"우리 도현이는 네 살배기 손주 재롱까지 보는데.\" Dohyeon on the left and Chaerin on the right glance at each other."),
(7,9.5,"TWO-SHOT of DOHYEON and CHAERIN from slightly below, they smirk and nod at each other, handheld subtle drift."),
(9.5,12,"CLOSE-UP of SEOYEON in three-quarter profile, hands folded on her lap, expression unchanged, one slow blink, camera static, shallow focus.")])
clip(2,1,12,"SDCR",[
(0,3,"MEDIUM CLOSE-UP of CHAERIN on the far right, camera from the front-left, she slides a plate of braised short ribs toward the camera with her fingertips, sweet smile. CHAERIN says sweetly: \"선배님, 오늘 코스가 1인당 이십만 원이에요.\""),
(3,5,"CLOSE-UP of SEOYEON profile looking down at the plate, motionless. Chaerin's voice finishes off-screen: CHAERIN: \"많이 드세요.\""),
(5,9,"MEDIUM SHOT of DOHYEON on the far left, camera from the front, slow push-in. He lifts his glass, leans back, smug. DOHYEON: \"어머니 칠순인데 이 정도는 해 드려야지. 공기업 과장 월급이 어디 가겠어요.\""),
(9,12,"EXTREME CLOSE-UP of SEOYEON's eyes and silver watch as her gaze stops on Dohyeon; at the end of the shot a faint smile appears only at the corner of her mouth. Slow push-in. No dialogue.")])
clip(3,1,12,"SDCR",[
(0,4,"CLOSE-UP of SEOYEON in three-quarter profile from the right side, camera static, she lifts her head slowly and speaks low and clearly. SEOYEON: \"이십 년 동안 제가 차려 드린 생신상은 한 상에 오만 원이었는데,\""),
(4,7,"MEDIUM SHOT from behind Seoyeon's shoulder, the trio's faces fading from smiles to stiffness. SEOYEON continues off-screen: \"오늘은 1인당 이십만 원이네요.\""),
(7,9.5,"CLOSE-UP of DOHYEON's face as his smile twitches and dies, slight push-in. SEOYEON off-screen: \"도현 씨, 많이 크셨어요.\""),
(9.5,12,"CLOSE-UP from behind and above of SEOYEON's hand lowering to the brown envelope in her bag by the chair, resting on it. No dialogue.")])
clip(4,1,12,"SMDR",[
(0,4,"MEDIUM CLOSE-UP of SEOYEON straight on from the front, calm, camera static. SEOYEON: \"어머님, 결과는 생신 지나고 따로 드리기로 했죠.\""),
(4,7,"CLOSE-UP of MALJA, her smirk slowly stiffening, glass still in her hand, camera drifting in. SEOYEON off-screen: \"오늘 이렇게 불러 주셨으니, 선물로 오늘 드릴게요.\""),
(7,9.5,"MEDIUM SHOT from behind Seoyeon's shoulder, Seoyeon rests her palm on the brown envelope; Malja, Dohyeon and Chaerin freeze. Slow push-in."),
(9.5,12,"CLOSE-UP of SEOYEON's face, low and firm. SEOYEON: \"3주 전에 어머님이 제 손에 쥐여 주신 거예요.\"")])
clip(5,1,12,"SMDR",[
(0,4,"CLOSE-UP of SEOYEON in profile, steady. SEOYEON: \"도현 씨가 아이 아빠가 맞는지, 아무도 모르게 알아봐 달라고요.\""),
(4,6,"EXTREME CLOSE-UP of MALJA's glass stopping in mid-air, her smile freezing, the glass trembles slightly. No dialogue."),
(6,8.5,"MEDIUM CLOSE-UP of DOHYEON turning to look at Malja, confused. DOHYEON: \"엄마? 무슨 소리야?\""),
(8.5,12,"CLOSE-UP of MALJA avoiding his eyes, voice thin and quick. MALJA: \"그, 그건 우리 둘이서만 하기로 했잖니…\" Camera slowly pushes in on her face.")])
clip(6,2,11,"SMR",[
(0,3,"MEDIUM SHOT from behind and above, SEOYEON lifts the brown envelope out of her bag and sets it down firmly in the middle of the table beside the cake, the red string taut. Camera tilts down to follow the envelope."),
(3,6,"CLOSE-UP of SEOYEON looking straight at Malja off-screen-right, steady. SEOYEON: \"제가 읽는 것보다, 전문가가 읽는 게 낫겠죠.\""),
(6,8,"WIDE SHOT of the whole room from the left end of the table, the sliding paper door at the right end slides open slowly, MINSU steps in with a black briefcase and stops at the right end of the table."),
(8,11,"MEDIUM SHOT of MINSU, calm and flat, camera static. MINSU: \"유전자 감정원 최민수입니다. 3주 전 맡기신 검체 결과입니다.\"")])
clip(7,2,11,"SMDR",[
(0,3,"MEDIUM SHOT from the right end of the table: SEOYEON unties the red string and hands the brown envelope to MINSU, who takes it with both hands. Camera follows the envelope across."),
(3,5.5,"CLOSE-UP of MINSU's hands drawing one white sheet (blank, only a red stamp visible at the bottom, no readable text) out of the envelope and laying it on the table next to the cake. Slow tilt down."),
(5.5,7,"WIDE SHOT of the room from behind Seoyeon: everyone is still, faces tense, the candles flicker. Total silence for one second."),
(7,11,"MEDIUM CLOSE-UP of MINSU, slow push-in, his tone flat and exact. MINSU: \"강도현 씨와 아이의 친자 확률, 영 퍼센트입니다. 친자가 아닙니다.\"")])
clip(8,3,14,"MDCR",[
(0,3,"CLOSE-UP of DOHYEON, his face turning white, he pushes his chair back and stands. Camera pulls back slightly. DOHYEON, voice cracking: \"뭐라고요? 지금 뭐라고…\""),
(3,6.5,"MEDIUM SHOT of CHAERIN jumping to her feet on the right side of the far side, pale, voice sharp and rising. CHAERIN: \"거짓말이에요! 서류 조작이에요, 오빠!\""),
(6.5,10,"MEDIUM SHOT of MINSU, expressionless, camera static. MINSU: \"머리카락 뿌리째 채취해서 두 번 대조했습니다.\""),
(10,14,"TWO-SHOT of MINSU and the white sheet on the table, MINSU continues: \"이의가 있으시면 재검사 가능합니다.\" Chaerin and Dohyeon are blurred behind him, staring.")])
clip(9,3,12,"DCR",[
(0,3,"CLOSE-UP of DOHYEON turning slowly toward Chaerin, his hands shaking. Camera pushes in. DOHYEON: \"네 빚 이천만 원, 내가 갚았어.\""),
(3,6,"MEDIUM SHOT of DOHYEON and CHAERIN face to face. DOHYEON: \"아이한테 들인 돈이 일억이 넘는데… 그게 남의 애였어?\""),
(6,8.5,"EXTREME CLOSE-UP of CHAERIN's face, the sweetness draining away, her eyes hardening, slight push-in. No dialogue."),
(8.5,12,"CLOSE-UP of CHAERIN, voice sharp and rising. CHAERIN: \"오빠가 맨날 눈치만 보고 무능하니까 외로워서 그랬잖아!\" Dohyeon recoils in the foreground, out of focus.")])
clip(10,3,12,"SMDR",[
(0,3,"CLOSE-UP of SEOYEON gently setting her tea cup down on the saucer, camera static, calm."),
(3,7,"MEDIUM CLOSE-UP of SEOYEON, low voice, slow push-in. SEOYEON: \"이십 년 제 눈치는 그렇게 잘 보시더니, 정작 자기 집 눈치는 못 보셨네요.\""),
(7,10,"MEDIUM SHOT of MALJA sinking back into her chair, her glass set down, gold necklace trembling. MALJA, voice cracked: \"설마 했다… 설마 했는데,\""),
(10,12,"CLOSE-UP of MALJA, eyes wide. MALJA: \"내 손주가…\" Behind her, Dohyeon covers his face with both hands, out of focus.")])
clip(11,4,13,"SMDR",[
(0,3,"MEDIUM SHOT from behind Seoyeon's shoulder, Chaerin takes her bag and walks to the sliding door at the right end of the room, stops, head lowered. Camera pans slowly right with her."),
(3,8,"CLOSE-UP of MALJA looking up at Seoyeon with reddened eyelids, hands pressed together, trembling voice. MALJA: \"서연아… 내가 눈이 멀었다. 네가 복덩이였는데. 한 번만 용서해 주라.\""),
(8,13,"MEDIUM SHOT of DOHYEON stumbling around the table toward Seoyeon's side, hands open, pleading. DOHYEON: \"서연아, 내가 미쳤었어. 다시 시작하자. 나 아직 공기업 과장이야. 너 하나는 먹여 살려.\"")])
clip(12,4,13,"SMD",[
(0,3,"MEDIUM SHOT of SEOYEON rising slowly from her chair, buttoning her beige blazer, looking down at Dohyeon and Malja. Camera tilts up with her."),
(3,8,"CLOSE-UP of SEOYEON, level and low, camera static. SEOYEON: \"이혼 서류에 도장 찍던 날, 어머님이 그러셨죠. 남자가 바람 한 번쯤은 누구나 한다고.\""),
(8,10.5,"OVER-SHOULDER from Seoyeon's side on MALJA's stunned face. SEOYEON off-screen: \"그 한 번이, 알고 보니 네 해나 이어졌네요.\""),
(10.5,13,"CLOSE-UP of SEOYEON, calm. SEOYEON: \"사람 귀한 줄 모르는 집엔 복이 오래 안 머물러요.\" Her hand moves into her blazer's inner pocket and stops.")])
clip(13,5,14,"SDM",[
(0,4,"CLOSE-UP of SEOYEON looking straight at Dohyeon, quiet. SEOYEON: \"공기업 과장 월급으로, 채린 씨 빚 이천만 원을 한 달 만에 갚았죠.\""),
(4,6.5,"CLOSE-UP of DOHYEON's smile freezing, eyes darting. SEOYEON off-screen: \"그 돈, 어디서 났는지 말해 볼까요?\""),
(6.5,9,"CLOSE-UP of SEOYEON's hand drawing a folded white paper (blank, only a red stamp at the bottom, no readable text) from the inner pocket and laying it in front of Dohyeon on the table. Slow tilt down."),
(9,14,"MEDIUM CLOSE-UP of SEOYEON, steady. SEOYEON: \"협력업체에서 받은 돈이죠. 3년 전엔 아이 아빠로 사는 사람이라 눈감았어요.\"")])
clip(14,5,15,"SDMR",[
(0,3.5,"CLOSE-UP of SEOYEON, cold and clear. SEOYEON: \"이젠 남이니까요. 오늘 아침에 접수했어요.\""),
(3.5,6,"CLOSE-UP of DOHYEON, voice cracking, staring at the paper. DOHYEON: \"너… 그걸 어떻게…\""),
(6,7.5,"WIDE SHOT of the room from behind Seoyeon, everyone motionless. Total silence for one second."),
(7.5,9,"CLOSE-UP on Dohyeon's black phone lying on the table, its screen lighting up and buzzing, no readable text, his trembling hand reaching to press the speaker."),
(9,15,"MEDIUM SHOT of Dohyeon holding the phone with a shaking hand, his face going white. From the phone's speaker comes a calm male voice (a company audit office employee, 40s, flat and official; he is never shown). VOICE FROM PHONE: \"강도현 과장님, 공기업 감사실입니다. 협력업체 리베이트 수수 건으로 내일 아침 아홉 시까지 출석하십시오. 형사 고발도 함께 진행됩니다.\"")])
clip(15,5,13,"SMDCR",[
(0,3,"MEDIUM SHOT of MALJA sinking into her chair, face drained. MALJA, voice cracked: \"도현아… 이게 무슨 소리냐…\""),
(3,6.5,"MEDIUM SHOT of CHAERIN by the sliding door turning around, voice sharp and rising. CHAERIN: \"월급이 끊기면 우리 애는 누가 키워요!\""),
(6.5,9.5,"CLOSE-UP of DOHYEON turning toward Chaerin, face white and shaking. DOHYEON: \"네 빚 갚다 이렇게 된 거야!\""),
(9.5,13,"MEDIUM CLOSE-UP of CHAERIN, jaw tight. CHAERIN: \"누가 갚으래요!\" Dohyeon and Chaerin glare at each other across the room while Seoyeon, small in the background, picks up her bag.")])
clip(16,5,14,"SMDR",[
(0,3.5,"WIDE SHOT from the left end of the room, SEOYEON walks along the near side of the table toward the sliding door at the right end, her bag on her shoulder, CHAERIN steps aside. Camera tracks sideways with her."),
(3.5,6,"MEDIUM SHOT of SEOYEON stopping at the door, her back then half-turned toward the camera, silence for one second."),
(6,10,"CLOSE-UP of SEOYEON turning to look back, a faint smile. SEOYEON: \"어머님, 생신 축하드려요. 그 복, 이제 두 번 다시 안 와요.\""),
(10,12,"MEDIUM SHOT of SEOYEON opening the door and leaving, MINSU bows slightly and follows her out. Camera holds on the empty doorway."),
(12,14,"STATIC WIDE SHOT of the table: the cake with its candles and two blank white papers remain, Dohyeon's phone buzzes again, Malja stares blankly at the candle flame, the flame flickers and goes out. The end.")])

total=sum(c['dur'] for c in C)
import os
out=os.path.dirname(os.path.abspath(__file__))
for c in C:
    lines=[]
    for t0,t1,txt in c['shots']:
        lines.append(f"{t0:g}-{t1:g}s: {txt}")
    c['prompt']=G+"\nSHOT LIST (cut on each timecode, hard cuts, no transitions):\n"+"\n".join(lines)
json.dump(C,open(out+'/clips.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
md=["# 클립 계획 v01 (세로 9:16, Wan 3.0 480p)",f"클립 {len(C)}개, 총 약 {total}초. 클립은 11~15초, 한 클립 안에서 2~4초마다 컷이 바뀝니다.",""]
for c in C:
    md.append(f"## 클립 {c['n']} · 장면 {c['scene']} · {c['dur']}초 · 참조 그림: {c['refs']}")
    for t0,t1,txt in c['shots']: md.append(f"- {t0:g}~{t1:g}초 · {txt}")
    md.append("")
open(out+'/클립계획_v01.md','w',encoding='utf-8').write("\n".join(md))
print(len(C),total, max(len(c['prompt']) for c in C))
