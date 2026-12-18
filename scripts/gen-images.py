"""アイコン/OGP画像を 背景画像(src/assets/VRChat_2026-12-18_23-23-47.624_2160x3840.png)から生成する(任意・手動実行)。
使い方: python scripts/gen-images.py   (Pillow が必要)
名前・紹介文を変えたら OGP も再生成すること。"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

root = Path(__file__).resolve().parent.parent
FONT = sys.argv[1] if len(sys.argv) > 1 else 'C:/Windows/Fonts/NotoSansJP-VF.ttf'
NAME, TAGLINE = 'やぁーさ', '学生趣味開発者 / 境目無き知性'  # profile.ts と揃える
BG = (11, 13, 16)

src = Image.open(root / 'src/assets/VRChat_2026-12-18_23-23-47.624_2160x3840.png').convert('RGB')
# 顔まわりの正方形クロップ(元画像 2160x3840 前提)
face = src.crop((1060, 40, 2060, 1040)).resize((480, 480), Image.LANCZOS)

icons = root / 'public/icons'
icons.mkdir(parents=True, exist_ok=True)
for s in (192, 512):
    face.resize((s, s), Image.LANCZOS).save(icons / f'icon-{s}.png', optimize=True)
face.resize((180, 180), Image.LANCZOS).save(root / 'public/apple-touch-icon.png', optimize=True)
m = Image.new('RGB', (512, 512), BG)  # maskable: 中央80%の安全領域に収める
m.paste(face.resize((360, 360), Image.LANCZOS), (76, 76))
m.save(icons / 'maskable-512.png', optimize=True)
face.resize((48, 48), Image.LANCZOS).save(root / 'public/favicon.ico', sizes=[(48, 48)])

# OGP 1200x630: 背景を全面に、左下に名前
og = src.resize((1200, 2133), Image.LANCZOS).crop((0, 20, 1200, 650))
grad = Image.new('L', og.size, 0)
gd = ImageDraw.Draw(grad)
for y in range(og.height):
    gd.line((0, y, og.width, y), fill=int(230 * max(0, (y - 200) / (og.height - 200))))
og = Image.composite(Image.new('RGB', og.size, BG), og, grad)
d = ImageDraw.Draw(og)
big, small = ImageFont.truetype(FONT, 120), ImageFont.truetype(FONT, 36)
for f, name in ((big, 'Bold'), (small, 'Regular')):
    try: f.set_variation_by_name(name)
    except Exception: pass
size = 36
while d.textlength(TAGLINE, font=small) > 1000 and size > 16:  # 収まるまで縮小
    size -= 2
    small = ImageFont.truetype(FONT, size)
    try: small.set_variation_by_name('Regular')
    except Exception: pass
d.text((60, 400), NAME, font=big, fill=(245, 247, 250))
d.text((64, 548), TAGLINE, font=small, fill=(195, 202, 213))
og.save(root / 'public/og.png', optimize=True)
