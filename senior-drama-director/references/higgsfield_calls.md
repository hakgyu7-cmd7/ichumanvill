# 힉스필드 MCP 호출 모음

도구 이름과 매개변수는 바뀔 수 있다. **처음 쓰는 모델은 반드시 `models_explore` `{"action": "get", "model_id": "..."}` (또는 `{"action": "list"}`)로 지금 MCP에서 받는 정확한 `model_id`, `mode`, `duration` 범위, `media role`을 확인한다.**

## 기본 고정 모델

| 용도 | 지정 모델 | 기본 설정 | 확인 사항 |
|---|---|---|---|
| **이미지 생성** (컨셉·캐릭터 시트·장소·소품·첫 장면·글자 화면) | **GPT Image 2.6** (`gpt_image_2_6`) | 기본 `"aspect_ratio": "9:16"` (0단계에서 16:9 선택 시 16:9) | 빠른 시안은 Flare, 얼굴·한글 글자 일관성이 중요하면 Sunburst 옵션 여부 확인 (`models_explore`) |
| **영상 생성** (초안 클립·이어 만들기·첫 장면 시작) | **Wan 3.0** (`wan_3_0`) | **`resolution: "480p"`**, `generate_audio: true` | 실제 MCP `model_id`(`wan_3_0` / `wan3_0` 등), 지원 `mode`, `duration`(2~30초) 확인 (`models_explore`) |

- **Wan 3.0 콘텐츠 필터 주의**: Wan 3.0은 폭력(뺨 때리기·몸싸움)·욕설·유혈·선정적 표현 필터가 엄격하다. 갈등 장면은 폭행이나 욕설 대신 **봉투·반찬통 밀어내기, 차가운 표정, 단호한 어조, 서류·증거 제시**로 프롬프트를 작성한다.

## 값 먼저

- 영상: `estimate_video_cost` (보낼 요청과 같은 params)
- 그림: `estimate_image_cost`
- 받은 값을 보여 주고 "응"을 받은 뒤 보낸다. 시간 초과로 결과를 모를 때는 다시 보내지 말고 job id로 확인한다.

## 내 파일 올리기 (잘라 낸 영상, 정지 화면, 얼굴 사진)

1. `media_upload` `{"filename": "cut_09_0-8.75.mp4"}` → `upload_url`, `media_id`
2. `curl -f -X PUT -H 'Content-Type: video/mp4' --upload-file cut_09_0-8.75.mp4 '<upload_url>'`
3. `media_confirm` `{"type": "video", "media_id": "<media_id>"}`

이후 `medias[].value`에 이 media_id를 쓴다. 이미 만든 결과는 job id를 그대로 써도 된다.

## 이어 만들기 (원본 끝에서 앞으로 N초 · Wan 3.0 480p)

```json
{"model": "wan_3_0", "mode": "video_extension", "extension_mode": "forward",
 "duration": 7, "aspect_ratio": "9:16", "resolution": "480p",
 "generate_audio": true,
 "medias": [
  {"value": "<잘라 올린 앞부분 media_id>", "role": "video_references"},
  {"value": "<장소 그림 job id>", "role": "image_references"},
  {"value": "<인물 시트 job id>", "role": "image_references"}
 ],
 "prompt": "(05_fix_techniques.md의 틀)"}
```

- `aspect_ratio`는 0단계에서 정한 비율(기본 `"9:16"`, 가로 선택 시 `"16:9"`)로 맞춘다.
- `duration`은 Wan 3.0 기준 2~30초(실제 MCP의 `video_extension` 지원 여부·최소 초·정확한 `model_id`/`mode`/`role`은 호출 전 `models_explore`로 확인한다. 만약 Wan 3.0에 `video_extension` 모드가 없으면, 앞부분 마지막 프레임을 `still`로 뽑아 `start_image`로 넣고 `image_references`에 인물·장소 시트를 함께 넣어 이어 만든다).
- 값은 잘라 올린 앞부분 media_id까지 넣은 요청으로 받는다(참고 영상이 값에 들어갈 수 있다). 올리기는 무료라 승인 전에 해도 된다.
- 결과 영상에는 **새로 만든 초만** 들어 있다. 편집 목록에서 「원본 0~8.75초 + 새 7초」로 붙인다.
- Image reference 순서는 프롬프트의 「Image reference 1, 2…」 줄 순서와 같게.
- 여러 구간은 `generate_video_batch`로 한 번에.

## 첫 장면 그림에서 시작 (Wan 3.0 480p)

```json
{"model": "wan_3_0", "mode": "image_to_video", "duration": 6, "aspect_ratio": "9:16",
 "resolution": "480p", "generate_audio": true,
 "medias": [
  {"value": "<첫 장면 그림 job id>", "role": "start_image"},
  {"value": "<인물 시트 job id>", "role": "image_references"}
 ],
 "prompt": "The start image is the first frame. ..."}
```

