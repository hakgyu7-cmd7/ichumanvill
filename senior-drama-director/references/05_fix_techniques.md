# 고치는 법 A~G

모든 영상 구간은 **원래 클립 프롬프트를 가져와 바뀐 줄만 고친다.** 화풍 줄, Image reference 줄, Continuity 줄, Restrictions 줄은 plan.json의 원래 프롬프트에서 그대로 복사한다. 그래야 얼굴·옷·빛이 앞뒤 장면과 이어진다.

## 이어 만들기 프롬프트 틀

```text
STRICT RULE: Absolutely no music, only diegetic sounds.
(원래 클립의 화풍·빛 줄 그대로)
(원래 클립의 구도·렌즈 줄 그대로)
Image reference 1 (location 장소): ... 100% as in the reference.
Image reference 2 (character 인물): ... 100% as in the reference; (지금 상태: 짚이 묻음 등)
Continuity: (지금 상태 그대로)
In frame only: (나오는 사람·물건, 화면 위치)
Opening: (첫 순간) exactly as at the end of the reference video.
(인물) speaks aloud N times between a.as and b.bs and never again; (다른 인물) never speak in this clip.
(동기 한 줄: 무엇을 하려는지, 어떤 기분으로)
Pace: (느리게/빠르게, every shot opens in motion)
S1 0.0-1.4s · (샷 크기, 카메라 위치) · (동작); his voice 0.2-1.1s.
S2 1.4-2.2s · ...
All speech is in Korean. Only the words inside double quotation marks are ever spoken aloud.
Pronunciation: (필요할 때만, 기술 B)
S1 (0.2-1.1s) (인물), (말투): "대사"
Restrictions:
- No music of any kind ...
- No words but the quoted lines, each only inside its own window.
```

샷마다 초를 적고, 대사는 그 샷 안의 초 구간에만 둔다. 대사 끝과 컷 사이에는 0.2초 이상 여유를 둔다.

- **길이는 모델 기준에 맞춘다**(Wan 3.0 480p(`wan_3_0`) 기준 2~30초. 이어 만들기 최소 길이는 `models_explore`로 확인).
- **Opening 줄**은 잘라 올린 원본의 **마지막 프레임에 보이는 것**을 쓴다. 고칠 장면이 다른 샷으로 시작해야 하면(앞 컷은 핸들 클로즈업인데 고칠 것은 얼굴): `Opening: the handlebar close-up exactly as at the end of the reference video.` 다음 줄에 `S1 0.0-0.3s · the same close-up, then a hard cut.` `S2 0.3-… · (새 샷)`처럼 첫 0.3초만 이어 받고 바로 끊는다. 편집에서 이 0.3초는 잘라 낸다.
- 화면은 그대로 두고 연기만 바꾸고 싶으면, `models_explore`로 그 모델에 영상 편집 모드(`video_edit` 등)가 있는지 본다. 있으면 그 구간을 참고 영상으로 넣어 값을 받아 비교한다. 없거나 비싸면 이어 만들기.

## A · 대본이 시킨 대로 나온 곳

증상: 화면이 대본 문장과 똑같이 틀렸다(쪽문이 열림, 엉뚱한 사람이 길에 누움).
1. 그 장면을 만든 대본·세부 지시 문장을 찾아 보고서에 옮긴다.
2. 문장을 고친다: 열려야 할 것, 비어 있어야 할 곳을 정확히. 「가운데 큰 대문(붉은 문짝)이 안쪽으로 천천히 열린다. 옆 쪽문은 닫혀 있다.」
3. 그 장면 바로 앞 컷 경계까지 잘라 올리고 이어 만들기.
대본 파일에도 고친 문장을 반영해 다음 화에서 같은 실수를 막는다.

## B · 발음

증상: 「사극」이 「사격」, 「짚」이 「치킨」, 「부근」이 「부칸」으로 들림. 짧고 드문 낱말에서 자주 난다.
1. 받아쓰기로 실제로 어떻게 들리는지 확인.
2. 프롬프트에 발음 줄: `Pronunciation: 사극 is said sa-geuk, two clear syllables meaning a historical TV drama, never 사격 (sa-gyeok).`
3. 한 번 더 틀리면 낱말을 바꾼다(짚 → 지푸라기, 사극 → 드라마). 바꾼 말은 받는 대사에도 같이 바꾼다.
4. 화면은 괜찮고 소리만 틀렸으면: 그 대사만 들어간 짧은 구간을 다시 만들어 **소리만** 바꿔 넣는다(편집 목록 `audio` `mode: replace`). 입 모양이 크게 안 보이는 샷일 때 쓴다.

## C · 연기·말투

