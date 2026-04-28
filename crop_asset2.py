"""
Crop individual screens from __-2.webp (1171x2048)
"Flow after the lifecycle has been initiated"

Layout (3 columns):
- Left column (~0-300px): EM Header lifecycle, onboarded results, lifecycle stages
- Center column (~300-730px): Delayed pLTV setup path screens
- Right column (~730-1171px): Real-time pLTV setup path screens
"""
from PIL import Image
import os

Image.MAX_IMAGE_PIXELS = None
outdir = "/home/ubuntu/cropped_assets"
os.makedirs(outdir, exist_ok=True)

img = Image.open("/home/ubuntu/upload/__-2.webp")
w, h = img.size
print(f"Asset 2 (lifecycle): {w}x{h}")

# Title bar at top
crop = img.crop((0, 0, w, 50))
crop.save(f"{outdir}/05_lifecycle_title_bar.png")

# Left column - EM Header lifecycle (top left area)
crop = img.crop((0, 50, 310, 310))
crop.save(f"{outdir}/06_em_header_lifecycle.png")

# Left column - Onboarded results / status indicators
crop = img.crop((0, 310, 310, 530))
crop.save(f"{outdir}/07_onboarded_results.png")

# Left column - Lifecycle stages text (Real-time vs Delayed)
crop = img.crop((0, 530, 310, 780))
crop.save(f"{outdir}/08_lifecycle_stages_text.png")

# Left column - Lifecycle step cards
crop = img.crop((0, 780, 310, 1250))
crop.save(f"{outdir}/09_lifecycle_step_cards.png")

# Left column - Bottom section (additional lifecycle details)
crop = img.crop((0, 1250, 310, 1700))
crop.save(f"{outdir}/10_lifecycle_details_bottom.png")

# Left column - Lifecycle for ROAS category
crop = img.crop((0, 1700, 310, 2048))
crop.save(f"{outdir}/11_lifecycle_roas_category.png")

# Center column - Delayed pLTV Step 1
crop = img.crop((310, 50, 730, 310))
crop.save(f"{outdir}/12_delayed_step1_integration_guide.png")

# Center column - Delayed pLTV Step 2
crop = img.crop((310, 310, 730, 560))
crop.save(f"{outdir}/13_delayed_step2_data_validation.png")

# Center column - Delayed pLTV Step 3 (diagnostics)
crop = img.crop((310, 560, 730, 810))
crop.save(f"{outdir}/14_delayed_step3_diagnostics.png")

# Center column - Delayed pLTV matching/progress
crop = img.crop((310, 810, 730, 1060))
crop.save(f"{outdir}/15_delayed_matching_progress.png")

# Center column - Send to Developer
crop = img.crop((310, 1060, 730, 1310))
crop.save(f"{outdir}/16_send_to_developer.png")

# Center column - Issue diagnostics
crop = img.crop((310, 1310, 730, 1560))
crop.save(f"{outdir}/17_issue_diagnostics.png")

# Center column - All steps completed
crop = img.crop((310, 1560, 730, 1810))
crop.save(f"{outdir}/18_all_steps_completed.png")

# Center column - Bottom
crop = img.crop((310, 1810, 730, 2048))
crop.save(f"{outdir}/19_delayed_bottom.png")

# Right column - Real-time Step 1
crop = img.crop((730, 50, 1171, 310))
crop.save(f"{outdir}/20_realtime_step1.png")

# Right column - Real-time Step 2
crop = img.crop((730, 310, 1171, 560))
crop.save(f"{outdir}/21_realtime_step2.png")

# Right column - Real-time diagnostics/matching
crop = img.crop((730, 560, 1171, 810))
crop.save(f"{outdir}/22_realtime_diagnostics.png")

# Right column - Real-time Add Trust
crop = img.crop((730, 810, 1171, 1060))
crop.save(f"{outdir}/23_realtime_add_trust.png")

# Right column - Total overview
crop = img.crop((730, 1060, 1171, 1400))
crop.save(f"{outdir}/24_total_overview.png")

# Right column - Bottom sections
crop = img.crop((730, 1400, 1171, 2048))
crop.save(f"{outdir}/25_realtime_bottom_sections.png")

print("Asset 2 cropping complete")
