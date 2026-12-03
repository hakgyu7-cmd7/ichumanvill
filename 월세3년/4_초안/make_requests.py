import json
REF=["d2f7a8b1-1330-4d36-bb9d-a621ea4a49a7","61da3ddc-6878-4d4b-bf61-21288ecf0a48","6ff85c9c-f7cf-4234-bf78-bf559f780a90","bea2e58d-1a89-4ef1-ab15-6c6972208733","949a1573-17f0-4032-88fa-08b2d5f1bf44","ce067f7c-71e6-4912-ae3f-55b6554d7035","5a9b3a04-e1bf-4b44-b7cf-bd60f7feb887"]
HEAD="""Vertical 9:16 photorealistic cinematic Korean family drama. Evening, warm yellow pendant light, modern Korean apartment, wooden four-seat dining table with galbi-jjim, japchae, side dishes, four rice bowls, a small plain white cake in the centre and a small white flower bouquet beside the father's rice bowl (Image 5 is the room and table).
Image 1: Han Young-soon, 63-year-old Korean mother, short grey-tinged perm, beige cardigan, white blouse, pearl earrings. Seated on the LEFT side of the table, nearest the camera.
Image 2: Park Gi-cheol, 65-year-old Korean father, short salt-and-pepper hair, navy knit vest, light blue shirt. Seated on the LEFT side beside her, farther from camera.
Image 3: Park Jun-ho, 34-year-old Korean son, short black hair, round face, plain grey sweatshirt. Seated on the RIGHT side, nearest the camera.
Image 4: Lee Su-jin, 32-year-old Korean daughter-in-law, black hair tied low, light pink knit. Seated on the RIGHT side beside him.
Image 6 is the black car key (no logo). Image 7 is the sky-blue passbook (plain cover, no writing).
Voices: Young-soon a low soft woman's voice in her 60s, slow and clear. Gi-cheol a deep firm man's voice in his 60s, short words. Jun-ho a light quick man's voice in his 30s. Su-jin a clear calm woman's voice in her early 30s.
Everyone speaks Korean. Only the lines in double quotes are spoken aloud, exactly as written, each once, by the named person, lips in sync. No other speech, no narration, no music, only quiet room sound. Same four people, same clothes, same seats in every shot. Faces and mouths always visible. No crying, at most slightly reddened eyes. No text, subtitles, captions, logos or writing anywhere; the phone screen is off.
"""
C=[
(12,"""0-4s: medium shot across the table. Jun-ho stops reaching for the galbi-jjim, holds up his phone with its dark back toward the camera and waves it toward his mother. Jun-ho: "엄마, 이번 달 우리 집 월세 칠십만 원, 아직 안 들어왔던데?"
4-6s: Gi-cheol freezes holding his spoon. Young-soon slowly lays her chopsticks down.
6-12s: close-up of Young-soon, a small tight smile. Young-soon: "준호야. 아버지 퇴직하신 날인데, 그 얘기부터니?\""""),
(13,"""0-3s: Jun-ho smiles, lays his phone face down on the table, takes the black car key out of his trouser pocket and drops it beside his rice bowl with a small clack.
3-5s: Gi-cheol glances at the key. Gi-cheol: "웬 차 키냐?"
5-9s: Jun-ho quickly puts the key back into his trouser pocket, smiling awkwardly. Jun-ho: "아, 회사 차예요… 회사 차."
9-11s: Young-soon silently glances at her son's trouser pocket.
11-14s: Su-jin, seated, grips the sky-blue passbook on her lap with both hands. Young-soon takes one quiet breath."""),
(15,"""0-6s: Young-soon looks at the young couple, calm. Young-soon: "삼 년 동안 매달 칠십만 원. 다 합치니까 이천오백이 넘더라."
6-8s: Jun-ho's smile stiffens. Jun-ho: "갑자기 왜 그러세요."
8-12s: Gi-cheol puts his spoon down, firm. Gi-cheol: "나 이제 월급 없다. 다음 달부터 월세는 너희가 내라."
12-16s: Jun-ho glances at Su-jin, then at his father. Jun-ho: "아버지, 갑자기 칠십만 원이 빠지면… 저희도 계획이 있는데요.\""""),
(15,"""0-3s: Young-soon looks at her husband with wavering eyes. Young-soon: "여보… 한두 달만 더 내줄까요?"
3-7s: Gi-cheol shakes his head firmly. Gi-cheol: "언제까지 부모가 내 줘. 자기 생활은 자기들이 해야지."
7-10s: Jun-ho, a little whiny. Jun-ho: "엄마가 자리 잡을 때까지라고 하셨잖아요."
10-14s: Young-soon gives a bitter small smile. Young-soon: "그래, 그랬지. 엄마는 그 말 지키느라 새 옷 한 벌 안 샀어."
14-16s: silence. Young-soon fiddles with her spoon. Jun-ho, relieved, picks up galbi-jjim again."""),
(15,"""0-3s: Su-jin, holding the sky-blue passbook in both hands, quietly pushes her chair back and stands up. One second of silence. The other three look up at her. She stays standing for the rest of the clip.
3-7s: Su-jin, steady. Su-jin: "어머님, 더 내 주지 마세요. 진작 끊으셨어야 했어요."
7-12s: Su-jin. Su-jin: "일 년 전에 그만 받자고 했어요. 준호 씨가… 부모님이 괜찮다시는데 왜 거절하냐고요."
12-16s: close-up of Young-soon, eyes widening, slowly turning to look at her son. Young-soon: "처음 듣는 얘기구나.\""""),
(20,"""Su-jin is standing at her place on the right side the whole clip.
0-2s: Su-jin reaches forward and lays the sky-blue passbook on the table in front of the cake.
2-8s: Su-jin. Su-jin: "준호 씨가 맡은 통장, 어제 처음 열어 봤어요. 이천오백은 있어야 하는데… 사백만 원뿐이에요."
8-10s: Jun-ho's face goes stiff; he presses his right hand on his trouser pocket.
10-13s: Young-soon, quiet. Young-soon: "준호야. 주머니에 있는 거, 꺼내 볼래?"
13-15s: one second of silence, then Jun-ho slowly takes out the black car key and lays it next to the passbook.
15-19s: Jun-ho, head lowered, small voice. Jun-ho: "회사 차 아니에요. 이 년 반 전에 뽑았어요. 할부가… 한 달에 육십팔만 원이에요."
19-21s: Su-jin draws a small sharp breath. Su-jin: "회사 차라면서요…\""""),
(18,"""Su-jin is standing at her place on the right side the whole clip. The black key and the sky-blue passbook lie on the table.
0-2s: Gi-cheol exhales long and turns his head away. Young-soon looks from the key to the passbook.
2-7s: Young-soon, calm. Young-soon: "준호야. 엄마가 보낸 칠십만 원이, 네 집 월세였니, 네 차 할부였니?"
7-9s: Jun-ho, head down. Jun-ho: "죄송해요."
9-15s: close-up of Young-soon, low and distinct, never raising her voice. Young-soon: "부모 돈은 건너가라고 놓아 주는 징검다리야. 그 위에 주저앉아 살라고 놓는 게 아니다."
15-16s: she looks at her son a moment, then turns her face toward Su-jin.
16-19s: Young-soon. Young-soon: "일 년 전 네 아내 말이, 이 집에서 제일 어른스러웠다.\""""),
(13,"""0-3s: Young-soon stands up, walks around the table to Su-jin, who is standing, and holds both of her hands. Young-soon's eyes are slightly reddened, lips pressed together, no tears.
3-8s: Young-soon. Young-soon: "고맙다, 수진아. 네가 아니었으면, 나는 또 한두 달만 하고 보냈을 거다."
8-10s: Young-soon lets go, picks up the sky-blue passbook and the black car key from the table and places both in Su-jin's palms.
10-13s: Young-soon. Young-soon: "이제 통장도, 이 키도 네가 쥐어라. 할부 다 갚을 때까지."
13-14s: Su-jin holds them in both hands and bows her head slightly. Su-jin: "네, 어머님.\""""),
(13,"""Su-jin stands on the right side holding the passbook and key. Young-soon is standing beside her at first.
0-2s: Jun-ho, head lowered, seated. Jun-ho: "다음 달부터 제가 낼게요."
2-4s: Gi-cheol picks his spoon back up. Gi-cheol: "다음 달 말고. 이번 달부터."
4-6s: one second of silence. Young-soon walks back and sits down in her seat beside her husband, then slowly pushes the white cake plate toward him with a faint smile.
6-11s: Young-soon, softly, only for her husband to hear. Young-soon: "여보, 그건 월세가 아니었어요. 아들 철드는 걸 삼 년 미룬 값이었네요."
11-13s: Gi-cheol, without a word, pats the back of her hand once. Hold on the two of them."""),
]
reqs=[]
for i,(d,body) in enumerate(C,1):
    reqs.append({"index":i,"params":{"model":"wan3_0","duration":d,"resolution":"480p","aspect_ratio":"9:16","generate_audio":True,"count":1,
      "medias":[{"value":v,"role":"image_references"} for v in REF],"prompt":HEAD+"\nClip "+str(i)+", "+str(d)+" seconds:\n"+body}})
json.dump({"requests":reqs},open("clips_requests.json","w"),ensure_ascii=False,indent=1)
print(sum(d for d,_ in C), max(len(r["params"]["prompt"]) for r in reqs))
