"""캐릭터 팩(adminmrobo/fruitfly-lab-expressions)을 옆 폴더에 받아 두고 실행 → data/sprites.json
말풍선 얼굴 216px(하루 7 · 시아 6 · 모아 6)과 만화·장면용 얼굴 96px(하루·시아·모아·박사)을 WebP data URI로 만든다.
표정 키: 하루는 접두어 없음, 시아 = sia_, 모아 = moa_ (지침서 5.2 짝 그대로)."""
from PIL import Image
import base64, io, json, os

SRC = os.environ.get("PACK", "../fruitfly-lab-expressions/images/")
PAIR = {"neutral": "E07_explaining", "happy": "E01_joy", "point": "E08_guiding", "surprise": "E04_surprise",
        "think": "E09_thinking", "cheer": "E12_cheering", "wink": "E10_confirming"}
M = {k: "haru/" + v for k, v in PAIR.items()}
for who in ("sia", "moa"):
    for k in ("neutral", "happy", "point", "surprise", "think", "cheer"):
        M[f"{who}_{k}"] = f"{who}/{PAIR[k]}"
FACES = {"sia": "sia/E01_joy", "moa": "moa/E01_joy", "doc": "doctor/E13_neutral", "haru": "haru/E01_joy"}
out, tot = {}, 0
for k, f in list(M.items()) + list(FACES.items()):
    im = Image.open(SRC + f + ".png").convert("RGBA")
    face = k in FACES
    if face:                                         # 얼굴 쪽만 잘라 정사각형으로
        w, h = im.size
        im = im.crop((int(w * .18), int(h * .02), int(w * .82), int(h * .66)))
    n = 96 if face else 216
    bg = Image.new("RGBA", im.size, (212, 212, 214, 255))
    bg.alpha_composite(im)
    img = bg.convert("RGB").resize((n, n), Image.LANCZOS)
    b = io.BytesIO()
    img.save(b, "WEBP", quality=86, method=6)
    out[k] = "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()
    tot += len(b.getvalue())
json.dump(out, open("data/sprites.json", "w"))
print("sprites", len(out), "장", tot, "bytes")
