# EP.08 최적화 연습 — Genspark 이미지 프롬프트

부별 표지 6장 + 부별 만화 4장 × 6부 = 30장. 모두 16:9, 16비트 RPG 픽셀아트, **그림 안 글자·숫자·기호 없음**(말은 페이지 말풍선으로 넣음).

## 쓰는 법

1. **참고 그림을 같이 올립니다.** 캐릭터 팩(fruitfly-lab-expressions)에서 하루·시아·모아·박사 원형 그림을 한 장씩 첨부하고, 프롬프트 맨 앞에 "Keep each character identical to the attached reference sheets."가 들어가게 합니다. 시아·모아·박사는 아래에서 외모를 따로 적지 않았으니 참고 그림이 꼭 필요합니다.
2. 아래 **공통 스타일**을 매번 프롬프트 앞에 붙이고, 장마다 **장면** 문단을 이어 붙입니다.
3. 저장 이름: 표지 `images/cover_partN.webp`(960×540), 만화 `images/comic/pN_cK_이름.webp`(N = 부, K = 1~4). 홈 썸네일은 1부 표지를 960px 폭으로 `thumbs/haru_lab/ep08.webp`.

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

## 부별 표지 6장 (`images/cover_part1.webp` ~ `cover_part6.webp`, 960×540)

머리글 오른쪽에 들어가는 표지입니다(EP.04 2부 머리글 형식). 홈 썸네일 `thumbs/haru_lab/ep08.webp`는 1부 표지를 씁니다.

**cover_part1**
```
Title-screen illustration. A foggy grassy hill in Haru's 3D lab room. Sia holds a glowing pixel compass whose red needle points uphill. Haru points at a bold red arrow lying on a cream floor grid with orange-red, green (up) and blue axis arrows. In the corner the Doctor holds up a task card with a hill pictogram. Adventurous, curious mood.
```
**cover_part2**
```
Title-screen illustration. A giant glossy bowl; several colorful balls roll down its inside along dotted trails toward a gold bottom point, and one ball bounces out over the rim. Moa grins and points at the flying ball, Haru holds a stopwatch. Cream floor grid with orange-red, green (up) and blue axis arrows. Playful mood.
```
**cover_part3**
```
Title-screen illustration. A long narrow trough-shaped bowl: a red ball zigzags wall to wall while a blue ball goes straight to the gold bottom. Sia holds a glowing curved ruler with a bubble level, Haru beside her looks impressed. A yellow banana-shaped valley floats in the background. Cream floor grid with orange-red, green (up) and blue axes.
```
**cover_part4**
```
Title-screen illustration. A tilted wooden board with a purple glowing circular fence. Moa walks along the inside of the fence toward its highest point, where two glowing arrows (red and blue) stand parallel. Haru claps nearby. Cream floor grid with orange-red, green (up) and blue axes.
```
**cover_part5**
```
Title-screen illustration. A bumpy landscape with many hills and valleys; hundreds of tiny marbles rest in different valleys, and the two deepest valleys glow gold. Sia looks down thoughtfully, Haru holds an empty marble tray. A small glowing neuron model sits on a bench in the foreground. Cream floor grid with orange-red, green (up) and blue axes.
```
**cover_part6**
```
Title-screen illustration. A curved yellow banana-shaped valley race track: red, blue and purple balls race toward a gold goal flag. Sia (blue armband) and Moa (purple armband) cheer for their balls, Haru waves a starting flag, the Doctor stands as referee with a whistle and stopwatch. Six small pixel seals float in the sky like trophies. Festive tournament mood.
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

- [ ] 30장 모두 글자·숫자·워터마크 없음 (생기면 다시 생성하거나 지움)
- [ ] 하루 원형(분홍 생머리 + 남색 줄, 번 2개, 바보털, 파란 눈, 라벤더 후드티 + 흰 가운) 유지
- [ ] 시아·모아·박사가 참고 그림과 같은 얼굴·옷
- [ ] 마지막 장(c4)마다 축 색 x 주황빨강 · y 초록(위) · z 파랑
