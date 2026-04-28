from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

# Lifecycle screens in order of progression
screens = [
    ("cropped_assets/09_lifecycle_step_cards.png", "Overview", "All lifecycle stages at a glance"),
    ("cropped_assets/12_delayed_step1_integration_guide.png", "Step 1", "Check Integration Readiness"),
    ("cropped_assets/13_delayed_step2_data_validation.png", "Step 2", "Data Validation & Quality"),
    ("cropped_assets/14_delayed_step3_diagnostics.png", "Step 3", "Run Diagnostics"),
    ("cropped_assets/15_delayed_matching_progress.png", "Step 4", "Event Matching Progress"),
    ("cropped_assets/17_issue_diagnostics.png", "Action", "Review Diagnostic Details"),
    ("cropped_assets/16_send_to_developer.png", "Action", "Send to Developer"),
    ("cropped_assets/18_all_steps_completed.png", "Complete", "All Steps Passed"),
    ("cropped_assets/07_onboarded_results.png", "Result", "Onboarded & Optimizing"),
]

# Larger canvas for better quality
target_width = 1200
target_height = 900

# Colors
BG_COLOR = (248, 249, 251)  # very light gray
HEADER_COLOR = (59, 89, 122)  # muted blue
CORAL = (207, 119, 100)
LIGHT_BLUE = (200, 215, 230)
WHITE = (255, 255, 255)
DARK_TEXT = (40, 50, 65)
GRAY_TEXT = (120, 130, 140)

try:
    title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 28)
    subtitle_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
    step_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 14)
    small_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 12)
except:
    title_font = ImageFont.load_default()
    subtitle_font = title_font
    step_font = title_font
    small_font = title_font

frames = []

for idx, (path, step_label, description) in enumerate(screens):
    full_path = os.path.join("/home/ubuntu", path)
    if not os.path.exists(full_path):
        print(f"Skipping {path} - not found")
        continue
    
    img = Image.open(full_path).convert("RGBA")
    
    # Create canvas
    canvas = Image.new("RGB", (target_width, target_height), BG_COLOR)
    draw = ImageDraw.Draw(canvas)
    
    # Top bar with gradient effect
    for y in range(80):
        r = int(HEADER_COLOR[0] + (BG_COLOR[0] - HEADER_COLOR[0]) * (y / 80) ** 2)
        g = int(HEADER_COLOR[1] + (BG_COLOR[1] - HEADER_COLOR[1]) * (y / 80) ** 2)
        b = int(HEADER_COLOR[2] + (BG_COLOR[2] - HEADER_COLOR[2]) * (y / 80) ** 2)
        draw.line([(0, y), (target_width, y)], fill=(r, g, b))
    
    # Step badge
    badge_x = 40
    badge_y = 18
    badge_w = 90
    badge_h = 36
    draw.rounded_rectangle([badge_x, badge_y, badge_x + badge_w, badge_y + badge_h], radius=4, fill=CORAL)
    bbox = draw.textbbox((0, 0), step_label, font=step_font)
    tw = bbox[2] - bbox[0]
    draw.text((badge_x + (badge_w - tw) // 2, badge_y + 10), step_label, fill=WHITE, font=step_font)
    
    # Description text
    draw.text((badge_x + badge_w + 20, badge_y + 8), description, fill=WHITE, font=title_font)
    
    # Progress bar
    progress_y = 90
    bar_width = target_width - 80
    bar_x = 40
    draw.rounded_rectangle([bar_x, progress_y, bar_x + bar_width, progress_y + 6], radius=3, fill=LIGHT_BLUE)
    filled_width = int(bar_width * (idx + 1) / len(screens))
    if filled_width > 0:
        draw.rounded_rectangle([bar_x, progress_y, bar_x + filled_width, progress_y + 6], radius=3, fill=CORAL)
    
    # Step labels along progress bar
    for i, (_, sl, _) in enumerate(screens):
        dot_x = bar_x + int(bar_width * (i + 0.5) / len(screens))
        if i <= idx:
            draw.ellipse([dot_x - 4, progress_y - 2, dot_x + 4, progress_y + 8], fill=CORAL)
        else:
            draw.ellipse([dot_x - 3, progress_y - 1, dot_x + 3, progress_y + 7], fill=LIGHT_BLUE)
    
    # Screen image area - with shadow effect
    screen_area_y = 115
    screen_area_height = target_height - screen_area_y - 30
    screen_area_width = target_width - 80
    
    # Draw shadow
    shadow_offset = 4
    draw.rounded_rectangle(
        [40 + shadow_offset, screen_area_y + shadow_offset, 
         40 + screen_area_width + shadow_offset, screen_area_y + screen_area_height + shadow_offset],
        radius=8, fill=(200, 200, 200)
    )
    
    # Draw white card for the screen
    draw.rounded_rectangle(
        [40, screen_area_y, 40 + screen_area_width, screen_area_y + screen_area_height],
        radius=8, fill=WHITE
    )
    
    # Scale and place the screen image
    padding = 15
    avail_w = screen_area_width - 2 * padding
    avail_h = screen_area_height - 2 * padding
    
    img_ratio = img.width / img.height
    avail_ratio = avail_w / avail_h
    
    if img_ratio > avail_ratio:
        new_width = avail_w
        new_height = int(avail_w / img_ratio)
    else:
        new_height = avail_h
        new_width = int(avail_h * img_ratio)
    
    img_resized = img.resize((new_width, new_height), Image.LANCZOS)
    
    # Convert RGBA to RGB for pasting
    img_rgb = Image.new("RGB", img_resized.size, WHITE)
    img_rgb.paste(img_resized, mask=img_resized.split()[3] if img_resized.mode == 'RGBA' else None)
    
    x_offset = 40 + padding + (avail_w - new_width) // 2
    y_offset = screen_area_y + padding + (avail_h - new_height) // 2
    
    canvas.paste(img_rgb, (x_offset, y_offset))
    
    # Footer text
    footer_text = f"pLTV Onboarding Lifecycle  |  {idx + 1} of {len(screens)}"
    bbox = draw.textbbox((0, 0), footer_text, font=small_font)
    tw = bbox[2] - bbox[0]
    draw.text(((target_width - tw) // 2, target_height - 22), footer_text, fill=GRAY_TEXT, font=small_font)
    
    frames.append(canvas)

# Save as animated GIF
output_path = "/home/ubuntu/diagrams_final_v5/lifecycle_animation.gif"
frames[0].save(
    output_path,
    save_all=True,
    append_images=frames[1:],
    duration=2500,  # 2.5 seconds per frame
    loop=0
)

print(f"Created GIF with {len(frames)} frames at {output_path}")
print(f"File size: {os.path.getsize(output_path) / 1024:.1f} KB")
