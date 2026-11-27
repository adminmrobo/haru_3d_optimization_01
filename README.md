# 조수 하루의 3차원 실험실 EP.08 — 박사의 과제: 최적화 연습

박사가 부마다 과제 카드를 내주고, 인턴 시아·모아가 하루 실험실에서 직접 굴려 보는 최적화 연습 6부작입니다.

- 1부 기울기 나침반: `index.html` (공개 · 표지는 3D 장면 캡처 임시본, 만화는 아직 없음, Genspark 그림으로 교체 예정)
- 2~6부: 준비 중

| 부 | 제목 | 핵심 숫자 (재현 코드 출력) |
|---|---|---|
| 1 | 기울기 나침반 | 기울기 길이 7.211 · 가장 가파른 방향 56° · 보폭 0.01 오차 0.032 |
| 2 | 그릇 굴리기 | α 0.25에서 13걸음 · 한계 α 0.333 · α 0.05에서 79걸음 |
| 3 | 휘어짐 재기 | 조건수 25 · 104 → 1걸음 · 바나나 계곡 17,082 → 5걸음 |
| 4 | 울타리 안에서 | 최댓값 1.414 · λ 0.707 · 울타리 따라 64걸음 |
| 5 | 울퉁불퉁 산 | 뉴런 0.608 · 출발점 400곳 중 160곳 전역 바닥 · 골짜기 4종 |
| 6 | 옵티마이저 대회 | Adam 2,530 · 모멘텀 5,580 · 경사하강 11,329걸음 · 산 성공률 0.398 |

## 폴더

- `index.html` — 1부 페이지 (2~6부는 `partN/index.html`)
- `tools/build_page.py` — 틀(`page_template.html`) + 머리글(`header.py`) + 장면(`scenes_partN.js`) + 대사(`data/haru_lines_partN.json`) → 페이지
- `tools/sprites.py` — 캐릭터 팩 → `data/sprites.json`

- `tools/experiment.py` — 실험 재현(시드 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — 구성안
- `docs/genspark_prompts.md` — 표지·만화 이미지 프롬프트

## 다시 만들기

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## 출처

출발 자료: matharium 「Convex Optimization」·「Lagrange Multipliers」, askwhyvalley 「Gradient, Jacobian and Hessian」, 「The Del Operator」, ML Tut 「Mathematics Behind AI」 인포그래픽. 원본 그림은 쓰지 않고, 모든 숫자는 재현 코드로 다시 계산했습니다.

글 · 안상선 ((주)M-Robo 대표) · CC BY-NC 4.0
