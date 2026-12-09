"""Draw video 1's thumbnail (1280x720): the Japanese man watching the landing, with the headline on a dark panel.

Usage: python3 thumbnail.py episode_dir      writes episode_dir/thumbnail.jpg
"""
import os, sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFont, ImageOps

T1 = '/usr/share/fonts/X11/Type1/'
BOLD, TYPE = T1 + 'c0632bt_.pfb', T1 + 'c0583bt_.pfb'
INK, PAPER, RED = (24, 23, 27), (240, 233, 216), (226, 66, 48)

def main():
    ep = sys.argv[1]
    photo = Image.open(os.path.join(ep, 'pictures', '05-landing', 'the-war-against-japan-p-459.jpg')).convert('L')
    photo = photo.crop((0, 380, photo.width, photo.height))                     # the beach, the troops and the man's back
    photo = ImageOps.autocontrast(photo, cutoff=1); photo = ImageEnhance.Contrast(photo).enhance(1.15).convert('RGB')
    h = 720; w = round(photo.width * h / photo.height); photo = photo.resize((w, h), Image.LANCZOS)
    im = Image.new('RGB', (1280, 720), INK); x0 = 1280 - w; im.paste(photo, (x0, 0))
    fade = Image.new('L', (1280, 720), 0); fd = ImageDraw.Draw(fade)            # dark panel melting into the photo's left edge
    for x in range(1280):
        a = 255 if x < x0 + 20 else max(0, 255 - int((x - x0 - 20) * 255 / 230))
        fd.line([x, 0, x, 720], fill=a)
    im.paste(Image.new('RGB', (1280, 720), INK), (0, 0), fade)
    d = ImageDraw.Draw(im)
    d.rectangle([56, 92, 136, 100], fill=RED)
    x = 56
    for c in 'JAPAN, 1945':
        d.text((x, 118), c, font=ImageFont.truetype(TYPE, 44), fill=PAPER); x += d.textlength(c, font=ImageFont.truetype(TYPE, 44)) + 6
    big = ImageFont.truetype(BOLD, 128)
    for i, (line, colour) in enumerate([('THEY', PAPER), ('EXPECTED', PAPER), ('THE WORST', RED)]):
        d.text((52, 200 + i * 138), line, font=big, fill=colour, stroke_width=2, stroke_fill=INK)
    im.save(os.path.join(ep, 'thumbnail.jpg'), quality=92); print(im.size)

if __name__ == '__main__':
    main()
