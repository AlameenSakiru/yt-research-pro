"""Draw one contact sheet of every credited photograph, grouped by section.

Usage: python3 overview.py pictures_dir     writes pictures_dir/contact-sheet.jpg
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

NAMES = {'01-road': '01  The road to Yokohama', '02-broadcast': '02  The voice at noon', '03-told': '03  What they had been told',
         '04-waiting': '04  Dying is cheap', '05-landing': '05  Backs to the road', '06-hiroshima': '06  The doctor in Hiroshima',
         '07-boys': '07  Two boys', '08-printed': '08  What could not be printed', '09-hunger': '09  Hunger',
         '10-photo': '10  The photograph', '11-today': '11  What is left'}

def font(size, bold=False):
    for f in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',):
        if os.path.exists(f): return ImageFont.truetype(f, size)
    return ImageFont.load_default()

def main():
    root = sys.argv[1]; credits = json.load(open(os.path.join(root, 'credits.json')))
    cols, tile, pad, head = 9, 200, 10, 44
    sections = sorted({c['section'] for c in credits}); rows = sum((len([c for c in credits if c['section'] == s]) + cols - 1) // cols for s in sections)
    sheet = Image.new('RGB', (cols * (tile + pad) + pad, rows * (tile + 22 + pad) + len(sections) * head + pad + 36), (239, 230, 210))
    d = ImageDraw.Draw(sheet); y = pad
    for s in sections:
        d.text((pad, y + 8), NAMES.get(s, s), fill=(31, 41, 51), font=font(24, True)); y += head
        items = [c for c in credits if c['section'] == s]
        for i, c in enumerate(items):
            x = pad + (i % cols) * (tile + pad); yy = y + (i // cols) * (tile + 22 + pad)
            im = Image.open(os.path.join(root, c['file'])).convert('RGB'); im.thumbnail((tile, tile))
            sheet.paste(im, (x + (tile - im.width) // 2, yy + (tile - im.height) // 2))
            mark = '' if c.get('certain', True) else ' *'
            d.text((x, yy + tile + 4), os.path.basename(c['file'])[:27] + mark, fill=(31, 41, 51), font=font(12))
        y += ((len(items) + cols - 1) // cols) * (tile + 22 + pad)
    d.text((pad, y + 6), '* the library knows of no copyright claim but does not guarantee it: see credits.md', fill=(31, 41, 51), font=font(16))
    sheet.save(os.path.join(root, 'contact-sheet.jpg'), quality=85); print(sheet.size, len(credits))

if __name__ == '__main__':
    main()
