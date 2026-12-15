"""Maps for video 3 (Bastogne, December 1944).

Usage: python3 maps_bastogne.py research_maps_dir out_dir

1. One map drawn in the channel's style: western Europe on 16 December 1944, the attack toward the Meuse and Antwerp.
   Coastlines and rivers come from the offline basemap data; town positions are Wikipedia's coordinates. No borders are drawn.
2. Frames cut from the US Army's official history maps (Cole, "The Ardennes: Battle of the Bulge", CMH 1965; public domain,
   downloaded from the ibiblio mirror into research/maps/). The video builder stretches a map to 1920x1080, so every frame
   is cut at 16:9. The full maps are also saved whole, to be shown on paper with a caption.
3. One of those frames (Map VI, south of Bastogne) carries a line we drew: the four Germans' walk up the Arlon road from
   Remoifosse (Cole spells it "Remonfosse") to the American line, about 11:30 on 22 December. It is marked as ours on screen.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import maps, maps_elbe
from maps import base, place, frame_width, FONT, RED
from maps_elbe import rivers, label, arrow

def europe(out, dark=False):
    """dark=True draws the same map for the dark-archive look: charcoal land, near-black sea, off-white ink, a brighter red."""
    if dark:
        maps.PAPER, maps.SEA, maps.INK = '#2c2a27', '#14191c', '#e8e1d3'
        maps_elbe.RIVER, maps_elbe.NOTE = '#5d7780', '#a9b4b8'
    INK, red = maps.INK, '#d8483a' if dark else RED
    lat0, lat1 = 49.25, 51.55; w = frame_width(lat0, lat1, 5.4); lon0 = 5.35 - w / 2
    fig, ax, m = base(lon0, lon0 + w, lat0, lat1, 'h'); rivers(m, 1.2)
    place(ax, m, 4.4025, 51.2194, 'Antwerp', big=True, dx=18, dy=8)
    place(ax, m, 4.3525, 50.8467, 'Brussels', dx=-16, dy=-6, ha='right')
    place(ax, m, 5.72, 50.0042, 'Bastogne', big=True, dx=18, dy=-30)
    place(ax, m, 4.8667, 50.4667, 'Namur', dx=-16, dy=4, ha='right')
    place(ax, m, 4.9167, 50.2667, 'Dinant', dx=-16, dy=-30, ha='right')
    place(ax, m, 6.0836, 50.7756, 'Aachen', dx=16, dy=6)
    place(ax, m, 6.13, 49.6114, 'Luxembourg', dx=16, dy=-14)
    label(ax, m, 4.62, 49.95, 'Meuse', size=28, rot=70, color=maps_elbe.NOTE)
    label(ax, m, 5.75, 50.42, 'ARDENNES', size=34, color=INK, style='normal', weight='bold')
    arrow(ax, m, [(6.75, 50.15), (6.1, 50.12), (5.45, 50.2), (4.98, 50.32)], red, width=10)
    arrow(ax, m, [(4.92, 50.42), (4.7, 50.8), (4.47, 51.12)], red, width=7, dashed=True)
    label(ax, m, 5.55, 51.0, 'The goal:\nAntwerp', size=30, color=red, style='normal', weight='bold')
    if not dark: label(ax, m, 7.2, 49.4, '16 December 1944', size=34, color=INK, style='normal')   # the dark video lays its own date over it
    fig.savefig(os.path.join(out, 'map-europe-dec-1944-dark.png' if dark else 'map-europe-dec-1944.png')); plt.close(fig)

def frame(src, box, dst):
    """Cut a 16:9 box out of a scanned map; the builder scales it to 1920x1080."""
    x0, y0, x1, y1 = box
    assert abs((x1 - x0) / (y1 - y0) - 16 / 9) < 0.01, (dst, box)
    Image.open(src).convert('RGB').crop(box).resize((1920, 1080), Image.LANCZOS).save(dst, quality=92)

def walk(src, dst):
    """Map VI south of Bastogne, with the envoys' route drawn on the Arlon road."""
    box = (760, 560, 1720, 1100)
    im = Image.open(src).convert('RGB').crop(box).resize((1920, 1080), Image.LANCZOS); d = ImageDraw.Draw(im)
    s = 1920 / (box[2] - box[0]); P = lambda x, y: ((x - box[0]) * s, (y - box[1]) * s)
    a, b = P(1243, 1012), P(1250, 920)          # Remonfosse up the road to the US line (Cole Map VI pixels)
    n = 9
    for i in range(n):                          # a dashed line, drawn by hand so it sits on the road
        if i % 2: continue
        p = (a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n); q = (a[0] + (b[0] - a[0]) * (i + 1) / n, a[1] + (b[1] - a[1]) * (i + 1) / n)
        d.line([p, q], fill=(255, 255, 255), width=22); d.line([p, q], fill=(30, 29, 33), width=12)
    tip = b; d.polygon([(tip[0], tip[1] - 34), (tip[0] - 22, tip[1] + 8), (tip[0] + 22, tip[1] + 8)], fill=(30, 29, 33), outline=(255, 255, 255))
    font = ImageFont.truetype('/usr/share/fonts/X11/Type1/c0632bt_.pfb', 40); small = ImageFont.truetype('/usr/share/fonts/X11/Type1/c0583bt_.pfb', 30)
    tx, ty = a[0] + 70, a[1] - 150
    for t, f, y in (('22 December, about 11:30', font, 0), ('Four Germans under white flags', small, 52), ('(route drawn by us on the US Army map)', small, 92)):
        w = d.textlength(t, font=f); d.rectangle([tx - 10, ty + y - 4, tx + w + 10, ty + y + 44], fill=(250, 247, 240)); d.text((tx, ty + y), t, font=f, fill=(30, 29, 33))
    im.save(dst, quality=92)

def main():
    src, out = sys.argv[1], sys.argv[2]; os.makedirs(out, exist_ok=True)
    S = lambda n: os.path.join(src, f'cole-map-{n}.jpg'); O = lambda n: os.path.join(out, n)
    europe(out); europe(out, dark=True)
    frame(S('I'), (300, 800, 1700, 1587), O('cole-map-i-ardennes.jpg'))           # the German plan: Meuse, Marche, Bastogne, Libramont
    frame(S('IV'), (0, 40, 2000, 1165), O('cole-map-iv.jpg'))                       # 16-19 Dec: the road to Bastogne
    frame(S('VI'), (0, 20, 2000, 1145), O('cole-map-vi.jpg'))                       # the perimeter, 19-23 Dec
    frame(S('VI'), (1120, 520, 1920, 970), O('cole-map-vi-east.jpg'))               # Mageret, Neffe, Longvilly: Panzer Lehr's approach
    frame(S('4'), (0, 0, 1000, 562), O('cole-map-4-christmas.jpg'))                 # Champs and Hemroulle, 25 Dec
    frame(S('4'), (0, 328, 1000, 890), O('cole-map-4-south.jpg'))                   # Assenois, 26 Dec
    walk(S('VI'), O('cole-map-vi-walk.jpg'))
    Image.open(S('I')).convert('RGB').save(O('cole-map-i.jpg'), quality=92)          # whole maps, shown on paper with a caption
    Image.open(S('IX')).convert('RGB').crop((300, 250, 1500, 1800)).save(O('cole-map-ix-relief.jpg'), quality=92)   # the 4th Armored drive from Arlon, upright
    Image.open(S('IX')).convert('RGB').crop((2124, 47, 2897, 604)).save(O('cole-map-ix-inset.jpg'), quality=92)
    print(sorted(os.listdir(out)))

if __name__ == '__main__':
    main()
