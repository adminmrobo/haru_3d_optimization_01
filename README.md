**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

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

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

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

---

<a id="en"></a>

# Haru's 3D Lab EP.08 — Doctor's Assignment: Optimization Practice

A six-part optimization practice series in which the Doctor hands out an assignment card for each part and interns Sia and Moa roll the balls themselves in Haru's lab.

- Part 1 Gradient Compass: `index.html` (public · cover is a temporary capture of the 3D scene, comic not yet made, to be replaced with Genspark art)
- Parts 2–6: in preparation

| Part | Title | Key numbers (reproduction code output) |
|---|---|---|
| 1 | Gradient Compass | Gradient length 7.211 · steepest direction 56° · error at step 0.01 is 0.032 |
| 2 | Rolling in a Bowl | 13 steps at α 0.25 · limit α 0.333 · 79 steps at α 0.05 |
| 3 | Measuring Curvature | Condition number 25 · 104 → 1 step · banana valley 17,082 → 5 steps |
| 4 | Inside the Fence | Maximum 1.414 · λ 0.707 · 64 steps along the fence |
| 5 | Bumpy Mountains | Neuron 0.608 · 160 of 400 starting points reach the global bottom · 4 kinds of valleys |
| 6 | Optimizer Contest | Adam 2,530 · Momentum 5,580 · Gradient descent 11,329 steps · Hill-climb success rate 0.398 |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: on your first visit to the Korean page, if your browser language is a supported one, you're moved to that language edition. Opening a translated address opens it as is.
- Adding `?lang=en` (or similar) to the end of the address opens that language directly.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Folders

- `index.html` — Part 1 page (Parts 2–6 are `partN/index.html`)
- `tools/build_page.py` — template (`page_template.html`) + header (`header.py`) + scene (`scenes_partN.js`) + lines (`data/haru_lines_partN.json`) → page
- `tools/sprites.py` — character pack → `data/sprites.json`

