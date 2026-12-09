"""Make a 1920x1080 plate of every credited photograph: the picture on the channel's paper background.

Usage: python3 frame.py pictures_dir
Reads pictures_dir/credits.json and writes pictures_dir/framed/<section>/<name>.jpg. Archive scans are smaller
than a video frame, so each is enlarged gently (never more than twice) and set on paper rather than stretched
to fill the screen. Wide pictures fill the width; tall ones sit to one side, leaving room for a caption card.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageOps

W, H = 1920, 1080
PAPER, INK = (239, 230, 210), (31, 41, 51)

def plate(src, dst):
    im = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    scale = min(1680 / im.width, 960 / im.height, 2.0)
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    bg = Image.new('RGB', (W, H), PAPER)
    x = (W - im.width) // 2 if im.width > 1000 else 150   # tall pictures sit left, leaving room for a caption card
    y = (H - im.height) // 2
    shadow = Image.new('L', (W, H), 0)
    ImageDraw.Draw(shadow).rectangle([x + 10, y + 14, x + im.width + 10, y + im.height + 14], fill=110)
    bg.paste(Image.new('RGB', (W, H), (60, 50, 40)), (0, 0), shadow.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(bg).rectangle([x - 5, y - 5, x + im.width + 4, y + im.height + 4], fill=(250, 247, 240), outline=INK, width=1)
    bg.paste(im, (x, y))
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    bg.save(dst, quality=90)

def main():
    root = sys.argv[1]
    for c in json.load(open(os.path.join(root, 'credits.json'))):
        plate(os.path.join(root, c['file']), os.path.join(root, 'framed', c['file']))
    print('plates written to', os.path.join(root, 'framed'))

if __name__ == '__main__':
    main()
