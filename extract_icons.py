"""
Extract individual isometric icons from each original PNG diagram.
We'll use the OpenAI vision API to identify icon positions, then crop them.
First pass: get bounding box coordinates for each icon in each image.
"""
import os, json, base64
from openai import OpenAI

client = OpenAI()

# All source images and what icons to extract from each
EXTRACTIONS = {
    "before_after.png": [
        "lock_icon", "hourglass_icon", "cloud_person_icon", 
        "paper_icon", "chain_icon", "question_person_icon",
        "gate_icon", "slider_icon", "path_pins_icon",
        "checklist_cards_icon", "envelope_check_icon", "rocket_icon"
    ],
    "architecture.png": [
        "shopping_cart", "servers_globe", "satellite_dish", 
        "calculator_abacus", "robotic_arm", "stopwatch_gears",
        "road_intersection", "brain_digital", "target_arrow", "bar_chart_3d"
    ],
    "lifecycle.png": [
        "monitor_charts", "bar_chart_3d", "megaphone",
        "beacon_light", "x_mark", "satellite_dish_lc",
        "robotic_arm_lc", "clipboard_magnifier", "puzzle_pieces",
        "stopwatch_gears_lc", "wrench_gear", "trophy", "rocket_lc"
    ],
    "diagnostics.png": [
        "satellite_dish_dg", "clipboard_magnifier_dg", "puzzle_pieces_dg",
        "key_arrow", "folder_dup", "id_card",
        "server_cross", "question_mark", "warning_triangle", "minus_circle",
        "clock_icon", "down_arrow_doc", "folder_missing", "gear_id",
        "wrench_gear_dg", "envelope_airplane"
    ],
    "pipeline.png": [
        "funnel_bits", "checklist_magnifier", "ruby_gem_tag",
        "chain_links", "pipe_arrows"
    ],
    "journey_map.png": [
        "clipboard_pencil", "gear_wrench", "magnifier_check",
        "rocket_jm", "chart_monitor"
    ],
    "problem_statements.png": [
        "compass", "tangled_ropes", "person_chart",
        "torn_paper_question", "clock_x", "broken_chain",
        "puzzle_scattered", "hourglass_arrow"
    ],
    "eligibility_entry_points.png": [
        "data_table", "dollar_chart", "browser_create",
        "eligibility_cube"
    ],
    "roas_entry_point.png": [
        "roas_isometric_block"
    ],
    "diagnostic_card_infographic.png": [
        "warning_alert", "lightbulb", "checklist_fix", 
        "browser_doc", "envelope_coral", "book_blue"
    ],
    "send_to_developer.png": [
        "person_warning", "code_paper", "envelope_checkmark",
        "wrench_checkmark"
    ]
}

def get_icon_positions(filename):
    filepath = f"/home/ubuntu/upload/{filename}"
    with open(filepath, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    
    from PIL import Image
    img = Image.open(filepath)
    w, h = img.size
    
    icons = EXTRACTIONS[filename]
    icon_list = ", ".join(icons)
    
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": f"""This image is {w}x{h} pixels. I need to crop out individual isometric 3D icons from it.

For each of these icons, give me the bounding box as pixel coordinates [x1, y1, x2, y2] where (x1,y1) is top-left and (x2,y2) is bottom-right. Include the isometric platform/cube base that each icon sits on, plus some padding.

Icons to locate: {icon_list}

Respond ONLY with valid JSON in this exact format:
{{
  "icon_name": [x1, y1, x2, y2],
  "icon_name2": [x1, y1, x2, y2]
}}

Be precise with coordinates. Each icon should be cropped tightly but include the full platform base and a small margin."""
                },
                {
                    "type": "image_url",
                    "image_url": {"url": f"data:image/png;base64,{b64}"}
                }
            ]
        }],
        max_tokens=1500
    )
    
    text = response.choices[0].message.content
    # Extract JSON from response
    start = text.find("{")
    end = text.rfind("}") + 1
    if start >= 0 and end > start:
        return json.loads(text[start:end])
    return {}

def crop_icons(filename, positions):
    from PIL import Image
    filepath = f"/home/ubuntu/upload/{filename}"
    img = Image.open(filepath)
    
    out_dir = f"/home/ubuntu/icons/{filename.replace('.png', '')}"
    os.makedirs(out_dir, exist_ok=True)
    
    for name, bbox in positions.items():
        x1, y1, x2, y2 = bbox
        # Clamp to image bounds
        x1 = max(0, x1)
        y1 = max(0, y1)
        x2 = min(img.width, x2)
        y2 = min(img.height, y2)
        
        cropped = img.crop((x1, y1, x2, y2))
        out_path = f"{out_dir}/{name}.png"
        cropped.save(out_path)
        print(f"  Saved: {out_path} ({x2-x1}x{y2-y1})")

# Process each image
for filename in EXTRACTIONS:
    print(f"\n=== {filename} ===")
    print(f"  Getting icon positions...")
    try:
        positions = get_icon_positions(filename)
        print(f"  Found {len(positions)} icons")
        crop_icons(filename, positions)
    except Exception as e:
        print(f"  ERROR: {e}")

print("\n=== DONE ===")
# List all extracted icons
for root, dirs, files in os.walk("/home/ubuntu/icons"):
    for f in sorted(files):
        path = os.path.join(root, f)
        from PIL import Image
        img = Image.open(path)
        print(f"  {path} ({img.width}x{img.height})")
