import pyvips
import os

outdir = "/home/ubuntu/cropped_assets"
os.makedirs(outdir, exist_ok=True)

# Load with pyvips (streaming, memory-efficient)
img = pyvips.Image.new_from_file("/home/ubuntu/upload/__-3.png", access="sequential")
w, h = img.width, img.height
print(f"Full canvas: {w}x{h}")

# Create overview thumbnail
scale = 3000 / w
thumb = img.resize(scale)
thumb.write_to_file(f"{outdir}/45_full_canvas_overview.png")
print(f"Saved overview: {thumb.width}x{thumb.height}")
