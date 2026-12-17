"""Maps for video 4 (German prisoners of war in America), dark-archive colours.

Usage: python3 maps_pows.py out_dir
Coastlines, state lines and rivers come from the offline basemap data; town and camp positions are Wikipedia's
coordinates, to about a kilometre. Modern state lines are the same as in 1943 (48 states). No country borders are drawn.
"""
import os, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import maps, maps_elbe
maps.PAPER, maps.SEA, maps.INK = '#2c2a27', '#14191c', '#e8e1d3'
maps_elbe.RIVER, maps_elbe.NOTE = '#5d7780', '#a9b4b8'
from maps import base, place, frame_width
from maps_elbe import label, arrow

INK, NOTE, RED = maps.INK, maps_elbe.NOTE, '#d8483a'

def tunisia(out):
    lat0, lat1 = 30.5, 39.8; w = frame_width(lat0, lat1, 10); lon0 = 10.2 - w / 2
    fig, ax, m = base(lon0, lon0 + w, lat0, lat1, 'i')
    place(ax, m, 10.1815, 36.8065, 'Tunis', big=True, dx=18, dy=-30)
    place(ax, m, 9.8739, 37.2744, 'Bizerte', dx=-16, dy=8, ha='right')
    label(ax, m, 11.05, 37.25, 'Cape Bon', size=24)
    label(ax, m, 14.5, 35.0, 'Mediterranean Sea', size=30)
    label(ax, m, 9.0, 33.6, 'TUNISIA', size=34, color=INK, style='normal', weight='bold')
    label(ax, m, 4.0, 33.5, 'ALGERIA', size=28, color=NOTE, style='normal')
    label(ax, m, 15.5, 31.4, 'LIBYA', size=28, color=NOTE, style='normal')
    label(ax, m, 13.5, 38.9, 'Sicily', size=24)
    fig.savefig(os.path.join(out, 'map-tunisia-1943-dark.png')); plt.close(fig)

def ocean(out, name, home=False):
    lat0, lat1 = 14.0, 60.5; w = frame_width(lat0, lat1, -33); lon0 = -33 - w / 2
    fig, ax, m = base(lon0, lon0 + w, lat0, lat1, 'l')
    place(ax, m, -74.006, 40.7128, 'New York', big=True, dx=16, dy=10)
    place(ax, m, -76.2859, 36.8508, 'Norfolk, Virginia', dx=16, dy=-30)
    label(ax, m, -40, 30, 'Atlantic Ocean', size=34)
    if not home:
        place(ax, m, 10.1815, 36.8065, 'Tunis', dx=-14, dy=-34, ha='right')
        place(ax, m, -0.6417, 35.6971, 'Oran', dx=-10, dy=-34, ha='right')
        arrow(ax, m, [(-0.64, 35.7), (-6.0, 35.95), (-20, 36.5), (-45, 37.5), (-70.5, 38.8), (-73.3, 40.2)], RED, width=8)
        label(ax, m, -38, 40.2, 'Liberty ships, 1943-1945', size=28, color=RED, style='normal', weight='bold')
    else:
        place(ax, m, 0.1076, 49.4944, '', dx=16, dy=-8)
        place(ax, m, -1.4044, 50.9097, '', dx=-14, dy=14, ha='right')
        arrow(ax, m, [(-73.5, 40.4), (-50, 44.5), (-25, 48.6), (-8, 49.6), (-1.6, 50.6)], RED, width=8)
        arrow(ax, m, [(-73.5, 40.4), (-50, 43.5), (-25, 46.5), (-8, 48.4), (-0.2, 49.35)], RED, width=6, dashed=True)
        label(ax, m, -36, 57.5, '1946: not home, but to Britain and France', size=28, color=RED, style='normal', weight='bold')
        label(ax, m, 2.0, 45.6, 'FRANCE', size=26, color=NOTE, style='normal')
        label(ax, m, -9.5, 54.6, 'BRITAIN', size=26, color=NOTE, style='normal')
        label(ax, m, 10.2, 51.2, 'GERMANY', size=26, color=INK, style='normal', weight='bold')
    fig.savefig(os.path.join(out, name)); plt.close(fig)

CAMPS = [  # (lon, lat, name, dx, dy, ha)
    (-96.5928, 30.8785, 'Camp Hearne', -16, -26, 'right'),
    (-96.4822, 31.6799, 'Mexia', -16, 4, 'right'),
    (-111.9480, 33.4595, 'Papago Park', 16, -30, 'left'),
    (-89.9398, 34.5126, 'Camp Como', 16, 4, 'left'),
    (-92.6379, 32.5232, 'Camp Ruston', 16, 4, 'left'),
    (-94.2330, 43.0700, 'Algona', 16, 4, 'left'),
    (-98.6670, 36.8050, 'Alva', -16, 4, 'right'),
    (-122.5800, 47.0870, 'Camp Lewis', 16, -24, 'left'),
    (-85.9630, 37.8910, 'Fort Knox', 16, 4, 'left'),
    (-71.4500, 41.4500, 'Fort Kearney', -16, 12, 'right'),
    (-94.9200, 39.3500, 'Fort Leavenworth', 16, 4, 'left'),
]

def america(out):
    lat0, lat1 = 23.5, 50.8; w = frame_width(lat0, lat1, -96); lon0 = -96.5 - w / 2
    fig, ax, m = base(lon0, lon0 + w, lat0, lat1, 'l')
    m.drawstates(color='#5a5650', linewidth=0.9); m.drawcountries(color='#5a5650', linewidth=0.9)
    for lon, lat, name, dx, dy, ha in CAMPS:
        place(ax, m, lon, lat, name, dx=dx, dy=dy, size=22, ha=ha)
    label(ax, m, -105.5, 39.0, 'COLORADO', size=20, color=RED, style='normal', weight='bold')
    label(ax, m, -78.6, 37.6, 'VIRGINIA', size=20, color=RED, style='normal', weight='bold')
    label(ax, m, -106, 24.6, 'About 700 camps in 46 of the 48 states', size=28, color=INK, style='normal')
    fig.savefig(os.path.join(out, 'map-camps-dark.png')); plt.close(fig)

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    tunisia(out); ocean(out, 'map-atlantic-1943-dark.png'); ocean(out, 'map-atlantic-1946-dark.png', home=True); america(out)
