#!/usr/bin/env python3
"""Build a labeled contact sheet of all 70 pLTV v2 icons."""

from PIL import Image, ImageDraw, ImageFont
import os

ICON_DIR = "/home/ubuntu/icons_v2"
OUTPUT = "/home/ubuntu/icon_contact_sheet_v2.png"

# Ordered list: (filename, label, diagram)
ICONS = [
    ("01_locked_padlock.png", "1. Locked Padlock", "before_after"),
    ("02_hourglass.png", "2. Hourglass", "before_after"),
    ("03_blindfolded_person.png", "3. Blindfolded Person", "before_after"),
    ("04_cracked_phone.png", "4. Cracked Phone", "before_after"),
    ("05_person_questions.png", "5. Person + Questions", "before_after"),
    ("06_broken_chain.png", "6. Broken Chain", "before_after"),
    ("07_doorway_gate.png", "7. Open Doorway", "before_after"),
    ("08_conveyor_belt.png", "8. Conveyor Belt", "before_after"),
    ("09_road_map_pin.png", "9. Road Map Pin", "before_after"),
    ("10_diagnostic_cards_stack.png", "10. Diagnostic Cards", "before_after"),
    ("11_envelope_checkmark.png", "11. Envelope Check", "before_after"),
    ("12_rocket_launch.png", "12. Rocket Launch", "before_after"),
    ("13_shopping_cart.png", "13. Shopping Cart", "architecture"),
    ("14_server_globe.png", "14. Server Globe", "architecture"),
    ("15_satellite_dish.png", "15. Satellite Dish", "architecture"),
    ("16_calculator.png", "16. Calculator", "architecture"),
    ("17_robotic_arm.png", "17. Robotic Arm", "architecture"),
    ("18_orange_box_arrow.png", "18. Orange Box Arrow", "architecture"),
    ("19_gears_pipeline.png", "19. Gears Pipeline", "architecture"),
    ("20_branching_arrows.png", "20. Branching Arrows", "architecture"),
    ("21_brain_neural.png", "21. Brain Neural", "architecture"),
    ("22_monitor_charts.png", "22. Monitor Charts", "lifecycle"),
    ("23_megaphone.png", "23. Megaphone", "lifecycle"),
    ("24_beacon_light.png", "24. Beacon Light", "lifecycle"),
    ("25_x_mark_tile.png", "25. X Mark Tile", "lifecycle"),
    ("26_gold_trophy.png", "26. Gold Trophy", "lifecycle"),
    ("27_key_arrow_cube.png", "27. Key Arrow Cube", "diagnostics"),
    ("28_folder_dup_cube.png", "28. Folder Dup Cube", "diagnostics"),
    ("29_id_card_cube.png", "29. ID Card Cube", "diagnostics"),
    ("30_server_cross_cube.png", "30. Server Cross Cube", "diagnostics"),
    ("31_question_tag_cube.png", "31. Question Tag Cube", "diagnostics"),
    ("32_warning_triangle_cube.png", "32. Warning Triangle", "diagnostics"),
    ("33_minus_circle_cube.png", "33. Minus Circle Cube", "diagnostics"),
    ("34_clock_cube.png", "34. Clock Cube", "diagnostics"),
    ("35_down_arrow_doc_cube.png", "35. Down Arrow Doc", "diagnostics"),
    ("36_folder_missing_cube.png", "36. Folder Missing", "diagnostics"),
    ("37_gear_id_cube.png", "37. Gear ID Cube", "diagnostics"),
    ("38_envelope_airplane.png", "38. Envelope Airplane", "diagnostics"),
    ("39_funnel_ingestion.png", "39. Funnel Ingestion", "pipeline"),
    ("40_checklist_magnifier.png", "40. Checklist Magnifier", "pipeline"),
    ("41_ruby_gem_tag.png", "41. Ruby Gem Tag", "pipeline"),
    ("42_chain_links.png", "42. Chain Links", "pipeline"),
    ("43_pipe_arrows.png", "43. Pipe Arrows", "pipeline"),
    ("44_clipboard_pencil.png", "44. Clipboard Pencil", "journey_map"),
    ("45_gear_wrench.png", "45. Gear Wrench", "journey_map"),
    ("46_magnifier_check.png", "46. Magnifier Check", "journey_map"),
    ("47_rising_graph.png", "47. Rising Graph", "journey_map"),
    ("48_compass.png", "48. Compass", "problem_statements"),
    ("49_tangled_wires.png", "49. Tangled Wires", "problem_statements"),
    ("50_faceless_head_chart.png", "50. Faceless Head", "problem_statements"),
    ("51_document_question.png", "51. Document Question", "problem_statements"),
    ("52_clock_red_cross.png", "52. Clock Red Cross", "problem_statements"),
    ("53_broken_chain_p6.png", "53. Broken Chain P6", "problem_statements"),
    ("54_puzzle_scattered.png", "54. Puzzle Scattered", "problem_statements"),
    ("55_hourglass_arrow.png", "55. Hourglass Arrow", "problem_statements"),
    ("56_data_table.png", "56. Data Table", "eligibility"),
    ("57_dollar_chart.png", "57. Dollar Chart", "eligibility"),
    ("58_browser_create.png", "58. Browser Create", "eligibility"),
    ("59_eligibility_cube.png", "59. Eligibility Cube", "eligibility"),
    ("60_roas_block.png", "60. ROAS Block", "roas_entry"),
    ("61_warning_alert.png", "61. Warning Alert", "diagnostic_card"),
    ("62_lightbulb.png", "62. Lightbulb", "diagnostic_card"),
    ("63_checklist_fix.png", "63. Checklist Fix", "diagnostic_card"),
    ("64_browser_doc.png", "64. Browser Doc", "diagnostic_card"),
    ("65_envelope_coral.png", "65. Envelope Coral", "diagnostic_card"),
    ("66_book_blue.png", "66. Book Blue", "diagnostic_card"),
    ("67_person_warning.png", "67. Person Warning", "send_to_dev"),
    ("68_code_paper.png", "68. Code Paper", "send_to_dev"),
    ("69_envelope_checkmark_handoff.png", "69. Envelope Handoff", "send_to_dev"),
    ("70_wrench_checkmark.png", "70. Wrench Check", "send_to_dev"),
]

