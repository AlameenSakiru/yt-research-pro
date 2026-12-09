"""Draw the maps for video 1 in the channel's style (paper, dark ink, red dashed line).

Usage: python3 maps.py out_dir
Coastlines come from the offline data in the basemap-data-hires package.
"""
import os, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.basemap import Basemap

PAPER, SEA, INK, RED = '#efe6d2', '#b7c3c4', '#1f2933', '#a8342a'
FONT = 'DejaVu Serif'

def base(lon0, lon1, lat0, lat1, res):
    fig = plt.figure(figsize=(19.2, 10.8), dpi=100); ax = fig.add_axes([0, 0, 1, 1])
    m = Basemap(projection='merc', llcrnrlon=lon0, urcrnrlon=lon1, llcrnrlat=lat0, urcrnrlat=lat1, resolution=res, ax=ax, fix_aspect=False)
    m.drawmapboundary(fill_color=SEA, linewidth=0); m.fillcontinents(color=PAPER, lake_color=SEA); m.drawcoastlines(color=INK, linewidth=1.1)
    return fig, ax, m

def place(ax, m, lon, lat, name, dx=14, dy=10, size=30, big=False, ha='left', leader=False):
    x, y = m(lon, lat); ax.plot(x, y, 'o', color=INK, markersize=13 if big else 10, zorder=5)
    ax.annotate(name, (x, y), xytext=(dx, dy), textcoords='offset points', fontsize=size, fontname=FONT, color=INK, ha=ha, fontweight='bold' if big else 'normal', zorder=6,
                arrowprops=dict(arrowstyle='-', color=INK, linewidth=1.6, shrinkA=4, shrinkB=6) if leader else None)

def frame_width(lat0, lat1, lon_mid):
    """Longitude span that fills a 16:9 frame for this latitude span on a Mercator map."""
    import math
    yc = lambda la: math.log(math.tan(math.pi / 4 + math.radians(la) / 2))
    return math.degrees((yc(lat1) - yc(lat0)) * 16 / 9)

def road(out):
    lat0, lat1 = 35.12, 35.80; w = frame_width(lat0, lat1, 139.6); lon0 = 139.62 - w / 2
    fig, ax, m = base(lon0, lon0 + w, lat0, lat1, 'f')
    place(ax, m, 139.4500, 35.4546, 'Atsugi airfield', dx=-16, dy=14, ha='right', big=True)
    place(ax, m, 139.6380, 35.4437, 'Yokohama', dx=16, dy=-34, big=True)
    place(ax, m, 139.6917, 35.6895, 'Tokyo', dx=16, dy=8)
    place(ax, m, 139.6722, 35.2814, 'Yokosuka', dx=16, dy=-10)
    xs, ys = m([139.4500, 139.50, 139.56, 139.6380], [35.4546, 35.462, 35.455, 35.4437])
    ax.plot(xs, ys, color=RED, linewidth=5, dashes=(4, 2.5), zorder=4)
    x, y = m(139.86, 35.47); ax.text(x, y, 'Tokyo Bay', fontsize=26, fontname=FONT, color='#44525c', style='italic', ha='center')
    fig.savefig(os.path.join(out, 'map-road-to-yokohama.png')); plt.close(fig)
    # the same map without the route, for drawing the line on in the edit
    fig, ax, m = base(lon0, lon0 + w, lat0, lat1, 'f')
    place(ax, m, 139.4500, 35.4546, 'Atsugi airfield', dx=-16, dy=14, ha='right', big=True)
    place(ax, m, 139.6380, 35.4437, 'Yokohama', dx=16, dy=-34, big=True)
    place(ax, m, 139.6917, 35.6895, 'Tokyo', dx=16, dy=8); place(ax, m, 139.6722, 35.2814, 'Yokosuka', dx=16, dy=-10)
    x, y = m(139.86, 35.47); ax.text(x, y, 'Tokyo Bay', fontsize=26, fontname=FONT, color='#44525c', style='italic', ha='center')
    fig.savefig(os.path.join(out, 'map-tokyo-bay-no-route.png')); plt.close(fig)

def japan(out):
    lat0, lat1 = 30.2, 42.0; w = frame_width(lat0, lat1, 137); lon0 = 136.2 - w / 2
    fig, ax, m = base(lon0, lon0 + w, lat0, lat1, 'i')
    place(ax, m, 139.6917, 35.6895, 'Tokyo', big=True, dx=70, dy=-70, leader=True)
    place(ax, m, 132.4553, 34.3853, 'Hiroshima', big=True, dx=-40, dy=110, ha='center', leader=True)
    x, y = m(135.5, 39.6); ax.text(x, y, 'Sea of Japan', fontsize=26, fontname=FONT, color='#44525c', style='italic', ha='center')
    x, y = m(141.5, 31.6); ax.text(x, y, 'Pacific Ocean', fontsize=26, fontname=FONT, color='#44525c', style='italic', ha='center')
    fig.savefig(os.path.join(out, 'map-japan-tokyo-hiroshima.png')); plt.close(fig)

def hiroshima(out):
    lat0, lat1 = 33.85, 34.75; w = frame_width(lat0, lat1, 132.9); lon0 = 132.85 - w / 2
    fig, ax, m = base(lon0, lon0 + w, lat0, lat1, 'f')
    place(ax, m, 132.4553, 34.3853, 'Hiroshima', big=True, dx=-14, dy=16, ha='right')
    place(ax, m, 132.5658, 34.2492, 'Kure', dx=16, dy=-30)
    place(ax, m, 133.3623, 34.4858, 'Fukuyama', dx=-10, dy=18, ha='right')
    x, y = m(132.95, 34.08); ax.text(x, y, 'Inland Sea', fontsize=26, fontname=FONT, color='#44525c', style='italic', ha='center')
    fig.savefig(os.path.join(out, 'map-hiroshima-kure-fukuyama.png')); plt.close(fig)

def saipan(out):
    lat0, lat1 = 9.0, 40.5; w = frame_width(lat0, lat1, 138); lon0 = 138.5 - w / 2
    fig, ax, m = base(lon0, lon0 + w, lat0, lat1, 'i')
    place(ax, m, 139.6917, 35.6895, 'Tokyo', big=True, dx=26, dy=18)
    place(ax, m, 145.75, 15.19, 'Saipan', big=True, dx=18, dy=-12)
    xs, ys = m([145.75, 139.6917], [15.19, 35.6895]); ax.plot(xs, ys, color=RED, linewidth=4, dashes=(4, 2.5), zorder=4)
    x, y = m(153.0, 27.0); ax.text(x, y, 'Pacific Ocean', fontsize=28, fontname=FONT, color='#44525c', style='italic', ha='center')
    x, y = m(127.5, 21.0); ax.text(x, y, 'Philippine Sea', fontsize=24, fontname=FONT, color='#44525c', style='italic', ha='center')
    fig.savefig(os.path.join(out, 'map-saipan-to-tokyo.png')); plt.close(fig)

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    road(out); japan(out); hiroshima(out); saipan(out); print(sorted(os.listdir(out)))
