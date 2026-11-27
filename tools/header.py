"""회차 머리글 — EP.04 2부(Distance-metrics-tutorial/part2) 형식.

연재 표기 한 줄(kick0) · 회차 제목(h1) · 부 제목(sub0) · 한 줄 소개(lead0)
· 탭(1~6부 + 2층 실험실 ↗) · 오른쪽 표지(images/cover_partN.webp, 16:9).

build_page.py에서 header_html(part, built_parts)를 불러 쓴다.
  python3 tools/header.py  → docs/header_preview.html (6부 머리글 미리보기)
"""
import html
import os

EP = "EP.08"   # EP.07은 지도학습 편(X1·X2·X3)이 먼저 잡음. 바뀌면 여기 한 곳만 고침
SERIES = "조수 하루의 3차원 실험실"
TITLE = "박사의 과제 — 최적화 연습"
LAB_URL = "https://adminmrobo.github.io/ahn_boat_lab_town/haru3d.html"

PARTS = [
    {"name": "기울기 나침반",
     "lead": "안개 낀 언덕에서 발밑만 보고 가장 가파른 방향을 찾아요. 시아가 360방향을 하나씩 재 봐요.",
     "alt": "안개 낀 언덕에서 시아가 빛나는 나침반을 들고, 하루가 바닥 격자 위 빨간 기울기 화살표를 가리키는 픽셀아트 표지"},
    {"name": "그릇 굴리기",
     "lead": "공을 그릇 바닥까지 가장 적은 걸음으로 굴려요. 모아가 한 걸음 크기를 여섯 가지로 바꿔 봐요.",
     "alt": "커다란 그릇 안으로 색색의 공이 굴러 내려가고 하나는 튕겨 나가며, 모아와 하루가 초시계를 든 픽셀아트 표지"},
    {"name": "휘어짐 재기",
     "lead": "길쭉한 그릇과 바나나 계곡에서 지그재그를 없애요. 시아가 헤시안으로 휘어짐을 재요.",
     "alt": "길쭉한 그릇에서 지그재그로 튀는 공과 곧게 내려가는 공, 휘어짐 자를 든 시아와 하루의 픽셀아트 표지"},
    {"name": "울타리 안에서",
     "lead": "원형 울타리 밖으로 나가지 않고 가장 높은 곳을 찾아요. 모아가 라그랑주 승수로 풀어요.",
     "alt": "기울어진 판 위 원형 울타리를 따라 오르는 모아와, 꼭대기에서 나란히 선 두 화살표를 가리키는 하루의 픽셀아트 표지"},
    {"name": "울퉁불퉁 산",
     "lead": "물결 뉴런 하나를 맞히는데 골짜기가 여럿이에요. 시아가 출발점 400곳에서 굴려 봐요.",
     "alt": "골짜기가 여럿인 울퉁불퉁한 지형 위로 작은 구슬들이 흩어져 멈추고, 시아와 하루가 내려다보는 픽셀아트 표지"},
    {"name": "옵티마이저 대회",
     "lead": "시아팀과 모아팀이 바나나 계곡과 울퉁불퉁 산에서 겨뤄요. 심판은 박사님이에요.",
     "alt": "바나나 모양 계곡 경주로에서 빨강·파랑·보라 공이 달리고, 시아·모아가 응원하며 박사가 초시계를 든 픽셀아트 표지"},
]

CSS = """
:root{--ink:#18202c;--mute:#6b7686;--line:#e3e8ef}
header{padding:22px max(3vw,16px) 12px;border-bottom:1px solid var(--line)}
header h1{margin:6px 0 2px;font-size:clamp(22px,3vw,30px);line-height:1.2}
.kick0{font:700 12px ui-monospace,Menlo,monospace;letter-spacing:.08em;color:#957cc9}
.sub0{font:800 17px system-ui;color:#18202c;margin-bottom:8px}
.lead0{margin:0 0 12px;color:var(--mute);max-width:56ch;font-size:14px}
.hero{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:18px;align-items:center}
.hero img{width:100%;height:auto;aspect-ratio:16/9;border-radius:12px;border:1px solid var(--line);display:block;background:#f5f7fa}
.parts{display:flex;gap:8px;margin-top:10px;flex-wrap:wrap}
.parts a,.parts span{font-size:13px;border:1px solid var(--line);border-radius:99px;padding:6px 12px;text-decoration:none;color:var(--ink);min-height:32px;display:inline-flex;align-items:center}
.parts .on{background:var(--ink);color:#fff;border-color:var(--ink)}
.parts .soon{color:var(--mute);border-style:dashed}
.parts .lab{color:var(--mute)}
@media (max-width:900px){.hero{grid-template-columns:1fr}.hero img{max-width:520px}}
""".strip()


def part_href(frm, to):
    """frm 부의 페이지에서 to 부 페이지로 가는 상대 주소 (1부 = 저장소 루트, 2~6부 = partN/)."""
    root = "./" if frm == 1 else "../"
    return root if to == 1 else f"{root}part{to}/"


def page_title(part):
    return f"하루의 실험실 {EP} {part}부 : {TITLE} — {PARTS[part - 1]['name']}"


def header_html(part, built=range(1, 7)):
    """part: 지금 페이지(1~6). built: 이미 공개한 부 — 나머지 탭은 점선 '준비 중'."""
    p = PARTS[part - 1]
    tabs = []
    for i, q in enumerate(PARTS, 1):
        label = f"{i}부 · {q['name']}"
        if i == part:
            tabs.append(f'<span class="on">{label}</span>')
        elif i in built:
            tabs.append(f'<a href="{part_href(part, i)}">{label}</a>')
        else:
            tabs.append(f'<span class="soon">{label}</span>')
    tabs.append(f'<a class="lab" href="{LAB_URL}">2층 실험실 ↗</a>')
    img = ("images/" if part == 1 else "../images/") + f"cover_part{part}.webp"
    return (
        "<header>\n"
        '  <div class="hero"><div>\n'
        f'  <div class="kick0">{SERIES} · {EP}</div>\n'
        f"  <h1>{html.escape(TITLE)}</h1>\n"
        f'  <div class="sub0">{part}부 · {p["name"]}</div>\n'
        f'  <p class="lead0">{html.escape(p["lead"])}</p>\n'
        f'  <div class="parts">{"".join(tabs)}</div>\n'
        f'  </div><img src="{img}" alt="{html.escape(p["alt"])}" width="960" height="540"></div>\n'
        "</header>"
    )


def preview():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    blocks = []
    for k in range(1, 7):
        h = header_html(k, built=range(1, k + 1))
        h = h.replace('src="images/', 'src="../images/')   # docs/ 기준
        blocks.append(f'<p class="cap">{k}부 페이지 머리글 (1~{k}부 공개 가정)</p>\n{h}')
    doc = ("<!DOCTYPE html>\n<html lang=\"ko\"><head><meta charset=\"utf-8\">"
           "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">"
           f"<title>{EP} 머리글 미리보기</title><style>\n"
           "body{margin:0;background:#fff;color:#18202c;font:15px/1.6 \"Pretendard\",\"Apple SD Gothic Neo\",\"Noto Sans KR\",system-ui,sans-serif}\n"
           ".cap{margin:18px max(3vw,16px) 0;font:12px ui-monospace,Menlo,monospace;color:#e4572e}\n"
           f"{CSS}\n</style></head><body>\n" + "\n".join(blocks) + "\n</body></html>\n")
    out = os.path.join(root, "docs", "header_preview.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(doc)
    print(out)


if __name__ == "__main__":
    preview()