COLS = 10
THUMB = 300
PAD = 20
LABEL_H = 50
SOURCE_H = 20
CELL_W = THUMB + PAD * 2
CELL_H = THUMB + PAD * 2 + LABEL_H + SOURCE_H

ROWS = (len(ICONS) + COLS - 1) // COLS
TITLE_H = 80

WIDTH = COLS * CELL_W
HEIGHT = TITLE_H + ROWS * CELL_H

# Color map for diagram sources
SOURCE_COLORS = {
    "before_after": "#E07A5F",
    "architecture": "#5A6E80",
    "lifecycle": "#7B8FA0",
    "diagnostics": "#E67E22",
    "pipeline": "#3498DB",
    "journey_map": "#2ECC71",
    "problem_statements": "#E74C3C",
    "eligibility": "#9B59B6",
    "roas_entry": "#F39C12",
    "diagnostic_card": "#1ABC9C",
    "send_to_dev": "#34495E",
}

canvas = Image.new("RGB", (WIDTH, HEIGHT), "white")
draw = ImageDraw.Draw(canvas)

# Try to load a nice font
try:
    title_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 36)
    label_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
    source_font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 12)
except:
    title_font = ImageFont.load_default()
    label_font = ImageFont.load_default()
    source_font = ImageFont.load_default()

# Title
draw.text((WIDTH // 2, 20), "pLTV Case Study — 70 Icon Set (v2)", fill="#1a1a2e", font=title_font, anchor="mt")
draw.text((WIDTH // 2, 58), "Frosted Glass Isometric Style • Transparent PNGs • 2048×2048px", fill="#666", font=source_font, anchor="mt")

missing = 0
for idx, (fname, label, source) in enumerate(ICONS):
    row = idx // COLS
    col = idx % COLS
    x = col * CELL_W
    y = TITLE_H + row * CELL_H

    path = os.path.join(ICON_DIR, fname)
    if os.path.exists(path):
        img = Image.open(path).convert("RGBA")
        # Create white background for thumbnail
        bg = Image.new("RGBA", img.size, (255, 255, 255, 255))
        bg.paste(img, (0, 0), img)
        bg = bg.convert("RGB")
        bg.thumbnail((THUMB, THUMB), Image.LANCZOS)
        tx = x + PAD + (THUMB - bg.width) // 2
        ty = y + PAD + (THUMB - bg.height) // 2
        canvas.paste(bg, (tx, ty))
    else:
        # Red missing cell
        draw.rectangle([x + PAD, y + PAD, x + PAD + THUMB, y + PAD + THUMB], fill="#FFE0E0", outline="#E74C3C")
        draw.text((x + CELL_W // 2, y + PAD + THUMB // 2), "MISSING", fill="#E74C3C", font=label_font, anchor="mm")
        missing += 1

    # Label
    draw.text((x + CELL_W // 2, y + PAD + THUMB + 8), label, fill="#1a1a2e", font=label_font, anchor="mt")
    # Source tag
    sc = SOURCE_COLORS.get(source, "#666")
    draw.text((x + CELL_W // 2, y + PAD + THUMB + 30), source, fill=sc, font=source_font, anchor="mt")

canvas.save(OUTPUT, quality=95)
print(f"Contact sheet saved to {OUTPUT}")
print(f"Dimensions: {WIDTH}x{HEIGHT}")
print(f"Missing icons: {missing}/70")
