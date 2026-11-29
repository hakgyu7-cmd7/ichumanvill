#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""AI 드라마 감독 스킬 도구.

ffmpeg/ffprobe와 Pillow만 있으면 내 컴퓨터(클로드 코드)와 힉스필드 샌드박스(sandbox_exec)
어디서나 돈다. 하위 명령:

  probe    영상 길이·크기·fps·소리 여부
  frames   N초 간격 정지 화면을 시각 표시와 함께 한 장으로 (초안 훑기, 1초 지도용)
  still    한 시각의 정지 화면 한 장
  cuts     장면이 바뀌는 곳(컷) 시각과 샷 길이 (plan.json이 없을 때 경계 찾기)
  cut      구간 잘라 새 파일 (이어 만들기 원본 올릴 때)
  silences 말 없는 구간 찾기 (지루한 쉼 찾기)
  transcribe 받아쓰기로 대사 시각·발음 확인 (faster-whisper 있을 때)
  splice   편집 목록(JSON)대로 이어 붙이고, 화면 덮기·타원 창·소리 바꾸기·음악까지
  join     긴 대본을 여러 번에 나눠 만든 필름을 순서대로 한 편으로 (+ 부분 경계 JSON)
  report   보고서 JSON -> 한 파일짜리 HTML 보고서 (수정·장면 개편·컨셉·정산). 그림은 전부 안에 박는다
  thumbs   유튜브 영상 썸네일 받기 (조사·컨셉 보고서의 영상 카드용)

윈도우에서는 python3 대신 python. 스킬 폴더 밖에서 돌릴 때는 이 파일을 절대 경로로 부른다.
예) python3 drama_tools.py frames draft_v01.mp4 --every 1 --out sheet.jpg
    python3 drama_tools.py splice edit_v02.json
    python3 drama_tools.py report fix_report_v01.json --out fix_report_v01.html
