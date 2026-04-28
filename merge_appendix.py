#!/usr/bin/env python3
import re

def merge_appendix():
    with open("/home/ubuntu/icon_specification_enriched.md", "r") as f:
        content = f.read()

    # Split the document into main body and appendix
    parts = content.split("## Appendix: Canonical Icon Style Reference (Original Pipeline Diagram)")
    
    if len(parts) != 2:
        print("Error: Could not find the appendix section.")
        return
        
    main_body = parts[0].strip()
    appendix = parts[1].strip()
    
    # Extract sections from the appendix
    # 1. Overall Composition
    # 2. Platform Style
    # 3. Object Rendering Style
    # 4. Per-Icon Breakdown (we'll skip this as it's redundant with the main list)
    # 5. Connector Arrows
    # 6. Step Number Badges
    # 7. Typography
    # 8. Key Style Rules Summary
    
    # We want to move the global style rules to the top, right after "Master Style Defaults"
    
    # Let's extract the specific sections from the appendix
    platform_style_match = re.search(r'### Platform Style \(Critical — Must Be Exact\)(.*?)### Object Rendering Style', appendix, re.DOTALL)
    object_style_match = re.search(r'### Object Rendering Style(.*?)### Per-Icon Breakdown', appendix, re.DOTALL)
    
    # Extract the diagram-specific elements (arrows, badges, typography)
    diagram_elements_match = re.search(r'### Connector Arrows(.*?)### Key Style Rules Summary', appendix, re.DOTALL)
    
    # Extract the summary table
    summary_table_match = re.search(r'### Key Style Rules Summary(.*)', appendix, re.DOTALL)
    
    if not (platform_style_match and object_style_match and diagram_elements_match and summary_table_match):
        print("Error: Could not parse all appendix sections.")
        return
        
    platform_style = platform_style_match.group(1).strip()
    object_style = object_style_match.group(1).strip()
    diagram_elements = "### Connector Arrows\n" + diagram_elements_match.group(1).strip()
    summary_table = summary_table_match.group(1).strip()
    
    # Now let's reconstruct the document
    # Split the main body at the "Master Style Defaults" section
    main_parts = main_body.split("## Master Style Defaults")
    
    intro = main_parts[0].strip()
    rest_of_main = main_parts[1].strip()
    
    # Split rest_of_main to separate the brief defaults from the diagram lists
    defaults_parts = rest_of_main.split("---", 1)
    brief_defaults = defaults_parts[0].strip()
    diagram_lists = defaults_parts[1].strip()
    
    # Construct the new cohesive document
    new_doc = f"""{intro}

## Master Style Specification

This section defines the canonical visual style that all 70 icons must match. Every detail described below should be treated as a binding specification.

### 1. Platform Style (Critical — Must Be Exact)
The platforms are the most distinctive element of this style. They are **not opaque solid blocks**. They are translucent, frosted-glass slabs that appear to be carved from ice or acrylic.

{platform_style}

### 2. Object Rendering Style
Objects sitting on the platforms share these consistent properties:

{object_style}

### 3. Diagram Elements & Typography
{diagram_elements}

### 4. Key Style Rules Summary
{summary_table}

---

{diagram_lists}
"""

    with open("/home/ubuntu/icon_specification_final.md", "w") as f:
        f.write(new_doc)
        
    print("Successfully merged appendix into main body. Saved to /home/ubuntu/icon_specification_final.md")

if __name__ == "__main__":
    merge_appendix()
