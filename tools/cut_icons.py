# usage: python tools/cut_icons.py sheet.webp outDir COLSxROWS name1 name2 ...   ("-" skips a cell)
# Cuts a transparent sheet of drawings (one per cell) into trimmed, square, transparent WebP icons.
# Shapes are found by following touching pixels, so a drawing that leans into the next cell is still cut whole.
import os, sys
from PIL import Image
sheet, out, grid, names = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:]
cols, rows = map(int, grid.split("x"))
im = Image.open(sheet).convert("RGBA"); W, H = im.size
S = 4                                                    # work on a small mask, it is plenty to find the shapes
w, h = W // S, H // S
m = im.getchannel("A").resize((w, h), Image.BOX).point(lambda v: 255 if v > 24 else 0).load()
seen = [[0] * w for _ in range(h)]; shapes = []
for y in range(h):
    for x in range(w):
        if m[x, y] and not seen[y][x]:
            seen[y][x] = 1; st = [(x, y)]; pts = []
            while st:
                a, b = st.pop(); pts.append((a, b))
                for c, d in ((a+1, b), (a-1, b), (a, b+1), (a, b-1), (a+1, b+1), (a-1, b-1), (a+1, b-1), (a-1, b+1)):
                    if 0 <= c < w and 0 <= d < h and m[c, d] and not seen[d][c]: seen[d][c] = 1; st.append((c, d))
            if len(pts) > 6: shapes.append(pts)
cells = {}
for p in shapes:
    cx = (min(a for a, _ in p) + max(a for a, _ in p)) / 2; cy = (min(b for _, b in p) + max(b for _, b in p)) / 2
    cells.setdefault(int(cy * rows / h) * cols + int(cx * cols / w), []).append(p)
os.makedirs(out, exist_ok=True)
for i, n in enumerate(names):
    if n == "-": continue
    keep = Image.new("L", (w, h), 0); k = keep.load()
    for p in cells[i]:
        for a, b in p:
            for c in (a-1, a, a+1):
                for d in (b-1, b, b+1):
                    if 0 <= c < w and 0 <= d < h: k[c, d] = 255
    big = keep.resize((W, H), Image.NEAREST)
    one = Image.composite(im, Image.new("RGBA", im.size, (0, 0, 0, 0)), big)
    one = one.crop(one.getchannel("A").getbbox())
    s = int(max(one.size) * 1.04); sq = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    sq.paste(one, ((s - one.width) // 2, (s - one.height) // 2))
    sq.thumbnail((320, 320), Image.LANCZOS); f = os.path.join(out, n + ".webp"); sq.save(f, quality=90, method=6)
    print(n, one.size, os.path.getsize(f))
