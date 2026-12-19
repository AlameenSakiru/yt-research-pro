"""Maps for video 5 (Georg Gärtner, the escaped prisoner), dark-archive colours.

Usage: python3 maps_escaped.py out_dir
Coastlines, rivers and modern borders come from the offline basemap data; town positions are Wikipedia's coordinates.
The Oder-Neisse line is drawn by hand along the two rivers (to a few kilometres), as the 1945 Potsdam line.
The freight route from Deming to Los Angeles follows the Southern Pacific main line through Tucson and Yuma, in outline only.
"""
import os, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import maps, maps_elbe
maps.PAPER, maps.SEA, maps.INK = '#2c2a27', '#14191c', '#e8e1d3'
maps_elbe.RIVER, maps_elbe.NOTE = '#5d7780', '#a9b4b8'
from maps import base, place, frame_width
from maps_elbe import label, arrow, rivers

INK, NOTE, RED = maps.INK, maps_elbe.NOTE, '#d8483a'

ODER_NEISSE = [(14.28, 53.92), (14.42, 53.45), (14.30, 53.05), (14.15, 52.85), (14.62, 52.60), (14.55, 52.34), (14.71, 52.08),
               (14.72, 51.95), (14.65, 51.73), (14.73, 51.55), (14.99, 51.15), (14.83, 50.87)]

def silesia(out):
    lat0, lat1 = 48.6, 55.2; w = frame_width(lat0, lat1, 15.5); lon0 = 15.6 - w / 2
    fig, ax, m = base(lon0, lon0 + w, lat0, lat1, 'i'); rivers(m, 0.45)
    xs, ys = m([p[0] for p in ODER_NEISSE], [p[1] for p in ODER_NEISSE])
    ax.plot(xs, ys, color=RED, linewidth=6, dashes=(4, 2.5), zorder=4)
    place(ax, m, 13.405, 52.52, 'Berlin', big=True, dx=-18, dy=8, ha='right')
    place(ax, m, 16.4823, 50.8449, 'Schweidnitz', big=True, dx=18, dy=-36)
    place(ax, m, 17.0385, 51.1079, 'Breslau', dx=18, dy=8)
    place(ax, m, 13.0645, 52.3906, 'Potsdam', dx=-18, dy=-34, ha='right')
    label(ax, m, 11.2, 53.55, 'Oder-Neisse line, 1945', size=30, color=RED, style='normal', weight='bold')
    label(ax, m, 18.6, 52.2, 'Placed under Polish administration', size=26, color=INK, style='normal')
    label(ax, m, 11.2, 51.0, 'GERMANY', size=28, color=NOTE, style='normal')
    label(ax, m, 17.2, 50.25, 'SILESIA', size=26, color=INK, style='normal', weight='bold')
    label(ax, m, 16.2, 54.95, 'Baltic Sea', size=26)
    fig.savefig(os.path.join(out, 'map-silesia-1945-dark.png')); plt.close(fig)

TRAIN = [(-107.7586, 32.2687), (-110.97, 32.22), (-112.9, 32.6), (-114.62, 32.69), (-116.5, 33.8), (-117.3, 34.06), (-118.0, 33.9), (-118.29, 33.74)]

def west(out, name, train=False, life=False):
    lat0, lat1 = 30.6, 40.6; w = frame_width(lat0, lat1, -115); lon0 = -115.2 - w / 2
    fig, ax, m = base(lon0, lon0 + w, lat0, lat1, 'i')
    m.drawstates(color='#5a5650', linewidth=0.9); m.drawcountries(color='#5a5650', linewidth=1.2)
    place(ax, m, -107.7586, 32.2687, 'Deming', big=True, dx=18, dy=-34)
    label(ax, m, -106.0, 31.0, 'MEXICO', size=24, color=NOTE, style='normal')
    label(ax, m, -106.3, 34.6, 'NEW MEXICO', size=22, color=NOTE, style='normal')
    label(ax, m, -117.6, 37.4, 'CALIFORNIA', size=22, color=NOTE, style='normal')
    label(ax, m, -122.6, 32.4, 'Pacific Ocean', size=28)
    if train:
        arrow(ax, m, TRAIN, RED, width=7, dashed=True)
        label(ax, m, -112.2, 31.35, 'September 1945: by freight train', size=26, color=RED, style='normal', weight='bold')
    if train or life:
        place(ax, m, -118.2923, 33.7361, 'San Pedro', big=True, dx=-18, dy=-34, ha='right')
    if life:
        place(ax, m, -119.7871, 36.7378, 'Fresno', dx=18, dy=-8)
        place(ax, m, -120.3583, 39.3249, 'Sugar Bowl', dx=18, dy=8)
        place(ax, m, -121.8991, 36.9772, 'Aptos', dx=-18, dy=-26, ha='right')
        place(ax, m, -122.4194, 37.7749, 'San Francisco', dx=18, dy=8)
    fig.savefig(os.path.join(out, name)); plt.close(fig)

def pacific(out):
    lat0, lat1 = 15.0, 44.0; w = frame_width(lat0, lat1, -140); lon0 = -140 - w / 2
    fig, ax, m = base(lon0, lon0 + w, lat0, lat1, 'l')
    place(ax, m, -121.8991, 36.9772, 'Aptos', dx=18, dy=-30)
    place(ax, m, -157.8583, 21.3069, 'Honolulu', big=True, dx=-18, dy=-36, ha='right')
    arrow(ax, m, [(-122.2, 36.8), (-135, 31.5), (-148, 25.6), (-156.6, 21.7)], RED, width=7, dashed=True)
    label(ax, m, -138, 38.8, 'About 2,400 miles', size=28, color=RED, style='normal', weight='bold')
    label(ax, m, -152, 18.2, 'HAWAII', size=26, color=INK, style='normal', weight='bold')
    label(ax, m, -138, 22.0, 'Pacific Ocean', size=30)
    fig.savefig(os.path.join(out, 'map-hawaii-dark.png')); plt.close(fig)

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    silesia(out); west(out, 'map-deming-dark.png'); west(out, 'map-escape-train-dark.png', train=True)
    west(out, 'map-new-life-dark.png', life=True); pacific(out); print(sorted(os.listdir(out)))
