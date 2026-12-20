"""Draws preview.png: one swatch card per theme in tools/palettes.txt. Needs Pillow."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
ROLES = ['bg', 'bgd', 's1', 'brd', 'fg', 'mut', 'acc', 'sec', 'red', 'grn']
pal = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, 'tools', 'palettes.txt')
rows = []
for line in open(pal, encoding='utf-8'):
    if not line.strip() or line.startswith('#'): continue
    name, kind, cols, _ = [x.strip() for x in line.split('|')]
    rows.append((name, dict(zip(ROLES, [tuple(int(h[i:i+2], 16) for i in (0, 2, 4)) for h in cols.split()]))))

def font(bold):
    for f in (['Inter-SemiBold.otf', 'Inter-Bold.otf'] if bold else ['Inter-Regular.otf']):
        p = '/usr/share/fonts/opentype/inter/' + f
        if os.path.exists(p): return ImageFont.truetype(p, 26)
    return ImageFont.load_default(26)

def mix(a, b, t): return tuple(round(x + (y - x) * t) for x, y in zip(a, b))
S, W, H, G, COLS = 2, 490, 48, 7, 2
B, R = font(True), font(False)
n = (len(rows) + COLS - 1) // COLS
img = Image.new('RGB', ((W * COLS + G * (COLS + 1)) * S, (n * (H + G) + G) * S), (118, 118, 118))
d = ImageDraw.Draw(img)
for i, (name, c) in enumerate(rows):
    x0, y0 = (G + (i % COLS) * (W + G)) * S, (G + (i // COLS) * (H + G)) * S
    w, h = W * S, H // 2 * S
    d.rectangle([x0, y0, x0 + w, y0 + 2 * h], fill=c['bg'], outline=c['brd'], width=S)
    d.rectangle([x0 + S, y0 + h, x0 + w - S, y0 + 2 * h - S], fill=c['bgd'])
    d.line([x0, y0 + h, x0 + w, y0 + h], fill=c['brd'], width=S)
    def chip(x, y, text, fill, fg, f=R):
        tw = d.textlength(text, font=f)
        if fill: d.rectangle([x, y + 4 * S, x + tw + 12 * S, y + h - 4 * S], fill=fill)
        d.text((x + 6 * S, y + h / 2), text, font=f, fill=fg, anchor='lm')
        return x + tw + 18 * S
    x = chip(x0 + 2 * S, y0, name, None, c['fg'], B)
    x = chip(x, y0, 'Hover', mix(c['bg'], c['acc'], 0.35), c['fg'])
    x = chip(x, y0, 'muted', None, c['mut'])
    x = chip(x, y0, 'flash', mix(c['bg'], c['sec'], 0.7), c['fg'])
    d.rectangle([x, y0 + 7 * S, x + 40 * S, y0 + h - 7 * S], fill=mix(c['bg'], c['grn'], 0.8))
    d.rectangle([x + 50 * S, y0 + 7 * S, x + 64 * S, y0 + h - 7 * S], fill=mix(c['bg'], c['red'], 0.8))
    x = chip(x0 + 2 * S, y0 + h, 'menu item', None, c['fg'])
    chip(x - 6 * S, y0 + h, 'row', c['s1'], c['fg'])
img.save(os.path.join(ROOT, 'preview.png'), optimize=True)
print('wrote preview.png,', len(rows), 'themes')
