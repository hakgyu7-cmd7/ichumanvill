#!/usr/bin/env python3
"""시니어 숏폼 대본을 OpenAI Codex CLI(`codex exec`)에게 검토받는 도구.

2단계(대본)에서 Codex 검토 서브에이전트가 부른다. 대본 파일을 읽어
Codex에게 읽기 전용으로 넘기고, 정해진 JSON 형식의 검토 결과를 파일로 남긴다.

  python3 codex_review.py check
  python3 codex_review.py review --script 2_대본/대본_v01.txt --round 1 \
      --out 2_대본/codex검토_1차.json
  python3 codex_review.py review --script 2_대본/대본_v02.txt --round 2 \
      --prev 2_대본/codex검토_1차.json --applied 2_대본/반영표_1차.md \
      --out 2_대본/codex검토_2차.json

종료 코드: 0 성공 / 2 Codex 없음 / 3 로그인 안 됨 / 4 Codex 실행 실패
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL = HERE.parent
SCHEMA = SKILL / "assets" / "codex_review_schema.json"
RUBRIC = SKILL / "references" / "02b_codex_review.md"

PROMPT = """너는 한국 유튜브 시니어 숏폼 드라마(55세 이상 여성 시청자, 약 2분 완결, 내레이션 0% 대화극)의
수석 대본 검토자다. 대본을 직접 고쳐 쓰지 말고, 아래 기준으로 냉정하게 검토해 JSON으로만 답한다.
파일을 만들거나 명령을 실행하지 말고, 주어진 글만 읽고 판단한다.

[검토 기준]
{rubric}

[이번 검토]
- 회차: {round}차 검토 (총 2회 중)
{round_note}

[대본]
<<<SCRIPT
{script}
SCRIPT>>>
{prev_block}
"""

ROUND_NOTE = {
    1: "- 1차는 구조·감정선·반전 설득력·안전 규칙까지 넓게 본다. 문제는 심각한 것부터 최대 10개.",
    2: ("- 2차는 1차 지적이 제대로 반영됐는지 먼저 확인하고(prev_issue_check), "
        "고치면서 새로 생긴 문제와 대사 타격감·엔딩 펀치라인을 세밀하게 본다. 문제는 최대 7개. "
        "1차에서 작가가 '반영 안 함'으로 근거를 댄 항목은 그 근거가 타당하면 다시 지적하지 않는다."),
}


def find_codex():
    return shutil.which("codex")


def logged_in(codex):
    if os.environ.get("OPENAI_API_KEY") or os.environ.get("CODEX_API_KEY"):
        return True
    try:
        r = subprocess.run([codex, "login", "status"], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=30)
    except Exception:
        return False
    out = (r.stdout + r.stderr).lower()
    return r.returncode == 0 and "not logged in" not in out


def cmd_check(_args):
    codex = find_codex()
    if not codex:
        print("CODEX_MISSING: codex 명령이 없습니다. 설치: npm install -g @openai/codex")
        return 2
    ver = subprocess.run([codex, "--version"], capture_output=True, text=True,
                         encoding="utf-8", errors="replace").stdout.strip()
    if not logged_in(codex):
        print(f"CODEX_NOT_LOGGED_IN: {ver} 설치됨, 로그인 필요. 실행: codex login "
              "(ChatGPT 계정) 또는 OPENAI_API_KEY 설정")
        return 3
    print(f"CODEX_READY: {ver}")
    return 0


def cmd_review(args):
    rc = cmd_check(args)
    if rc:
        return rc
    codex = find_codex()
    script = Path(args.script).read_text(encoding="utf-8")
    rubric = RUBRIC.read_text(encoding="utf-8") if RUBRIC.exists() else ""
    # 검토 기준은 02b 문서의 「Codex에게 넘기는 기준」 부분만 넘긴다.
    marker = "<!-- CODEX_RUBRIC_START -->"
    end = "<!-- CODEX_RUBRIC_END -->"
    if marker in rubric and end in rubric:
        rubric = rubric.split(marker, 1)[1].split(end, 1)[0].strip()

    prev_block = ""
    if args.prev:
        prev_block += "\n[1차 검토 결과]\n" + Path(args.prev).read_text(encoding="utf-8")
    if args.applied:
        prev_block += "\n[작가의 1차 반영표 (반영함/일부/반영 안 함 + 근거)]\n" + \
            Path(args.applied).read_text(encoding="utf-8")

    prompt = PROMPT.format(rubric=rubric, round=args.round,
                           round_note=ROUND_NOTE.get(args.round, ""),
                           script=script, prev_block=prev_block)

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as work:
        last = Path(work) / "last.json"
        cmd = [codex, "exec", "--sandbox", "read-only", "--skip-git-repo-check",
               "--ephemeral", "--color", "never", "-C", work,
               "--output-schema", str(SCHEMA), "-o", str(last)]
        if args.model:
            cmd += ["-m", args.model]
        cmd.append("-")
        try:
            r = subprocess.run(cmd, input=prompt, capture_output=True, text=True,
                               encoding="utf-8", errors="replace", timeout=args.timeout)
        except subprocess.TimeoutExpired:
            print(f"CODEX_FAILED: {args.timeout}초 안에 끝나지 않았습니다.")
            return 4
        if r.returncode != 0 or not last.exists():
            print("CODEX_FAILED:", (r.stderr or r.stdout)[-1500:])
            return 4
        raw = last.read_text(encoding="utf-8").strip()
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        print("CODEX_FAILED: JSON이 아닌 답이 왔습니다.\n" + raw[:1500])
        return 4
    data["round"] = args.round
    data["script_file"] = str(args.script)
    out.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"CODEX_OK: {out}  총점 {data.get('score_total')}/10, "
          f"판정 {data.get('verdict')}, 지적 {len(data.get('issues', []))}개")
    return 0


def main():
    for st in (sys.stdout, sys.stderr):
        try:
            st.reconfigure(encoding="utf-8")
        except Exception:
            pass
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check", help="codex 설치·로그인 확인")
    rv = sub.add_parser("review", help="대본 검토")
    rv.add_argument("--script", required=True)
    rv.add_argument("--round", type=int, choices=[1, 2], required=True)
    rv.add_argument("--out", required=True)
    rv.add_argument("--prev", help="1차 검토 JSON (2차에서)")
    rv.add_argument("--applied", help="1차 반영표 (2차에서)")
    rv.add_argument("--model", help="Codex 모델 지정(생략하면 Codex 기본값)")
    rv.add_argument("--timeout", type=int, default=600)
    a = p.parse_args()
    sys.exit({"check": cmd_check, "review": cmd_review}[a.cmd](a))


if __name__ == "__main__":
    main()
