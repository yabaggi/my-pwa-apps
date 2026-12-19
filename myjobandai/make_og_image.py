#!/usr/bin/env python3
"""Regenerate og-image.png (1200x630 share preview) for مهنتي والمساعد الذكي.
Needs Pillow with libraqm for correct Arabic shaping: pip install pillow
Run: python3 make_og_image.py
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG, CARD, TEXT, MUTED = "#f6f4ef", "#ffffff", "#1d2430", "#6b7280"
BRAND, SOFT, LINE = "#0e7a5f", "#e8f4f0", "#e5e0d5"
KUFI = "/usr/share/fonts/truetype/noto/NotoKufiArabic-{}"
SANS = "/usr/share/fonts/truetype/noto/NotoSansArabic-{}"

def font(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)
d.rectangle([0, 0, W, 14], fill=BRAND)
d.ellipse([W - 260, -190, W + 90, 160], fill=SOFT)
d.ellipse([-150, H - 170, 190, H + 170], fill=SOFT)

def centered(text, y, fnt, fill):
    d.text((W / 2, y), text, font=fnt, fill=fill, anchor="ma",
           direction="rtl", language="ar")

# kicker pill
kicker = "١٬٢٢٤ وظيفة عربية محلّلة"
kf = font(SANS.format("Bold.ttf"), 30)
kw = d.textlength(kicker, font=kf, direction="rtl", language="ar")
d.rounded_rectangle([(W - kw) / 2 - 28, 78, (W + kw) / 2 + 28, 140],
                    radius=31, fill=SOFT, outline=LINE)
centered(kicker, 88, kf, BRAND)

centered("مهنتي والمساعد الذكي", 168, font(KUFI.format("ExtraBold.ttf"), 92), TEXT)
centered("كيف يساعد الذكاء الاصطناعي في وظيفتك أنت؟", 312,
         font(KUFI.format("SemiBold.ttf"), 44), BRAND)
centered("تحليل أثر، أمثلة برومبتات جاهزة، أدوات مقترحة لكل مهنة", 390,
         font(SANS.format("Regular.ttf"), 32), MUTED)

stats = [("١٬٣٧٢", "مسمى وظيفي"), ("٣٬٦٧٢", "برومبت جاهز"), ("٢١١", "أداة ذكاء اصطناعي")]
box_w, gap, y0 = 300, 28, 448
x = (W - (box_w * 3 + gap * 2)) / 2
for num, label in reversed(stats):  # RTL: first stat on the right
    d.rounded_rectangle([x, y0, x + box_w, y0 + 124], radius=18,
                        fill=CARD, outline=LINE)
    d.text((x + box_w / 2, y0 + 12), num, font=font(KUFI.format("Bold.ttf"), 44),
           fill=BRAND, anchor="ma", direction="rtl", language="ar")
    d.text((x + box_w / 2, y0 + 72), label, font=font(SANS.format("Regular.ttf"), 26),
           fill=MUTED, anchor="ma", direction="rtl", language="ar")
    x += box_w + gap

img.save("og-image.png")
print("wrote og-image.png", img.size)
