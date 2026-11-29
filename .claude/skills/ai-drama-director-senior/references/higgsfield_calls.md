# 힉스필드 MCP 호출 모음

도구 이름과 매개변수는 바뀔 수 있다. 처음 쓰는 모델은 `models_explore` `{"action": "get", "model_id": "..."}`로 지금 받는 값과 media role을 확인한다. 아래는 실제로 돌아간 형태다.

## 값 먼저

- 영상: `estimate_video_cost` (보낼 요청과 같은 params)
- 그림: `estimate_image_cost`
- 받은 값을 보여 주고 "응"을 받은 뒤 보낸다. 시간 초과로 결과를 모를 때는 다시 보내지 말고 job id로 확인한다.

## 내 파일 올리기 (잘라 낸 영상, 정지 화면, 얼굴 사진)

1. `media_upload` `{"filename": "cut_09_0-8.75.mp4"}` → `upload_url`, `media_id`
2. `curl -f -X PUT -H 'Content-Type: video/mp4' --upload-file cut_09_0-8.75.mp4 '<upload_url>'`
3. `media_confirm` `{"type": "video", "media_id": "<media_id>"}`

이후 `medias[].value`에 이 media_id를 쓴다. 이미 만든 결과는 job id를 그대로 써도 된다.

## 이어 만들기 (원본 끝에서 앞으로 N초)

```json
{"model": "seedance_2_5", "mode": "video_extension", "extension_mode": "forward",
 "duration": 7, "aspect_ratio": "16:9", "resolution": "480p", "draft": true,
 "generate_audio": true, "bitrate_mode": "high",
 "medias": [
  {"value": "<잘라 올린 앞부분 media_id>", "role": "video_references"},
  {"value": "<장소 그림 job id>", "role": "image_references"},
  {"value": "<인물 시트 job id>", "role": "image_references"}
 ],
 "prompt": "(05_fix_techniques.md의 틀)"}
```

- `duration`은 4~30초(seedance_2_5). 다른 모델은 `models_explore`로 확인.
- 값은 잘라 올린 앞부분 media_id까지 넣은 요청으로 받는다(참고 영상이 값에 들어갈 수 있다). 올리기는 무료라 승인 전에 해도 된다.
- 결과 영상에는 **새로 만든 초만** 들어 있다. 편집 목록에서 「원본 0~8.75초 + 새 7초」로 붙인다.
- Image reference 순서는 프롬프트의 「Image reference 1, 2…」 줄 순서와 같게.
- 여러 구간은 `generate_video_batch`로 한 번에.

## 첫 장면 그림에서 시작

```json
{"model": "seedance_2_5", "mode": "omni_reference", "duration": 6, "aspect_ratio": "16:9",
 "resolution": "480p", "draft": true, "generate_audio": true, "bitrate_mode": "high",
 "medias": [
  {"value": "<첫 장면 그림 job id>", "role": "start_image"},
  {"value": "<인물 시트 job id>", "role": "image_references"}
 ],
 "prompt": "The start image is the first frame. ..."}
```

글자 화면 덮기용 짧은 영상은 `duration: 4`, `generate_audio: false`, medias는 `start_image` 하나.

## 그림 (첫 장면, 글자 화면, 얼굴)

`generate_image` `{"model": "gpt_image_2_6", "prompt": "...", "medias": [{"value": "<참고 그림>", "role": "<models_explore로 확인>"}], "aspect_ratio": "16:9"}`
- 글자가 들어가는 그림은 그림 모델로 만든다(영상 모델은 글자를 뭉갠다).
- 같은 그림에서 글자만 바꿀 때는 앞서 만든 그림을 참고로 넣고 「글자만 바꾸고 나머지는 그대로」.
- 여러 장은 `generate_image_batch`.
- 컨셉 보고서용 첫 장면 그림(컨셉마다 한 장)도 이걸로. 참고 그림 없이 `prompt`만, `aspect_ratio` 16:9. 값은 `estimate_image_cost`로 먼저(01_research.md 「컨셉 그림」).

## 결과 받기

`jobs_wait` 또는 `show_generations`로 job 결과 URL을 받아 내려받는다.
- 클로드 코드: `curl -L -o 5_수정/새구간/N1.mp4 '<result_url>'`
- 샌드박스: 같은 curl을 `sandbox_exec`에서.

## 업스케일

`upscale_video` `{"provider": "bytedance", "video_id": "<media_id 또는 job id>", "width": 854, "height": 480, "resolution": "1080p", "preset": "aigc", "fps": 24}`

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
