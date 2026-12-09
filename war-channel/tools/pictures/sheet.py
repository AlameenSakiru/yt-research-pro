"""Make numbered contact sheets from the candidate thumbnails.

Usage: python3 sheet.py out_dir [per_sheet]
Each tile shows the candidate id and a licence code: PD (public domain), BY (attribution needed), -- (do not use).
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

def licence_class(c):
    lic = (c.get('licence') or '').lower()
    if 'public domain' in lic or lic.startswith('pd') or 'cc0' in lic or 'no restrictions' in lic: return 'PD'
    if lic.startswith('cc by') and 'sa' not in lic and 'nc' not in lic and 'nd' not in lic: return 'BY'
    return '--'

def main():
    out_dir = sys.argv[1]; per = int(sys.argv[2]) if len(sys.argv) > 2 else 48
    cands = json.load(open(os.path.join(out_dir, 'candidates.json')))
    cols, tile, pad = 8, 190, 6
    font = ImageFont.load_default()
    for s in range(0, len(cands), per):
        chunk = cands[s:s + per]; rows = (len(chunk) + cols - 1) // cols
        sheet = Image.new('RGB', (cols * (tile + pad) + pad, rows * (tile + 20 + pad) + pad), 'white'); d = ImageDraw.Draw(sheet)
        for i, c in enumerate(chunk):
            x = pad + (i % cols) * (tile + pad); y = pad + (i // cols) * (tile + 20 + pad)
            fn = os.path.join(out_dir, 'thumbs', f"{c['id']:04d}.jpg")
            try:
                im = Image.open(fn).convert('RGB'); im.thumbnail((tile, tile)); sheet.paste(im, (x + (tile - im.width) // 2, y + (tile - im.height) // 2))
            except Exception:
                d.rectangle([x, y, x + tile, y + tile], outline='red')
            kind = 'VIDEO ' if not (c.get('mime') or '').startswith('image/') else ''
            d.text((x, y + tile + 3), f"{c['id']}  {licence_class(c)}  {kind}{c['section'][:10]}", fill='black', font=font)
        name = os.path.join(out_dir, f'sheet_{s // per + 1:02d}.jpg'); sheet.save(name, quality=80); print(name, sheet.size)

if __name__ == '__main__':
    main()
