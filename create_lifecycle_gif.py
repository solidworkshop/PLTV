from PIL import Image, ImageDraw, ImageFont
import os

# Lifecycle screens in order of progression
screens = [
    ("cropped_assets/09_lifecycle_step_cards.png", "Step Overview: All lifecycle stages"),
    ("cropped_assets/12_delayed_step1_integration_guide.png", "Step 1: Integration Guide & Readiness"),
    ("cropped_assets/13_delayed_step2_data_validation.png", "Step 2: Data Validation"),
    ("cropped_assets/14_delayed_step3_diagnostics.png", "Step 3: Diagnostics"),
    ("cropped_assets/15_delayed_matching_progress.png", "Step 4: Matching Progress"),
    ("cropped_assets/17_issue_diagnostics.png", "Diagnostic Details"),
    ("cropped_assets/16_send_to_developer.png", "Send to Developer"),
    ("cropped_assets/18_all_steps_completed.png", "All Steps Completed"),
    ("cropped_assets/07_onboarded_results.png", "Onboarded & Results"),
]

# Target size for all frames
target_width = 800
target_height = 1000

frames = []

for path, caption in screens:
    full_path = os.path.join("/home/ubuntu", path)
    if not os.path.exists(full_path):
        print(f"Skipping {path} - not found")
        continue
    
    img = Image.open(full_path).convert("RGBA")
    
    # Create a white canvas
    canvas = Image.new("RGBA", (target_width, target_height), (255, 255, 255, 255))
    
    # Add a header bar
    header = Image.new("RGBA", (target_width, 60), (59, 89, 122, 255))  # muted blue
    canvas.paste(header, (0, 0))
    
    # Add caption text on header
    draw = ImageDraw.Draw(canvas)
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
        small_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
    except:
        font = ImageFont.load_default()
        small_font = font
    
    # Center caption
    bbox = draw.textbbox((0, 0), caption, font=font)
    text_width = bbox[2] - bbox[0]
    draw.text(((target_width - text_width) // 2, 18), caption, fill=(255, 255, 255), font=font)
    
    # Scale the screen image to fit within the canvas (below header)
    available_height = target_height - 100  # header + padding
    available_width = target_width - 40  # side padding
    
    img_ratio = img.width / img.height
    avail_ratio = available_width / available_height
    
    if img_ratio > avail_ratio:
        new_width = available_width
        new_height = int(available_width / img_ratio)
    else:
        new_height = available_height
        new_width = int(available_height * img_ratio)
    
    img_resized = img.resize((new_width, new_height), Image.LANCZOS)
    
    # Center the image on the canvas
    x_offset = (target_width - new_width) // 2
    y_offset = 70 + (available_height - new_height) // 2
    
    canvas.paste(img_resized, (x_offset, y_offset), img_resized)
    
    # Add step indicator dots at bottom
    dot_y = target_height - 25
    total_dots = len(screens)
    dot_spacing = 20
    start_x = (target_width - (total_dots - 1) * dot_spacing) // 2
    current_idx = len(frames)
    
    for i in range(total_dots):
        dot_x = start_x + i * dot_spacing
        if i == current_idx:
            draw.ellipse([dot_x - 5, dot_y - 5, dot_x + 5, dot_y + 5], fill=(207, 119, 100, 255))  # coral
        else:
            draw.ellipse([dot_x - 3, dot_y - 3, dot_x + 3, dot_y + 3], fill=(180, 180, 180, 255))  # gray
    
    # Convert to RGB for GIF
    rgb_canvas = Image.new("RGB", canvas.size, (255, 255, 255))
    rgb_canvas.paste(canvas, mask=canvas.split()[3])
    frames.append(rgb_canvas)

# Save as animated GIF
output_path = "/home/ubuntu/diagrams_final_v5/lifecycle_animation.gif"
frames[0].save(
    output_path,
    save_all=True,
    append_images=frames[1:],
    duration=2000,  # 2 seconds per frame
    loop=0  # loop forever
)

print(f"Created GIF with {len(frames)} frames at {output_path}")
print(f"File size: {os.path.getsize(output_path) / 1024:.1f} KB")
