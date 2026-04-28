"""
Crop individual screens from __-1.webp (1118x2048)
"pLTV onboarding flow"

Layout (3 columns):
- Left column (~0-370px): EM initial touchpoint, setup flow, AM alternate touchpoint, AM learning phase, optimization status variants
- Center column (~370-740px): EM event details (happy path, continue, sad path, post-integration, margin statuses, all steps completed)
- Right column (~740-1118px): EM event bottom sheet pre-pLTV, AppendValue event, post-setup metrics, data quality issues
"""
from PIL import Image
import os

Image.MAX_IMAGE_PIXELS = None
outdir = "/home/ubuntu/cropped_assets"
os.makedirs(outdir, exist_ok=True)

img = Image.open("/home/ubuntu/upload/__-1.webp")
w, h = img.size
print(f"Asset 3 (onboarding flow): {w}x{h}")

# Title bar
crop = img.crop((0, 0, w, 35))
crop.save(f"{outdir}/26_onboarding_flow_title.png")

# Left column - EM Initial touchpoint
crop = img.crop((0, 35, 370, 260))
crop.save(f"{outdir}/27_em_initial_touchpoint.png")

# Left column - Status indicators / alerts
crop = img.crop((0, 260, 370, 400))
crop.save(f"{outdir}/28_status_indicators.png")

# Left column - Setup Flow text
crop = img.crop((0, 400, 370, 560))
crop.save(f"{outdir}/29_setup_flow_text.png")

# Left column - Full spec/wireframe view
crop = img.crop((0, 560, 370, 830))
crop.save(f"{outdir}/30_full_spec_wireframe.png")

# Left column - AM Alternate touchpoint
crop = img.crop((0, 830, 370, 1030))
crop.save(f"{outdir}/31_am_alternate_touchpoint.png")

# Left column - AM Learning phase
crop = img.crop((0, 1030, 370, 1200))
crop.save(f"{outdir}/32_am_learning_phase.png")

# Left column - Optimization Status Variants
crop = img.crop((0, 1200, 370, 2048))
crop.save(f"{outdir}/33_optimization_status_variants.png")

# Center column - EM Event details Happy path
crop = img.crop((370, 35, 740, 260))
crop.save(f"{outdir}/34_em_event_details_happy_path.png")

# Center column - Happy path Continue
crop = img.crop((370, 260, 740, 500))
crop.save(f"{outdir}/35_happy_path_continue.png")

# Center column - Sad path / Fix issues
crop = img.crop((370, 500, 740, 740))
crop.save(f"{outdir}/36_sad_path_fix_issues.png")

# Center column - Post integration
crop = img.crop((370, 740, 740, 960))
crop.save(f"{outdir}/37_post_integration.png")

# Center column - Margin statuses
crop = img.crop((370, 960, 740, 1150))
crop.save(f"{outdir}/38_margin_statuses.png")

# Center column - All steps completed
crop = img.crop((370, 1150, 740, 1400))
crop.save(f"{outdir}/39_all_steps_completed_flow.png")

# Right column - EM Event bottom sheet pre-pLTV setup
crop = img.crop((740, 35, 1118, 260))
crop.save(f"{outdir}/40_em_bottom_sheet_pre_pltv.png")

# Right column - AppendValue Event
crop = img.crop((740, 260, 1118, 560))
crop.save(f"{outdir}/41_appendvalue_event_view.png")

# Right column - Post setup all metrics active
crop = img.crop((740, 560, 1118, 830))
crop.save(f"{outdir}/42_post_setup_metrics_active.png")

# Right column - Data quality issues / bottom sheet
crop = img.crop((740, 830, 1118, 1150))
crop.save(f"{outdir}/43_data_quality_issues.png")

# Right column - Bottom sections
crop = img.crop((740, 1150, 1118, 2048))
crop.save(f"{outdir}/44_bottom_sections_right.png")

print("Asset 3 cropping complete")
