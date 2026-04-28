from PIL import Image, ImageDraw, ImageFont
import os
import math

# Icon mapping: (filename, label, diagram_source)
icons = [
    ("01_locked_padlock.png", "Locked Padlock", "before_after"),
    ("02_hourglass.png", "Hourglass", "before_after"),
    ("03_blindfolded_person.png", "Blindfolded Person", "before_after"),
    ("04_cracked_phone.png", "Cracked Phone", "before_after"),
    ("05_person_question_marks.png", "Person + Questions", "before_after"),
    ("06_broken_chain.png", "Broken Chain", "before_after"),
    ("07_doorway_gate.png", "Doorway Gate", "before_after"),
    ("08_conveyor_belt.png", "Conveyor Belt", "before_after"),
    ("09_road_map_pin.png", "Road Map Pin", "before_after"),
    ("10_diagnostic_cards_stack.png", "Diagnostic Cards", "before_after"),
    ("11_envelope_checkmark.png", "Envelope Check", "before_after"),
    ("12_rocket_launch.png", "Rocket Launch", "before_after"),
    ("13_shopping_cart.png", "Shopping Cart", "architecture"),
    ("14_server_globe.png", "Server Globe", "architecture"),
    ("15_satellite_dish.png", "Satellite Dish", "architecture"),
    ("16_calculator_abacus.png", "Calculator Abacus", "architecture"),
    ("17_robotic_arm.png", "Robotic Arm", "architecture"),
    ("18_orange_box_arrow.png", "Orange Box Arrow", "architecture"),
    ("19_gears_pipeline.png", "Gears Pipeline", "architecture"),
    ("20_branching_arrows.png", "Branching Arrows", "architecture"),
    ("21_brain_neural.png", "Brain Neural", "architecture"),
    ("22_monitor_charts.png", "Monitor Charts", "lifecycle"),
    ("23_megaphone.png", "Megaphone", "lifecycle"),
    ("24_beacon_light.png", "Beacon Light", "lifecycle"),
    ("25_x_mark_tile.png", "X Mark Tile", "lifecycle"),
    ("26_trophy.png", "Trophy", "lifecycle"),
    ("27_key_arrow_cube.png", "Key Arrow", "diagnostics"),
    ("28_folder_dup_cube.png", "Folder Dup", "diagnostics"),
    ("29_id_card_cube.png", "ID Card", "diagnostics"),
    ("30_server_cross_cube.png", "Server Cross", "diagnostics"),
    ("31_question_tag_cube.png", "Question Tag", "diagnostics"),
    ("32_warning_triangle_cube.png", "Warning Triangle", "diagnostics"),
    ("33_minus_circle_cube.png", "Minus Circle", "diagnostics"),
    ("34_clock_cube.png", "Clock", "diagnostics"),
    ("35_down_arrow_doc_cube.png", "Down Arrow Doc", "diagnostics"),
    ("36_folder_missing_cube.png", "Folder Missing", "diagnostics"),
    ("37_gear_id_cube.png", "Gear ID", "diagnostics"),
    ("38_envelope_airplane.png", "Envelope Airplane", "diagnostics"),
    ("39_funnel_bits.png", "Funnel Bits", "pipeline"),
    ("40_checklist_magnifier.png", "Checklist Magnifier", "pipeline"),
    ("41_ruby_gem_tag.png", "Ruby Gem Tag", "pipeline"),
    ("42_chain_links.png", "Chain Links", "pipeline"),
    ("43_pipe_arrows.png", "Pipe Arrows", "pipeline"),
    ("44_clipboard_pencil.png", "Clipboard Pencil", "journey_map"),
    ("45_gear_wrench.png", "Gear Wrench", "journey_map"),
    ("46_magnifier_check.png", "Magnifier Check", "journey_map"),
    ("47_rising_graph.png", "Rising Graph", "journey_map"),
    ("48_compass.png", "Compass", "problem_statements"),
    ("49_tangled_wires.png", "Tangled Wires", "problem_statements"),
    ("50_faceless_head_chart.png", "Faceless Head Chart", "problem_statements"),
    ("51_document_question.png", "Document Question", "problem_statements"),
    ("52_clock_red_cross.png", "Clock Red Cross", "problem_statements"),
    ("53_broken_chain.png", "Broken Chain", "problem_statements"),
    ("54_puzzle_scattered.png", "Puzzle Scattered", "problem_statements"),
    ("55_hourglass_arrow.png", "Hourglass Arrow", "problem_statements"),
    ("56_data_table.png", "Data Table", "eligibility"),
    ("57_dollar_chart.png", "Dollar Chart", "eligibility"),
    ("58_browser_create.png", "Browser Create", "eligibility"),
    ("59_eligibility_cube.png", "Eligibility Cube", "eligibility"),
    ("60_roas_block.png", "ROAS Block", "roas"),
    ("61_warning_alert.png", "Warning Alert", "diagnostic_card"),
    ("62_lightbulb.png", "Lightbulb", "diagnostic_card"),
    ("63_checklist_fix.png", "Checklist Fix", "diagnostic_card"),
    ("64_browser_doc.png", "Browser Doc", "diagnostic_card"),
    ("65_envelope_coral.png", "Envelope Coral", "diagnostic_card"),
    ("66_book_blue.png", "Book Blue", "diagnostic_card"),
    ("67_person_warning.png", "Person Warning", "send_to_developer"),
    ("68_code_paper.png", "Code Paper", "send_to_developer"),
    ("69_envelope_checkmark.png", "Envelope Checkmark", "send_to_developer"),
    ("70_wrench_checkmark.png", "Wrench Checkmark", "send_to_developer"),
]

