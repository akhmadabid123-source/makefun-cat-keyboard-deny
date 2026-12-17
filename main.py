"""Deny Everything: cat on a keyboard, paw still on the keys.

Deterministic PIL scene, 1024x1024 PNG written to /output/entry.png.
The gag is the contrast: huge innocent eyes and a speech-bubble denial
while one paw stays planted on the keys under a screen of gibberish.
"""

import os
from PIL import Image, ImageDraw, ImageFont

CANVAS = 1024
BACKGROUND = (24, 28, 48)
FUR = (240, 150, 60)
FUR_LIGHT = (248, 168, 80)
FUR_DARK = (200, 105, 35)
PINK = (250, 190, 170)
TOE_BEAN = (250, 190, 190)
KEY_FACE = (200, 208, 222)
GIBBERISH = [
    "asdfghjkl;;;;",
    "qwertyuiop[]]]",
    "zxcvbnm,./\\",
    "pppppppppppp",
    "meow_meow_meow",
]


def load_font(size):
    candidates = (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    )
    for path in candidates:
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def draw_monitor(d):
    d.rounded_rectangle([70, 60, 954, 470], 28, fill=(16, 20, 34),
                        outline=(90, 200, 255), width=8)
    d.rounded_rectangle([100, 90, 924, 440], 18, fill=(210, 240, 255))
    for row, line in enumerate(GIBBERISH):
        d.text((140, 120 + row * 62), line, fill=(30, 60, 110),
               font=load_font(46))
    d.rectangle([470, 470, 554, 540], fill=(60, 70, 95))


def draw_desk_and_keyboard(d):
    d.rectangle([0, 820, 1024, 1024], fill=(92, 62, 40))
    d.rounded_rectangle([90, 800, 934, 960], 24, fill=(235, 238, 245),
                        outline=(120, 130, 150), width=6)
    for row in range(3):
        for col in range(12):
            x = 120 + col * 66
            y = 822 + row * 44
            d.rounded_rectangle([x, y, x + 54, y + 34], 7, fill=KEY_FACE)
    # wide space bar under the paw's row
    d.rounded_rectangle([330, 822 + 3 * 44 - 6, 700, 822 + 3 * 44 + 28], 7,
                        fill=KEY_FACE)


def draw_cat(d):
    d.ellipse([250, 560, 780, 900], fill=FUR)
    d.polygon([(300, 600), (340, 430), (460, 540)], fill=FUR)
    d.polygon([(730, 600), (690, 430), (570, 540)], fill=FUR)
    d.polygon([(330, 570), (355, 480), (425, 540)], fill=PINK)
    d.polygon([(700, 570), (675, 480), (605, 540)], fill=PINK)
    d.ellipse([290, 500, 740, 830], fill=FUR_LIGHT)
    for x in (430, 500, 570):
        d.line([x, 515, x, 565], fill=FUR_DARK, width=14)
    # wide innocent eyes aimed up at the viewer
    for cx in (430, 600):
        d.ellipse([cx - 62, 590, cx + 62, 730], fill=(255, 255, 255))
        d.ellipse([cx - 30, 625, cx + 30, 705], fill=(35, 90, 60))
        d.ellipse([cx - 13, 645, cx + 13, 695], fill=(10, 10, 10))
        d.ellipse([cx - 8, 632, cx + 12, 652], fill=(255, 255, 255))
    d.polygon([(495, 730), (535, 730), (515, 755)], fill=(235, 110, 130))
    d.arc([470, 740, 515, 785], 20, 160, fill=(120, 60, 30), width=7)
    d.arc([515, 740, 560, 785], 20, 160, fill=(120, 60, 30), width=7)
    for dy in (-18, 0, 18):
        d.line([300, 735 + dy, 430, 745 + dy // 2],
               fill=(255, 240, 220), width=5)
        d.line([730, 735 + dy, 600, 745 + dy // 2],
               fill=(255, 240, 220), width=5)


def draw_paw_and_bubble(d):
    # paw planted on the keys, toe beans showing
    d.ellipse([600, 790, 790, 920], fill=FUR_LIGHT, outline=FUR_DARK, width=6)
    for cx in (645, 695, 745):
        d.ellipse([cx - 22, 815, cx + 22, 860], fill=TOE_BEAN)
    d.ellipse([665, 862, 730, 910], fill=TOE_BEAN)
    # the denial itself
    d.rounded_rectangle([600, 470, 980, 580], 34, fill=(255, 255, 255))
    d.polygon([(640, 575), (600, 640), (700, 580)], fill=(255, 255, 255))
    d.text((640, 492), "I typed", fill=(20, 20, 30), font=load_font(44))
    d.text((640, 532), "nothing.", fill=(20, 20, 30), font=load_font(44))


def main() -> None:
    img = Image.new("RGB", (CANVAS, CANVAS), BACKGROUND)
    d = ImageDraw.Draw(img)
    draw_monitor(d)
    draw_desk_and_keyboard(d)
    draw_cat(d)
    draw_paw_and_bubble(d)
    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png")
    print("wrote /output/entry.png", img.size)


if __name__ == "__main__":
    main()