- `mode` 이름(`image_to_video`, `reference_to_video`, `omni_reference` 등)과 `role`은 첫 호출 전 `models_explore`로 확인해 맞춘다.
- 글자 화면(전세 계약서·유언장·입금확인서·휴대폰 문자) 덮기용 짧은 영상은 `duration: 3~4`, `generate_audio: false`, medias는 `start_image` 하나.

## 그림 (캐릭터 시트, 장소, 소품, 첫 장면, 글자 화면, 얼굴 · GPT Image 2.6)

`generate_image` `{"model": "gpt_image_2_6", "prompt": "...", "medias": [{"value": "<참고 그림>", "role": "<models_explore로 확인>"}], "aspect_ratio": "9:16"}`
- 모든 이미지 생성은 **GPT Image 2.6 (`gpt_image_2_6`)**을 사용한다(`aspect_ratio`는 0단계에서 정한 비율 적용, 기본 `"9:16"`).
- 글자가 들어가는 그림(전세 계약서, 공증 유언장, 통장 내역, 휴대폰 문자 화면 등)은 반드시 그림 모델(`gpt_image_2_6`)로 만든다(영상 모델은 한글 글자를 뭉갠다).
- 같은 그림에서 글자만 바꿀 때는 앞서 만든 그림을 참고로 넣고 「글자만 바꾸고 나머지는 그대로」.
- 여러 장은 `generate_image_batch`.
- 컨셉 보고서용 첫 장면 그림(컨셉마다 한 장)도 `gpt_image_2_6`으로. 참고 그림 없이 `prompt`만. 값은 `estimate_image_cost`로 먼저(01_research.md 「컨셉 그림」).

## 결과 받기

`jobs_wait` 또는 `show_generations`로 job 결과 URL을 받아 내려받는다.
- 클로드 코드: `curl -L -o 5_수정/새구간/N1.mp4 '<result_url>'`
- 샌드박스: 같은 curl을 `sandbox_exec`에서.

## 업스케일

`upscale_video` `{"provider": "bytedance", "video_id": "<media_id 또는 job id>", "width": 480, "height": 854, "resolution": "1080p", "preset": "aigc", "fps": 24}`
(실제 `drama_tools.py probe` 결과의 `width`/`height`를 그대로 넣는다. 세로 9:16이면 480×854, 가로 16:9이면 854×480.)

## 샌드박스에 도구 놓기 (클로드 앱)

클로드 앱에는 내 컴퓨터 셸이 없으니 힉스필드 `sandbox_exec`에서 돌린다. 처음 한 번:

1. 이 스킬의 `scripts/drama_tools.py`와 `assets/report.css` 내용을 읽는다.
2. `sandbox_exec`로 써 둔다(내용이 길면 두 번에 나눠서).
   ```bash
   mkdir -p ~/drama/tools/scripts ~/drama/tools/assets
   cat > ~/drama/tools/scripts/drama_tools.py <<'PY'
   (drama_tools.py 내용)
   PY
   cat > ~/drama/tools/assets/report.css <<'CSS'
   (report.css 내용)
   CSS
   python3 ~/drama/tools/scripts/drama_tools.py --help
   ```
3. 이후 `python3 ~/drama/tools/scripts/drama_tools.py <명령>`.
4. 결과 그림을 직접 볼 때는 `sandbox_exec`의 `image_paths`로(합쳐서 512KB 이하, `--width 160` 정도로 작게).
5. 보고서 HTML과 새 초안은 `media_upload`로 내보내 사용자에게 링크로 보여 주거나, 보고서는 HTML 내용을 아티팩트로 띄운다.

샌드박스에서 `sandbox_created: true`가 나오면 새로 만들어진 것이라 파일이 없다. 도구를 다시 쓰고, 영상은 job 결과 URL에서 다시 받는다.

## /short-drama 실행 폴더

/short-drama는 같은 샌드박스의 `~/short-drama/<slug>/`에서 일한다. 초안이 나오면 `plan.json`(클립별 프롬프트·초·job id)과 클립 파일을 작업 폴더로 복사한다. /short-drama가 도는 동안에는 이 폴더를 건드리지 않는다.

대본이 3분보다 길면 /short-drama가 앞에서부터 이어서 만들며 덩어리마다 폴더를 새로 만든다(`ls ~/short-drama/`). 마지막 덩어리가 끝난 뒤 폴더마다 `plan.json`과 `episode.mp4`를 순서대로 옮기고 `drama_tools.py join`으로 한 편으로 붙인다(03_first_draft.md 5-1).
