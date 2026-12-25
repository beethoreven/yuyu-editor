"""產生 App 圖示的 SVG：一隻飛魚，翅膀是羽毛。

用法：python3 icon.py [full|mac|android] > icon.svg
full 是滿版方形；mac 是有留白的圓角方形；android 只有飛魚、背景透明，大小縮在安全範圍內。
"""
import sys
from math import cos, radians, sin

BG, INK, CREAM = '#ffb185', '#3a2030', '#fff6ec'


def feather(x, y, angle, length, width, fill):
    """從 (x, y) 長出去的一根羽毛：根部窄、末端圓，微微往後彎。"""
    a = radians(angle)

    def p(along, side):
        side += -0.10 * length * (along ** 2)
        return f'{x + cos(a) * along * length - sin(a) * side:.1f} {y + sin(a) * along * length + cos(a) * side:.1f}'

    w = width / 2
    blade = f'M{p(0, -w * .35)} C{p(.3, -w * 1.15)} {p(.72, -w * 1.2)} {p(.93, -w * .62)} C{p(1.03, -w * .3)} {p(1.03, w * .45)} {p(.9, w * .8)} C{p(.66, w * 1.2)} {p(.3, w)} {p(0, w * .35)} Z'
    rib = f'M{p(.42, 0)} Q{p(.65, 0)} {p(.84, 0)}'
    return (f'<path d="{blade}" fill="{fill}" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>'
            f'<path d="{rib}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round" opacity=".45"/>')


def wing(x, y, first, last, longest, shortest, count, width, fills):
    out = []
    for i in reversed(range(count)):
        t = i / (count - 1)
        out.append(feather(x - 30 * t, y + 6 * t, first + (last - first) * t, longest + (shortest - longest) * t ** 1.25, width, fills[i % len(fills)]))
    return ''.join(out)


far = wing(112, -52, -78, -112, 330, 250, 3, 80, ['#f7d7bd'])
near = wing(48, -34, -112, -174, 410, 225, 6, 92, [CREAM])
cover = wing(52, -26, -118, -168, 185, 130, 4, 72, ['#ffd9bd'])
body = 'M306 4 C246 -78 78 -104 -76 -62 C-150 -42 -206 -24 -262 -14 L-262 22 C-196 42 -60 98 92 88 C206 80 276 48 306 4 Z'
tail = 'M-240 4 C-290 -14 -334 -66 -352 -128 C-392 -72 -378 -22 -340 8 C-392 44 -424 104 -414 182 C-362 132 -300 82 -240 4 Z'
belly = 'M300 14 C268 52 200 79 92 87 C-60 97 -196 42 -262 22 L-262 10 C-150 30 -40 52 80 46 C180 42 250 30 300 14 Z'

kind = sys.argv[1] if len(sys.argv) > 1 else 'full'
fish = f'''<g transform="translate(556 610) rotate(-17) scale(1.2)">
{far}
<path d="{tail}" fill="#6fb0c9" stroke="{INK}" stroke-width="16" stroke-linejoin="round"/>
<path d="{body}" fill="#6fb0c9"/>
<path d="{belly}" fill="{CREAM}"/>
<path d="{body}" fill="none" stroke="{INK}" stroke-width="16" stroke-linejoin="round"/>
<path d="M150 -66 C126 -26 128 28 152 68" fill="none" stroke="{INK}" stroke-width="11" stroke-linecap="round" opacity=".55"/>
<path d="M-36 84 C-60 128 -104 150 -150 150 C-140 118 -126 86 -112 62 Z" fill="{CREAM}" stroke="{INK}" stroke-width="13" stroke-linejoin="round"/>
{near}
{cover}
<circle cx="216" cy="-14" r="23" fill="{INK}"/><circle cx="224" cy="-22" r="8" fill="#fff"/>
</g>'''
frame = {
    'full': f'<rect width="1024" height="1024" fill="{BG}"/>{fish}',
    'mac': f'<rect x="100" y="100" width="824" height="824" rx="186" fill="{BG}"/><g transform="translate(131 125) scale(.75)">{fish}</g>',
    'android': f'<g transform="translate(143 132) scale(.72)">{fish}</g>',
}[kind]
print(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024">{frame}</svg>')
