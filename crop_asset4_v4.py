"""
Use PIL with increased pixel limit and reduced memory approach.
The image is 31488x21891 = ~689M pixels. We'll increase the limit and 
use reduce() to load at lower resolution.
"""
from PIL import Image
import os

# Allow very large images
Image.MAX_IMAGE_PIXELS = 800000000

outdir = "/home/ubuntu/cropped_assets"
os.makedirs(outdir, exist_ok=True)

# Open without loading pixel data
img = Image.open("/home/ubuntu/upload/__-3.png")
w, h = img.size
print(f"Full canvas: {w}x{h}")

# Use reduce to load at 1/8 resolution (3936x2736)
img_reduced = img.reduce(8)
img_reduced.save(f"{outdir}/45_full_canvas_overview.png")
print(f"Saved overview: {img_reduced.size}")
del img_reduced
del img
print("Done")
