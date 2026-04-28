"""
Analyze all 11 PNG diagrams using OpenAI vision API to catalog every icon
with location, context, and detailed physical description.
"""
import os, base64
from openai import OpenAI

client = OpenAI()

DIAGRAMS = [
    "before_after.png",
    "architecture.png",
    "lifecycle.png",
    "diagnostics.png",
    "pipeline.png",
    "journey_map.png",
    "problem_statements.png",
    "eligibility_entry_points.png",
    "roas_entry_point.png",
    "diagnostic_card_infographic.png",
    "send_to_developer.png",
]

PROMPT = """You are analyzing a diagram image to create a detailed catalog of every icon/illustration in it.

For EVERY distinct icon/illustration in this diagram (the isometric 3D illustrated objects sitting on coral/blue platforms, or standalone illustrated elements — NOT text labels, NOT arrows, NOT background shapes), provide:

1. **Name**: A short descriptive name (e.g. "open_padlock", "shopping_cart")
2. **Position**: Where on the diagram it appears (e.g. "top-left, first item in the Before column", "center row, 3rd node")
3. **Label**: What text label accompanies it in the diagram
4. **Detailed Physical Description**: Describe every visible element of the icon artwork itself so an illustrator could recreate it:
   - The main object (shape, proportions, orientation)
   - All sub-components (e.g. wheels, handles, screens, gears, papers, arrows)
   - The isometric platform it sits on (color, shape)
   - Color palette of the icon (specific colors for each part)
   - Any small details (shadows, highlights, markings, symbols)
   - Approximate viewing angle (isometric from which direction)
   - Relative size compared to the platform

Be EXHAUSTIVE. List every single icon. Do not skip any. Format as markdown with ## headers per icon."""

def analyze_diagram(filename):
    filepath = f"/home/ubuntu/upload/{filename}"
    with open(filepath, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{
            "role": "user",
            "content": [
                {"type": "text", "text": PROMPT},
                {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{b64}"}}
            ]
        }],
        max_tokens=4000
    )
    return response.choices[0].message.content

output = ""
for filename in DIAGRAMS:
    name = filename.replace(".png", "")
    print(f"Analyzing {filename}...")
    try:
        result = analyze_diagram(filename)
        output += f"\n\n# {name}\n\n{result}\n"
        print(f"  Done ({len(result)} chars)")
    except Exception as e:
        output += f"\n\n# {name}\n\nERROR: {e}\n"
        print(f"  ERROR: {e}")

with open("/home/ubuntu/icon_catalog.md", "w") as f:
    f.write("# Complete Icon Catalog — pLTV Case Study Diagrams\n\n")
    f.write("Every icon across all 11 diagrams with location, context, and detailed physical description.\n")
    f.write(output)

print("\n=== DONE === Saved to /home/ubuntu/icon_catalog.md")
