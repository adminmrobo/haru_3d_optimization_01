# EP.07 최적화 연습 — Genspark 이미지 프롬프트

표지 1장 + 부별 만화 4장 × 6부 = 25장. 모두 16:9, 16비트 RPG 픽셀아트, **그림 안 글자·숫자·기호 없음**(말은 페이지 말풍선으로 넣음).

## 쓰는 법

1. **참고 그림을 같이 올립니다.** 캐릭터 팩(fruitfly-lab-expressions)에서 하루·시아·모아·박사 원형 그림을 한 장씩 첨부하고, 프롬프트 맨 앞에 "Keep each character identical to the attached reference sheets."가 들어가게 합니다. 시아·모아·박사는 아래에서 외모를 따로 적지 않았으니 참고 그림이 꼭 필요합니다.
2. 아래 **공통 스타일**을 매번 프롬프트 앞에 붙이고, 장마다 **장면** 문단을 이어 붙입니다.
3. 저장 이름: 표지 `images/cover.webp`, 만화 `images/comic/pN_cK_이름.webp`(N = 부, K = 1~4). 홈 썸네일은 표지를 960px 폭으로 줄여 `thumbs/haru_lab/ep07.webp`.

---

## 공통 스타일 (매번 앞에 붙임)

```
16-bit SNES-era RPG pixel art, crisp pixels, limited palette, no anti-aliasing blur, 16:9.
Bright clean laboratory interior with a white background and soft lavender accents.
Keep each character identical to the attached reference sheets.
Haru: lab assistant girl, straight pink hair with a navy streak, two hair buns, one ahoge strand, blue eyes, lavender hoodie under a white lab coat.
Sia and Moa: the two interns from the reference sheets. The Doctor: the senior researcher from the reference sheet.
Absolutely no text, letters, numbers, math symbols, logos or watermarks anywhere in the image. Cards, boards and screens show only simple pictograms.
```

---

## 표지 (`images/cover.webp`)

```
Wide establishing shot of Haru's 3D lab room: a large glowing cyan wireframe bowl-shaped surface floats above a cream floor grid with three colored axis arrows (orange-red, green pointing up, blue). A shiny gold ball rolls down the bowl along a zigzag dotted trail toward the bottom point. Haru stands in front pointing at the bowl with a cheerful smile. Sia and Moa stand on either side, one holding a compass, the other holding a stopwatch. In the background the Doctor holds up a stack of six task cards with pictograms (arrow, bowl, magnifying glass, ring fence, bumpy mountain, trophy). Adventurous title-screen mood.
```

---

## 1부 기울기 나침반 (담당 시아)

**p1_c1_card**
```
The Doctor hands a task card to Sia across a lab bench. The card shows only a pictogram of a foggy hill with a question mark-shaped arrow. Sia takes it with a serious, curious face. Haru peeks from behind holding a clipboard.
```
**p1_c2_think**
```
Sia frowns thoughtfully, looking at the card. Haru beside her holds up a pixel compass with a glowing red needle and smiles encouragingly. Small thought bubble above Sia showing a hill pictogram.
```
**p1_c3_fog**
```
Sia and Haru stand on a gentle grassy hillside covered in thick pixel fog; only the ground right under their feet is visible. Sia looks down at her feet, the compass needle glowing and pointing up the slope. Mysterious but cozy mood.
```
**p1_c4_grid**
```
The fog lifts and the hill turns into a translucent cyan wireframe bowl surface. Under it a cream floor grid grows outward from the characters' feet, with orange-red, green (up) and blue axis arrows sprouting. A red arrow appears on the floor plane pointing in the steepest uphill direction. Sia and Haru look amazed.
```

---

## 2부 그릇 굴리기 (담당 모아)

**p2_c1_card**
```
The Doctor gives Moa a task card showing only a pictogram of a bowl with a ball and footprints. Moa grins confidently and gives a thumbs up. Haru holds a basket of colorful balls.
```
**p2_c2_balls**
```
Moa lines up six small balls of different colors on a bench, each with a different sized footprint pictogram beside it. Haru holds a stopwatch. Excited, playful mood.
```
**p2_c3_roll**
```
A giant glossy bowl in the lab. Several balls roll down its inside: some take tiny careful steps, one bounces in big hops, and one flies out over the rim. Moa reacts with a shocked face at the flying ball while Haru laughs.
```
**p2_c4_grid**
```
The bowl turns into a cyan wireframe surface over a cream floor grid with orange-red, green (up) and blue axis arrows. Six dotted trails of different colors lead toward the gold bottom point; one trail spirals outward. Moa and Haru lean in to watch.
```

