"""Tile screenshots into 2x3 contact sheets you can Read in one go.
usage: python3 sheet.py outdir   -> outdir/sheet0.png, sheet1.png ..."""
import glob, sys
from PIL import Image
d = sys.argv[1]
fs = sorted(glob.glob(f"{d}/s*.png"))
for k in range(0, len(fs), 6):
    im = Image.new("RGB", (1920, 1620), "white")
    for j, f in enumerate(fs[k:k + 6]):
        im.paste(Image.open(f).resize((960, 540)), ((j % 2) * 960, (j // 2) * 540))
    im.save(f"{d}/sheet{k // 6}.png")
print(f"{(len(fs) + 5) // 6} sheet(s) in {d}")
