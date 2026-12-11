"""Draw the maps for video 2 (the Elbe, April 1945) in the channel's style.

Usage: python3 maps_elbe.py out_dir
Coastlines and rivers come from the offline basemap data. Village positions are approximate (to about a kilometre);
what matters on screen is which bank each one is on: Strehla on the west bank, Lorenzkirch and Kreinitz on the east.
No 1945 borders are drawn: the offline data holds only modern ones, which would be wrong for 1945.
"""
import os, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from maps import base, place, frame_width, FONT, INK, RED

RIVER, NOTE = '#6f8d96', '#44525c'

def rivers(m, width):
    m.drawrivers(color=RIVER, linewidth=width, zorder=2)

def label(ax, m, lon, lat, text, size=26, color=NOTE, style='italic', rot=0, ha='center', weight='normal'):
    x, y = m(lon, lat)
    ax.text(x, y, text, fontsize=size, fontname=FONT, color=color, style=style, rotation=rot, ha=ha, va='center', fontweight=weight, zorder=6)

def arrow(ax, m, pts, color, width=7, dashed=False):
    xs, ys = m([p[0] for p in pts], [p[1] for p in pts])
    if len(pts) > 2:
        ax.plot(xs[:-1], ys[:-1], color=color, linewidth=width, solid_capstyle='round', dashes=(4, 2.5) if dashed else (None, None), zorder=4)
    ax.annotate('', xy=(xs[-1], ys[-1]), xytext=(xs[-2], ys[-2]), zorder=4,
                arrowprops=dict(arrowstyle='-|>,head_length=1.4,head_width=0.8', color=color, linewidth=width, linestyle='--' if dashed else '-'))

def europe(out):
    lat0, lat1 = 45.0, 56.8; w = frame_width(lat0, lat1, 13); lon0 = 13.2 - w / 2
    fig, ax, m = base(lon0, lon0 + w, lat0, lat1, 'i'); rivers(m, 0.45)
    place(ax, m, 13.405, 52.52, 'Berlin', big=True, dx=18, dy=10)
    place(ax, m, 13.006, 51.560, 'Torgau', big=True, dx=0, dy=-52, ha='center')
    label(ax, m, 12.1, 53.1, 'Elbe', size=24, rot=-35)
    arrow(ax, m, [(21.5, 51.9), (17.5, 51.75), (14.0, 51.62)], RED, width=9)
    label(ax, m, 20.2, 52.75, 'Red Army', size=34, color=RED, style='normal', weight='bold')
    arrow(ax, m, [(5.2, 51.1), (8.8, 51.35), (12.0, 51.5)], INK, width=9)
    label(ax, m, 6.9, 50.35, 'Americans and British', size=30, color=INK, style='normal', weight='bold')
    label(ax, m, 18.5, 46.2, 'April 1945', size=34, color=INK, style='normal')
    fig.savefig(os.path.join(out, 'map-europe-april-1945.png')); plt.close(fig)

STRETCH = dict(lat0=51.25, lat1=51.63, lon=12.97)
TOWNS = [  # name, lon, lat, dx, dy, ha
    ('Wurzen', 12.7395, 51.3707, -18, 8, 'right'),
    ('Torgau', 13.0059, 51.5603, 20, 6, 'left'),
    ('Leckwitz', 13.122, 51.364, -16, 16, 'right'),
    ('Strehla', 13.2262, 51.3540, -16, -36, 'right'),
    ('Lorenzkirch', 13.258, 51.350, 18, -26, 'left'),
    ('Kreinitz', 13.265, 51.384, 18, 4, 'left'),
]

def stretch(out, name, kotzebue=False, robertson=False):
    s = STRETCH; w = frame_width(s['lat0'], s['lat1'], s['lon']); lon0 = s['lon'] - w / 2
    fig, ax, m = base(lon0, lon0 + w, s['lat0'], s['lat1'], 'f'); rivers(m, 5)
    for t in TOWNS:
        place(ax, m, t[1], t[2], t[0], dx=t[3], dy=t[4], ha=t[5], big=t[0] == 'Torgau')
    label(ax, m, 12.66, 51.555, 'Mulde: the American\nhalt line', size=24, ha='left')
    label(ax, m, 13.10, 51.505, 'Elbe', size=30, rot=-35)
    label(ax, m, 13.35, 51.60, '25 April 1945', size=30, color=INK, style='normal')
    if kotzebue:
        arrow(ax, m, [(12.93, 51.36), (13.122, 51.364), (13.215, 51.357), (13.25, 51.352)], RED, width=6, dashed=True)
        label(ax, m, 13.02, 51.33, 'Kotzebue, about 11:30', size=24, color=RED, style='normal')
    if robertson:
        arrow(ax, m, [(12.76, 51.385), (12.88, 51.47), (12.99, 51.553)], RED, width=6, dashed=True)
        label(ax, m, 12.79, 51.47, 'Robertson, about 16:00', size=24, color=RED, style='normal', ha='right')
    fig.savefig(os.path.join(out, name)); plt.close(fig)

def july(out):
    lat0, lat1 = 47.6, 55.2; w = frame_width(lat0, lat1, 11); lon0 = 11.2 - w / 2
    fig, ax, m = base(lon0, lon0 + w, lat0, lat1, 'i'); rivers(m, 0.45)
    place(ax, m, 13.405, 52.52, 'Berlin', big=True, dx=18, dy=10)
    place(ax, m, 13.006, 51.560, 'Torgau', big=True, dx=18, dy=-12)
    arrow(ax, m, [(12.6, 51.0), (11.2, 50.85), (9.6, 50.75)], INK, width=8)
    label(ax, m, 11.1, 50.25, 'American troops pull back west', size=28, color=INK, style='normal', weight='bold')
    label(ax, m, 11.1, 49.85, '1 to 3 July 1945', size=26, color=INK, style='normal')
    label(ax, m, 15.4, 51.0, 'Soviet zone', size=34, color=RED, style='normal', weight='bold')
    fig.savefig(os.path.join(out, 'map-july-1945-pullback.png')); plt.close(fig)

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    europe(out)
    stretch(out, 'map-elbe-stretch.png')
    stretch(out, 'map-elbe-kotzebue.png', kotzebue=True)
    stretch(out, 'map-elbe-both-patrols.png', kotzebue=True, robertson=True)
    july(out)
    print(sorted(os.listdir(out)))