---

## 3부 휘어짐 재기 (담당 시아)

**p3_c1_card**
```
The Doctor hands Sia a task card showing a long stretched oval bowl pictogram with a zigzag line. Sia adjusts her grip on the card, determined. Haru holds a magnifying glass.
```
**p3_c2_zigzag**
```
Inside a long narrow trough-shaped bowl, a ball bounces wall to wall in a tiring zigzag. Sia covers her eyes in frustration; Haru looks dizzy with little spiral eyes.
```
**p3_c3_curve_tool**
```
Sia holds a glowing curvature gauge (a curved ruler with a bubble level) against the bowl wall. A single bold arrow beams straight from the ball to the bottom. Haru cheers. A yellow banana-shaped valley floats in the background as the next challenge.
```
**p3_c4_grid**
```
The trough and a curved banana-shaped valley become cyan wireframe surfaces over the cream floor grid with orange-red, green (up) and blue axes. A red zigzag trail and a short straight blue trail both end at a gold point. Sia and Haru compare them side by side.
```

---

## 4부 울타리 안에서 (담당 모아)

**p4_c1_card**
```
The Doctor hands Moa a task card showing a pictogram of a circular fence on a tilted board with an upward arrow. Moa scratches her head, puzzled. Haru holds a coil of rope.
```
**p4_c2_fence**
```
On a large tilted wooden board stands a round picket fence. Moa tries to walk straight uphill but bumps into the fence. Haru points along the fence line with a smile.
```
**p4_c3_walk**
```
Moa walks along the inside edge of the round fence, step by step, climbing as she goes. At the highest point on the fence, two glowing arrows (one red, one blue) point in exactly the same direction. Haru claps.
```
**p4_c4_grid**
```
The tilted board turns into a cyan wireframe tilted plane, the fence into a purple glowing ring, over a cream floor grid with orange-red, green (up) and blue axes. A dotted trail follows the ring to a gold point where two parallel arrows stand. Moa and Haru look satisfied.
```

---

## 5부 울퉁불퉁 산 (담당 시아)

**p5_c1_card**
```
The Doctor hands Sia a task card showing a pictogram of a wavy line and a single neuron circle. Sia looks surprised. Haru holds a tray full of tiny marbles.
```
**p5_c2_neuron**
```
Sia and Haru look at a big glowing neuron model on a bench: three small input orbs connect by lines to one central orb with an S-shaped curve symbol inside, then one output orb. Calm study mood.
```
**p5_c3_marbles**
```
Haru pours many tiny marbles onto a bumpy landscape model with several valleys of different depths. Marbles settle into different valleys; only some reach the deepest one. Sia counts on her fingers, worried.
```
**p5_c4_grid**
```
The bumpy landscape becomes a cyan wireframe surface with many hills and valleys over the cream floor grid with orange-red, green (up) and blue axes. Hundreds of tiny dots rest in different valleys; two deepest valleys glow gold. Sia and Haru stare thoughtfully.
```

---

## 6부 옵티마이저 대회 (시아팀 vs 모아팀, 심판 박사)

**p6_c1_card**
```
The Doctor, wearing a referee whistle, holds up a task card with a trophy pictogram. Sia and Moa face each other with competitive smiles, each wearing a team armband of a different color (blue and purple). Haru holds a starting flag.
```
**p6_c2_start**
```
Starting line at the top of a curved yellow banana-shaped valley track. Three balls wait: red (Haru's), blue (Sia's team, with little motion lines suggesting momentum), purple (Moa's team, with tiny adaptive wings). Haru waves the flag.
```
**p6_c3_race**
```
The three balls race down the curved valley. The purple ball is ahead, the blue ball second, the red ball slowly behind. Moa cheers wildly, Sia shouts encouragement, the Doctor watches with a stopwatch.
```
**p6_c4_grid**
```
The race track and a bumpy mountain model both turn into cyan wireframe surfaces over the cream floor grid with orange-red, green (up) and blue axes. Three colored trails reach the gold goal. In the corner the Doctor stamps a pixel seal onto a certificate pictogram while Haru, Sia and Moa celebrate together.
```

---

## 점검

- [ ] 25장 모두 글자·숫자·워터마크 없음 (생기면 다시 생성하거나 지움)
- [ ] 하루 원형(분홍 생머리 + 남색 줄, 번 2개, 바보털, 파란 눈, 라벤더 후드티 + 흰 가운) 유지
- [ ] 시아·모아·박사가 참고 그림과 같은 얼굴·옷
- [ ] 마지막 장(c4)마다 축 색 x 주황빨강 · y 초록(위) · z 파랑