icon_dir = "/home/ubuntu/generated_icons"
thumb_size = 300  # px per icon thumbnail
padding = 20
label_height = 50
cols = 10
rows = math.ceil(len(icons) / cols)

# Canvas size
canvas_w = cols * (thumb_size + padding) + padding
canvas_h = rows * (thumb_size + label_height + padding) + padding + 80  # extra for title

# Create canvas
canvas = Image.new("RGB", (canvas_w, canvas_h), (255, 255, 255))
draw = ImageDraw.Draw(canvas)

# Try to load a font
try:
    font_label = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 18)
    font_source = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 14)
    font_title = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 36)
except:
    font_label = ImageFont.load_default()
    font_source = ImageFont.load_default()
    font_title = ImageFont.load_default()

# Title
draw.text((canvas_w // 2, 20), "pLTV Case Study — Complete Icon Set (70 icons)", 
          fill=(30, 30, 30), font=font_title, anchor="mt")

# Draw each icon
for idx, (filename, label, source) in enumerate(icons):
    row = idx // cols
    col = idx % cols
    
    x = padding + col * (thumb_size + padding)
    y = 80 + padding + row * (thumb_size + label_height + padding)
    
    # Load and resize icon
    filepath = os.path.join(icon_dir, filename)
    if os.path.exists(filepath):
        img = Image.open(filepath).convert("RGBA")
        img.thumbnail((thumb_size, thumb_size), Image.LANCZOS)
        
        # Center on cell
        offset_x = x + (thumb_size - img.width) // 2
        offset_y = y + (thumb_size - img.height) // 2
        
        # Light gray background for each cell
        draw.rectangle([x, y, x + thumb_size, y + thumb_size], fill=(245, 245, 248))
        
        # Paste icon (with alpha)
        canvas.paste(img, (offset_x, offset_y), img)
    else:
        draw.rectangle([x, y, x + thumb_size, y + thumb_size], fill=(245, 200, 200))
        draw.text((x + thumb_size//2, y + thumb_size//2), "MISSING", fill=(200, 0, 0), font=font_label, anchor="mm")
    
    # Label below
    draw.text((x + thumb_size // 2, y + thumb_size + 5), label, fill=(30, 30, 30), font=font_label, anchor="mt")
    draw.text((x + thumb_size // 2, y + thumb_size + 28), source, fill=(120, 120, 140), font=font_source, anchor="mt")

# Save
canvas.save("/home/ubuntu/icon_contact_sheet.png", quality=95)
print(f"Contact sheet saved: {canvas_w}x{canvas_h}px")
print(f"Total icons: {len(icons)}")