- `tools/experiment.py` — experiment reproduction (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — series outline
- `docs/genspark_prompts.md` — image prompts for the cover and comics

## How to rebuild

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Sources

Source material: matharium “Convex Optimization” and “Lagrange Multipliers,” askwhyvalley “Gradient, Jacobian and Hessian,” “The Del Operator,” and the ML Tut “Mathematics Behind AI” infographic. No original figures were used, and all numbers were recalculated with reproduction code.

Written by Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0

---

<a id="zh"></a>

# 哈鲁的三维实验室 EP.08 — 博士的课题：优化练习

这是博士每部分发放课题卡，实习生西娅、茉雅在哈鲁实验室亲自滚动体验的优化练习六部曲。

- 第1部分梯度指南针：`index.html`（已公开 · 封面为3D场景截图临时版，漫画尚未制作，计划用Genspark图像替换）
- 第2~6部分：筹备中

| 部分 | 标题 | 核心数字（复现代码输出） |
|---|---|---|
| 1 | 梯度指南针 | 梯度长度7.211 · 最陡方向56° · 步长0.01误差0.032 |
| 2 | 滚碗 | α 0.25时13步 · 极限α 0.333 · α 0.05时79步 |
| 3 | 测弯曲 | 条件数25 · 104 → 1步 · 香蕉山谷17,082 → 5步 |
| 4 | 在围栏内 | 最大值1.414 · λ 0.707 · 沿围栏64步 |
| 5 | 崎岖山 | 神经元0.608 · 400个起点中160个到达全局底部 · 4种低谷 |
| 6 | 优化器大赛 | Adam 2,530 · 动量5,580 · 梯度下降11,329步 · 山上成功率0.398 |

## 语言

本系列可以阅读韩语原版和6种外语版。

- 选择方法：从页面顶部菜单的🌐语言选择框或右下角🌐横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言受支持，会切换到该语言版。通过翻译版地址进入则直接打开。
- 在网址末尾加上`?lang=en`等，即可直接以该语言打开。
- 语言版文件名为`名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## 文件夹

- `index.html` — 第1部分页面（第2~6部分为`partN/index.html`）
- `tools/build_page.py` — 模板(`page_template.html`) + 页眉(`header.py`) + 场景(`scenes_partN.js`) + 台词(`data/haru_lines_partN.json`) → 页面
- `tools/sprites.py` — 角色包 → `data/sprites.json`

- `tools/experiment.py` — 实验复现（种子2026）。`python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — 构成方案
- `docs/genspark_prompts.md` — 封面·漫画图像提示词

## 重新制作

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## 出处

出处素材：matharium「Convex Optimization」·「Lagrange Multipliers」、askwhyvalley「Gradient, Jacobian and Hessian」、「The Del Operator」、ML Tut「Mathematics Behind AI」信息图。未使用原图，所有数字均通过复现代码重新计算。

文 · 安相善（(株)M-Robo 社长）· CC BY-NC 4.0

---

<a id="ja"></a>

# ハルの3次元実験室 EP.08 — 博士の課題：最適化の練習

博士が各部で課題カードを出し、インターンのシアとモアがハルの実験室で実際に転がしてみる、最適化の練習6部作です。

- 第1部 勾配コンパス：`index.html`（公開・表紙は3Dシーンのキャプチャによる仮版、漫画はまだなし、Gensparkの絵に差し替え予定）
- 第2〜6部：準備中

| 部 | タイトル | 主な数字（再現コードの出力） |
|---|---|---|
| 1 | 勾配コンパス | 勾配の長さ 7.211 ・ いちばん急な方向 56° ・ 歩幅0.01の誤差 0.032 |
| 2 | お椀を転がす | α 0.25 で13歩 ・ 限界 α 0.333 ・ α 0.05 で79歩 |
| 3 | 曲がりを測る | 条件数 25 ・ 104 → 1歩 ・ バナナの谷 17,082 → 5歩 |
| 4 | 柵の中で | 最大値 1.414 ・ λ 0.707 ・ 柵に沿って64歩 |
| 5 | でこぼこ山 | ニューロン 0.608 ・ 出発点400か所中160か所が全体の底 ・ 谷の4種 |
| 6 | オプティマイザー大会 | Adam 2,530 ・ モーメンタム 5,580 ・ 勾配降下 11,329歩 ・ 山の成功率 0.398 |

## 言語

このシリーズは韓国語の原本と外国語版6言語で見られます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語であればその言語版に移ります。翻訳版のアドレスで開いた場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## フォルダ

- `index.html` — 第1部のページ（第2〜6部は `partN/index.html`）
- `tools/build_page.py` — 枠（`page_template.html`）＋ヘッダー（`header.py`）＋シーン（`scenes_partN.js`）＋セリフ（`data/haru_lines_partN.json`）→ ページ
- `tools/sprites.py` — キャラクターパック → `data/sprites.json`

- `tools/experiment.py` — 実験の再現（シード2026）。`python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — 構成案
- `docs/genspark_prompts.md` — 表紙・漫画の画像プロンプト

## 作り直す

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## 出典

出典資料：matharium「Convex Optimization」・「Lagrange Multipliers」、askwhyvalley「Gradient, Jacobian and Hessian」、「The Del Operator」、ML Tut「Mathematics Behind AI」のインフォグラフィック。元の図は使わず、すべての数字は再現コードで計算し直しました。

文 · アン・サンソン（(株)M-Robo 代表） · CC BY-NC 4.0

---

<a id="uz"></a>

# Yordamchi Haruning 3D laboratoriyasi EP.08 — Doktorning vazifasi: optimallashtirish mashqi

Doktor har bir qismda vazifa kartasini beradi, stajyor Sia va Moa esa Haruning laboratoriyasida bevosita dumalatib ko‘radigan 6 qismli optimallashtirish mashqi.

- 1-qism Gradient kompasi: `index.html` (ochiq · muqova 3D sahnadan vaqtinchalik olingan, komiks hali yo‘q, Genspark rasmi bilan almashtiriladi)
- 2–6-qismlar: tayyorlanmoqda

| Qism | Sarlavha | Asosiy raqamlar (qayta ishlab chiqarish kodi chiqishi) |
|---|---|---|
| 1 | Gradient kompasi | gradient uzunligi 7.211 · eng tik yo‘nalish 56° · qadam 0.01 xatosi 0.032 |
| 2 | Kosada dumalatish | α 0.25 da 13 qadam · chegara α 0.333 · α 0.05 da 79 qadam |
| 3 | Egrilikni o‘lchash | shartlilik 25 · 104 → 1 qadam · banan vodiysi 17,082 → 5 qadam |
| 4 | To‘siq ichida | maksimum 1.414 · λ 0.707 · to‘siq bo‘ylab 64 qadam |
| 5 | Notekis tog‘ | neyron 0.608 · 400 boshlang‘ich nuqtadan 160 tasi global taglikka · 4 xil vodiy |
| 6 | Optimizator musobaqasi | Adam 2,530 · Momentum 5,580 · Gradient descent 11,329 qadam · Togʻ muvaffaqiyat darajasi 0.398 |

## Til

Bu seriyani koreys tilidagi asl nusxa va 6 ta chet tilidagi tarjimada ko‘rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili orqali kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tilli fayllar `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Papkalar

- `index.html` — 1-qism sahifasi (2–6-qismlar `partN/index.html`)
- `tools/build_page.py` — shablon (`page_template.html`) + sarlavha (`header.py`) + sahna (`scenes_partN.js`) + replikalar (`data/haru_lines_partN.json`) → sahifa
- `tools/sprites.py` — xarakter to‘plami → `data/sprites.json`

- `tools/experiment.py` — tajribani qayta ishlab chiqarish (urug‘ 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — loyiha rejasi
- `docs/genspark_prompts.md` — muqova va komiks rasmlari uchun promptlar

## Qayta yaratish

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Manba

Manbalar: matharium «Convex Optimization» va «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», ML Tut «Mathematics Behind AI» infografikalari. Asl rasmlar ishlatilmagan, barcha raqamlar qayta ishlab chiqarish kodi bilan qayta hisoblangan.

Matn · Ahn Sangsun ((M-Robo kompaniyasi rahbari) · CC BY-NC 4.0

---

<a id="ru"></a>

# Трёхмерная лаборатория Хару EP.08 — Задание Доктора: упражнение на оптимизацию

Шеститомный цикл упражнений на оптимизацию: Доктор выдаёт карточку задания для каждой части, а стажёрки Сия и Моа катают шарики в лаборатории Хару.

- Часть 1 Компас градиента: `index.html` (открыта · обложка — временный снимок 3D-сцены, комикса пока нет, будет заменён рисунками Genspark)
- Части 2–6: в подготовке

| Часть | Название | Ключевые числа (вывод кода воспроизведения) |
|---|---|---|
| 1 | Компас градиента | Длина градиента 7.211 · самое крутое направление 56° · ошибка при шаге 0.01 — 0.032 |
| 2 | Катание по чаше | 13 шагов при α 0.25 · предел α 0.333 · 79 шагов при α 0.05 |
| 3 | Измерение изгиба | Число обусловленности 25 · 104 → 1 шаг · долина-банан 17 082 → 5 шагов |
| 4 | Внутри ограды | Максимум 1.414 · λ 0.707 · 64 шага вдоль ограды |
| 5 | Горная местность с буграми | Нейрон 0.608 · 160 из 400 стартов в глобальном минимуме · 4 типа долин |
| 6 | Турнир оптимизаторов | Adam 2,530 · Моментум 5,580 · Градиентный спуск 11,329 шагов · Успешность восхождения 0.398 |

## Язык

Этот цикл можно смотреть на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле языка 🌐 или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом заходе на корейскую страницу, если язык браузера поддерживается, страница откроется в этой языковой версии. Если вы зашли по адресу перевода, открывается она.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` (или другой код).
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Папки

- `index.html` — страница части 1 (части 2–6 — `partN/index.html`)
- `tools/build_page.py` — шаблон (`page_template.html`) + колонтитул (`header.py`) + сцены (`scenes_partN.js`) + реплики (`data/haru_lines_partN.json`) → страница
- `tools/sprites.py` — набор персонажей → `data/sprites.json`

- `tools/experiment.py` — воспроизведение эксперимента (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — план структуры
- `docs/genspark_prompts.md` — промпты для обложек и комиксов

## Пересборка

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Источник

Исходные материалы: matharium «Convex Optimization» и «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», инфографика ML Tut «Mathematics Behind AI». Исходные рисунки не использованы, все числа пересчитаны воспроизводимым кодом.

Текст · Ahn Sangsun (генеральный директор M-Robo) · CC BY-NC 4.0

---

<a id="vi"></a>

# Phòng thí nghiệm 3D của trợ lý Haru EP.08 — Bài tập của Tiến sĩ: Luyện tối ưu hóa

Loạt 6 phần luyện tối ưu hóa: mỗi phần Tiến sĩ giao một thẻ bài tập, và thực tập sinh Sia, Moa tự lăn thử trong phòng thí nghiệm của Haru.

- Phần 1 La bàn độ dốc: `index.html` (công khai · bìa là ảnh chụp cảnh 3D tạm thời, chưa có truyện tranh, sẽ thay bằng tranh Genspark)
- Phần 2–6: đang chuẩn bị

| Phần | Tiêu đề | Số liệu chính (kết quả mã tái lập) |
|---|---|---|
| 1 | La bàn độ dốc | Độ dài gradient 7.211 · hướng dốc nhất 56° · sai số bước 0.01 là 0.032 |
| 2 | Lăn bát | Với α 0.25 cần 13 bước · giới hạn α 0.333 · với α 0.05 cần 79 bước |
| 3 | Đo độ cong | Số điều kiện 25 · 104 → 1 bước · thung lũng chuối 17,082 → 5 bước |
| 4 | Trong hàng rào | Cực đại 1.414 · λ 0.707 · đi theo hàng rào 64 bước |
| 5 | Núi gập ghềnh | Neuron 0.608 · 160 trên 400 điểm xuất phát tới đáy toàn cục · 4 loại thung lũng |
| 6 | Đại hội tối ưu | Adam 2.530 · Momentum 5.580 · Gradient descent 11.329 bước · Tỷ lệ thành công trên núi 0.398 |

## Ngôn ngữ

Loạt này có bản tiếng Hàn gốc và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Thư mục

- `index.html` — trang Phần 1 (Phần 2–6 là `partN/index.html`)
- `tools/build_page.py` — khung (`page_template.html`) + đầu trang (`header.py`) + cảnh (`scenes_partN.js`) + lời thoại (`data/haru_lines_partN.json`) → trang
- `tools/sprites.py` — bộ nhân vật → `data/sprites.json`

- `tools/experiment.py` — tái lập thí nghiệm (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — kế hoạch cấu trúc
- `docs/genspark_prompts.md` — prompt ảnh bìa và truyện tranh

## Làm lại

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Nguồn

Tư liệu gốc: matharium «Convex Optimization» và «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», infographic «Mathematics Behind AI» của ML Tut. Không dùng hình gốc; mọi số đều được tính lại bằng mã tái lập.

Văn bản · Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0

---

<a id="en"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Haru's 3D Lab EP.08 — Doctor's Assignment: Optimization Practice

A six-part optimization practice series in which the Doctor hands out an assignment card for each part and interns Sia and Moa roll the balls themselves in Haru's lab.

- Part 1 Gradient Compass: `index.html` (public · cover is a temporary capture of the 3D scene, comic not yet made, to be replaced with Genspark art)
- Parts 2–6: in preparation

| Part | Title | Key numbers (reproduction code output) |
|---|---|---|
| 1 | Gradient Compass | Gradient length 7.211 · steepest direction 56° · error at step 0.01 is 0.032 |
| 2 | Rolling in a Bowl | 13 steps at α 0.25 · limit α 0.333 · 79 steps at α 0.05 |
| 3 | Measuring Curvature | Condition number 25 · 104 → 1 step · banana valley 17,082 → 5 steps |
| 4 | Inside the Fence | Maximum 1.414 · λ 0.707 · 64 steps along the fence |
| 5 | Bumpy Mountains | Neuron 0.608 · 160 of 400 starting points reach the global bottom · 4 kinds of valleys |
| 6 | Optimizer Contest | Adam 2,530 · Momentum 5,580 · Gradient descent 11,329 steps · Hill-climb success rate 0.398 |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: on your first visit to the Korean page, if your browser language is a supported one, you're moved to that language edition. Opening a translated address opens it as is.
- Adding `?lang=en` (or similar) to the end of the address opens that language directly.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Folders

- `index.html` — Part 1 page (Parts 2–6 are `partN/index.html`)
- `tools/build_page.py` — template (`page_template.html`) + header (`header.py`) + scene (`scenes_partN.js`) + lines (`data/haru_lines_partN.json`) → page
- `tools/sprites.py` — character pack → `data/sprites.json`

- `tools/experiment.py` — experiment reproduction (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — series outline
- `docs/genspark_prompts.md` — image prompts for the cover and comics

## How to rebuild

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Sources

Source material: matharium “Convex Optimization” and “Lagrange Multipliers,” askwhyvalley “Gradient, Jacobian and Hessian,” “The Del Operator,” and the ML Tut “Mathematics Behind AI” infographic. No original figures were used, and all numbers were recalculated with reproduction code.

Written by Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0

---

<a id="en"></a>

# Haru's 3D Lab EP.08 — Doctor's Assignment: Optimization Practice

A six-part optimization practice series in which the Doctor hands out an assignment card for each part and interns Sia and Moa roll the balls themselves in Haru's lab.

- Part 1 Gradient Compass: `index.html` (public · cover is a temporary capture of the 3D scene, comic not yet made, to be replaced with Genspark art)
- Parts 2–6: in preparation

| Part | Title | Key numbers (reproduction code output) |
|---|---|---|
| 1 | Gradient Compass | Gradient length 7.211 · steepest direction 56° · error at step 0.01 is 0.032 |
| 2 | Rolling in a Bowl | 13 steps at α 0.25 · limit α 0.333 · 79 steps at α 0.05 |
| 3 | Measuring Curvature | Condition number 25 · 104 → 1 step · banana valley 17,082 → 5 steps |
| 4 | Inside the Fence | Maximum 1.414 · λ 0.707 · 64 steps along the fence |
| 5 | Bumpy Mountains | Neuron 0.608 · 160 of 400 starting points reach the global bottom · 4 kinds of valleys |
| 6 | Optimizer Contest | Adam 2,530 · Momentum 5,580 · Gradient descent 11,329 steps · Hill-climb success rate 0.398 |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: on your first visit to the Korean page, if your browser language is a supported one, you're moved to that language edition. Opening a translated address opens it as is.
- Adding `?lang=en` (or similar) to the end of the address opens that language directly.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Folders

- `index.html` — Part 1 page (Parts 2–6 are `partN/index.html`)
- `tools/build_page.py` — template (`page_template.html`) + header (`header.py`) + scene (`scenes_partN.js`) + lines (`data/haru_lines_partN.json`) → page
- `tools/sprites.py` — character pack → `data/sprites.json`

- `tools/experiment.py` — experiment reproduction (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — series outline
- `docs/genspark_prompts.md` — image prompts for the cover and comics

## How to rebuild

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Sources

Source material: matharium “Convex Optimization” and “Lagrange Multipliers,” askwhyvalley “Gradient, Jacobian and Hessian,” “The Del Operator,” and the ML Tut “Mathematics Behind AI” infographic. No original figures were used, and all numbers were recalculated with reproduction code.

Written by Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0

---

<a id="zh"></a>

# 哈鲁的三维实验室 EP.08 — 博士的课题：优化练习

这是博士每部分发放课题卡，实习生西娅、茉雅在哈鲁实验室亲自滚动体验的优化练习六部曲。

- 第1部分梯度指南针：`index.html`（已公开 · 封面为3D场景截图临时版，漫画尚未制作，计划用Genspark图像替换）
- 第2~6部分：筹备中

| 部分 | 标题 | 核心数字（复现代码输出） |
|---|---|---|
| 1 | 梯度指南针 | 梯度长度7.211 · 最陡方向56° · 步长0.01误差0.032 |
| 2 | 滚碗 | α 0.25时13步 · 极限α 0.333 · α 0.05时79步 |
| 3 | 测弯曲 | 条件数25 · 104 → 1步 · 香蕉山谷17,082 → 5步 |
| 4 | 在围栏内 | 最大值1.414 · λ 0.707 · 沿围栏64步 |
| 5 | 崎岖山 | 神经元0.608 · 400个起点中160个到达全局底部 · 4种低谷 |
| 6 | 优化器大赛 | Adam 2,530 · 动量5,580 · 梯度下降11,329步 · 山上成功率0.398 |

## 语言

本系列可以阅读韩语原版和6种外语版。

- 选择方法：从页面顶部菜单的🌐语言选择框或右下角🌐横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言受支持，会切换到该语言版。通过翻译版地址进入则直接打开。
- 在网址末尾加上`?lang=en`等，即可直接以该语言打开。
- 语言版文件名为`名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## 文件夹

- `index.html` — 第1部分页面（第2~6部分为`partN/index.html`）
- `tools/build_page.py` — 模板(`page_template.html`) + 页眉(`header.py`) + 场景(`scenes_partN.js`) + 台词(`data/haru_lines_partN.json`) → 页面
- `tools/sprites.py` — 角色包 → `data/sprites.json`

- `tools/experiment.py` — 实验复现（种子2026）。`python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — 构成方案
- `docs/genspark_prompts.md` — 封面·漫画图像提示词

## 重新制作

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## 出处

出处素材：matharium「Convex Optimization」·「Lagrange Multipliers」、askwhyvalley「Gradient, Jacobian and Hessian」、「The Del Operator」、ML Tut「Mathematics Behind AI」信息图。未使用原图，所有数字均通过复现代码重新计算。

文 · 安相善（(株)M-Robo 社长）· CC BY-NC 4.0

---

<a id="ja"></a>

# ハルの3次元実験室 EP.08 — 博士の課題：最適化の練習

博士が各部で課題カードを出し、インターンのシアとモアがハルの実験室で実際に転がしてみる、最適化の練習6部作です。

- 第1部 勾配コンパス：`index.html`（公開・表紙は3Dシーンのキャプチャによる仮版、漫画はまだなし、Gensparkの絵に差し替え予定）
- 第2〜6部：準備中

| 部 | タイトル | 主な数字（再現コードの出力） |
|---|---|---|
| 1 | 勾配コンパス | 勾配の長さ 7.211 ・ いちばん急な方向 56° ・ 歩幅0.01の誤差 0.032 |
| 2 | お椀を転がす | α 0.25 で13歩 ・ 限界 α 0.333 ・ α 0.05 で79歩 |
| 3 | 曲がりを測る | 条件数 25 ・ 104 → 1歩 ・ バナナの谷 17,082 → 5歩 |
| 4 | 柵の中で | 最大値 1.414 ・ λ 0.707 ・ 柵に沿って64歩 |
| 5 | でこぼこ山 | ニューロン 0.608 ・ 出発点400か所中160か所が全体の底 ・ 谷の4種 |
| 6 | オプティマイザー大会 | Adam 2,530 ・ モーメンタム 5,580 ・ 勾配降下 11,329歩 ・ 山の成功率 0.398 |

## 言語

このシリーズは韓国語の原本と外国語版6言語で見られます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語であればその言語版に移ります。翻訳版のアドレスで開いた場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## フォルダ

- `index.html` — 第1部のページ（第2〜6部は `partN/index.html`）
- `tools/build_page.py` — 枠（`page_template.html`）＋ヘッダー（`header.py`）＋シーン（`scenes_partN.js`）＋セリフ（`data/haru_lines_partN.json`）→ ページ
- `tools/sprites.py` — キャラクターパック → `data/sprites.json`

- `tools/experiment.py` — 実験の再現（シード2026）。`python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — 構成案
- `docs/genspark_prompts.md` — 表紙・漫画の画像プロンプト

## 作り直す

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## 出典

出典資料：matharium「Convex Optimization」・「Lagrange Multipliers」、askwhyvalley「Gradient, Jacobian and Hessian」、「The Del Operator」、ML Tut「Mathematics Behind AI」のインフォグラフィック。元の図は使わず、すべての数字は再現コードで計算し直しました。

文 · アン・サンソン（(株)M-Robo 代表） · CC BY-NC 4.0

---

<a id="uz"></a>

# Yordamchi Haruning 3D laboratoriyasi EP.08 — Doktorning vazifasi: optimallashtirish mashqi

Doktor har bir qismda vazifa kartasini beradi, stajyor Sia va Moa esa Haruning laboratoriyasida bevosita dumalatib ko‘radigan 6 qismli optimallashtirish mashqi.

- 1-qism Gradient kompasi: `index.html` (ochiq · muqova 3D sahnadan vaqtinchalik olingan, komiks hali yo‘q, Genspark rasmi bilan almashtiriladi)
- 2–6-qismlar: tayyorlanmoqda

| Qism | Sarlavha | Asosiy raqamlar (qayta ishlab chiqarish kodi chiqishi) |
|---|---|---|
| 1 | Gradient kompasi | gradient uzunligi 7.211 · eng tik yo‘nalish 56° · qadam 0.01 xatosi 0.032 |
| 2 | Kosada dumalatish | α 0.25 da 13 qadam · chegara α 0.333 · α 0.05 da 79 qadam |
| 3 | Egrilikni o‘lchash | shartlilik 25 · 104 → 1 qadam · banan vodiysi 17,082 → 5 qadam |
| 4 | To‘siq ichida | maksimum 1.414 · λ 0.707 · to‘siq bo‘ylab 64 qadam |
| 5 | Notekis tog‘ | neyron 0.608 · 400 boshlang‘ich nuqtadan 160 tasi global taglikka · 4 xil vodiy |
| 6 | Optimizator musobaqasi | Adam 2,530 · Momentum 5,580 · Gradient descent 11,329 qadam · Togʻ muvaffaqiyat darajasi 0.398 |

## Til

Bu seriyani koreys tilidagi asl nusxa va 6 ta chet tilidagi tarjimada ko‘rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili orqali kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tilli fayllar `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Papkalar

- `index.html` — 1-qism sahifasi (2–6-qismlar `partN/index.html`)
- `tools/build_page.py` — shablon (`page_template.html`) + sarlavha (`header.py`) + sahna (`scenes_partN.js`) + replikalar (`data/haru_lines_partN.json`) → sahifa
- `tools/sprites.py` — xarakter to‘plami → `data/sprites.json`

- `tools/experiment.py` — tajribani qayta ishlab chiqarish (urug‘ 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — loyiha rejasi
- `docs/genspark_prompts.md` — muqova va komiks rasmlari uchun promptlar

## Qayta yaratish

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Manba

Manbalar: matharium «Convex Optimization» va «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», ML Tut «Mathematics Behind AI» infografikalari. Asl rasmlar ishlatilmagan, barcha raqamlar qayta ishlab chiqarish kodi bilan qayta hisoblangan.

Matn · Ahn Sangsun ((M-Robo kompaniyasi rahbari) · CC BY-NC 4.0

---

<a id="ru"></a>

# Трёхмерная лаборатория Хару EP.08 — Задание Доктора: упражнение на оптимизацию

Шеститомный цикл упражнений на оптимизацию: Доктор выдаёт карточку задания для каждой части, а стажёрки Сия и Моа катают шарики в лаборатории Хару.

- Часть 1 Компас градиента: `index.html` (открыта · обложка — временный снимок 3D-сцены, комикса пока нет, будет заменён рисунками Genspark)
- Части 2–6: в подготовке

| Часть | Название | Ключевые числа (вывод кода воспроизведения) |
|---|---|---|
| 1 | Компас градиента | Длина градиента 7.211 · самое крутое направление 56° · ошибка при шаге 0.01 — 0.032 |
| 2 | Катание по чаше | 13 шагов при α 0.25 · предел α 0.333 · 79 шагов при α 0.05 |
| 3 | Измерение изгиба | Число обусловленности 25 · 104 → 1 шаг · долина-банан 17 082 → 5 шагов |
| 4 | Внутри ограды | Максимум 1.414 · λ 0.707 · 64 шага вдоль ограды |
| 5 | Горная местность с буграми | Нейрон 0.608 · 160 из 400 стартов в глобальном минимуме · 4 типа долин |
| 6 | Турнир оптимизаторов | Adam 2,530 · Моментум 5,580 · Градиентный спуск 11,329 шагов · Успешность восхождения 0.398 |

## Язык

Этот цикл можно смотреть на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле языка 🌐 или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом заходе на корейскую страницу, если язык браузера поддерживается, страница откроется в этой языковой версии. Если вы зашли по адресу перевода, открывается она.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` (или другой код).
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Папки

- `index.html` — страница части 1 (части 2–6 — `partN/index.html`)
- `tools/build_page.py` — шаблон (`page_template.html`) + колонтитул (`header.py`) + сцены (`scenes_partN.js`) + реплики (`data/haru_lines_partN.json`) → страница
- `tools/sprites.py` — набор персонажей → `data/sprites.json`

- `tools/experiment.py` — воспроизведение эксперимента (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — план структуры
- `docs/genspark_prompts.md` — промпты для обложек и комиксов

## Пересборка

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Источник

Исходные материалы: matharium «Convex Optimization» и «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», инфографика ML Tut «Mathematics Behind AI». Исходные рисунки не использованы, все числа пересчитаны воспроизводимым кодом.

Текст · Ahn Sangsun (генеральный директор M-Robo) · CC BY-NC 4.0

---

<a id="vi"></a>

# Phòng thí nghiệm 3D của trợ lý Haru EP.08 — Bài tập của Tiến sĩ: Luyện tối ưu hóa

Loạt 6 phần luyện tối ưu hóa: mỗi phần Tiến sĩ giao một thẻ bài tập, và thực tập sinh Sia, Moa tự lăn thử trong phòng thí nghiệm của Haru.

- Phần 1 La bàn độ dốc: `index.html` (công khai · bìa là ảnh chụp cảnh 3D tạm thời, chưa có truyện tranh, sẽ thay bằng tranh Genspark)
- Phần 2–6: đang chuẩn bị

| Phần | Tiêu đề | Số liệu chính (kết quả mã tái lập) |
|---|---|---|
| 1 | La bàn độ dốc | Độ dài gradient 7.211 · hướng dốc nhất 56° · sai số bước 0.01 là 0.032 |
| 2 | Lăn bát | Với α 0.25 cần 13 bước · giới hạn α 0.333 · với α 0.05 cần 79 bước |
| 3 | Đo độ cong | Số điều kiện 25 · 104 → 1 bước · thung lũng chuối 17,082 → 5 bước |
| 4 | Trong hàng rào | Cực đại 1.414 · λ 0.707 · đi theo hàng rào 64 bước |
| 5 | Núi gập ghềnh | Neuron 0.608 · 160 trên 400 điểm xuất phát tới đáy toàn cục · 4 loại thung lũng |
| 6 | Đại hội tối ưu | Adam 2.530 · Momentum 5.580 · Gradient descent 11.329 bước · Tỷ lệ thành công trên núi 0.398 |

## Ngôn ngữ

Loạt này có bản tiếng Hàn gốc và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Thư mục

- `index.html` — trang Phần 1 (Phần 2–6 là `partN/index.html`)
- `tools/build_page.py` — khung (`page_template.html`) + đầu trang (`header.py`) + cảnh (`scenes_partN.js`) + lời thoại (`data/haru_lines_partN.json`) → trang
- `tools/sprites.py` — bộ nhân vật → `data/sprites.json`

- `tools/experiment.py` — tái lập thí nghiệm (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — kế hoạch cấu trúc
- `docs/genspark_prompts.md` — prompt ảnh bìa và truyện tranh

## Làm lại

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Nguồn

Tư liệu gốc: matharium «Convex Optimization» và «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», infographic «Mathematics Behind AI» của ML Tut. Không dùng hình gốc; mọi số đều được tính lại bằng mã tái lập.

Văn bản · Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 哈鲁的三维实验室 EP.08 — 博士的课题：优化练习

这是博士每部分发放课题卡，实习生西娅、茉雅在哈鲁实验室亲自滚动体验的优化练习六部曲。

- 第1部分梯度指南针：`index.html`（已公开 · 封面为3D场景截图临时版，漫画尚未制作，计划用Genspark图像替换）
- 第2~6部分：筹备中

| 部分 | 标题 | 核心数字（复现代码输出） |
|---|---|---|
| 1 | 梯度指南针 | 梯度长度7.211 · 最陡方向56° · 步长0.01误差0.032 |
| 2 | 滚碗 | α 0.25时13步 · 极限α 0.333 · α 0.05时79步 |
| 3 | 测弯曲 | 条件数25 · 104 → 1步 · 香蕉山谷17,082 → 5步 |
| 4 | 在围栏内 | 最大值1.414 · λ 0.707 · 沿围栏64步 |
| 5 | 崎岖山 | 神经元0.608 · 400个起点中160个到达全局底部 · 4种低谷 |
| 6 | 优化器大赛 | Adam 2,530 · 动量5,580 · 梯度下降11,329步 · 山上成功率0.398 |

## 语言

本系列可以阅读韩语原版和6种外语版。

- 选择方法：从页面顶部菜单的🌐语言选择框或右下角🌐横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言受支持，会切换到该语言版。通过翻译版地址进入则直接打开。
- 在网址末尾加上`?lang=en`等，即可直接以该语言打开。
- 语言版文件名为`名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## 文件夹

- `index.html` — 第1部分页面（第2~6部分为`partN/index.html`）
- `tools/build_page.py` — 模板(`page_template.html`) + 页眉(`header.py`) + 场景(`scenes_partN.js`) + 台词(`data/haru_lines_partN.json`) → 页面
- `tools/sprites.py` — 角色包 → `data/sprites.json`

- `tools/experiment.py` — 实验复现（种子2026）。`python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — 构成方案
- `docs/genspark_prompts.md` — 封面·漫画图像提示词

## 重新制作

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## 出处

出处素材：matharium「Convex Optimization」·「Lagrange Multipliers」、askwhyvalley「Gradient, Jacobian and Hessian」、「The Del Operator」、ML Tut「Mathematics Behind AI」信息图。未使用原图，所有数字均通过复现代码重新计算。

文 · 安相善（(株)M-Robo 社长）· CC BY-NC 4.0

---

<a id="en"></a>

# Haru's 3D Lab EP.08 — Doctor's Assignment: Optimization Practice

A six-part optimization practice series in which the Doctor hands out an assignment card for each part and interns Sia and Moa roll the balls themselves in Haru's lab.

- Part 1 Gradient Compass: `index.html` (public · cover is a temporary capture of the 3D scene, comic not yet made, to be replaced with Genspark art)
- Parts 2–6: in preparation

| Part | Title | Key numbers (reproduction code output) |
|---|---|---|
| 1 | Gradient Compass | Gradient length 7.211 · steepest direction 56° · error at step 0.01 is 0.032 |
| 2 | Rolling in a Bowl | 13 steps at α 0.25 · limit α 0.333 · 79 steps at α 0.05 |
| 3 | Measuring Curvature | Condition number 25 · 104 → 1 step · banana valley 17,082 → 5 steps |
| 4 | Inside the Fence | Maximum 1.414 · λ 0.707 · 64 steps along the fence |
| 5 | Bumpy Mountains | Neuron 0.608 · 160 of 400 starting points reach the global bottom · 4 kinds of valleys |
| 6 | Optimizer Contest | Adam 2,530 · Momentum 5,580 · Gradient descent 11,329 steps · Hill-climb success rate 0.398 |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: on your first visit to the Korean page, if your browser language is a supported one, you're moved to that language edition. Opening a translated address opens it as is.
- Adding `?lang=en` (or similar) to the end of the address opens that language directly.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Folders

- `index.html` — Part 1 page (Parts 2–6 are `partN/index.html`)
- `tools/build_page.py` — template (`page_template.html`) + header (`header.py`) + scene (`scenes_partN.js`) + lines (`data/haru_lines_partN.json`) → page
- `tools/sprites.py` — character pack → `data/sprites.json`

- `tools/experiment.py` — experiment reproduction (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — series outline
- `docs/genspark_prompts.md` — image prompts for the cover and comics

## How to rebuild

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Sources

Source material: matharium “Convex Optimization” and “Lagrange Multipliers,” askwhyvalley “Gradient, Jacobian and Hessian,” “The Del Operator,” and the ML Tut “Mathematics Behind AI” infographic. No original figures were used, and all numbers were recalculated with reproduction code.

Written by Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0

---

<a id="zh"></a>

# 哈鲁的三维实验室 EP.08 — 博士的课题：优化练习

这是博士每部分发放课题卡，实习生西娅、茉雅在哈鲁实验室亲自滚动体验的优化练习六部曲。

- 第1部分梯度指南针：`index.html`（已公开 · 封面为3D场景截图临时版，漫画尚未制作，计划用Genspark图像替换）
- 第2~6部分：筹备中

| 部分 | 标题 | 核心数字（复现代码输出） |
|---|---|---|
| 1 | 梯度指南针 | 梯度长度7.211 · 最陡方向56° · 步长0.01误差0.032 |
| 2 | 滚碗 | α 0.25时13步 · 极限α 0.333 · α 0.05时79步 |
| 3 | 测弯曲 | 条件数25 · 104 → 1步 · 香蕉山谷17,082 → 5步 |
| 4 | 在围栏内 | 最大值1.414 · λ 0.707 · 沿围栏64步 |
| 5 | 崎岖山 | 神经元0.608 · 400个起点中160个到达全局底部 · 4种低谷 |
| 6 | 优化器大赛 | Adam 2,530 · 动量5,580 · 梯度下降11,329步 · 山上成功率0.398 |

## 语言

本系列可以阅读韩语原版和6种外语版。

- 选择方法：从页面顶部菜单的🌐语言选择框或右下角🌐横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言受支持，会切换到该语言版。通过翻译版地址进入则直接打开。
- 在网址末尾加上`?lang=en`等，即可直接以该语言打开。
- 语言版文件名为`名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## 文件夹

- `index.html` — 第1部分页面（第2~6部分为`partN/index.html`）
- `tools/build_page.py` — 模板(`page_template.html`) + 页眉(`header.py`) + 场景(`scenes_partN.js`) + 台词(`data/haru_lines_partN.json`) → 页面
- `tools/sprites.py` — 角色包 → `data/sprites.json`

- `tools/experiment.py` — 实验复现（种子2026）。`python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — 构成方案
- `docs/genspark_prompts.md` — 封面·漫画图像提示词

## 重新制作

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## 出处

出处素材：matharium「Convex Optimization」·「Lagrange Multipliers」、askwhyvalley「Gradient, Jacobian and Hessian」、「The Del Operator」、ML Tut「Mathematics Behind AI」信息图。未使用原图，所有数字均通过复现代码重新计算。

文 · 安相善（(株)M-Robo 社长）· CC BY-NC 4.0

---

<a id="ja"></a>

# ハルの3次元実験室 EP.08 — 博士の課題：最適化の練習

博士が各部で課題カードを出し、インターンのシアとモアがハルの実験室で実際に転がしてみる、最適化の練習6部作です。

- 第1部 勾配コンパス：`index.html`（公開・表紙は3Dシーンのキャプチャによる仮版、漫画はまだなし、Gensparkの絵に差し替え予定）
- 第2〜6部：準備中

| 部 | タイトル | 主な数字（再現コードの出力） |
|---|---|---|
| 1 | 勾配コンパス | 勾配の長さ 7.211 ・ いちばん急な方向 56° ・ 歩幅0.01の誤差 0.032 |
| 2 | お椀を転がす | α 0.25 で13歩 ・ 限界 α 0.333 ・ α 0.05 で79歩 |
| 3 | 曲がりを測る | 条件数 25 ・ 104 → 1歩 ・ バナナの谷 17,082 → 5歩 |
| 4 | 柵の中で | 最大値 1.414 ・ λ 0.707 ・ 柵に沿って64歩 |
| 5 | でこぼこ山 | ニューロン 0.608 ・ 出発点400か所中160か所が全体の底 ・ 谷の4種 |
| 6 | オプティマイザー大会 | Adam 2,530 ・ モーメンタム 5,580 ・ 勾配降下 11,329歩 ・ 山の成功率 0.398 |

## 言語

このシリーズは韓国語の原本と外国語版6言語で見られます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語であればその言語版に移ります。翻訳版のアドレスで開いた場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## フォルダ

- `index.html` — 第1部のページ（第2〜6部は `partN/index.html`）
- `tools/build_page.py` — 枠（`page_template.html`）＋ヘッダー（`header.py`）＋シーン（`scenes_partN.js`）＋セリフ（`data/haru_lines_partN.json`）→ ページ
- `tools/sprites.py` — キャラクターパック → `data/sprites.json`

- `tools/experiment.py` — 実験の再現（シード2026）。`python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — 構成案
- `docs/genspark_prompts.md` — 表紙・漫画の画像プロンプト

## 作り直す

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## 出典

出典資料：matharium「Convex Optimization」・「Lagrange Multipliers」、askwhyvalley「Gradient, Jacobian and Hessian」、「The Del Operator」、ML Tut「Mathematics Behind AI」のインフォグラフィック。元の図は使わず、すべての数字は再現コードで計算し直しました。

文 · アン・サンソン（(株)M-Robo 代表） · CC BY-NC 4.0

---

<a id="uz"></a>

# Yordamchi Haruning 3D laboratoriyasi EP.08 — Doktorning vazifasi: optimallashtirish mashqi

Doktor har bir qismda vazifa kartasini beradi, stajyor Sia va Moa esa Haruning laboratoriyasida bevosita dumalatib ko‘radigan 6 qismli optimallashtirish mashqi.

- 1-qism Gradient kompasi: `index.html` (ochiq · muqova 3D sahnadan vaqtinchalik olingan, komiks hali yo‘q, Genspark rasmi bilan almashtiriladi)
- 2–6-qismlar: tayyorlanmoqda

| Qism | Sarlavha | Asosiy raqamlar (qayta ishlab chiqarish kodi chiqishi) |
|---|---|---|
| 1 | Gradient kompasi | gradient uzunligi 7.211 · eng tik yo‘nalish 56° · qadam 0.01 xatosi 0.032 |
| 2 | Kosada dumalatish | α 0.25 da 13 qadam · chegara α 0.333 · α 0.05 da 79 qadam |
| 3 | Egrilikni o‘lchash | shartlilik 25 · 104 → 1 qadam · banan vodiysi 17,082 → 5 qadam |
| 4 | To‘siq ichida | maksimum 1.414 · λ 0.707 · to‘siq bo‘ylab 64 qadam |
| 5 | Notekis tog‘ | neyron 0.608 · 400 boshlang‘ich nuqtadan 160 tasi global taglikka · 4 xil vodiy |
| 6 | Optimizator musobaqasi | Adam 2,530 · Momentum 5,580 · Gradient descent 11,329 qadam · Togʻ muvaffaqiyat darajasi 0.398 |

## Til

Bu seriyani koreys tilidagi asl nusxa va 6 ta chet tilidagi tarjimada ko‘rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili orqali kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tilli fayllar `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Papkalar

- `index.html` — 1-qism sahifasi (2–6-qismlar `partN/index.html`)
- `tools/build_page.py` — shablon (`page_template.html`) + sarlavha (`header.py`) + sahna (`scenes_partN.js`) + replikalar (`data/haru_lines_partN.json`) → sahifa
- `tools/sprites.py` — xarakter to‘plami → `data/sprites.json`

- `tools/experiment.py` — tajribani qayta ishlab chiqarish (urug‘ 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — loyiha rejasi
- `docs/genspark_prompts.md` — muqova va komiks rasmlari uchun promptlar

## Qayta yaratish

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Manba

Manbalar: matharium «Convex Optimization» va «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», ML Tut «Mathematics Behind AI» infografikalari. Asl rasmlar ishlatilmagan, barcha raqamlar qayta ishlab chiqarish kodi bilan qayta hisoblangan.

Matn · Ahn Sangsun ((M-Robo kompaniyasi rahbari) · CC BY-NC 4.0

---

<a id="ru"></a>

# Трёхмерная лаборатория Хару EP.08 — Задание Доктора: упражнение на оптимизацию

Шеститомный цикл упражнений на оптимизацию: Доктор выдаёт карточку задания для каждой части, а стажёрки Сия и Моа катают шарики в лаборатории Хару.

- Часть 1 Компас градиента: `index.html` (открыта · обложка — временный снимок 3D-сцены, комикса пока нет, будет заменён рисунками Genspark)
- Части 2–6: в подготовке

| Часть | Название | Ключевые числа (вывод кода воспроизведения) |
|---|---|---|
| 1 | Компас градиента | Длина градиента 7.211 · самое крутое направление 56° · ошибка при шаге 0.01 — 0.032 |
| 2 | Катание по чаше | 13 шагов при α 0.25 · предел α 0.333 · 79 шагов при α 0.05 |
| 3 | Измерение изгиба | Число обусловленности 25 · 104 → 1 шаг · долина-банан 17 082 → 5 шагов |
| 4 | Внутри ограды | Максимум 1.414 · λ 0.707 · 64 шага вдоль ограды |
| 5 | Горная местность с буграми | Нейрон 0.608 · 160 из 400 стартов в глобальном минимуме · 4 типа долин |
| 6 | Турнир оптимизаторов | Adam 2,530 · Моментум 5,580 · Градиентный спуск 11,329 шагов · Успешность восхождения 0.398 |

## Язык

Этот цикл можно смотреть на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле языка 🌐 или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом заходе на корейскую страницу, если язык браузера поддерживается, страница откроется в этой языковой версии. Если вы зашли по адресу перевода, открывается она.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` (или другой код).
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Папки

- `index.html` — страница части 1 (части 2–6 — `partN/index.html`)
- `tools/build_page.py` — шаблон (`page_template.html`) + колонтитул (`header.py`) + сцены (`scenes_partN.js`) + реплики (`data/haru_lines_partN.json`) → страница
- `tools/sprites.py` — набор персонажей → `data/sprites.json`

- `tools/experiment.py` — воспроизведение эксперимента (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — план структуры
- `docs/genspark_prompts.md` — промпты для обложек и комиксов

## Пересборка

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Источник

Исходные материалы: matharium «Convex Optimization» и «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», инфографика ML Tut «Mathematics Behind AI». Исходные рисунки не использованы, все числа пересчитаны воспроизводимым кодом.

Текст · Ahn Sangsun (генеральный директор M-Robo) · CC BY-NC 4.0

---

<a id="vi"></a>

# Phòng thí nghiệm 3D của trợ lý Haru EP.08 — Bài tập của Tiến sĩ: Luyện tối ưu hóa

Loạt 6 phần luyện tối ưu hóa: mỗi phần Tiến sĩ giao một thẻ bài tập, và thực tập sinh Sia, Moa tự lăn thử trong phòng thí nghiệm của Haru.

- Phần 1 La bàn độ dốc: `index.html` (công khai · bìa là ảnh chụp cảnh 3D tạm thời, chưa có truyện tranh, sẽ thay bằng tranh Genspark)
- Phần 2–6: đang chuẩn bị

| Phần | Tiêu đề | Số liệu chính (kết quả mã tái lập) |
|---|---|---|
| 1 | La bàn độ dốc | Độ dài gradient 7.211 · hướng dốc nhất 56° · sai số bước 0.01 là 0.032 |
| 2 | Lăn bát | Với α 0.25 cần 13 bước · giới hạn α 0.333 · với α 0.05 cần 79 bước |
| 3 | Đo độ cong | Số điều kiện 25 · 104 → 1 bước · thung lũng chuối 17,082 → 5 bước |
| 4 | Trong hàng rào | Cực đại 1.414 · λ 0.707 · đi theo hàng rào 64 bước |
| 5 | Núi gập ghềnh | Neuron 0.608 · 160 trên 400 điểm xuất phát tới đáy toàn cục · 4 loại thung lũng |
| 6 | Đại hội tối ưu | Adam 2.530 · Momentum 5.580 · Gradient descent 11.329 bước · Tỷ lệ thành công trên núi 0.398 |

## Ngôn ngữ

Loạt này có bản tiếng Hàn gốc và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Thư mục

- `index.html` — trang Phần 1 (Phần 2–6 là `partN/index.html`)
- `tools/build_page.py` — khung (`page_template.html`) + đầu trang (`header.py`) + cảnh (`scenes_partN.js`) + lời thoại (`data/haru_lines_partN.json`) → trang
- `tools/sprites.py` — bộ nhân vật → `data/sprites.json`

- `tools/experiment.py` — tái lập thí nghiệm (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — kế hoạch cấu trúc
- `docs/genspark_prompts.md` — prompt ảnh bìa và truyện tranh

## Làm lại

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Nguồn

Tư liệu gốc: matharium «Convex Optimization» và «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», infographic «Mathematics Behind AI» của ML Tut. Không dùng hình gốc; mọi số đều được tính lại bằng mã tái lập.

Văn bản · Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# ハルの3次元実験室 EP.08 — 博士の課題：最適化の練習

博士が各部で課題カードを出し、インターンのシアとモアがハルの実験室で実際に転がしてみる、最適化の練習6部作です。

- 第1部 勾配コンパス：`index.html`（公開・表紙は3Dシーンのキャプチャによる仮版、漫画はまだなし、Gensparkの絵に差し替え予定）
- 第2〜6部：準備中

| 部 | タイトル | 主な数字（再現コードの出力） |
|---|---|---|
| 1 | 勾配コンパス | 勾配の長さ 7.211 ・ いちばん急な方向 56° ・ 歩幅0.01の誤差 0.032 |
| 2 | お椀を転がす | α 0.25 で13歩 ・ 限界 α 0.333 ・ α 0.05 で79歩 |
| 3 | 曲がりを測る | 条件数 25 ・ 104 → 1歩 ・ バナナの谷 17,082 → 5歩 |
| 4 | 柵の中で | 最大値 1.414 ・ λ 0.707 ・ 柵に沿って64歩 |
| 5 | でこぼこ山 | ニューロン 0.608 ・ 出発点400か所中160か所が全体の底 ・ 谷の4種 |
| 6 | オプティマイザー大会 | Adam 2,530 ・ モーメンタム 5,580 ・ 勾配降下 11,329歩 ・ 山の成功率 0.398 |

## 言語

このシリーズは韓国語の原本と外国語版6言語で見られます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語であればその言語版に移ります。翻訳版のアドレスで開いた場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## フォルダ

- `index.html` — 第1部のページ（第2〜6部は `partN/index.html`）
- `tools/build_page.py` — 枠（`page_template.html`）＋ヘッダー（`header.py`）＋シーン（`scenes_partN.js`）＋セリフ（`data/haru_lines_partN.json`）→ ページ
- `tools/sprites.py` — キャラクターパック → `data/sprites.json`

- `tools/experiment.py` — 実験の再現（シード2026）。`python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — 構成案
- `docs/genspark_prompts.md` — 表紙・漫画の画像プロンプト

## 作り直す

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## 出典

出典資料：matharium「Convex Optimization」・「Lagrange Multipliers」、askwhyvalley「Gradient, Jacobian and Hessian」、「The Del Operator」、ML Tut「Mathematics Behind AI」のインフォグラフィック。元の図は使わず、すべての数字は再現コードで計算し直しました。

文 · アン・サンソン（(株)M-Robo 代表） · CC BY-NC 4.0

---

<a id="en"></a>

# Haru's 3D Lab EP.08 — Doctor's Assignment: Optimization Practice

A six-part optimization practice series in which the Doctor hands out an assignment card for each part and interns Sia and Moa roll the balls themselves in Haru's lab.

- Part 1 Gradient Compass: `index.html` (public · cover is a temporary capture of the 3D scene, comic not yet made, to be replaced with Genspark art)
- Parts 2–6: in preparation

| Part | Title | Key numbers (reproduction code output) |
|---|---|---|
| 1 | Gradient Compass | Gradient length 7.211 · steepest direction 56° · error at step 0.01 is 0.032 |
| 2 | Rolling in a Bowl | 13 steps at α 0.25 · limit α 0.333 · 79 steps at α 0.05 |
| 3 | Measuring Curvature | Condition number 25 · 104 → 1 step · banana valley 17,082 → 5 steps |
| 4 | Inside the Fence | Maximum 1.414 · λ 0.707 · 64 steps along the fence |
| 5 | Bumpy Mountains | Neuron 0.608 · 160 of 400 starting points reach the global bottom · 4 kinds of valleys |
| 6 | Optimizer Contest | Adam 2,530 · Momentum 5,580 · Gradient descent 11,329 steps · Hill-climb success rate 0.398 |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: on your first visit to the Korean page, if your browser language is a supported one, you're moved to that language edition. Opening a translated address opens it as is.
- Adding `?lang=en` (or similar) to the end of the address opens that language directly.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Folders

- `index.html` — Part 1 page (Parts 2–6 are `partN/index.html`)
- `tools/build_page.py` — template (`page_template.html`) + header (`header.py`) + scene (`scenes_partN.js`) + lines (`data/haru_lines_partN.json`) → page
- `tools/sprites.py` — character pack → `data/sprites.json`

- `tools/experiment.py` — experiment reproduction (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — series outline
- `docs/genspark_prompts.md` — image prompts for the cover and comics

## How to rebuild

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Sources

Source material: matharium “Convex Optimization” and “Lagrange Multipliers,” askwhyvalley “Gradient, Jacobian and Hessian,” “The Del Operator,” and the ML Tut “Mathematics Behind AI” infographic. No original figures were used, and all numbers were recalculated with reproduction code.

Written by Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0

---

<a id="zh"></a>

# 哈鲁的三维实验室 EP.08 — 博士的课题：优化练习

这是博士每部分发放课题卡，实习生西娅、茉雅在哈鲁实验室亲自滚动体验的优化练习六部曲。

- 第1部分梯度指南针：`index.html`（已公开 · 封面为3D场景截图临时版，漫画尚未制作，计划用Genspark图像替换）
- 第2~6部分：筹备中

| 部分 | 标题 | 核心数字（复现代码输出） |
|---|---|---|
| 1 | 梯度指南针 | 梯度长度7.211 · 最陡方向56° · 步长0.01误差0.032 |
| 2 | 滚碗 | α 0.25时13步 · 极限α 0.333 · α 0.05时79步 |
| 3 | 测弯曲 | 条件数25 · 104 → 1步 · 香蕉山谷17,082 → 5步 |
| 4 | 在围栏内 | 最大值1.414 · λ 0.707 · 沿围栏64步 |
| 5 | 崎岖山 | 神经元0.608 · 400个起点中160个到达全局底部 · 4种低谷 |
| 6 | 优化器大赛 | Adam 2,530 · 动量5,580 · 梯度下降11,329步 · 山上成功率0.398 |

## 语言

本系列可以阅读韩语原版和6种外语版。

- 选择方法：从页面顶部菜单的🌐语言选择框或右下角🌐横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言受支持，会切换到该语言版。通过翻译版地址进入则直接打开。
- 在网址末尾加上`?lang=en`等，即可直接以该语言打开。
- 语言版文件名为`名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## 文件夹

- `index.html` — 第1部分页面（第2~6部分为`partN/index.html`）
- `tools/build_page.py` — 模板(`page_template.html`) + 页眉(`header.py`) + 场景(`scenes_partN.js`) + 台词(`data/haru_lines_partN.json`) → 页面
- `tools/sprites.py` — 角色包 → `data/sprites.json`

- `tools/experiment.py` — 实验复现（种子2026）。`python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — 构成方案
- `docs/genspark_prompts.md` — 封面·漫画图像提示词

## 重新制作

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## 出处

出处素材：matharium「Convex Optimization」·「Lagrange Multipliers」、askwhyvalley「Gradient, Jacobian and Hessian」、「The Del Operator」、ML Tut「Mathematics Behind AI」信息图。未使用原图，所有数字均通过复现代码重新计算。

文 · 安相善（(株)M-Robo 社长）· CC BY-NC 4.0

---

<a id="ja"></a>

# ハルの3次元実験室 EP.08 — 博士の課題：最適化の練習

博士が各部で課題カードを出し、インターンのシアとモアがハルの実験室で実際に転がしてみる、最適化の練習6部作です。

- 第1部 勾配コンパス：`index.html`（公開・表紙は3Dシーンのキャプチャによる仮版、漫画はまだなし、Gensparkの絵に差し替え予定）
- 第2〜6部：準備中

| 部 | タイトル | 主な数字（再現コードの出力） |
|---|---|---|
| 1 | 勾配コンパス | 勾配の長さ 7.211 ・ いちばん急な方向 56° ・ 歩幅0.01の誤差 0.032 |
| 2 | お椀を転がす | α 0.25 で13歩 ・ 限界 α 0.333 ・ α 0.05 で79歩 |
| 3 | 曲がりを測る | 条件数 25 ・ 104 → 1歩 ・ バナナの谷 17,082 → 5歩 |
| 4 | 柵の中で | 最大値 1.414 ・ λ 0.707 ・ 柵に沿って64歩 |
| 5 | でこぼこ山 | ニューロン 0.608 ・ 出発点400か所中160か所が全体の底 ・ 谷の4種 |
| 6 | オプティマイザー大会 | Adam 2,530 ・ モーメンタム 5,580 ・ 勾配降下 11,329歩 ・ 山の成功率 0.398 |

## 言語

このシリーズは韓国語の原本と外国語版6言語で見られます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語であればその言語版に移ります。翻訳版のアドレスで開いた場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## フォルダ

- `index.html` — 第1部のページ（第2〜6部は `partN/index.html`）
- `tools/build_page.py` — 枠（`page_template.html`）＋ヘッダー（`header.py`）＋シーン（`scenes_partN.js`）＋セリフ（`data/haru_lines_partN.json`）→ ページ
- `tools/sprites.py` — キャラクターパック → `data/sprites.json`

- `tools/experiment.py` — 実験の再現（シード2026）。`python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — 構成案
- `docs/genspark_prompts.md` — 表紙・漫画の画像プロンプト

## 作り直す

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## 出典

出典資料：matharium「Convex Optimization」・「Lagrange Multipliers」、askwhyvalley「Gradient, Jacobian and Hessian」、「The Del Operator」、ML Tut「Mathematics Behind AI」のインフォグラフィック。元の図は使わず、すべての数字は再現コードで計算し直しました。

文 · アン・サンソン（(株)M-Robo 代表） · CC BY-NC 4.0

---

<a id="uz"></a>

# Yordamchi Haruning 3D laboratoriyasi EP.08 — Doktorning vazifasi: optimallashtirish mashqi

Doktor har bir qismda vazifa kartasini beradi, stajyor Sia va Moa esa Haruning laboratoriyasida bevosita dumalatib ko‘radigan 6 qismli optimallashtirish mashqi.

- 1-qism Gradient kompasi: `index.html` (ochiq · muqova 3D sahnadan vaqtinchalik olingan, komiks hali yo‘q, Genspark rasmi bilan almashtiriladi)
- 2–6-qismlar: tayyorlanmoqda

| Qism | Sarlavha | Asosiy raqamlar (qayta ishlab chiqarish kodi chiqishi) |
|---|---|---|
| 1 | Gradient kompasi | gradient uzunligi 7.211 · eng tik yo‘nalish 56° · qadam 0.01 xatosi 0.032 |
| 2 | Kosada dumalatish | α 0.25 da 13 qadam · chegara α 0.333 · α 0.05 da 79 qadam |
| 3 | Egrilikni o‘lchash | shartlilik 25 · 104 → 1 qadam · banan vodiysi 17,082 → 5 qadam |
| 4 | To‘siq ichida | maksimum 1.414 · λ 0.707 · to‘siq bo‘ylab 64 qadam |
| 5 | Notekis tog‘ | neyron 0.608 · 400 boshlang‘ich nuqtadan 160 tasi global taglikka · 4 xil vodiy |
| 6 | Optimizator musobaqasi | Adam 2,530 · Momentum 5,580 · Gradient descent 11,329 qadam · Togʻ muvaffaqiyat darajasi 0.398 |

## Til

Bu seriyani koreys tilidagi asl nusxa va 6 ta chet tilidagi tarjimada ko‘rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili orqali kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tilli fayllar `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Papkalar

- `index.html` — 1-qism sahifasi (2–6-qismlar `partN/index.html`)
- `tools/build_page.py` — shablon (`page_template.html`) + sarlavha (`header.py`) + sahna (`scenes_partN.js`) + replikalar (`data/haru_lines_partN.json`) → sahifa
- `tools/sprites.py` — xarakter to‘plami → `data/sprites.json`

- `tools/experiment.py` — tajribani qayta ishlab chiqarish (urug‘ 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — loyiha rejasi
- `docs/genspark_prompts.md` — muqova va komiks rasmlari uchun promptlar

## Qayta yaratish

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Manba

Manbalar: matharium «Convex Optimization» va «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», ML Tut «Mathematics Behind AI» infografikalari. Asl rasmlar ishlatilmagan, barcha raqamlar qayta ishlab chiqarish kodi bilan qayta hisoblangan.

Matn · Ahn Sangsun ((M-Robo kompaniyasi rahbari) · CC BY-NC 4.0

---

<a id="ru"></a>

# Трёхмерная лаборатория Хару EP.08 — Задание Доктора: упражнение на оптимизацию

Шеститомный цикл упражнений на оптимизацию: Доктор выдаёт карточку задания для каждой части, а стажёрки Сия и Моа катают шарики в лаборатории Хару.

- Часть 1 Компас градиента: `index.html` (открыта · обложка — временный снимок 3D-сцены, комикса пока нет, будет заменён рисунками Genspark)
- Части 2–6: в подготовке

| Часть | Название | Ключевые числа (вывод кода воспроизведения) |
|---|---|---|
| 1 | Компас градиента | Длина градиента 7.211 · самое крутое направление 56° · ошибка при шаге 0.01 — 0.032 |
| 2 | Катание по чаше | 13 шагов при α 0.25 · предел α 0.333 · 79 шагов при α 0.05 |
| 3 | Измерение изгиба | Число обусловленности 25 · 104 → 1 шаг · долина-банан 17 082 → 5 шагов |
| 4 | Внутри ограды | Максимум 1.414 · λ 0.707 · 64 шага вдоль ограды |
| 5 | Горная местность с буграми | Нейрон 0.608 · 160 из 400 стартов в глобальном минимуме · 4 типа долин |
| 6 | Турнир оптимизаторов | Adam 2,530 · Моментум 5,580 · Градиентный спуск 11,329 шагов · Успешность восхождения 0.398 |

## Язык

Этот цикл можно смотреть на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле языка 🌐 или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом заходе на корейскую страницу, если язык браузера поддерживается, страница откроется в этой языковой версии. Если вы зашли по адресу перевода, открывается она.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` (или другой код).
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Папки

- `index.html` — страница части 1 (части 2–6 — `partN/index.html`)
- `tools/build_page.py` — шаблон (`page_template.html`) + колонтитул (`header.py`) + сцены (`scenes_partN.js`) + реплики (`data/haru_lines_partN.json`) → страница
- `tools/sprites.py` — набор персонажей → `data/sprites.json`

- `tools/experiment.py` — воспроизведение эксперимента (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — план структуры
- `docs/genspark_prompts.md` — промпты для обложек и комиксов

## Пересборка

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Источник

Исходные материалы: matharium «Convex Optimization» и «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», инфографика ML Tut «Mathematics Behind AI». Исходные рисунки не использованы, все числа пересчитаны воспроизводимым кодом.

Текст · Ahn Sangsun (генеральный директор M-Robo) · CC BY-NC 4.0

---

<a id="vi"></a>

# Phòng thí nghiệm 3D của trợ lý Haru EP.08 — Bài tập của Tiến sĩ: Luyện tối ưu hóa

Loạt 6 phần luyện tối ưu hóa: mỗi phần Tiến sĩ giao một thẻ bài tập, và thực tập sinh Sia, Moa tự lăn thử trong phòng thí nghiệm của Haru.

- Phần 1 La bàn độ dốc: `index.html` (công khai · bìa là ảnh chụp cảnh 3D tạm thời, chưa có truyện tranh, sẽ thay bằng tranh Genspark)
- Phần 2–6: đang chuẩn bị

| Phần | Tiêu đề | Số liệu chính (kết quả mã tái lập) |
|---|---|---|
| 1 | La bàn độ dốc | Độ dài gradient 7.211 · hướng dốc nhất 56° · sai số bước 0.01 là 0.032 |
| 2 | Lăn bát | Với α 0.25 cần 13 bước · giới hạn α 0.333 · với α 0.05 cần 79 bước |
| 3 | Đo độ cong | Số điều kiện 25 · 104 → 1 bước · thung lũng chuối 17,082 → 5 bước |
| 4 | Trong hàng rào | Cực đại 1.414 · λ 0.707 · đi theo hàng rào 64 bước |
| 5 | Núi gập ghềnh | Neuron 0.608 · 160 trên 400 điểm xuất phát tới đáy toàn cục · 4 loại thung lũng |
| 6 | Đại hội tối ưu | Adam 2.530 · Momentum 5.580 · Gradient descent 11.329 bước · Tỷ lệ thành công trên núi 0.398 |

## Ngôn ngữ

Loạt này có bản tiếng Hàn gốc và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Thư mục

- `index.html` — trang Phần 1 (Phần 2–6 là `partN/index.html`)
- `tools/build_page.py` — khung (`page_template.html`) + đầu trang (`header.py`) + cảnh (`scenes_partN.js`) + lời thoại (`data/haru_lines_partN.json`) → trang
- `tools/sprites.py` — bộ nhân vật → `data/sprites.json`

- `tools/experiment.py` — tái lập thí nghiệm (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — kế hoạch cấu trúc
- `docs/genspark_prompts.md` — prompt ảnh bìa và truyện tranh

## Làm lại

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Nguồn

Tư liệu gốc: matharium «Convex Optimization» và «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», infographic «Mathematics Behind AI» của ML Tut. Không dùng hình gốc; mọi số đều được tính lại bằng mã tái lập.

Văn bản · Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Yordamchi Haruning 3D laboratoriyasi EP.08 — Doktorning vazifasi: optimallashtirish mashqi

Doktor har bir qismda vazifa kartasini beradi, stajyor Sia va Moa esa Haruning laboratoriyasida bevosita dumalatib ko‘radigan 6 qismli optimallashtirish mashqi.

- 1-qism Gradient kompasi: `index.html` (ochiq · muqova 3D sahnadan vaqtinchalik olingan, komiks hali yo‘q, Genspark rasmi bilan almashtiriladi)
- 2–6-qismlar: tayyorlanmoqda

| Qism | Sarlavha | Asosiy raqamlar (qayta ishlab chiqarish kodi chiqishi) |
|---|---|---|
| 1 | Gradient kompasi | gradient uzunligi 7.211 · eng tik yo‘nalish 56° · qadam 0.01 xatosi 0.032 |
| 2 | Kosada dumalatish | α 0.25 da 13 qadam · chegara α 0.333 · α 0.05 da 79 qadam |
| 3 | Egrilikni o‘lchash | shartlilik 25 · 104 → 1 qadam · banan vodiysi 17,082 → 5 qadam |
| 4 | To‘siq ichida | maksimum 1.414 · λ 0.707 · to‘siq bo‘ylab 64 qadam |
| 5 | Notekis tog‘ | neyron 0.608 · 400 boshlang‘ich nuqtadan 160 tasi global taglikka · 4 xil vodiy |
| 6 | Optimizator musobaqasi | Adam 2,530 · Momentum 5,580 · Gradient descent 11,329 qadam · Togʻ muvaffaqiyat darajasi 0.398 |

## Til

Bu seriyani koreys tilidagi asl nusxa va 6 ta chet tilidagi tarjimada ko‘rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili orqali kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tilli fayllar `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Papkalar

- `index.html` — 1-qism sahifasi (2–6-qismlar `partN/index.html`)
- `tools/build_page.py` — shablon (`page_template.html`) + sarlavha (`header.py`) + sahna (`scenes_partN.js`) + replikalar (`data/haru_lines_partN.json`) → sahifa
- `tools/sprites.py` — xarakter to‘plami → `data/sprites.json`

- `tools/experiment.py` — tajribani qayta ishlab chiqarish (urug‘ 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — loyiha rejasi
- `docs/genspark_prompts.md` — muqova va komiks rasmlari uchun promptlar

## Qayta yaratish

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Manba

Manbalar: matharium «Convex Optimization» va «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», ML Tut «Mathematics Behind AI» infografikalari. Asl rasmlar ishlatilmagan, barcha raqamlar qayta ishlab chiqarish kodi bilan qayta hisoblangan.

Matn · Ahn Sangsun ((M-Robo kompaniyasi rahbari) · CC BY-NC 4.0

---

<a id="en"></a>

# Haru's 3D Lab EP.08 — Doctor's Assignment: Optimization Practice

A six-part optimization practice series in which the Doctor hands out an assignment card for each part and interns Sia and Moa roll the balls themselves in Haru's lab.

- Part 1 Gradient Compass: `index.html` (public · cover is a temporary capture of the 3D scene, comic not yet made, to be replaced with Genspark art)
- Parts 2–6: in preparation

| Part | Title | Key numbers (reproduction code output) |
|---|---|---|
| 1 | Gradient Compass | Gradient length 7.211 · steepest direction 56° · error at step 0.01 is 0.032 |
| 2 | Rolling in a Bowl | 13 steps at α 0.25 · limit α 0.333 · 79 steps at α 0.05 |
| 3 | Measuring Curvature | Condition number 25 · 104 → 1 step · banana valley 17,082 → 5 steps |
| 4 | Inside the Fence | Maximum 1.414 · λ 0.707 · 64 steps along the fence |
| 5 | Bumpy Mountains | Neuron 0.608 · 160 of 400 starting points reach the global bottom · 4 kinds of valleys |
| 6 | Optimizer Contest | Adam 2,530 · Momentum 5,580 · Gradient descent 11,329 steps · Hill-climb success rate 0.398 |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: on your first visit to the Korean page, if your browser language is a supported one, you're moved to that language edition. Opening a translated address opens it as is.
- Adding `?lang=en` (or similar) to the end of the address opens that language directly.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Folders

- `index.html` — Part 1 page (Parts 2–6 are `partN/index.html`)
- `tools/build_page.py` — template (`page_template.html`) + header (`header.py`) + scene (`scenes_partN.js`) + lines (`data/haru_lines_partN.json`) → page
- `tools/sprites.py` — character pack → `data/sprites.json`

- `tools/experiment.py` — experiment reproduction (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — series outline
- `docs/genspark_prompts.md` — image prompts for the cover and comics

## How to rebuild

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Sources

Source material: matharium “Convex Optimization” and “Lagrange Multipliers,” askwhyvalley “Gradient, Jacobian and Hessian,” “The Del Operator,” and the ML Tut “Mathematics Behind AI” infographic. No original figures were used, and all numbers were recalculated with reproduction code.

Written by Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0

---

<a id="zh"></a>

# 哈鲁的三维实验室 EP.08 — 博士的课题：优化练习

这是博士每部分发放课题卡，实习生西娅、茉雅在哈鲁实验室亲自滚动体验的优化练习六部曲。

- 第1部分梯度指南针：`index.html`（已公开 · 封面为3D场景截图临时版，漫画尚未制作，计划用Genspark图像替换）
- 第2~6部分：筹备中

| 部分 | 标题 | 核心数字（复现代码输出） |
|---|---|---|
| 1 | 梯度指南针 | 梯度长度7.211 · 最陡方向56° · 步长0.01误差0.032 |
| 2 | 滚碗 | α 0.25时13步 · 极限α 0.333 · α 0.05时79步 |
| 3 | 测弯曲 | 条件数25 · 104 → 1步 · 香蕉山谷17,082 → 5步 |
| 4 | 在围栏内 | 最大值1.414 · λ 0.707 · 沿围栏64步 |
| 5 | 崎岖山 | 神经元0.608 · 400个起点中160个到达全局底部 · 4种低谷 |
| 6 | 优化器大赛 | Adam 2,530 · 动量5,580 · 梯度下降11,329步 · 山上成功率0.398 |

## 语言

本系列可以阅读韩语原版和6种外语版。

- 选择方法：从页面顶部菜单的🌐语言选择框或右下角🌐横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言受支持，会切换到该语言版。通过翻译版地址进入则直接打开。
- 在网址末尾加上`?lang=en`等，即可直接以该语言打开。
- 语言版文件名为`名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## 文件夹

- `index.html` — 第1部分页面（第2~6部分为`partN/index.html`）
- `tools/build_page.py` — 模板(`page_template.html`) + 页眉(`header.py`) + 场景(`scenes_partN.js`) + 台词(`data/haru_lines_partN.json`) → 页面
- `tools/sprites.py` — 角色包 → `data/sprites.json`

- `tools/experiment.py` — 实验复现（种子2026）。`python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — 构成方案
- `docs/genspark_prompts.md` — 封面·漫画图像提示词

## 重新制作

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## 出处

出处素材：matharium「Convex Optimization」·「Lagrange Multipliers」、askwhyvalley「Gradient, Jacobian and Hessian」、「The Del Operator」、ML Tut「Mathematics Behind AI」信息图。未使用原图，所有数字均通过复现代码重新计算。

文 · 安相善（(株)M-Robo 社长）· CC BY-NC 4.0

---

<a id="ja"></a>

# ハルの3次元実験室 EP.08 — 博士の課題：最適化の練習

博士が各部で課題カードを出し、インターンのシアとモアがハルの実験室で実際に転がしてみる、最適化の練習6部作です。

- 第1部 勾配コンパス：`index.html`（公開・表紙は3Dシーンのキャプチャによる仮版、漫画はまだなし、Gensparkの絵に差し替え予定）
- 第2〜6部：準備中

| 部 | タイトル | 主な数字（再現コードの出力） |
|---|---|---|
| 1 | 勾配コンパス | 勾配の長さ 7.211 ・ いちばん急な方向 56° ・ 歩幅0.01の誤差 0.032 |
| 2 | お椀を転がす | α 0.25 で13歩 ・ 限界 α 0.333 ・ α 0.05 で79歩 |
| 3 | 曲がりを測る | 条件数 25 ・ 104 → 1歩 ・ バナナの谷 17,082 → 5歩 |
| 4 | 柵の中で | 最大値 1.414 ・ λ 0.707 ・ 柵に沿って64歩 |
| 5 | でこぼこ山 | ニューロン 0.608 ・ 出発点400か所中160か所が全体の底 ・ 谷の4種 |
| 6 | オプティマイザー大会 | Adam 2,530 ・ モーメンタム 5,580 ・ 勾配降下 11,329歩 ・ 山の成功率 0.398 |

## 言語

このシリーズは韓国語の原本と外国語版6言語で見られます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語であればその言語版に移ります。翻訳版のアドレスで開いた場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## フォルダ

- `index.html` — 第1部のページ（第2〜6部は `partN/index.html`）
- `tools/build_page.py` — 枠（`page_template.html`）＋ヘッダー（`header.py`）＋シーン（`scenes_partN.js`）＋セリフ（`data/haru_lines_partN.json`）→ ページ
- `tools/sprites.py` — キャラクターパック → `data/sprites.json`

- `tools/experiment.py` — 実験の再現（シード2026）。`python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — 構成案
- `docs/genspark_prompts.md` — 表紙・漫画の画像プロンプト

## 作り直す

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## 出典

出典資料：matharium「Convex Optimization」・「Lagrange Multipliers」、askwhyvalley「Gradient, Jacobian and Hessian」、「The Del Operator」、ML Tut「Mathematics Behind AI」のインフォグラフィック。元の図は使わず、すべての数字は再現コードで計算し直しました。

文 · アン・サンソン（(株)M-Robo 代表） · CC BY-NC 4.0

---

<a id="uz"></a>

# Yordamchi Haruning 3D laboratoriyasi EP.08 — Doktorning vazifasi: optimallashtirish mashqi

Doktor har bir qismda vazifa kartasini beradi, stajyor Sia va Moa esa Haruning laboratoriyasida bevosita dumalatib ko‘radigan 6 qismli optimallashtirish mashqi.

- 1-qism Gradient kompasi: `index.html` (ochiq · muqova 3D sahnadan vaqtinchalik olingan, komiks hali yo‘q, Genspark rasmi bilan almashtiriladi)
- 2–6-qismlar: tayyorlanmoqda

| Qism | Sarlavha | Asosiy raqamlar (qayta ishlab chiqarish kodi chiqishi) |
|---|---|---|
| 1 | Gradient kompasi | gradient uzunligi 7.211 · eng tik yo‘nalish 56° · qadam 0.01 xatosi 0.032 |
| 2 | Kosada dumalatish | α 0.25 da 13 qadam · chegara α 0.333 · α 0.05 da 79 qadam |
| 3 | Egrilikni o‘lchash | shartlilik 25 · 104 → 1 qadam · banan vodiysi 17,082 → 5 qadam |
| 4 | To‘siq ichida | maksimum 1.414 · λ 0.707 · to‘siq bo‘ylab 64 qadam |
| 5 | Notekis tog‘ | neyron 0.608 · 400 boshlang‘ich nuqtadan 160 tasi global taglikka · 4 xil vodiy |
| 6 | Optimizator musobaqasi | Adam 2,530 · Momentum 5,580 · Gradient descent 11,329 qadam · Togʻ muvaffaqiyat darajasi 0.398 |

## Til

Bu seriyani koreys tilidagi asl nusxa va 6 ta chet tilidagi tarjimada ko‘rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili orqali kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tilli fayllar `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Papkalar

- `index.html` — 1-qism sahifasi (2–6-qismlar `partN/index.html`)
- `tools/build_page.py` — shablon (`page_template.html`) + sarlavha (`header.py`) + sahna (`scenes_partN.js`) + replikalar (`data/haru_lines_partN.json`) → sahifa
- `tools/sprites.py` — xarakter to‘plami → `data/sprites.json`

- `tools/experiment.py` — tajribani qayta ishlab chiqarish (urug‘ 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — loyiha rejasi
- `docs/genspark_prompts.md` — muqova va komiks rasmlari uchun promptlar

## Qayta yaratish

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Manba

Manbalar: matharium «Convex Optimization» va «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», ML Tut «Mathematics Behind AI» infografikalari. Asl rasmlar ishlatilmagan, barcha raqamlar qayta ishlab chiqarish kodi bilan qayta hisoblangan.

Matn · Ahn Sangsun ((M-Robo kompaniyasi rahbari) · CC BY-NC 4.0

---

<a id="ru"></a>

# Трёхмерная лаборатория Хару EP.08 — Задание Доктора: упражнение на оптимизацию

Шеститомный цикл упражнений на оптимизацию: Доктор выдаёт карточку задания для каждой части, а стажёрки Сия и Моа катают шарики в лаборатории Хару.

- Часть 1 Компас градиента: `index.html` (открыта · обложка — временный снимок 3D-сцены, комикса пока нет, будет заменён рисунками Genspark)
- Части 2–6: в подготовке

| Часть | Название | Ключевые числа (вывод кода воспроизведения) |
|---|---|---|
| 1 | Компас градиента | Длина градиента 7.211 · самое крутое направление 56° · ошибка при шаге 0.01 — 0.032 |
| 2 | Катание по чаше | 13 шагов при α 0.25 · предел α 0.333 · 79 шагов при α 0.05 |
| 3 | Измерение изгиба | Число обусловленности 25 · 104 → 1 шаг · долина-банан 17 082 → 5 шагов |
| 4 | Внутри ограды | Максимум 1.414 · λ 0.707 · 64 шага вдоль ограды |
| 5 | Горная местность с буграми | Нейрон 0.608 · 160 из 400 стартов в глобальном минимуме · 4 типа долин |
| 6 | Турнир оптимизаторов | Adam 2,530 · Моментум 5,580 · Градиентный спуск 11,329 шагов · Успешность восхождения 0.398 |

## Язык

Этот цикл можно смотреть на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле языка 🌐 или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом заходе на корейскую страницу, если язык браузера поддерживается, страница откроется в этой языковой версии. Если вы зашли по адресу перевода, открывается она.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` (или другой код).
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Папки

- `index.html` — страница части 1 (части 2–6 — `partN/index.html`)
- `tools/build_page.py` — шаблон (`page_template.html`) + колонтитул (`header.py`) + сцены (`scenes_partN.js`) + реплики (`data/haru_lines_partN.json`) → страница
- `tools/sprites.py` — набор персонажей → `data/sprites.json`

- `tools/experiment.py` — воспроизведение эксперимента (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — план структуры
- `docs/genspark_prompts.md` — промпты для обложек и комиксов

## Пересборка

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Источник

Исходные материалы: matharium «Convex Optimization» и «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», инфографика ML Tut «Mathematics Behind AI». Исходные рисунки не использованы, все числа пересчитаны воспроизводимым кодом.

Текст · Ahn Sangsun (генеральный директор M-Robo) · CC BY-NC 4.0

---

<a id="vi"></a>

# Phòng thí nghiệm 3D của trợ lý Haru EP.08 — Bài tập của Tiến sĩ: Luyện tối ưu hóa

Loạt 6 phần luyện tối ưu hóa: mỗi phần Tiến sĩ giao một thẻ bài tập, và thực tập sinh Sia, Moa tự lăn thử trong phòng thí nghiệm của Haru.

- Phần 1 La bàn độ dốc: `index.html` (công khai · bìa là ảnh chụp cảnh 3D tạm thời, chưa có truyện tranh, sẽ thay bằng tranh Genspark)
- Phần 2–6: đang chuẩn bị

| Phần | Tiêu đề | Số liệu chính (kết quả mã tái lập) |
|---|---|---|
| 1 | La bàn độ dốc | Độ dài gradient 7.211 · hướng dốc nhất 56° · sai số bước 0.01 là 0.032 |
| 2 | Lăn bát | Với α 0.25 cần 13 bước · giới hạn α 0.333 · với α 0.05 cần 79 bước |
| 3 | Đo độ cong | Số điều kiện 25 · 104 → 1 bước · thung lũng chuối 17,082 → 5 bước |
| 4 | Trong hàng rào | Cực đại 1.414 · λ 0.707 · đi theo hàng rào 64 bước |
| 5 | Núi gập ghềnh | Neuron 0.608 · 160 trên 400 điểm xuất phát tới đáy toàn cục · 4 loại thung lũng |
| 6 | Đại hội tối ưu | Adam 2.530 · Momentum 5.580 · Gradient descent 11.329 bước · Tỷ lệ thành công trên núi 0.398 |

## Ngôn ngữ

Loạt này có bản tiếng Hàn gốc và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Thư mục

- `index.html` — trang Phần 1 (Phần 2–6 là `partN/index.html`)
- `tools/build_page.py` — khung (`page_template.html`) + đầu trang (`header.py`) + cảnh (`scenes_partN.js`) + lời thoại (`data/haru_lines_partN.json`) → trang
- `tools/sprites.py` — bộ nhân vật → `data/sprites.json`

- `tools/experiment.py` — tái lập thí nghiệm (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — kế hoạch cấu trúc
- `docs/genspark_prompts.md` — prompt ảnh bìa và truyện tranh

## Làm lại

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Nguồn

Tư liệu gốc: matharium «Convex Optimization» và «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», infographic «Mathematics Behind AI» của ML Tut. Không dùng hình gốc; mọi số đều được tính lại bằng mã tái lập.

Văn bản · Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Трёхмерная лаборатория Хару EP.08 — Задание Доктора: упражнение на оптимизацию

Шеститомный цикл упражнений на оптимизацию: Доктор выдаёт карточку задания для каждой части, а стажёрки Сия и Моа катают шарики в лаборатории Хару.

- Часть 1 Компас градиента: `index.html` (открыта · обложка — временный снимок 3D-сцены, комикса пока нет, будет заменён рисунками Genspark)
- Части 2–6: в подготовке

| Часть | Название | Ключевые числа (вывод кода воспроизведения) |
|---|---|---|
| 1 | Компас градиента | Длина градиента 7.211 · самое крутое направление 56° · ошибка при шаге 0.01 — 0.032 |
| 2 | Катание по чаше | 13 шагов при α 0.25 · предел α 0.333 · 79 шагов при α 0.05 |
| 3 | Измерение изгиба | Число обусловленности 25 · 104 → 1 шаг · долина-банан 17 082 → 5 шагов |
| 4 | Внутри ограды | Максимум 1.414 · λ 0.707 · 64 шага вдоль ограды |
| 5 | Горная местность с буграми | Нейрон 0.608 · 160 из 400 стартов в глобальном минимуме · 4 типа долин |
| 6 | Турнир оптимизаторов | Adam 2,530 · Моментум 5,580 · Градиентный спуск 11,329 шагов · Успешность восхождения 0.398 |

## Язык

Этот цикл можно смотреть на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле языка 🌐 или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом заходе на корейскую страницу, если язык браузера поддерживается, страница откроется в этой языковой версии. Если вы зашли по адресу перевода, открывается она.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` (или другой код).
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Папки

- `index.html` — страница части 1 (части 2–6 — `partN/index.html`)
- `tools/build_page.py` — шаблон (`page_template.html`) + колонтитул (`header.py`) + сцены (`scenes_partN.js`) + реплики (`data/haru_lines_partN.json`) → страница
- `tools/sprites.py` — набор персонажей → `data/sprites.json`

- `tools/experiment.py` — воспроизведение эксперимента (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — план структуры
- `docs/genspark_prompts.md` — промпты для обложек и комиксов

## Пересборка

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Источник

Исходные материалы: matharium «Convex Optimization» и «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», инфографика ML Tut «Mathematics Behind AI». Исходные рисунки не использованы, все числа пересчитаны воспроизводимым кодом.

Текст · Ahn Sangsun (генеральный директор M-Robo) · CC BY-NC 4.0

---

<a id="en"></a>

# Haru's 3D Lab EP.08 — Doctor's Assignment: Optimization Practice

A six-part optimization practice series in which the Doctor hands out an assignment card for each part and interns Sia and Moa roll the balls themselves in Haru's lab.

- Part 1 Gradient Compass: `index.html` (public · cover is a temporary capture of the 3D scene, comic not yet made, to be replaced with Genspark art)
- Parts 2–6: in preparation

| Part | Title | Key numbers (reproduction code output) |
|---|---|---|
| 1 | Gradient Compass | Gradient length 7.211 · steepest direction 56° · error at step 0.01 is 0.032 |
| 2 | Rolling in a Bowl | 13 steps at α 0.25 · limit α 0.333 · 79 steps at α 0.05 |
| 3 | Measuring Curvature | Condition number 25 · 104 → 1 step · banana valley 17,082 → 5 steps |
| 4 | Inside the Fence | Maximum 1.414 · λ 0.707 · 64 steps along the fence |
| 5 | Bumpy Mountains | Neuron 0.608 · 160 of 400 starting points reach the global bottom · 4 kinds of valleys |
| 6 | Optimizer Contest | Adam 2,530 · Momentum 5,580 · Gradient descent 11,329 steps · Hill-climb success rate 0.398 |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: on your first visit to the Korean page, if your browser language is a supported one, you're moved to that language edition. Opening a translated address opens it as is.
- Adding `?lang=en` (or similar) to the end of the address opens that language directly.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Folders

- `index.html` — Part 1 page (Parts 2–6 are `partN/index.html`)
- `tools/build_page.py` — template (`page_template.html`) + header (`header.py`) + scene (`scenes_partN.js`) + lines (`data/haru_lines_partN.json`) → page
- `tools/sprites.py` — character pack → `data/sprites.json`

- `tools/experiment.py` — experiment reproduction (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — series outline
- `docs/genspark_prompts.md` — image prompts for the cover and comics

## How to rebuild

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Sources

Source material: matharium “Convex Optimization” and “Lagrange Multipliers,” askwhyvalley “Gradient, Jacobian and Hessian,” “The Del Operator,” and the ML Tut “Mathematics Behind AI” infographic. No original figures were used, and all numbers were recalculated with reproduction code.

Written by Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0

---

<a id="zh"></a>

# 哈鲁的三维实验室 EP.08 — 博士的课题：优化练习

这是博士每部分发放课题卡，实习生西娅、茉雅在哈鲁实验室亲自滚动体验的优化练习六部曲。

- 第1部分梯度指南针：`index.html`（已公开 · 封面为3D场景截图临时版，漫画尚未制作，计划用Genspark图像替换）
- 第2~6部分：筹备中

| 部分 | 标题 | 核心数字（复现代码输出） |
|---|---|---|
| 1 | 梯度指南针 | 梯度长度7.211 · 最陡方向56° · 步长0.01误差0.032 |
| 2 | 滚碗 | α 0.25时13步 · 极限α 0.333 · α 0.05时79步 |
| 3 | 测弯曲 | 条件数25 · 104 → 1步 · 香蕉山谷17,082 → 5步 |
| 4 | 在围栏内 | 最大值1.414 · λ 0.707 · 沿围栏64步 |
| 5 | 崎岖山 | 神经元0.608 · 400个起点中160个到达全局底部 · 4种低谷 |
| 6 | 优化器大赛 | Adam 2,530 · 动量5,580 · 梯度下降11,329步 · 山上成功率0.398 |

## 语言

本系列可以阅读韩语原版和6种外语版。

- 选择方法：从页面顶部菜单的🌐语言选择框或右下角🌐横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言受支持，会切换到该语言版。通过翻译版地址进入则直接打开。
- 在网址末尾加上`?lang=en`等，即可直接以该语言打开。
- 语言版文件名为`名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## 文件夹

- `index.html` — 第1部分页面（第2~6部分为`partN/index.html`）
- `tools/build_page.py` — 模板(`page_template.html`) + 页眉(`header.py`) + 场景(`scenes_partN.js`) + 台词(`data/haru_lines_partN.json`) → 页面
- `tools/sprites.py` — 角色包 → `data/sprites.json`

- `tools/experiment.py` — 实验复现（种子2026）。`python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — 构成方案
- `docs/genspark_prompts.md` — 封面·漫画图像提示词

## 重新制作

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## 出处

出处素材：matharium「Convex Optimization」·「Lagrange Multipliers」、askwhyvalley「Gradient, Jacobian and Hessian」、「The Del Operator」、ML Tut「Mathematics Behind AI」信息图。未使用原图，所有数字均通过复现代码重新计算。

文 · 安相善（(株)M-Robo 社长）· CC BY-NC 4.0

---

<a id="ja"></a>

# ハルの3次元実験室 EP.08 — 博士の課題：最適化の練習

博士が各部で課題カードを出し、インターンのシアとモアがハルの実験室で実際に転がしてみる、最適化の練習6部作です。

- 第1部 勾配コンパス：`index.html`（公開・表紙は3Dシーンのキャプチャによる仮版、漫画はまだなし、Gensparkの絵に差し替え予定）
- 第2〜6部：準備中

| 部 | タイトル | 主な数字（再現コードの出力） |
|---|---|---|
| 1 | 勾配コンパス | 勾配の長さ 7.211 ・ いちばん急な方向 56° ・ 歩幅0.01の誤差 0.032 |
| 2 | お椀を転がす | α 0.25 で13歩 ・ 限界 α 0.333 ・ α 0.05 で79歩 |
| 3 | 曲がりを測る | 条件数 25 ・ 104 → 1歩 ・ バナナの谷 17,082 → 5歩 |
| 4 | 柵の中で | 最大値 1.414 ・ λ 0.707 ・ 柵に沿って64歩 |
| 5 | でこぼこ山 | ニューロン 0.608 ・ 出発点400か所中160か所が全体の底 ・ 谷の4種 |
| 6 | オプティマイザー大会 | Adam 2,530 ・ モーメンタム 5,580 ・ 勾配降下 11,329歩 ・ 山の成功率 0.398 |

## 言語

このシリーズは韓国語の原本と外国語版6言語で見られます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語であればその言語版に移ります。翻訳版のアドレスで開いた場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## フォルダ

- `index.html` — 第1部のページ（第2〜6部は `partN/index.html`）
- `tools/build_page.py` — 枠（`page_template.html`）＋ヘッダー（`header.py`）＋シーン（`scenes_partN.js`）＋セリフ（`data/haru_lines_partN.json`）→ ページ
- `tools/sprites.py` — キャラクターパック → `data/sprites.json`

- `tools/experiment.py` — 実験の再現（シード2026）。`python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — 構成案
- `docs/genspark_prompts.md` — 表紙・漫画の画像プロンプト

## 作り直す

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## 出典

出典資料：matharium「Convex Optimization」・「Lagrange Multipliers」、askwhyvalley「Gradient, Jacobian and Hessian」、「The Del Operator」、ML Tut「Mathematics Behind AI」のインフォグラフィック。元の図は使わず、すべての数字は再現コードで計算し直しました。

文 · アン・サンソン（(株)M-Robo 代表） · CC BY-NC 4.0

---

<a id="uz"></a>

# Yordamchi Haruning 3D laboratoriyasi EP.08 — Doktorning vazifasi: optimallashtirish mashqi

Doktor har bir qismda vazifa kartasini beradi, stajyor Sia va Moa esa Haruning laboratoriyasida bevosita dumalatib ko‘radigan 6 qismli optimallashtirish mashqi.

- 1-qism Gradient kompasi: `index.html` (ochiq · muqova 3D sahnadan vaqtinchalik olingan, komiks hali yo‘q, Genspark rasmi bilan almashtiriladi)
- 2–6-qismlar: tayyorlanmoqda

| Qism | Sarlavha | Asosiy raqamlar (qayta ishlab chiqarish kodi chiqishi) |
|---|---|---|
| 1 | Gradient kompasi | gradient uzunligi 7.211 · eng tik yo‘nalish 56° · qadam 0.01 xatosi 0.032 |
| 2 | Kosada dumalatish | α 0.25 da 13 qadam · chegara α 0.333 · α 0.05 da 79 qadam |
| 3 | Egrilikni o‘lchash | shartlilik 25 · 104 → 1 qadam · banan vodiysi 17,082 → 5 qadam |
| 4 | To‘siq ichida | maksimum 1.414 · λ 0.707 · to‘siq bo‘ylab 64 qadam |
| 5 | Notekis tog‘ | neyron 0.608 · 400 boshlang‘ich nuqtadan 160 tasi global taglikka · 4 xil vodiy |
| 6 | Optimizator musobaqasi | Adam 2,530 · Momentum 5,580 · Gradient descent 11,329 qadam · Togʻ muvaffaqiyat darajasi 0.398 |

## Til

Bu seriyani koreys tilidagi asl nusxa va 6 ta chet tilidagi tarjimada ko‘rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili orqali kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tilli fayllar `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Papkalar

- `index.html` — 1-qism sahifasi (2–6-qismlar `partN/index.html`)
- `tools/build_page.py` — shablon (`page_template.html`) + sarlavha (`header.py`) + sahna (`scenes_partN.js`) + replikalar (`data/haru_lines_partN.json`) → sahifa
- `tools/sprites.py` — xarakter to‘plami → `data/sprites.json`

- `tools/experiment.py` — tajribani qayta ishlab chiqarish (urug‘ 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — loyiha rejasi
- `docs/genspark_prompts.md` — muqova va komiks rasmlari uchun promptlar

## Qayta yaratish

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Manba

Manbalar: matharium «Convex Optimization» va «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», ML Tut «Mathematics Behind AI» infografikalari. Asl rasmlar ishlatilmagan, barcha raqamlar qayta ishlab chiqarish kodi bilan qayta hisoblangan.

Matn · Ahn Sangsun ((M-Robo kompaniyasi rahbari) · CC BY-NC 4.0

---

<a id="ru"></a>

# Трёхмерная лаборатория Хару EP.08 — Задание Доктора: упражнение на оптимизацию

Шеститомный цикл упражнений на оптимизацию: Доктор выдаёт карточку задания для каждой части, а стажёрки Сия и Моа катают шарики в лаборатории Хару.

- Часть 1 Компас градиента: `index.html` (открыта · обложка — временный снимок 3D-сцены, комикса пока нет, будет заменён рисунками Genspark)
- Части 2–6: в подготовке

| Часть | Название | Ключевые числа (вывод кода воспроизведения) |
|---|---|---|
| 1 | Компас градиента | Длина градиента 7.211 · самое крутое направление 56° · ошибка при шаге 0.01 — 0.032 |
| 2 | Катание по чаше | 13 шагов при α 0.25 · предел α 0.333 · 79 шагов при α 0.05 |
| 3 | Измерение изгиба | Число обусловленности 25 · 104 → 1 шаг · долина-банан 17 082 → 5 шагов |
| 4 | Внутри ограды | Максимум 1.414 · λ 0.707 · 64 шага вдоль ограды |
| 5 | Горная местность с буграми | Нейрон 0.608 · 160 из 400 стартов в глобальном минимуме · 4 типа долин |
| 6 | Турнир оптимизаторов | Adam 2,530 · Моментум 5,580 · Градиентный спуск 11,329 шагов · Успешность восхождения 0.398 |

## Язык

Этот цикл можно смотреть на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле языка 🌐 или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом заходе на корейскую страницу, если язык браузера поддерживается, страница откроется в этой языковой версии. Если вы зашли по адресу перевода, открывается она.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` (или другой код).
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Папки

- `index.html` — страница части 1 (части 2–6 — `partN/index.html`)
- `tools/build_page.py` — шаблон (`page_template.html`) + колонтитул (`header.py`) + сцены (`scenes_partN.js`) + реплики (`data/haru_lines_partN.json`) → страница
- `tools/sprites.py` — набор персонажей → `data/sprites.json`

- `tools/experiment.py` — воспроизведение эксперимента (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — план структуры
- `docs/genspark_prompts.md` — промпты для обложек и комиксов

## Пересборка

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Источник

Исходные материалы: matharium «Convex Optimization» и «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», инфографика ML Tut «Mathematics Behind AI». Исходные рисунки не использованы, все числа пересчитаны воспроизводимым кодом.

Текст · Ahn Sangsun (генеральный директор M-Robo) · CC BY-NC 4.0

---

<a id="vi"></a>

# Phòng thí nghiệm 3D của trợ lý Haru EP.08 — Bài tập của Tiến sĩ: Luyện tối ưu hóa

Loạt 6 phần luyện tối ưu hóa: mỗi phần Tiến sĩ giao một thẻ bài tập, và thực tập sinh Sia, Moa tự lăn thử trong phòng thí nghiệm của Haru.

- Phần 1 La bàn độ dốc: `index.html` (công khai · bìa là ảnh chụp cảnh 3D tạm thời, chưa có truyện tranh, sẽ thay bằng tranh Genspark)
- Phần 2–6: đang chuẩn bị

| Phần | Tiêu đề | Số liệu chính (kết quả mã tái lập) |
|---|---|---|
| 1 | La bàn độ dốc | Độ dài gradient 7.211 · hướng dốc nhất 56° · sai số bước 0.01 là 0.032 |
| 2 | Lăn bát | Với α 0.25 cần 13 bước · giới hạn α 0.333 · với α 0.05 cần 79 bước |
| 3 | Đo độ cong | Số điều kiện 25 · 104 → 1 bước · thung lũng chuối 17,082 → 5 bước |
| 4 | Trong hàng rào | Cực đại 1.414 · λ 0.707 · đi theo hàng rào 64 bước |
| 5 | Núi gập ghềnh | Neuron 0.608 · 160 trên 400 điểm xuất phát tới đáy toàn cục · 4 loại thung lũng |
| 6 | Đại hội tối ưu | Adam 2.530 · Momentum 5.580 · Gradient descent 11.329 bước · Tỷ lệ thành công trên núi 0.398 |

## Ngôn ngữ

Loạt này có bản tiếng Hàn gốc và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Thư mục

- `index.html` — trang Phần 1 (Phần 2–6 là `partN/index.html`)
- `tools/build_page.py` — khung (`page_template.html`) + đầu trang (`header.py`) + cảnh (`scenes_partN.js`) + lời thoại (`data/haru_lines_partN.json`) → trang
- `tools/sprites.py` — bộ nhân vật → `data/sprites.json`

- `tools/experiment.py` — tái lập thí nghiệm (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — kế hoạch cấu trúc
- `docs/genspark_prompts.md` — prompt ảnh bìa và truyện tranh

## Làm lại

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Nguồn

Tư liệu gốc: matharium «Convex Optimization» và «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», infographic «Mathematics Behind AI» của ML Tut. Không dùng hình gốc; mọi số đều được tính lại bằng mã tái lập.

Văn bản · Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0

---

<a id="vi"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Phòng thí nghiệm 3D của trợ lý Haru EP.08 — Bài tập của Tiến sĩ: Luyện tối ưu hóa

Loạt 6 phần luyện tối ưu hóa: mỗi phần Tiến sĩ giao một thẻ bài tập, và thực tập sinh Sia, Moa tự lăn thử trong phòng thí nghiệm của Haru.

- Phần 1 La bàn độ dốc: `index.html` (công khai · bìa là ảnh chụp cảnh 3D tạm thời, chưa có truyện tranh, sẽ thay bằng tranh Genspark)
- Phần 2–6: đang chuẩn bị

| Phần | Tiêu đề | Số liệu chính (kết quả mã tái lập) |
|---|---|---|
| 1 | La bàn độ dốc | Độ dài gradient 7.211 · hướng dốc nhất 56° · sai số bước 0.01 là 0.032 |
| 2 | Lăn bát | Với α 0.25 cần 13 bước · giới hạn α 0.333 · với α 0.05 cần 79 bước |
| 3 | Đo độ cong | Số điều kiện 25 · 104 → 1 bước · thung lũng chuối 17,082 → 5 bước |
| 4 | Trong hàng rào | Cực đại 1.414 · λ 0.707 · đi theo hàng rào 64 bước |
| 5 | Núi gập ghềnh | Neuron 0.608 · 160 trên 400 điểm xuất phát tới đáy toàn cục · 4 loại thung lũng |
| 6 | Đại hội tối ưu | Adam 2.530 · Momentum 5.580 · Gradient descent 11.329 bước · Tỷ lệ thành công trên núi 0.398 |

## Ngôn ngữ

Loạt này có bản tiếng Hàn gốc và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Thư mục

- `index.html` — trang Phần 1 (Phần 2–6 là `partN/index.html`)
- `tools/build_page.py` — khung (`page_template.html`) + đầu trang (`header.py`) + cảnh (`scenes_partN.js`) + lời thoại (`data/haru_lines_partN.json`) → trang
- `tools/sprites.py` — bộ nhân vật → `data/sprites.json`

- `tools/experiment.py` — tái lập thí nghiệm (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — kế hoạch cấu trúc
- `docs/genspark_prompts.md` — prompt ảnh bìa và truyện tranh

## Làm lại

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Nguồn

Tư liệu gốc: matharium «Convex Optimization» và «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», infographic «Mathematics Behind AI» của ML Tut. Không dùng hình gốc; mọi số đều được tính lại bằng mã tái lập.

Văn bản · Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0

---

<a id="en"></a>

# Haru's 3D Lab EP.08 — Doctor's Assignment: Optimization Practice

A six-part optimization practice series in which the Doctor hands out an assignment card for each part and interns Sia and Moa roll the balls themselves in Haru's lab.

- Part 1 Gradient Compass: `index.html` (public · cover is a temporary capture of the 3D scene, comic not yet made, to be replaced with Genspark art)
- Parts 2–6: in preparation

| Part | Title | Key numbers (reproduction code output) |
|---|---|---|
| 1 | Gradient Compass | Gradient length 7.211 · steepest direction 56° · error at step 0.01 is 0.032 |
| 2 | Rolling in a Bowl | 13 steps at α 0.25 · limit α 0.333 · 79 steps at α 0.05 |
| 3 | Measuring Curvature | Condition number 25 · 104 → 1 step · banana valley 17,082 → 5 steps |
| 4 | Inside the Fence | Maximum 1.414 · λ 0.707 · 64 steps along the fence |
| 5 | Bumpy Mountains | Neuron 0.608 · 160 of 400 starting points reach the global bottom · 4 kinds of valleys |
| 6 | Optimizer Contest | Adam 2,530 · Momentum 5,580 · Gradient descent 11,329 steps · Hill-climb success rate 0.398 |

## Language

This series is available in the original Korean and six translated editions.

- How to choose: pick from the 🌐 language selector in the top menu or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: on your first visit to the Korean page, if your browser language is a supported one, you're moved to that language edition. Opening a translated address opens it as is.
- Adding `?lang=en` (or similar) to the end of the address opens that language directly.
- Language edition files are named `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | View |
|---|---|---|
| 한국어 | `index.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [View](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Folders

- `index.html` — Part 1 page (Parts 2–6 are `partN/index.html`)
- `tools/build_page.py` — template (`page_template.html`) + header (`header.py`) + scene (`scenes_partN.js`) + lines (`data/haru_lines_partN.json`) → page
- `tools/sprites.py` — character pack → `data/sprites.json`

- `tools/experiment.py` — experiment reproduction (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — series outline
- `docs/genspark_prompts.md` — image prompts for the cover and comics

## How to rebuild

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Sources

Source material: matharium “Convex Optimization” and “Lagrange Multipliers,” askwhyvalley “Gradient, Jacobian and Hessian,” “The Del Operator,” and the ML Tut “Mathematics Behind AI” infographic. No original figures were used, and all numbers were recalculated with reproduction code.

Written by Ahn Sangsun (CEO, M-Robo Inc.) · CC BY-NC 4.0

---

<a id="zh"></a>

# 哈鲁的三维实验室 EP.08 — 博士的课题：优化练习

这是博士每部分发放课题卡，实习生西娅、茉雅在哈鲁实验室亲自滚动体验的优化练习六部曲。

- 第1部分梯度指南针：`index.html`（已公开 · 封面为3D场景截图临时版，漫画尚未制作，计划用Genspark图像替换）
- 第2~6部分：筹备中

| 部分 | 标题 | 核心数字（复现代码输出） |
|---|---|---|
| 1 | 梯度指南针 | 梯度长度7.211 · 最陡方向56° · 步长0.01误差0.032 |
| 2 | 滚碗 | α 0.25时13步 · 极限α 0.333 · α 0.05时79步 |
| 3 | 测弯曲 | 条件数25 · 104 → 1步 · 香蕉山谷17,082 → 5步 |
| 4 | 在围栏内 | 最大值1.414 · λ 0.707 · 沿围栏64步 |
| 5 | 崎岖山 | 神经元0.608 · 400个起点中160个到达全局底部 · 4种低谷 |
| 6 | 优化器大赛 | Adam 2,530 · 动量5,580 · 梯度下降11,329步 · 山上成功率0.398 |

## 语言

本系列可以阅读韩语原版和6种外语版。

- 选择方法：从页面顶部菜单的🌐语言选择框或右下角🌐横幅中选择。所选语言会保存在浏览器中。
- 自动切换：首次进入韩语页面时，若浏览器语言受支持，会切换到该语言版。通过翻译版地址进入则直接打开。
- 在网址末尾加上`?lang=en`等，即可直接以该语言打开。
- 语言版文件名为`名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## 文件夹

- `index.html` — 第1部分页面（第2~6部分为`partN/index.html`）
- `tools/build_page.py` — 模板(`page_template.html`) + 页眉(`header.py`) + 场景(`scenes_partN.js`) + 台词(`data/haru_lines_partN.json`) → 页面
- `tools/sprites.py` — 角色包 → `data/sprites.json`

- `tools/experiment.py` — 实验复现（种子2026）。`python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — 构成方案
- `docs/genspark_prompts.md` — 封面·漫画图像提示词

## 重新制作

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## 出处

出处素材：matharium「Convex Optimization」·「Lagrange Multipliers」、askwhyvalley「Gradient, Jacobian and Hessian」、「The Del Operator」、ML Tut「Mathematics Behind AI」信息图。未使用原图，所有数字均通过复现代码重新计算。

文 · 安相善（(株)M-Robo 社长）· CC BY-NC 4.0

---

<a id="ja"></a>

# ハルの3次元実験室 EP.08 — 博士の課題：最適化の練習

博士が各部で課題カードを出し、インターンのシアとモアがハルの実験室で実際に転がしてみる、最適化の練習6部作です。

- 第1部 勾配コンパス：`index.html`（公開・表紙は3Dシーンのキャプチャによる仮版、漫画はまだなし、Gensparkの絵に差し替え予定）
- 第2〜6部：準備中

| 部 | タイトル | 主な数字（再現コードの出力） |
|---|---|---|
| 1 | 勾配コンパス | 勾配の長さ 7.211 ・ いちばん急な方向 56° ・ 歩幅0.01の誤差 0.032 |
| 2 | お椀を転がす | α 0.25 で13歩 ・ 限界 α 0.333 ・ α 0.05 で79歩 |
| 3 | 曲がりを測る | 条件数 25 ・ 104 → 1歩 ・ バナナの谷 17,082 → 5歩 |
| 4 | 柵の中で | 最大値 1.414 ・ λ 0.707 ・ 柵に沿って64歩 |
| 5 | でこぼこ山 | ニューロン 0.608 ・ 出発点400か所中160か所が全体の底 ・ 谷の4種 |
| 6 | オプティマイザー大会 | Adam 2,530 ・ モーメンタム 5,580 ・ 勾配降下 11,329歩 ・ 山の成功率 0.398 |

## 言語

このシリーズは韓国語の原本と外国語版6言語で見られます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え：韓国語のページに初めて入ると、ブラウザの言語が対応言語であればその言語版に移ります。翻訳版のアドレスで開いた場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## フォルダ

- `index.html` — 第1部のページ（第2〜6部は `partN/index.html`）
- `tools/build_page.py` — 枠（`page_template.html`）＋ヘッダー（`header.py`）＋シーン（`scenes_partN.js`）＋セリフ（`data/haru_lines_partN.json`）→ ページ
- `tools/sprites.py` — キャラクターパック → `data/sprites.json`

- `tools/experiment.py` — 実験の再現（シード2026）。`python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — 構成案
- `docs/genspark_prompts.md` — 表紙・漫画の画像プロンプト

## 作り直す

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## 出典

出典資料：matharium「Convex Optimization」・「Lagrange Multipliers」、askwhyvalley「Gradient, Jacobian and Hessian」、「The Del Operator」、ML Tut「Mathematics Behind AI」のインフォグラフィック。元の図は使わず、すべての数字は再現コードで計算し直しました。

文 · アン・サンソン（(株)M-Robo 代表） · CC BY-NC 4.0

---

<a id="uz"></a>

# Yordamchi Haruning 3D laboratoriyasi EP.08 — Doktorning vazifasi: optimallashtirish mashqi

Doktor har bir qismda vazifa kartasini beradi, stajyor Sia va Moa esa Haruning laboratoriyasida bevosita dumalatib ko‘radigan 6 qismli optimallashtirish mashqi.

- 1-qism Gradient kompasi: `index.html` (ochiq · muqova 3D sahnadan vaqtinchalik olingan, komiks hali yo‘q, Genspark rasmi bilan almashtiriladi)
- 2–6-qismlar: tayyorlanmoqda

| Qism | Sarlavha | Asosiy raqamlar (qayta ishlab chiqarish kodi chiqishi) |
|---|---|---|
| 1 | Gradient kompasi | gradient uzunligi 7.211 · eng tik yo‘nalish 56° · qadam 0.01 xatosi 0.032 |
| 2 | Kosada dumalatish | α 0.25 da 13 qadam · chegara α 0.333 · α 0.05 da 79 qadam |
| 3 | Egrilikni o‘lchash | shartlilik 25 · 104 → 1 qadam · banan vodiysi 17,082 → 5 qadam |
| 4 | To‘siq ichida | maksimum 1.414 · λ 0.707 · to‘siq bo‘ylab 64 qadam |
| 5 | Notekis tog‘ | neyron 0.608 · 400 boshlang‘ich nuqtadan 160 tasi global taglikka · 4 xil vodiy |
| 6 | Optimizator musobaqasi | Adam 2,530 · Momentum 5,580 · Gradient descent 11,329 qadam · Togʻ muvaffaqiyat darajasi 0.398 |

## Til

Bu seriyani koreys tilidagi asl nusxa va 6 ta chet tilidagi tarjimada ko‘rish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tiladi. Tarjima manzili orqali kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tilli fayllar `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Papkalar

- `index.html` — 1-qism sahifasi (2–6-qismlar `partN/index.html`)
- `tools/build_page.py` — shablon (`page_template.html`) + sarlavha (`header.py`) + sahna (`scenes_partN.js`) + replikalar (`data/haru_lines_partN.json`) → sahifa
- `tools/sprites.py` — xarakter to‘plami → `data/sprites.json`

- `tools/experiment.py` — tajribani qayta ishlab chiqarish (urug‘ 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — loyiha rejasi
- `docs/genspark_prompts.md` — muqova va komiks rasmlari uchun promptlar

## Qayta yaratish

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Manba

Manbalar: matharium «Convex Optimization» va «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», ML Tut «Mathematics Behind AI» infografikalari. Asl rasmlar ishlatilmagan, barcha raqamlar qayta ishlab chiqarish kodi bilan qayta hisoblangan.

Matn · Ahn Sangsun ((M-Robo kompaniyasi rahbari) · CC BY-NC 4.0

---

<a id="ru"></a>

# Трёхмерная лаборатория Хару EP.08 — Задание Доктора: упражнение на оптимизацию

Шеститомный цикл упражнений на оптимизацию: Доктор выдаёт карточку задания для каждой части, а стажёрки Сия и Моа катают шарики в лаборатории Хару.

- Часть 1 Компас градиента: `index.html` (открыта · обложка — временный снимок 3D-сцены, комикса пока нет, будет заменён рисунками Genspark)
- Части 2–6: в подготовке

| Часть | Название | Ключевые числа (вывод кода воспроизведения) |
|---|---|---|
| 1 | Компас градиента | Длина градиента 7.211 · самое крутое направление 56° · ошибка при шаге 0.01 — 0.032 |
| 2 | Катание по чаше | 13 шагов при α 0.25 · предел α 0.333 · 79 шагов при α 0.05 |
| 3 | Измерение изгиба | Число обусловленности 25 · 104 → 1 шаг · долина-банан 17 082 → 5 шагов |
| 4 | Внутри ограды | Максимум 1.414 · λ 0.707 · 64 шага вдоль ограды |
| 5 | Горная местность с буграми | Нейрон 0.608 · 160 из 400 стартов в глобальном минимуме · 4 типа долин |
| 6 | Турнир оптимизаторов | Adam 2,530 · Моментум 5,580 · Градиентный спуск 11,329 шагов · Успешность восхождения 0.398 |

## Язык

Этот цикл можно смотреть на корейском оригинале и на 6 иностранных языках.

- Как выбрать: в верхнем меню выберите поле языка 🌐 или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом заходе на корейскую страницу, если язык браузера поддерживается, страница откроется в этой языковой версии. Если вы зашли по адресу перевода, открывается она.
- Чтобы сразу открыть нужный язык, добавьте к адресу `?lang=en` (или другой код).
- Файлы языковых версий имеют вид `имя.код-языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Папки

- `index.html` — страница части 1 (части 2–6 — `partN/index.html`)
- `tools/build_page.py` — шаблон (`page_template.html`) + колонтитул (`header.py`) + сцены (`scenes_partN.js`) + реплики (`data/haru_lines_partN.json`) → страница
- `tools/sprites.py` — набор персонажей → `data/sprites.json`

- `tools/experiment.py` — воспроизведение эксперимента (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — план структуры
- `docs/genspark_prompts.md` — промпты для обложек и комиксов

## Пересборка

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Источник

Исходные материалы: matharium «Convex Optimization» и «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», инфографика ML Tut «Mathematics Behind AI». Исходные рисунки не использованы, все числа пересчитаны воспроизводимым кодом.

Текст · Ahn Sangsun (генеральный директор M-Robo) · CC BY-NC 4.0

---

<a id="vi"></a>

# Phòng thí nghiệm 3D của trợ lý Haru EP.08 — Bài tập của Tiến sĩ: Luyện tối ưu hóa

Loạt 6 phần luyện tối ưu hóa: mỗi phần Tiến sĩ giao một thẻ bài tập, và thực tập sinh Sia, Moa tự lăn thử trong phòng thí nghiệm của Haru.

- Phần 1 La bàn độ dốc: `index.html` (công khai · bìa là ảnh chụp cảnh 3D tạm thời, chưa có truyện tranh, sẽ thay bằng tranh Genspark)
- Phần 2–6: đang chuẩn bị

| Phần | Tiêu đề | Số liệu chính (kết quả mã tái lập) |
|---|---|---|
| 1 | La bàn độ dốc | Độ dài gradient 7.211 · hướng dốc nhất 56° · sai số bước 0.01 là 0.032 |
| 2 | Lăn bát | Với α 0.25 cần 13 bước · giới hạn α 0.333 · với α 0.05 cần 79 bước |
| 3 | Đo độ cong | Số điều kiện 25 · 104 → 1 bước · thung lũng chuối 17,082 → 5 bước |
| 4 | Trong hàng rào | Cực đại 1.414 · λ 0.707 · đi theo hàng rào 64 bước |
| 5 | Núi gập ghềnh | Neuron 0.608 · 160 trên 400 điểm xuất phát tới đáy toàn cục · 4 loại thung lũng |
| 6 | Đại hội tối ưu | Adam 2.530 · Momentum 5.580 · Gradient descent 11.329 bước · Tỷ lệ thành công trên núi 0.398 |

## Ngôn ngữ

Loạt này có bản tiếng Hàn gốc và 6 bản dịch tiếng nước ngoài.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn sẽ được trình duyệt ghi nhớ.
- Tự động chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở thẳng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mãngônngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/haru_3d_optimization_01/index.vi.html) |
<!-- /i18n:langtable -->

## Thư mục

- `index.html` — trang Phần 1 (Phần 2–6 là `partN/index.html`)
- `tools/build_page.py` — khung (`page_template.html`) + đầu trang (`header.py`) + cảnh (`scenes_partN.js`) + lời thoại (`data/haru_lines_partN.json`) → trang
- `tools/sprites.py` — bộ nhân vật → `data/sprites.json`

- `tools/experiment.py` — tái lập thí nghiệm (seed 2026). `python3 tools/experiment.py` → `data/opt_run.json`
- `docs/haru3d_optimization_plan.md` — kế hoạch cấu trúc
- `docs/genspark_prompts.md` — prompt ảnh bìa và truyện tranh

## Làm lại

```
python3 tools/experiment.py   # data/opt_run.json
python3 tools/sprites.py      # ../fruitfly-lab-expressions 필요
python3 tools/build_page.py   # index.html (+ 대사 파일이 있는 부)
```

## Nguồn

Tư liệu gốc: matharium «Convex Optimization» và «Lagrange Multipliers», askwhyvalley «Gradient, Jacobian and Hessian», «The Del Operator», infographic «Mathematics Behind AI» của ML Tut. Không dùng hình gốc; mọi số đều được tính lại bằng mã tái lập.

Văn bản · Ahn Sangsun (Giám đốc điều hành M-Robo) · CC BY-NC 4.0
