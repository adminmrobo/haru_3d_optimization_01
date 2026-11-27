"""부별 페이지 만들기 — 틀에 머리글·실험 데이터·대사·그림·장면 코드를 넣는다.

순서 (저장소 맨 위 폴더에서)
  1) python3 tools/experiment.py      # data/opt_run.json (시드 2026)
  2) python3 tools/sprites.py         # 캐릭터 팩 → data/sprites.json (../fruitfly-lab-expressions 필요)
  3) python3 tools/build_page.py      # index.html (1부), part2/index.html … (대사 파일이 있는 부만)

1부 = 저장소 루트, 2~6부 = partN/. 머리글은 tools/header.py (EP.04 2부 형식).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import header as H  # noqa: E402

LAB = H.LAB_URL
run = json.load(open("data/opt_run.json", encoding="utf-8"))
sprites = open("data/sprites.json", encoding="utf-8").read()
WHO = {"sia": "인턴 시아", "moa": "인턴 모아"}

# 부마다 바뀌는 것
CFG = {
    1: {
        "desc": "박사의 첫 과제: 안개 낀 그릇 모양 언덕 f(x, z) = x² + 3z²의 (2, 1)에서 인턴 시아가 360방향을 재 가장 가파른 방향 56°와 기울기 길이 7.211을 찾고, 보폭 0.01로 손으로 잰 기울기의 오차 0.032를 확인합니다.",
        "ttl_sub": "발밑만 보고 가장 가파른 방향 찾기",
        "code": [["import numpy as np", ""],
                 ["f = lambda x, z: x**2 + 3*z**2", "# 그릇 모양 언덕"],
                 ["g = np.array([2*x, 6*z])", "# (2, 1)에서 (4, 6)"],
                 ["norm = np.linalg.norm(g)", "# 7.211"],
                 ["angle = np.degrees(np.arctan2(g[1], g[0]))", "# 56.3°"],
                 ["rates = [g @ [np.cos(t), np.sin(t)] for t in thetas]", "# 360방향"],
                 ["est = (f(x + h, z) - f(x, z)) / h", "# 앞쪽 차분"],
                 ["down = -g", "# 2부: 가장 가파른 내리막"]],
        "code_by": {},
        "alt": ["그릇 모양 언덕 f = x² + 3z²의 (2, 1)에 선 시아. 바닥 위 빨간 기울기 화살표는 56° 방향, 길이 7.211.",
                "방향을 1°씩 360번 돌려 잰 오르는 정도 곡선. 꼭대기 56°에서 7.211, 반대쪽 236°에서 −7.211.",
                "x 방향만 4, z 방향만 6, 기울기 방향 7.211, 반대 방향 −7.211.",
                "x 방향 단면의 기울기 4와 z 방향 단면의 기울기 6을 이어 붙이면 바닥 위 화살표 ∇f = (4, 6).",
                "앞쪽 차분 오차: 보폭 0.1 → 0.316, 0.01 → 0.032, 0.001 → 0.003.",
                "1부 결과: 기울기 길이 7.211, 가장 가파른 방향 56°, 보폭 0.01 오차 0.032.",
                "화살표를 뒤집은 −∇f가 가장 가파른 내리막. 2부에서 그릇을 굴립니다."],
        "note": "하루·시아·박사 그림: 캐릭터 팩 <a href=\"https://adminmrobo.github.io/fruitfly-lab-expressions/\">fruitfly-lab-expressions</a>. 모든 숫자는 <code>tools/experiment.py</code>(시드 2026)를 실행한 결과입니다(기울기 (4, 6) · 길이 7.211 · 56.3° · 360방향 꼭대기 56° · 앞쪽 차분 오차 0.316 · 0.032 · 0.003). 그릇 곡면·단면·방향 곡선은 같은 식으로 페이지 안에서 계산합니다. 언덕은 하루 실험실의 예시 함수입니다.",
        "footer": "출발 자료: 인포그래픽 「Gradient, Jacobian and Hessian」(@askwhyvalley 표기)·「The Del Operator」. 원본 그림과 숫자는 쓰지 않았고, 예시 함수를 새로 정해 다시 계산했습니다."
                  " · 경사하강의 출처: A.-L. Cauchy, 1847."
                  " · <a href=\"https://www.ahnboat.xyz/\">AHNBOAT LAB</a> · 그림: <a href=\"https://adminmrobo.github.io/fruitfly-lab-expressions/\">캐릭터 팩</a>"
                  " · Reon Ahn's Page © 2022 Reon Ahn · <a href=\"https://creativecommons.org/licenses/by-nc/4.0/deed.ko\">CC BY-NC 4.0</a>",
        "end": lambda r: {
            "title": "1부 CLEAR!", "sub": "기울기 나침반 · 박사의 과제 1/6 통과",
            "cards": [{"name": "기울기 길이", "val": f"{r['part1']['norm']:.3f}", "note": "|∇f| · 점 (2, 1)", "col": "plain"},
                      {"name": "가장 가파른 방향", "val": f"{r['part1']['scan_best_deg']}°", "note": "360방향 중 꼭대기", "col": "drop"},
                      {"name": "보폭 0.01 오차", "val": f"{r['part1']['fd']['0.01']['err']:.3f}", "note": "손으로 잰 기울기", "col": "sum"}]
                     + [{"name": f"{i}부 · {H.PARTS[i - 1]['name']}", "lock": True, "lockNote": f"{i}부에서 열려요"} for i in range(2, 7)],
            "gotText": "과제 1 / 6 통과!",
            "line": "1부 통과! 기울기 나침반을 얻었어요. 2부에서 그릇을 굴려 봐요!",
            "links": [["2부로 가기 →", "part2/"], ["↺ 처음부터", ""], ["2층 실험실 ↗", LAB]],
            "alt": "1부 클리어: 기울기 길이 7.211, 가장 가파른 방향 56°, 보폭 0.01 오차 0.032. 2~6부 카드는 잠겨 있습니다."},
    },
}


def built_parts():
    return [p for p in range(1, 7) if os.path.exists(f"data/haru_lines_part{p}.json")]


def build(part, built):
    cfg = CFG[part]
    out = "index.html" if part == 1 else f"part{part}/index.html"
    s = open("tools/page_template.html", encoding="utf-8").read()
    name = H.PARTS[part - 1]["name"]
    s = s.replace("__TITLE__", H.page_title(part))
    s = s.replace("__DESC__", cfg["desc"])
    s = s.replace("__HEADER__", H.header_html(part, built))
    s = s.replace("__TTL__", f'<div class="ttl"><div class="kick">{H.SERIES} · {H.EP} · {part}부</div><b>{name}</b><span>{cfg["ttl_sub"]}</span></div>')
    s = s.replace("__NOTE__", cfg["note"]).replace("__FOOTER__", cfg["footer"])
    s = s.replace("__CODE__", json.dumps(cfg["code"], ensure_ascii=False))
    s = s.replace("__CODE_BY__", json.dumps(cfg["code_by"]))
    s = s.replace("__ALT__", json.dumps(cfg["alt"], ensure_ascii=False))
    s = s.replace("__SCENES__", open(f"tools/scenes_part{part}.js", encoding="utf-8").read())
    s = s.replace("__HARU__", sprites)
    s = s.replace("__DATA__", json.dumps({f"part{part}": run[f"part{part}"]}, ensure_ascii=False, separators=(",", ":")))
    lines = json.load(open(f"data/haru_lines_part{part}.json", encoding="utf-8"))
    exp = json.load(open(f"data/haru_exp_part{part}.json", encoding="utf-8"))
    assert [len(p["lines"]) for p in lines] == [len(e) for e in exp], "대사 수와 표정 수가 다릅니다"
    for p, e in zip(lines, exp):
        p["lines"] = [[l[0], l[1] or l[0]] for l in p["lines"]]          # 읽기용이 비면 화면용과 같게
        p["who"] = [WHO.get(k.split("_")[0], "조수 하루") if "_" in k else "조수 하루" for k in e]
    comic = json.load(open(f"data/comic_part{part}.json", encoding="utf-8"))
    lines = [{"t": comic["t"], "code": [], "who": comic["who"], "lines": [[x, x] for x in comic["lines"]]}] + lines
    exp = [comic["exp"]] + exp
    base = "images/" if part == 1 else "../images/"
    comic["img"] = [x if os.path.exists(f"images/comic/{x}.webp") else None for x in comic["img"]]
    head = (f"const COMIC={json.dumps({k: comic[k] for k in ('img', 'faces', 'alt')}, ensure_ascii=False)},"
            f"COMIC_BASE={json.dumps(base + 'comic/')},COVER_SRC={json.dumps(base + f'cover_part{part}.webp')};\n")
    s = s.replace("__COMIC__", head + open("tools/comic.js", encoding="utf-8").read())
    s = s.replace("__EXP__", json.dumps(exp))
    end = cfg["end"](run)
    end["links"] = [l for l in end["links"] if not (l[1].startswith(("part", "../part")) and int(l[1].rstrip("/")[-1]) not in built)]
    s = s.replace("__END__", f"const END={json.dumps(end, ensure_ascii=False)};\n" + open("tools/end.js", encoding="utf-8").read())
    s = s.replace("__SCRIPT__", json.dumps(lines, ensure_ascii=False, separators=(",", ":")))
    left = [k for k in ("__TITLE__", "__HEADER__", "__SCENES__", "__DATA__", "__SCRIPT__", "__END__") if k in s]
    assert not left, left
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    open(out, "w", encoding="utf-8").write(s)
    print(out, len(s.encode()), "bytes", "· 대사", sum(len(p["lines"]) for p in lines[1:]))


if __name__ == "__main__":
    b = built_parts()
    for p in b:
        if p in CFG:
            build(p, b)
