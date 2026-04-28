"""
Crop individual screens from __.webp (962x2048)
"Initiating the onboarding flow & checking eligibility"

Based on visual inspection:
- Top section: Title card "Initiating the onboarding flow & checking eligibility" (dark bg)
- Middle section: Integration checks content, entry points, ROAS optimizations
- Bottom section: Problem list table (8 problems)
"""
from PIL import Image
import os

Image.MAX_IMAGE_PIXELS = None
outdir = "/home/ubuntu/cropped_assets"
os.makedirs(outdir, exist_ok=True)

img = Image.open("/home/ubuntu/upload/__.webp")
w, h = img.size
print(f"Asset 1 (eligibility): {w}x{h}")

# Crop sections based on the 962x2048 image
# Title section (top ~25%)
crop = img.crop((0, 0, w, 510))
crop.save(f"{outdir}/01_eligibility_title_card.png")
print("Saved: 01_eligibility_title_card.png")

# Integration checks section (middle)
crop = img.crop((0, 510, w, 1050))
crop.save(f"{outdir}/02_integration_checks_content.png")
print("Saved: 02_integration_checks_content.png")

# ROAS optimizations and L2 ad creation
crop = img.crop((0, 1050, w, 1500))
crop.save(f"{outdir}/03_roas_optimizations_column.png")
print("Saved: 03_roas_optimizations_column.png")

# Problem list table
crop = img.crop((0, 1500, w, h))
crop.save(f"{outdir}/04_problem_list_table.png")
print("Saved: 04_problem_list_table.png")

# Full image at higher quality
img.save(f"{outdir}/00_eligibility_full.png")
print("Saved: 00_eligibility_full.png")
