import os
import base64
from openai import OpenAI

client = OpenAI()

images = [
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

def analyze_image(filename):
    filepath = f"/home/ubuntu/upload/{filename}"
    with open(filepath, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()
    
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": """Analyze this diagram image in extreme detail for SVG recreation. Describe:
1. EXACT title text at top (word for word)
2. EXACT layout: positions of all elements (left/center/right, top/middle/bottom)
3. ALL text labels, word for word, including small labels
4. Shape types: isometric cubes, rectangles, circles, arrows, lines
5. Color scheme: background color, platform colors (blues), accent colors (coral/orange), text colors
6. Icons/emojis used on each element
7. Arrow/connector directions and styles
8. Any special elements: badges, callout boxes, progress bars
9. Overall composition: how many columns, rows, spacing
10. The isometric 3D style details: cube faces, shadows, gradients

Be extremely precise about text content - every word matters for SVG recreation."""
                },
                {
                    "type": "image_url",
                    "image_url": {"url": f"data:image/png;base64,{b64}"}
                }
            ]
        }],
        max_tokens=2000
    )
    return response.choices[0].message.content

for img in images:
    print(f"\n{'='*80}")
    print(f"=== {img} ===")
    print(f"{'='*80}")
    try:
        result = analyze_image(img)
        print(result)
    except Exception as e:
        print(f"ERROR: {e}")
    
    # Save incrementally
    with open("/home/ubuntu/image_analysis.md", "a") as f:
        f.write(f"\n## {img}\n\n{result if 'result' in dir() else 'ERROR'}\n\n")
