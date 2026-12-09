"""Minimap for the walk-through: render 7 (plan with foyer, 26.2 m across) scaled to 1200 x 800 JPEG."""
import sys
from PIL import Image

src, out = sys.argv[1], sys.argv[2]
Image.open(src).convert('RGB').resize((1200, 800), Image.LANCZOS).save(out, quality=84, optimize=True)
print('ok')
