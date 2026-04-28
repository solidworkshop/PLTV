"""
Crop the large hero/concept image (__-3.png, 31488x21891)
This is the massive Figma canvas export. We need to identify and extract 
key regions. Let's first downsample to see the layout, then crop key areas.
"""
from PIL import Image
import os

Image.MAX_IMAGE_PIXELS = None
outdir = "/home/ubuntu/cropped_assets"
os.makedirs(outdir, exist_ok=True)

img = Image.open("/home/ubuntu/upload/__-3.png")
w, h = img.size
print(f"Asset 4 (full canvas): {w}x{h}")

# Create a thumbnail overview first
thumb = img.copy()
thumb.thumbnail((3000, 2100), Image.LANCZOS)
thumb.save(f"{outdir}/45_full_canvas_overview.png")
print(f"Saved overview thumbnail: {thumb.size}")

# The canvas is 31488x21891 - likely organized in sections/frames
# Let's crop quadrants to identify content areas
# Top-left quadrant
crop = img.crop((0, 0, w//2, h//2))
crop_thumb = crop.copy()
crop_thumb.thumbnail((2000, 1400), Image.LANCZOS)
crop_thumb.save(f"{outdir}/46_canvas_top_left.png")

# Top-right quadrant
crop = img.crop((w//2, 0, w, h//2))
crop_thumb = crop.copy()
crop_thumb.thumbnail((2000, 1400), Image.LANCZOS)
crop_thumb.save(f"{outdir}/47_canvas_top_right.png")

# Bottom-left quadrant
crop = img.crop((0, h//2, w//2, h))
crop_thumb = crop.copy()
crop_thumb.thumbnail((2000, 1400), Image.LANCZOS)
crop_thumb.save(f"{outdir}/48_canvas_bottom_left.png")

# Bottom-right quadrant
crop = img.crop((w//2, h//2, w, h))
crop_thumb = crop.copy()
crop_thumb.thumbnail((2000, 1400), Image.LANCZOS)
crop_thumb.save(f"{outdir}/49_canvas_bottom_right.png")

print("Asset 4 quadrant cropping complete")
