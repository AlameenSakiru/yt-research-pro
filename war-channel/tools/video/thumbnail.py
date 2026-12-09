"""Draw video 1's thumbnail (1280x720): the Japanese man watching the landing, with the headline on a dark panel.

Usage: python3 thumbnail.py episode_dir          writes episode_dir/thumbnail.jpg
       python3 thumbnail.py episode_dir photo    writes thumbnail-background.jpg (no words) and thumbnail-photo.jpg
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



def photo_version(ep, words=(('THEY', None), ('EXPECTED', None), ('MONSTERS', 'red'))):
    """A second thumbnail built on the real photograph alone: writes thumbnail-background.jpg (no words) and thumbnail-photo.jpg.

    The photograph fills the right of the frame; the left is the same photograph, enlarged, blurred and darkened, so the
    headline sits on a background that belongs to the picture."""
    from PIL import ImageFilter
    src = Image.open(os.path.join(ep, 'pictures', '05-landing', 'the-war-against-japan-p-459.jpg')).convert('L')
    src = src.crop((0, 380, src.width, src.height)); src = ImageOps.autocontrast(src, cutoff=1)
    src = ImageEnhance.Contrast(src).enhance(1.2)
    tone = ImageOps.colorize(src, (14, 12, 10), (246, 238, 220), mid=(128, 116, 98))          # a warm print tone, not flat grey
    h = 720; w = round(tone.width * h / tone.height); photo = tone.resize((w, h), Image.LANCZOS); x0 = 1280 - w
    fill = tone.resize((1280, round(tone.height * 1280 / tone.width)), Image.LANCZOS)
    top = (fill.height - 720) // 2; fill = fill.crop((0, top, 1280, top + 720)).filter(ImageFilter.GaussianBlur(26))
    fill = ImageEnhance.Brightness(fill).enhance(0.38)
    im = fill.copy(); edge = Image.new('L', (1280, 720), 0); ed = ImageDraw.Draw(edge)
    for x in range(1280): ed.line([x, 0, x, 720], fill=max(0, min(255, int((x - x0) * 255 / 200))))
    im.paste(photo, (x0, 0), edge.crop((x0, 0, 1280, 720)))
    shade = Image.new('L', (1280, 720), 0); sd = ImageDraw.Draw(shade)                          # darker toward the left, under the words
    for x in range(1280): sd.line([x, 0, x, 720], fill=max(0, int(150 * (1 - x / 760))))
    im.paste(Image.new('RGB', (1280, 720), (8, 7, 6)), (0, 0), shade)
    im.save(os.path.join(ep, 'thumbnail-background.jpg'), quality=93)
    d = ImageDraw.Draw(im); face = '/usr/share/fonts/truetype/inter/InterDisplay-BlackItalic.ttf'
    if not os.path.exists(face):
        import subprocess
        face = subprocess.run(['fc-match', '-f', '%{file}', 'Inter Display:style=Black Italic'], capture_output=True, text=True).stdout
    size = 168; font = ImageFont.truetype(face, size)
    while max(d.textlength(t, font=font) for t, _ in words) > 760: size -= 4; font = ImageFont.truetype(face, size)
    y = (720 - len(words) * size * 1.02) / 2 - 10
    for text, colour in words:
        d.text((44 + 6, y + 8), text, font=font, fill=(0, 0, 0))
        d.text((44, y), text, font=font, fill=(232, 30, 24) if colour else (246, 236, 208), stroke_width=3, stroke_fill=(10, 9, 8))
        y += size * 1.02
    im.save(os.path.join(ep, 'thumbnail-photo.jpg'), quality=93); print('photo version', size)

if __name__ == '__main__':
    photo_version(sys.argv[1]) if len(sys.argv) > 2 and sys.argv[2] == 'photo' else main()