증상: 숨찬 장면이 평온함, 능청스러워야 할 대사가 딱딱함, 말하기 전 반응이 없음.
- 숨과 쉼을 대사 글자로: `"헉… 헉… 네, 네 이놈… 하… 하…"`, 그리고 `Heavy, ragged panting is heard all through the clip; it is breath, not words.`
- 말끝을 글자로 늘이기: `"아~ 안 돼요~ 이거 식으면 또 컴플레인 들어온다고요~"` + `drawn-out, wheedling and cheeky, stretching the vowels`
- 말하기 전 한 박자: 대사 샷 앞에 1초짜리 반응 샷(두리번거림, 침 삼키기)을 넣는다.

## D · 방향·위치

증상: 추격인데 마주 보고 달림, 앞길에 사람이 누워 있음.
1. 먼저 글로: 문장 하나에 위치 하나. `The scooter is always in front and the horse always behind it; both travel the same way, never toward each other. Nobody is lying on the road ahead.` 카메라 위치도 따로 한 줄.
2. 글로 두 번 안 되면 **첫 장면 그림**: 원하는 구도의 그림을 먼저 만든다(`generate_image`, 인물·장소 그림을 레퍼런스로, 글자 없음). 그림을 보여 주고 좋으면 그 그림을 `start_image`로 영상을 만든다(`mode: omni_reference`). 그림값 1~2크레딧이 영상 재시도보다 싸다.

## E · 화면 속 글자 (휴대폰 알림, 지도, 간판)

영상 모델은 글자를 잘 못 쓴다. 글자는 그림 모델로 만든다.
1. 깨진 장면의 정지 화면을 뽑아 올린다(`still` → `media_upload`).
2. 그림 모델(`gpt_image_2_6` 등)로 그 정지 화면에서 **화면만** 바꾼 그림을 만든다: 지어낸 앱 화면, 로고·상표 없음, 큰 한글 글자만. 같은 그림에서 글자만 바꿔 여러 장(별점 1점 → 새 주문 → 경로 이탈…).
3. 그림의 글자를 확인한다. 오타가 있으면 다시 만들지 말고 그림 편집으로 그 글자만 고친다.
4. 그 그림을 `start_image`로 3~4초 영상: `The phone screen shows exactly what it shows in the start image for the whole clip: every word stays perfectly still.` 소리 없음.
5. 편집 목록 `overlays`로 그 시간을 덮는다. **소리는 원본 그대로**(안내 음성이 그대로 들리게).
주의: 덮는 화면이 길면 장면이 멈춘 것처럼 보인다. 달리는 장면에서는 1초 안팎이나 구석 작은 창으로(06_pacing_edit.md).

## F · 편집으로 해결

생성하지 않고 편집만으로 되는 것은 편집으로 한다(0크레딧).
- **얼굴 창**: 목소리만 나오는 인물(전화 속 임금 등)의 얼굴 그림을 한 장 만들고, 그 대사 동안 `box: [0.68, 0.06, 0.27, 0.42], shape: "oval", fade: 0.3`로 띄운다.
- **순서 바꾸기·줄이기·빨리 감기**: 편집 목록 `timeline`에서 구간 순서와 `speed`(1.2~1.5)를 바꾼다.
- **같은 장면 다시 쓰기**: 한 번 만든 화면을 여러 곳에 잘라 쓴다.

## G · 장면 개편 (구간 전체가 지루할 때)

1. 06_pacing_edit.md의 1초 지도로 무엇이 늘어지는지 숫자로 보인다.
2. 익숙한 장르의 문법을 빌려 온다. 예) 추격 → 레이싱 게임 문법을 조선으로: 부스터 출발, 지붕 위에서 내려다보는 추격, 소달구지 사이 칼치기, 몸통 박치기, 드리프트, 바리케이드 점프, 「후방 차량이 사라졌습니다」.
3. 지금 컷 중 살릴 것과 새로 만들 장면(N1, N2…)을 표로, 장면마다 초·카메라·대사·크레딧. 음악이 들어가면 어디서 터지고 어디서 멈추는지.
4. 이 표를 **장면 개편 보고서**(보고서 JSON의 `table` + `items` + `shotmaps`)로 보여 주고 승인받는다.
5. 새 장면은 이어 만들기나 첫 장면 그림으로 만들고, 편집 목록으로 다시 엮는다.

## 다 하고 확인

- 정지 화면: 이음새에서 옷·소품·빛이 튀지 않는지, 덮은 화면이 제자리인지
- 받아쓰기: 대사가 빠지거나 겹치지 않는지, 고친 발음
- 길이 변화와 크레딧을 기록표에
