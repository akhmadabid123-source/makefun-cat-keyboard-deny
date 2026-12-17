"""Deny Everything: a cat on a keyboard, paw still on the keys.

Deterministic PIL drawing, 1024x1024 PNG to /output/entry.png.
Close-up gag: wide innocent eyes, one paw planted on the keyboard,
monitor glowing with the gibberish it just typed, speech bubble denial.
"""

import os
from PIL import Image, ImageDraw, ImageFont


def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def main() -> None:
    img = Image.new("RGB", (1024, 1024), (24, 28, 48))
    d = ImageDraw.Draw(img)
    # monitor with gibberish
    d.rounded_rectangle([70, 60, 954, 470], 28, fill=(16, 20, 34),
                        outline=(90, 200, 255), width=8)
    d.rounded_rectangle([100, 90, 924, 440], 18, fill=(210, 240, 255))
    lines = ["asdfghjkl;;;;", "qwertyuiop[]]]", "zxcvbnm,./\\",
             "pppppppppppp", "meow_meow_meow"]
    for i, t in enumerate(lines):
        d.text((140, 120 + i * 62), t, fill=(30, 60, 110), font=font(46))
    d.rectangle([470, 470, 554, 540], fill=(60, 70, 95))
    # desk
    d.rectangle([0, 820, 1024, 1024], fill=(92, 62, 40))
    # keyboard
    d.rounded_rectangle([90, 800, 934, 960], 24, fill=(235, 238, 245),
                        outline=(120, 130, 150), width=6)
    for r in range(3):
        for c in range(12):
            x, y = 120 + c * 66, 822 + r * 44
            d.rounded_rectangle([x, y, x + 54, y + 34], 7,
                                fill=(200, 208, 222))
    d.rounded_rectangle([330, 822 + 3 * 44 - 6, 700, 822 + 3 * 44 + 28], 7,
                        fill=(200, 208, 222))
    # cat body and head (orange tabby, close-up)
    d.ellipse([250, 560, 780, 900], fill=(240, 150, 60))
    d.polygon([(300, 600), (340, 430), (460, 540)], fill=(240, 150, 60))
    d.polygon([(730, 600), (690, 430), (570, 540)], fill=(240, 150, 60))
    d.polygon([(330, 570), (355, 480), (425, 540)], fill=(250, 190, 170))
    d.polygon([(700, 570), (675, 480), (605, 540)], fill=(250, 190, 170))
    d.ellipse([290, 500, 740, 830], fill=(248, 168, 80))
    for x in (430, 500, 570):  # forehead stripes
        d.line([x, 515, x, 565], fill=(200, 105, 35), width=14)
    # huge innocent eyes looking up at viewer
    for cx in (430, 600):
        d.ellipse([cx - 62, 590, cx + 62, 730], fill=(255, 255, 255))
        d.ellipse([cx - 30, 625, cx + 30, 705], fill=(35, 90, 60))
        d.ellipse([cx - 13, 645, cx + 13, 695], fill=(10, 10, 10))
        d.ellipse([cx - 8, 632, cx + 12, 652], fill=(255, 255, 255))
    # nose, small denying mouth, whiskers
    d.polygon([(495, 730), (535, 730), (515, 755)], fill=(235, 110, 130))
    d.arc([470, 740, 515, 785], 20, 160, fill=(120, 60, 30), width=7)
    d.arc([515, 740, 560, 785], 20, 160, fill=(120, 60, 30), width=7)
    for dy in (-18, 0, 18):
        d.line([300, 735 + dy, 430, 745 + dy // 2], fill=(255, 240, 220), width=5)
        d.line([730, 735 + dy, 600, 745 + dy // 2], fill=(255, 240, 220), width=5)
    # paw planted on the keys, toe beans visible
    d.ellipse([600, 790, 790, 920], fill=(248, 168, 80),
              outline=(200, 105, 35), width=6)
    for cx in (645, 695, 745):
        d.ellipse([cx - 22, 815, cx + 22, 860], fill=(250, 190, 190))
    d.ellipse([665, 862, 730, 910], fill=(250, 190, 190))
    # speech bubble denial
    d.rounded_rectangle([600, 470, 980, 580], 34, fill=(255, 255, 255))
    d.polygon([(640, 575), (600, 640), (700, 580)], fill=(255, 255, 255))
    d.text((640, 492), "I typed", fill=(20, 20, 30), font=font(44))
    d.text((640, 538 - 6), "nothing.", fill=(20, 20, 30), font=font(44))
    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png")
    print("wrote /output/entry.png", img.size)


if __name__ == "__main__":
    main()