"""
import argparse
import base64
import html
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(os.path.dirname(HERE), "assets")
IMAGE_EXT = {".png", ".jpg", ".jpeg", ".webp"}
AUDIO_EXT = {".wav", ".mp3", ".m4a", ".aac", ".flac", ".ogg"}


# ---------------------------------------------------------------- 공통
def run(cmd, quiet=True):
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode != 0:
        tail = p.stderr.decode("utf-8", "replace")[-2500:]
        raise SystemExit("명령 실패: " + " ".join(str(c) for c in cmd[:6]) + " ...\n" + tail)
    return p


def probe(path):
    p = run(["ffprobe", "-v", "error", "-show_entries",
             "format=duration:stream=codec_type,width,height,r_frame_rate",
             "-of", "json", path])
    d = json.loads(p.stdout.decode("utf-8", "replace"))
    info = {"path": path, "duration": float(d["format"].get("duration", 0) or 0),
            "width": None, "height": None, "fps": None, "audio": False}
    for s in d.get("streams", []):
        if s.get("codec_type") == "video" and info["width"] is None:
            info["width"], info["height"] = s.get("width"), s.get("height")
            num, _, den = (s.get("r_frame_rate") or "24/1").partition("/")
            try:
                info["fps"] = round(float(num) / float(den or 1), 3)
            except ZeroDivisionError:
                info["fps"] = 24.0
        if s.get("codec_type") == "audio":
            info["audio"] = True
    return info


def tc(t, dec=1):
    t = max(0.0, float(t))
    m = int(t // 60)
    s = t - m * 60
    return f"{m}:{s:0{3 + dec if dec else 2}.{dec}f}" if dec else f"{m}:{int(s):02d}"


def font(size):
    from PIL import ImageFont
    for name in ["DejaVuSans.ttf", "arial.ttf", "malgun.ttf"]:
        try:
            return ImageFont.truetype(name, size)
        except Exception:
            pass
    try:
        return ImageFont.load_default(size=size)
    except Exception:
        return ImageFont.load_default()


def grab(video, t, width=360):
    """t초 정지 화면을 JPEG 바이트로."""
    p = run(["ffmpeg", "-v", "error", "-ss", f"{max(0, t):.3f}", "-i", video, "-frames:v", "1",
             "-vf", f"scale={width}:-2", "-f", "image2", "-c:v", "mjpeg", "-q:v", "4", "pipe:1"])
    return p.stdout


def data_uri(b, mime="image/jpeg"):
    return f"data:{mime};base64," + base64.b64encode(b).decode()


def image_file_uri(path, width=360):
    from PIL import Image
    im = Image.open(path).convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)))
    b = io.BytesIO()
    im.save(b, "JPEG", quality=78)
    return data_uri(b.getvalue())


# ---------------------------------------------------------------- probe / frames / still / cut / silences
def cmd_probe(a):
    print(json.dumps(probe(a.video), ensure_ascii=False))


def _dec_for(*vals):
    for dec in (0, 1, 2):
        if all(abs(v * 10 ** dec - round(v * 10 ** dec)) < 1e-6 for v in vals):
            return dec
    return 2


def cmd_frames(a):
    """칸마다 표시한 시각의 정확한 정지 화면(그 시각에 보이는 프레임)을 모은다."""
    from concurrent.futures import ThreadPoolExecutor
    from PIL import Image, ImageDraw
    info = probe(a.video)
    start = a.start or 0.0
    end = min(a.end or info["duration"], info["duration"])
    times = []
    t = start
    while t < end - 1e-6:
        times.append(round(t, 3))
        t += a.every
    if not times:
        raise SystemExit("정지 화면이 없습니다. 시작·끝 시각을 확인하세요.")
    with ThreadPoolExecutor(max_workers=4) as ex:
        raw = list(ex.map(lambda x: grab(a.video, x, a.width), times))
    ims = [Image.open(io.BytesIO(b)).convert("RGB") for b in raw]
    w, h = ims[0].size
    cols = a.cols
    rows = (len(ims) + cols - 1) // cols
    sheet = Image.new("RGB", (w * cols, h * rows), "white")
    d = ImageDraw.Draw(sheet)
    f = font(max(11, w // 14))
    dec = _dec_for(start, a.every)
    for i, (im, tt) in enumerate(zip(ims, times)):
        x, y = (i % cols) * w, (i // cols) * h
        sheet.paste(im, (x, y))
        label = tc(tt, dec)
        d.rectangle([x, y, x + int(w * (0.3 + 0.08 * dec)), y + int(h * 0.16)], fill="black")
        d.text((x + 3, y + 1), label, fill="yellow", font=f)
    sheet.save(a.out, quality=80)
    print(json.dumps({"out": a.out, "frames": len(ims), "start": start, "every": a.every, "cols": cols,
                      "note": "칸 번호 i(0부터)의 시각 = start + i*every. 칸에는 그 시각에 화면에 보이는 프레임"},
                     ensure_ascii=False))


def cmd_cuts(a):
    """장면이 바뀌는 곳(컷) 찾기. plan.json이 없을 때 클립·샷 경계를 잡는다."""
    p = subprocess.run(["ffmpeg", "-hide_banner", "-i", a.video, "-vf",
                        f"select='gt(scene,{a.threshold})',showinfo", "-f", "null", "-"],
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    err = p.stderr.decode("utf-8", "replace")
    cuts = sorted({round(float(x), 2) for x in re.findall(r"pts_time:([0-9.]+)", err)})
    dur = probe(a.video)["duration"]
    edges = [0.0] + cuts + [round(dur, 2)]
    shots = [{"n": i + 1, "start": edges[i], "end": edges[i + 1], "length": round(edges[i + 1] - edges[i], 2)}
             for i in range(len(edges) - 1) if edges[i + 1] - edges[i] > 0.05]
    print(json.dumps({"threshold": a.threshold, "cuts": cuts, "shots": shots}, ensure_ascii=False, indent=1))


def cmd_still(a):
    b = grab(a.video, a.at, a.width)
    with open(a.out, "wb") as fh:
        fh.write(b)
    print(a.out)


def cmd_cut(a):
    dur = a.end - a.start
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a.start:.3f}", "-i", a.video, "-t", f"{dur:.3f}",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", a.out])
    print(json.dumps({"out": a.out, "duration": probe(a.out)["duration"]}, ensure_ascii=False))


def cmd_silences(a):
    p = subprocess.run(["ffmpeg", "-hide_banner", "-i", a.video, "-af",
                        f"silencedetect=n={a.db}dB:d={a.min}", "-f", "null", "-"],
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    err = p.stderr.decode("utf-8", "replace")
    starts = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", err)]
    ends = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", err)]
    out = [{"start": round(s, 2), "end": round(e, 2), "length": round(e - s, 2)} for s, e in zip(starts, ends)]
    print(json.dumps(out, ensure_ascii=False, indent=1))


def cmd_transcribe(a):
    """받아쓰기(대사 시각·발음 확인). faster-whisper가 있을 때만 (힉스필드 샌드박스에는 있음)."""
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        raise SystemExit("faster-whisper가 없습니다. 힉스필드 sandbox_exec에서 돌리거나 pip install faster-whisper")
    src = a.video
    tmp = None
    if a.start is not None or a.end is not None:
        tmp = tempfile.mkdtemp(prefix="stt_")
        info = probe(a.video)
        s = a.start or 0.0
        e = a.end or info["duration"]
        src = os.path.join(tmp, "part.wav")
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s:.3f}", "-i", a.video, "-t", f"{e - s:.3f}",
             "-ac", "1", "-ar", "16000", src])
    try:
        model = WhisperModel(a.model, device="cpu", compute_type="int8")
        segs, _ = model.transcribe(src, language=a.lang, word_timestamps=True, vad_filter=False)
        off = a.start or 0.0
        out = [{"start": round(sg.start + off, 2), "end": round(sg.end + off, 2), "text": sg.text.strip()} for sg in segs]
        print(json.dumps(out, ensure_ascii=False, indent=1))
    finally:
        if tmp:
            shutil.rmtree(tmp, ignore_errors=True)


# ---------------------------------------------------------------- splice
def _norm_piece(src, t_in, t_out, W, H, FPS, out, speed=1.0, mute=False):
    info = probe(src)
    is_img = os.path.splitext(src)[1].lower() in IMAGE_EXT
    dur = (t_out - t_in) if t_out is not None else (info["duration"] - t_in)
    vf = (f"scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,"
          f"setsar=1,fps={FPS}")
    af = "aresample=48000"
    if speed and abs(speed - 1.0) > 1e-3:
        vf = f"setpts=PTS/{speed}," + vf
        tempo = []
        s = speed
        while s > 2.0:
            tempo.append("atempo=2.0")
            s /= 2.0
        while s < 0.5:
            tempo.append("atempo=0.5")
            s /= 0.5
        tempo.append(f"atempo={s:.4f}")
        af = ",".join(tempo) + "," + af
    vf += ",format=yuv420p"
    cmd = ["ffmpeg", "-v", "error", "-y"]
    if is_img:
        cmd += ["-loop", "1", "-t", f"{dur:.3f}", "-i", src]
    else:
        cmd += ["-ss", f"{t_in:.3f}", "-t", f"{dur:.3f}", "-i", src]
    use_src_audio = info["audio"] and not mute and not is_img
    out_dur = dur / (speed or 1.0)
    if not use_src_audio:
        cmd += ["-f", "lavfi", "-t", f"{out_dur:.3f}", "-i", "anullsrc=r=48000:cl=stereo"]
        cmd += ["-map", "0:v:0", "-map", "1:a:0", "-vf", vf]
    else:
        cmd += ["-map", "0:v:0", "-map", "0:a:0", "-vf", vf, "-af", af]
    cmd += ["-t", f"{out_dur:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", out]
    run(cmd)
    return out_dur


def _oval_mask(w, h, feather, path):
    from PIL import Image, ImageDraw, ImageFilter
    m = Image.new("L", (w, h), 0)
    pad = max(2, int(min(w, h) * feather))
    ImageDraw.Draw(m).ellipse([pad, pad, w - pad, h - pad], fill=255)
    if pad > 2:
        m = m.filter(ImageFilter.GaussianBlur(pad / 2))
    m.save(path)


def cmd_splice(a):
    spec = json.load(open(a.spec, encoding="utf-8"))
    root = os.path.dirname(os.path.abspath(a.spec))

    def P(p):
        if p == "base":
            return base
        return p if os.path.isabs(p) else os.path.join(root, p)

    base = spec["base"] if os.path.isabs(spec["base"]) else os.path.join(root, spec["base"])
    out = P(spec["output"])
    if os.path.abspath(out) == os.path.abspath(base):
        raise SystemExit("output이 base와 같습니다. 원본은 두고 새 파일로 저장하세요.")
    bi = probe(base)
    W, H = spec.get("width", bi["width"]), spec.get("height", bi["height"])
    FPS = spec.get("fps", bi["fps"] or 24)
    tmp = tempfile.mkdtemp(prefix="splice_")
    log = []
    try:
        # 1) 이어 붙일 조각을 같은 규격으로
        timeline = spec.get("timeline") or [{"src": "base", "in": 0, "out": bi["duration"]}]
        pieces, t = [], 0.0
        for i, seg in enumerate(timeline):
            src = base if seg.get("src", "base") == "base" else P(seg["src"])
            piece = os.path.join(tmp, f"p{i:03d}.mp4")
            d = _norm_piece(src, float(seg.get("in", 0)), seg.get("out"), W, H, FPS, piece,
                            float(seg.get("speed", 1.0)), bool(seg.get("mute")))
            pieces.append(piece)
            log.append({"at": round(t, 2), "length": round(d, 2), "src": seg.get("src", "base"),
                        "in": seg.get("in", 0), "out": seg.get("out"), "note": seg.get("note", "")})
            t += d
        lst = os.path.join(tmp, "list.txt")
        with open(lst, "w", encoding="utf-8") as fh:
            for p in pieces:
                fh.write("file '" + p.replace("\\", "/").replace("'", "'\\''") + "'\n")
        joined = os.path.join(tmp, "joined.mp4")
        run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", joined])

        overlays = spec.get("overlays", [])
        sounds = list(spec.get("audio", []))
        for ov in overlays:
            if ov.get("audio") == "overlay":
                sounds.append({"src": ov["src"], "at": ov["at"], "dur": ov["dur"], "in": ov.get("in", 0),
                               "mode": "replace"})
        if not overlays and not sounds:
            shutil.copyfile(joined, out)
        else:
            cmd = ["ffmpeg", "-v", "error", "-y", "-i", joined]
            fc, n, vlast = [], 1, "0:v"
            for k, ov in enumerate(overlays):
                src = P(ov["src"])
                at, dur = float(ov["at"]), float(ov["dur"])
                box = ov.get("box", "full")
                if box == "full":
                    x, y, w, h = 0, 0, W, H
                else:
                    fx, fy, fw, fh = box
                    w, h = int(W * fw) // 2 * 2, int(H * fh) // 2 * 2
                    x, y = int(W * fx), int(H * fy)
                if os.path.splitext(src)[1].lower() in IMAGE_EXT:
                    cmd += ["-loop", "1", "-t", f"{dur:.3f}", "-i", src]
                else:
                    cmd += ["-ss", f"{float(ov.get('in', 0)):.3f}", "-t", f"{dur:.3f}", "-i", src]
                vi = n
                n += 1
                chain = f"[{vi}:v]setpts=PTS-STARTPTS,scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},format=rgba"
                if ov.get("shape") == "oval":
                    mpath = os.path.join(tmp, f"mask{k}.png")
                    _oval_mask(w, h, float(ov.get("feather", 0.04)), mpath)
                    cmd += ["-loop", "1", "-t", f"{dur:.3f}", "-i", mpath]
                    mi = n
                    n += 1
                    fc.append(chain + f"[s{k}]")
                    fc.append(f"[{mi}:v]scale={w}:{h},format=gray[m{k}]")
                    fc.append(f"[s{k}][m{k}]alphamerge[a{k}]")
                    chain = f"[a{k}]"
                else:
                    fc.append(chain + f"[a{k}]")
                    chain = f"[a{k}]"
                fade = float(ov.get("fade", 0))
                post = ""
                if fade > 0:
                    post = (f"fade=t=in:st=0:d={fade}:alpha=1,"
                            f"fade=t=out:st={max(0, dur - fade):.3f}:d={fade}:alpha=1,")
                fc.append(f"{chain}{post}setpts=PTS+{at:.3f}/TB[o{k}]")
                fc.append(f"[{vlast}][o{k}]overlay={x}:{y}:eof_action=pass:"
                          f"enable='between(t,{at:.3f},{at + dur:.3f})'[v{k}]")
                vlast = f"v{k}"
                log.append({"overlay": ov["src"], "at": at, "dur": dur, "box": box, "shape": ov.get("shape", "rect")})
            # 소리
            alast = "0:a"
            mutes = [s for s in sounds if s.get("mode", "replace") == "replace"]
            if mutes:
                vols = ",".join(f"volume=enable='between(t,{float(s['at']):.3f},{float(s['at']) + float(s['dur']):.3f})':volume=0"
                                for s in mutes)
                fc.append(f"[0:a]{vols}[bm]")
                alast = "bm"
            mix = [f"[{alast}]"]
            for j, s in enumerate(sounds):
                src = P(s["src"])
                at, dur = float(s["at"]), float(s["dur"])
                cmd += ["-ss", f"{float(s.get('in', 0)):.3f}", "-t", f"{dur:.3f}", "-i", src]
                ai = n
                n += 1
                g = float(s.get("gain_db", 0))
                fadein = float(s.get("fade", 0))
                f = f"[{ai}:a]aresample=48000,aformat=channel_layouts=stereo,volume={g}dB"
                if fadein > 0:
                    f += f",afade=t=in:st=0:d={fadein},afade=t=out:st={max(0, dur - fadein):.3f}:d={fadein}"
                ms = int(round(at * 1000))
                f += f",adelay={ms}|{ms}[x{j}]"
                fc.append(f)
                mix.append(f"[x{j}]")
                log.append({"audio": s["src"], "at": at, "dur": dur, "mode": s.get("mode", "replace")})
            if len(mix) > 1:
                fc.append("".join(mix) + f"amix=inputs={len(mix)}:duration=first:dropout_transition=0:normalize=0[aout]")
                amap = "[aout]"
            else:
                amap = "0:a" if alast == "0:a" else f"[{alast}]"
            vmap = "0:v" if vlast == "0:v" else f"[{vlast}]"
            tail = ["-map", vmap, "-map", amap,
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out]
            graph = ";".join(fc)
            try:
                run(cmd + ["-filter_complex", graph] + tail)
            except SystemExit as err:
                if "normalize" not in str(err):
                    raise
                # 옛 ffmpeg: amix가 normalize를 모르면 섞은 뒤 소리 크기를 되돌린다
                graph = graph.replace(":normalize=0[aout]", f"[amx];[amx]volume={len(mix)}[aout]")
                run(cmd + ["-filter_complex", graph] + tail)
        oi = probe(out)
        rep = {"output": out, "duration": round(oi["duration"], 2), "size": f"{oi['width']}x{oi['height']}",
               "pieces": log}
        with open(os.path.splitext(out)[0] + "_편집목록.json", "w", encoding="utf-8") as fh:
            json.dump(rep, fh, ensure_ascii=False, indent=1)
        print(json.dumps(rep, ensure_ascii=False, indent=1))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def cmd_join(a):
    """긴 대본을 /short-drama가 여러 번에 나눠 만든 필름을 순서대로 한 편으로."""
    vids = a.videos
    if len(vids) < 2:
        raise SystemExit("이어 붙일 영상을 순서대로 두 개 이상 주세요.")
    out = a.out
    for v in vids:
        if not os.path.exists(v):
            raise SystemExit(f"파일이 없습니다: {v}")
        if os.path.abspath(v) == os.path.abspath(out):
            raise SystemExit("out이 입력 파일과 같습니다. 원본은 두고 새 파일로 저장하세요.")
    infos = [probe(v) for v in vids]
    W = a.width or infos[0]["width"]
    H = a.height or infos[0]["height"]
    FPS = a.fps or infos[0]["fps"] or 24
    tmp = tempfile.mkdtemp(prefix="join_")
    parts, t = [], 0.0
    try:
        pieces = []
        for i, v in enumerate(vids):
            piece = os.path.join(tmp, f"j{i:03d}.mp4")
            d = _norm_piece(v, 0.0, None, W, H, FPS, piece)
            pieces.append(piece)
            parts.append({"part": i + 1, "src": v, "start": round(t, 3), "end": round(t + d, 3),
                          "length": round(d, 3)})
            t += d
        lst = os.path.join(tmp, "list.txt")
        with open(lst, "w", encoding="utf-8") as fh:
            for p in pieces:
                fh.write("file '" + p.replace("\\", "/").replace("'", "'\\''") + "'\n")
        os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
        run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy",
             "-movflags", "+faststart", out])
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    oi = probe(out)
    rep = {"output": out, "duration": round(oi["duration"], 2), "size": f"{oi['width']}x{oi['height']}",
           "fps": FPS, "parts": parts,
           "note": "4단계 클립 경계 = 그 부분의 start + 그 부분 plan.json의 클립 시각"}
    mp = a.map or os.path.splitext(out)[0] + "_부분경계.json"
    with open(mp, "w", encoding="utf-8") as fh:
        json.dump(rep, fh, ensure_ascii=False, indent=1)
    rep["map"] = mp
    print(json.dumps(rep, ensure_ascii=False, indent=1))


# ---------------------------------------------------------------- report
SHOT = {"P": ("글자 화면만", "var(--s-p)"), "B": ("둘이 한 화면", "var(--s-b)"), "O": ("한 사람", "var(--s-o)"),
        "C": ("사람 없는 컷", "var(--s-c)"), "G": ("개그·반응", "var(--s-g)"), "S": ("말 없는 정지", "var(--s-s)")}
KIND = {"fix": "var(--k-fix)", "overlay": "var(--k-ov)", "edit": "var(--k-edit)", "new": "var(--k-new)",
        "keep": "var(--line)"}


def E(s):
    return html.escape(str(s if s is not None else ""))


def _timeline_svg(tl):
    dur = float(tl["duration"])
    W = 1000

    def x(t):
        return 20 + float(t) / dur * (W - 40)
    s = [f'<svg viewBox="0 0 {W} 128" role="img" aria-label="원본 위 고칠 곳">']
    for c in tl.get("clips", []):
        s.append(f'<rect x="{x(c["start"]):.1f}" y="52" width="{max(1, x(c["end"]) - x(c["start"]) - 1.5):.1f}" '
                 f'height="30" rx="3" fill="var(--soft)" stroke="var(--line)"/>')
        if x(c["end"]) - x(c["start"]) > 26:
            s.append(f'<text x="{(x(c["start"]) + x(c["end"])) / 2:.1f}" y="72" text-anchor="middle" '
                     f'font-size="12" fill="var(--muted)">{E(c.get("n", ""))}</text>')
    if not tl.get("clips"):
        s.append(f'<rect x="{x(0):.1f}" y="52" width="{x(dur) - x(0):.1f}" height="30" rx="3" fill="var(--soft)" stroke="var(--line)"/>')
    for i, m in enumerate(tl.get("marks", [])):
        col = KIND.get(m.get("kind", "fix"), "var(--k-fix)")
        a, b = float(m["start"]), float(m.get("end", m["start"]))
        if b - a < 0.4:
            s.append(f'<rect x="{x(a) - 3:.1f}" y="86" width="6" height="8" rx="1.5" fill="{col}"/>')
        else:
            s.append(f'<rect x="{x(a):.1f}" y="52" width="{max(3, x(b) - x(a)):.1f}" height="30" rx="3" '
                     f'fill="{col}" opacity="0.85"/>')
        if m.get("label"):
            row = 30 if i % 2 == 0 else 14
            s.append(f'<line x1="{x(a):.1f}" y1="{row + 4}" x2="{x(a):.1f}" y2="52" stroke="{col}" stroke-width="1.2"/>')
            s.append(f'<text x="{x(a):.1f}" y="{row}" text-anchor="middle" font-size="12" font-weight="600" '
                     f'fill="var(--ink)">{E(m["label"])}</text>')
    step = 30 if dur <= 240 else 60
    t = 0
    while t <= dur + 0.01:
        s.append(f'<text x="{x(t):.1f}" y="112" text-anchor="middle" font-size="11" fill="var(--muted)" '
                 f'font-family="ui-monospace,monospace">{tc(t, 0)}</text>')
        t += step
    s.append("</svg>")
    return "".join(s)


def _shotmap(sm):
    seq = sm["seq"].replace(" ", "")
    start = float(sm.get("start", 0))
    every = float(sm.get("every", 1))
    cells = "".join(f'<i style="background:{SHOT.get(c, ("", "var(--line)"))[1]}" '
                    f'title="{tc(start + i * every, 0)} {SHOT.get(c, (c,))[0]}"></i>' for i, c in enumerate(seq))
    counts = {c: seq.count(c) for c in SHOT if c in seq}
    legend = " ".join(f'<span><b style="background:{SHOT[c][1]}"></b>{SHOT[c][0]} {int(v * every)}초</span>'
                      for c, v in counts.items())
    return (f'<div class="sm"><p class="sm-l">{E(sm.get("label", ""))}</p>'
            f'<div class="cells" style="--n:{len(seq)}">{cells}</div>'
            f'<p class="sm-t mono">{tc(start, 0)} ~ {tc(start + len(seq) * every, 0)}</p>'
            f'<div class="sm-c">{legend}</div></div>')


def _safe_grab(video, t):
    try:
        if video and os.path.exists(video):
            return data_uri(grab(video, t))
    except SystemExit:
        pass
    print(f"경고: 정지 화면을 못 뽑았습니다 ({video}, {t}초). 건너뜁니다.", file=sys.stderr)
    return None


def _pics(item, key, video, root):
    out = []
    for p in item.get(key, []) or []:
        if isinstance(p, (int, float)):
            u = _safe_grab(video, float(p))
            if u:
                out.append((u, tc(p)))
        elif isinstance(p, dict) and "t" in p:
            v = p.get("video") or video
            v = v if (not v or os.path.isabs(v)) else os.path.join(root, v)
            u = _safe_grab(v, float(p["t"]))
            if u:
                out.append((u, p.get("cap", tc(p["t"]))))
        else:
            path = p if os.path.isabs(p) else os.path.join(root, p)
            if not os.path.exists(path):
                print(f"경고: 파일이 없습니다 ({path}). 건너뜁니다.", file=sys.stderr)
                continue
            if os.path.splitext(path)[1].lower() in IMAGE_EXT:
                out.append((image_file_uri(path), os.path.basename(path)))
            else:
                u = _safe_grab(path, 1.0)
                if u:
                    out.append((u, os.path.basename(path)))
    return "".join(f'<figure><img src="{u}" alt=""><figcaption>{E(c)}</figcaption></figure>' for u, c in out)


YT_ID = re.compile(r"(?:v=|youtu\.be/|shorts/|^)([A-Za-z0-9_-]{11})(?:[&?#/]|$)")


def _yt_id(s):
    m = YT_ID.search(str(s or "").strip())
    return m.group(1) if m else None


def _fetch(url, timeout=12):
    import urllib.request
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def _yt_thumb_bytes(vid):
    # hq720(1280x720, 16:9) -> mqdefault(320x180, 16:9) 순서. hqdefault는 위아래 검은 띠가 있어 뒤로.
    for name in ("hq720.jpg", "maxresdefault.jpg", "mqdefault.jpg", "hqdefault.jpg"):
        try:
            b = _fetch(f"https://i.ytimg.com/vi/{vid}/{name}")
            if len(b) > 2000:
                return b
        except Exception:
            continue
    return None


def cmd_thumbs(a):
    """유튜브 영상 썸네일을 OUT/<id>.jpg로 받는다. 보고서 videos·refs 칸에 쓴다."""
    os.makedirs(a.out, exist_ok=True)
    got = []
    for s in a.ids:
        vid = _yt_id(s)
        if not vid:
            print(f"경고: 영상 ID를 못 읽었습니다 ({s})", file=sys.stderr)
            continue
        path = os.path.join(a.out, vid + ".jpg")
        if not os.path.exists(path):
            b = _yt_thumb_bytes(vid)
            if not b:
                print(f"경고: 썸네일을 못 받았습니다 ({vid})", file=sys.stderr)
                continue
            open(path, "wb").write(b)
        got.append(path)
    print(json.dumps({"saved": len(got), "dir": a.out}, ensure_ascii=False))


def _img(p, root, width=480):
    """로컬 그림(보고서 JSON 기준 상대 경로)·http 주소·유튜브 ID를 한 파일짜리 HTML에 박을 data URI로."""
    if not p:
        return None
    s = str(p)
    if s.startswith("http"):
        vid = _yt_id(s) if ("youtu" in s) else None
        try:
            b = _yt_thumb_bytes(vid) if vid else _fetch(s)
        except Exception:
            b = None
        if not b:
            return s
        from PIL import Image
        im = Image.open(io.BytesIO(b)).convert("RGB")
        if im.width > width:
            im = im.resize((width, round(im.height * width / im.width)))
        o = io.BytesIO()
        im.save(o, "JPEG", quality=80)
        return data_uri(o.getvalue())
    path = s if os.path.isabs(s) else os.path.join(root, s)
    if os.path.exists(path):
        return image_file_uri(path, width)
    vid = _yt_id(s) if len(s) == 11 else None
    if vid:
        return _img(f"https://www.youtube.com/watch?v={vid}", root, width)
    print(f"경고: 그림이 없습니다 ({path}). 건너뜁니다.", file=sys.stderr)
    return None


def _thumb_of(r, root, width):
    """영상 하나(dict)의 썸네일: thumb 경로 > root/thumbs/<id>.jpg > 유튜브에서 받기."""
    if r.get("thumb"):
        return _img(r["thumb"], root, width)
    vid = r.get("id") or _yt_id(r.get("url"))
    if vid:
        local = os.path.join(root, "thumbs", vid + ".jpg")
        return _img(local if os.path.exists(local) else f"https://www.youtube.com/watch?v={vid}", root, width)
    return None


def _videos_html(v, root):
    cards = []
    for r in v.get("items", []):
        u = _thumb_of(r, root, 480)
        chips = "".join(f'<span class="chip{" ok" if k == "ratio" else ""}">{E(r[k])}</span>'
                        for k in ("ratio", "genre") if r.get(k))
        img = (f'<div class="vthumb"><img src="{u}" alt="" loading="lazy">'
               + (f'<b class="badge mono">{E(r["views"])}</b>' if r.get("views") else "") + "</div>") if u else ""
        title = E(r.get("title", ""))
        if r.get("url") or r.get("id"):
            title = f'<a href="{E(r.get("url") or "https://www.youtube.com/watch?v=" + r["id"])}">{title}</a>'
        cards.append(f'<article class="vcard">{img}<div class="vbody"><p class="vtitle">{title}</p>'
                     f'<div class="head">{chips}</div>'
                     + (f'<p class="vopen">{E(r["open"])}</p>' if r.get("open") else "") + "</div></article>")
    return (f'<section><h2>{E(v.get("title", "많이 본 영상"))}</h2>'
            + (f'<p class="note">{E(v["note"])}</p>' if v.get("note") else "")
            + f'<div class="vgrid">{"".join(cards)}</div></section>')


def _chart_html(c):
    bars = c.get("bars", [])
    mx = max([float(b.get("value", 0)) for b in bars] + [1])
    rows = []
    for b in bars:
        w = max(2.0, float(b.get("value", 0)) / mx * 100)
        rows.append(f'<div class="brow"><span class="blab">{E(b.get("label", ""))}'
                    + (f'<small>{E(b["n"])}</small>' if b.get("n") not in (None, "") else "") + "</span>"
                    f'<span class="btrack"><i class="bar{" hi" if b.get("pick") else ""}" style="width:{w:.1f}%"></i></span>'
                    f'<span class="bval mono">{E(b.get("text", b.get("value", "")))}</span>'
                    + (f'<span class="bsub">{E(b["sub"])}</span>' if b.get("sub") else "") + "</div>")
    return (f'<section><h2>{E(c.get("title", "장르별"))}</h2>'
            + (f'<p class="note">{E(c["note"])}</p>' if c.get("note") else "")
            + f'<div class="box bars">{"".join(rows)}</div></section>')


def _concept_card(c, root):
    hero, cap = None, c.get("image_note", "컨셉 그림 (생성, 분위기 참고용)")
    if c.get("image"):
        hero = _img(c["image"], root, 900)
    if not hero and c.get("refs"):  # 그림을 못 만들면 참고 영상 썸네일로 대신
        hero, cap = _thumb_of(c["refs"][0], root, 900), "그림 대신 참고 영상 썸네일"
    refs = ""
    for r in c.get("refs", []):
        t = _thumb_of(r, root, 240)
        timg = f'<img src="{t}" alt="">' if t else ""
        refs += (f'<li>{timg}'
                 f'<a href="{E(r.get("url", "#"))}">{E(r.get("title", ""))}</a> '
                 f'<span class="mono">{E(r.get("views", ""))}</span></li>')
    badge = '<span class="chip ok">추천</span>' if c.get("pick") else ""
    no = f'<span class="id">{E(c["no"])}</span>' if c.get("no") else ""
    fig = (f'<figure class="hero"><img src="{hero}" alt=""><figcaption>{E(cap)}</figcaption></figure>' if hero else "")
    return (f'<article class="card{" picked" if c.get("pick") else ""}">{fig}'
            f'<div class="head">{no}<h3>{E(c.get("title", ""))}</h3>{badge}</div>'
            f'<p class="log">{E(c.get("logline", ""))}</p><dl>'
            + "".join(f'<dt>{E(k)}</dt><dd>{E(c[v])}</dd>' for k, v in
                      [("규모", "scale"), ("첫 2초", "hook"), ("1화 끝", "cliffhanger"), ("재미 장치", "engine"),
                       ("왜 지금", "why_now"), ("조심할 것", "avoid")] if c.get(v))
            + f'</dl>{"<ul class=refs>" + refs + "</ul>" if refs else ""}</article>')


def cmd_report(a):
    spec = json.load(open(a.spec, encoding="utf-8"))
    root = os.path.dirname(os.path.abspath(a.spec))
    video = spec.get("video")
    if video and not os.path.isabs(video):
        video = os.path.join(root, video)
    css = open(os.path.join(ASSETS, "report.css"), encoding="utf-8").read()
    h = ['<!doctype html>', '<html lang="ko">', '<head>', '<meta charset="utf-8">',
         f"<title>{E(spec.get('title', '보고서'))}</title>",
         '<meta name="viewport" content="width=device-width, initial-scale=1">',
         f"<style>{css}</style>", '</head>', '<body>', '<div class="wrap">',
         f'<p class="eye">{E(spec.get("eyebrow", ""))}</p>',
         f'<h1>{E(spec.get("title", ""))}</h1>',
         f'<p class="sub">{E(spec.get("subtitle", ""))}</p>']
    if spec.get("stats"):
        h.append('<div class="stats">' + "".join(
            f'<div class="stat"><b>{E(s["value"])}</b><span>{E(s.get("label", ""))}</span></div>'
            for s in spec["stats"]) + "</div>")
    if spec.get("feedback"):
        h.append('<section><h2>받은 피드백 (원문)</h2><ol class="next">'
                 + "".join(f"<li>{E(x)}</li>" for x in spec["feedback"]) + "</ol></section>")
    if spec.get("timeline"):
        h.append('<section><h2>원본 위 고칠 곳</h2><div class="box scroll">' + _timeline_svg(spec["timeline"]) + "</div>")
        h.append('<div class="legend"><span><b style="background:var(--k-fix)"></b>다시 만들기</span>'
                 '<span><b style="background:var(--k-ov)"></b>화면 덮기</span>'
                 '<span><b style="background:var(--k-edit)"></b>편집만</span>'
                 '<span><b style="background:var(--k-new)"></b>새 장면</span></div></section>')
    if spec.get("cover"):  # 맨 위 그림: 한 장이면 크게, 여러 장이면 번호 붙인 바둑판(컨셉 한눈에)
        cov = spec["cover"] if isinstance(spec["cover"], list) else [spec["cover"]]
        us = [u for u in (_img(c, root, 1200 if len(cov) == 1 else 700) for c in cov) if u]
        note = f'<figcaption>{E(spec["cover_note"])}</figcaption>' if spec.get("cover_note") else ""
        if len(us) == 1:
            h.append(f'<figure class="cover"><img src="{us[0]}" alt="">{note}</figure>')
        elif us:
            h.append('<figure class="cover"><div class="cover-grid">'
                     + "".join(f'<div><img src="{u}" alt=""><b>{i}</b></div>' for i, u in enumerate(us, 1))
                     + f"</div>{note}</figure>")
    if spec.get("chart"):
        h.append(_chart_html(spec["chart"]))
    if spec.get("videos"):
        h.append(_videos_html(spec["videos"], root))
    if spec.get("table"):
        t = spec["table"]
        h.append(f'<section><h2>{E(t.get("title", "구간 표"))}</h2><div class="box scroll"><table><thead><tr>'
                 + "".join(f"<th>{E(x)}</th>" for x in t["headers"]) + "</tr></thead><tbody>"
                 + "".join("<tr>" + "".join(f"<td>{E(x)}</td>" for x in r) + "</tr>" for r in t["rows"])
                 + "</tbody></table></div></section>")
    if spec.get("concepts"):
        h.append('<section><h2>컨셉 후보</h2><div class="grid cgrid">')
        for c in spec["concepts"]:
            h.append(_concept_card(c, root))
        h.append("</div></section>")
    if spec.get("items"):
        h.append(f'<section><h2>{E(spec.get("items_title", "구간별 계획"))}</h2>')
        for it in spec["items"]:
            chips = "".join(f'<span class="chip">{E(c)}</span>' for c in [it.get("technique"), it.get("clip")] if c)
            st = it.get("status")
            if st:
                chips += f'<span class="chip {"ok" if st in ("완료", "done") else "wait"}">{E(st)}</span>'
            cost = f'<span class="cost mono">{E(it["credits"])}크레딧</span>' if it.get("credits") not in (None, "") else ""
            rows = "".join(f'<dt>{E(k)}</dt><dd>{E(it[v])}</dd>' for k, v in
                           [("문제", "problem"), ("원인", "cause"), ("고치는 법", "method"), ("결과", "result")] if it.get(v))
            before = _pics(it, "before", video, root)
            after = _pics(it, "after", video if it.get("after_from_base") else None, root)
            pics = ""
            if before or after:
                pics = ('<div class="ba">' + (f'<div><p class="lab">지금</p><div class="pics">{before}</div></div>' if before else "")
                        + (f'<div><p class="lab">고친 뒤</p><div class="pics">{after}</div></div>' if after else "") + "</div>")
            prompt = (f'<details><summary>입력문 보기</summary><pre>{E(it["prompt"])}</pre></details>'
                      if it.get("prompt") else "")
            h.append(f'<article class="card item"><div class="head"><span class="id">{E(it.get("id", ""))}</span>'
                     f'<h3>{E(it.get("title", ""))}</h3><span class="mono rng">{E(it.get("range", ""))}</span>{chips}{cost}</div>'
                     f'<dl>{rows}</dl>{pics}{prompt}</article>')
        h.append("</section>")
    if spec.get("shotmaps"):
        h.append('<section><h2>1초 지도</h2><p class="note">1초에 한 장씩 보고 장면 종류로 칠한 것. 정지 화면 기준이라 대략값입니다.</p>'
                 '<div class="box scroll">' + "".join(_shotmap(s) for s in spec["shotmaps"]) + "</div></section>")
    if spec.get("costs"):
        c = spec["costs"]
        h.append('<section><h2>크레딧</h2><div class="box scroll"><table><thead><tr><th>항목</th><th>크레딧</th><th>메모</th></tr></thead><tbody>'
                 + "".join(f'<tr><td>{E(r[0])}</td><td class="mono">{E(r[1])}</td><td>{E(r[2] if len(r) > 2 else "")}</td></tr>'
                           for r in c["rows"])
                 + (f'<tr class="sum"><td>합계</td><td class="mono">{E(c.get("total", ""))}</td><td>{E(c.get("note", ""))}</td></tr>'
                    if c.get("total") is not None else "")
                 + "</tbody></table></div></section>")
    if spec.get("decisions"):
        h.append('<section><h2>정할 것</h2><div class="grid">' + "".join(
            f'<div class="card"><h3>{E(d["q"])}</h3><p class="pick"><b>추천</b> {E(d.get("pick", ""))}</p>'
            + (f'<p class="alt">다른 안: {E(d["alt"])}</p>' if d.get("alt") else "") + "</div>"
            for d in spec["decisions"]) + "</div></section>")
    if spec.get("next"):
        h.append('<section><h2>작업 순서</h2><ol class="next">' + "".join(f"<li>{E(x)}</li>" for x in spec["next"]) + "</ol></section>")
    if spec.get("footer"):
        h.append(f'<footer>{E(spec["footer"])}</footer>')
    h.append("</div></body></html>")
    out = a.out or os.path.splitext(a.spec)[0] + ".html"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write("\n".join(h))
    print(json.dumps({"out": out, "bytes": os.path.getsize(out)}, ensure_ascii=False))


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description="AI 드라마 감독 스킬 도구")
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("probe"); p.add_argument("video"); p.set_defaults(f=cmd_probe)
    p = sp.add_parser("frames"); p.add_argument("video"); p.add_argument("--start", type=float); p.add_argument("--end", type=float)
    p.add_argument("--every", type=float, default=1.0); p.add_argument("--width", type=int, default=200)
    p.add_argument("--cols", type=int, default=10); p.add_argument("--out", required=True); p.set_defaults(f=cmd_frames)
    p = sp.add_parser("still"); p.add_argument("video"); p.add_argument("--at", type=float, required=True)
    p.add_argument("--width", type=int, default=640); p.add_argument("--out", required=True); p.set_defaults(f=cmd_still)
    p = sp.add_parser("cut"); p.add_argument("video"); p.add_argument("--start", type=float, required=True)
    p.add_argument("--end", type=float, required=True); p.add_argument("--out", required=True); p.set_defaults(f=cmd_cut)
    p = sp.add_parser("cuts"); p.add_argument("video"); p.add_argument("--threshold", type=float, default=0.25)
    p.set_defaults(f=cmd_cuts)
    p = sp.add_parser("silences"); p.add_argument("video"); p.add_argument("--min", type=float, default=0.8)
    p.add_argument("--db", type=float, default=-35); p.set_defaults(f=cmd_silences)
    p = sp.add_parser("transcribe"); p.add_argument("video"); p.add_argument("--start", type=float); p.add_argument("--end", type=float)
    p.add_argument("--lang", default="ko"); p.add_argument("--model", default="small"); p.set_defaults(f=cmd_transcribe)
    p = sp.add_parser("splice"); p.add_argument("spec"); p.set_defaults(f=cmd_splice)
    p = sp.add_parser("join", help="나눠 만든 필름을 순서대로 한 편으로 (길이 제한 없음)")
    p.add_argument("videos", nargs="+", help="앞부분부터 순서대로")
    p.add_argument("--out", required=True); p.add_argument("--map", help="부분 경계 JSON (기본: <out>_부분경계.json)")
    p.add_argument("--width", type=int); p.add_argument("--height", type=int); p.add_argument("--fps", type=float)
    p.set_defaults(f=cmd_join)
    p = sp.add_parser("report"); p.add_argument("spec"); p.add_argument("--out"); p.set_defaults(f=cmd_report)
    p = sp.add_parser("thumbs"); p.add_argument("ids", nargs="+", help="유튜브 영상 ID나 주소")
    p.add_argument("--out", required=True); p.set_defaults(f=cmd_thumbs)
    a = ap.parse_args()
    if not shutil.which("ffmpeg") and a.cmd not in ("report", "thumbs"):
        raise SystemExit("ffmpeg가 없습니다. 클로드 코드라면 ffmpeg를 설치하고, 클로드 앱이라면 힉스필드 sandbox_exec에서 돌리세요.")
    a.f(a)


if __name__ == "__main__":
    main()
