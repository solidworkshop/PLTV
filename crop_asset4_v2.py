from PIL import Image
import os

Image.MAX_IMAGE_PIXELS = None
outdir = "/home/ubuntu/cropped_assets"
os.makedirs(outdir, exist_ok=True)

img = Image.open("/home/ubuntu/upload/__-3.png")
img.draft('RGB', (3936, 2736))
img = img.copy()
img.save(f"{outdir}/45_full_canvas_overview.png")
print(f"Saved overview: {img.size}")
