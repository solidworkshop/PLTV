#!/usr/bin/env python3
"""
Export the pLTV case study markdown to a Google Doc using gws CLI.
Uses batchUpdate API with proper formatting.
"""

import json
import subprocess
import re
import sys

def run_gws(args_str):
    """Run a gws command and return the parsed JSON output."""
    result = subprocess.run(
        args_str, shell=True, capture_output=True, text=True
    )
    if result.returncode != 0:
        print(f"Error: {result.stderr[:500]}", file=sys.stderr)
        return None
    try:
        return json.loads(result.stdout)
    except:
        return result.stdout

def batch_update(doc_id, requests):
    """Send a batchUpdate request to the Google Docs API."""
    payload = json.dumps({"requests": requests})
    # Write to temp file, then read it in the command using cat and pipe
    with open("/tmp/gdoc_batch.json", "w") as f:
        f.write(payload)
    
    # Use cat to pipe the JSON to avoid shell escaping issues
    cmd = f"cat /tmp/gdoc_batch.json | xargs -0 -I {{}} gws docs documents batchUpdate --params '{{\"documentId\": \"{doc_id}\"}}' --json '{{}}'"
    
    # Actually, let's just use subprocess with the json directly
    cmd = [
        "gws", "docs", "documents", "batchUpdate",
        "--params", json.dumps({"documentId": doc_id}),
        "--json", payload
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"BatchUpdate error: {result.stderr[:500]}", file=sys.stderr)
        return None
    try:
        return json.loads(result.stdout)
    except:
        return result.stdout


def process_inline_formatting(text):
    """
    Process **bold** and *italic* markers in text.
    Returns (clean_text, [(start, end, 'bold'|'italic'), ...])
    """
    result = ""
    formats = []
    i = 0
    
    while i < len(text):
        if i < len(text) - 1 and text[i:i+2] == '**':
            end = text.find('**', i + 2)
            if end != -1:
                bold_text = text[i+2:end]
                start_pos = len(result)
                result += bold_text
                formats.append((start_pos, start_pos + len(bold_text), 'bold'))
                i = end + 2
                continue
        elif text[i] == '*' and (i == 0 or text[i-1] != '*') and (i + 1 < len(text) and text[i+1] != '*'):
            end = text.find('*', i + 1)
            if end != -1 and (end + 1 >= len(text) or text[end+1] != '*'):
                italic_text = text[i+1:end]
                start_pos = len(result)
                result += italic_text
                formats.append((start_pos, start_pos + len(italic_text), 'italic'))
                i = end + 1
                continue
        result += text[i]
        i += 1
    
    return result, formats


def parse_markdown(filepath):
    """
    Parse markdown into a list of elements:
    Each element is a dict with 'type' and relevant data.
    """
    with open(filepath, "r") as f:
        lines = f.readlines()
    
    elements = []
    i = 0
    
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        
        # Skip image references
        if stripped.startswith('!['):
            i += 1
            # Check for caption
            if i < len(lines) and lines[i].strip().startswith('*') and lines[i].strip().endswith('*'):
                caption = lines[i].strip()[1:-1]  # strip outer *
                elements.append({'type': 'caption', 'text': caption})
                i += 1
            continue
        
        # Horizontal rule
        if stripped == '---':
            elements.append({'type': 'hr'})
            i += 1
            continue
        
        # Empty line
        if stripped == '':
            i += 1
            continue
        
        # Headings
        if stripped.startswith('### '):
            elements.append({'type': 'h3', 'text': stripped[4:]})
            i += 1
            continue
        if stripped.startswith('## '):
            elements.append({'type': 'h2', 'text': stripped[3:]})
            i += 1
            continue
        if stripped.startswith('# '):
            elements.append({'type': 'h1', 'text': stripped[2:]})
            i += 1
            continue
        
        # Table
        if stripped.startswith('|') and i + 1 < len(lines) and '---' in lines[i+1]:
            headers = [h.strip() for h in stripped.strip('|').split('|')]
            rows = []
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith('|'):
                row = [c.strip() for c in lines[j].strip().strip('|').split('|')]
                rows.append(row)
                j += 1
            elements.append({'type': 'table', 'headers': headers, 'rows': rows})
            i = j
            continue
        
        # Bullet list
        if stripped.startswith('- '):
            elements.append({'type': 'bullet', 'text': stripped[2:]})
            i += 1
            continue
        
        # Numbered list
        m = re.match(r'^(\d+)\.\s(.+)', stripped)
        if m:
            elements.append({'type': 'numbered', 'text': m.group(2)})
            i += 1
            continue
        
        # Regular paragraph
        elements.append({'type': 'paragraph', 'text': stripped})
        i += 1
    
    return elements


def build_requests(elements):
    """
    Build Google Docs batchUpdate requests from parsed elements.
    Strategy: First insert all text, then apply formatting.
    """
    # We'll build the full text first, tracking positions
    full_text = ""
    format_ops = []  # (start, end, format_type, extra_data)
    
    for elem in elements:
        etype = elem['type']
        
        if etype == 'hr':
            start = len(full_text)
            full_text += "━" * 40 + "\n"
            format_ops.append((start, start + 40, 'color_gray', None))
            format_ops.append((start, start + 40, 'font_size_small', None))
            continue
        
        if etype in ('h1', 'h2', 'h3'):
            text = elem['text']
            clean, fmts = process_inline_formatting(text)
            start = len(full_text)
            full_text += clean + "\n"
            heading_map = {'h1': 'HEADING_1', 'h2': 'HEADING_2', 'h3': 'HEADING_3'}
            format_ops.append((start, start + len(clean) + 1, 'heading', heading_map[etype]))
            for fs, fe, ft in fmts:
                format_ops.append((start + fs, start + fe, ft, None))
            continue
        
        if etype == 'caption':
            text = elem['text']
            start = len(full_text)
            full_text += text + "\n\n"
            format_ops.append((start, start + len(text), 'italic', None))
            format_ops.append((start, start + len(text), 'color_gray', None))
            continue
        
        if etype == 'bullet':
            text = elem['text']
            clean, fmts = process_inline_formatting(text)
            start = len(full_text)
            full_text += clean + "\n"
            format_ops.append((start, start + len(clean) + 1, 'bullet', None))
            for fs, fe, ft in fmts:
                format_ops.append((start + fs, start + fe, ft, None))
            continue
        
        if etype == 'numbered':
            text = elem['text']
            clean, fmts = process_inline_formatting(text)
            start = len(full_text)
            full_text += clean + "\n"
            format_ops.append((start, start + len(clean) + 1, 'numbered', None))
            for fs, fe, ft in fmts:
                format_ops.append((start + fs, start + fe, ft, None))
            continue
        
        if etype == 'paragraph':
            text = elem['text']
            clean, fmts = process_inline_formatting(text)
            start = len(full_text)
            full_text += clean + "\n\n"
            for fs, fe, ft in fmts:
                format_ops.append((start + fs, start + fe, ft, None))
            continue
        
        if etype == 'table':
            # Render table as formatted text (Google Docs tables via API are complex)
            headers = elem['headers']
            rows = elem['rows']
            
            # Header row
            header_text = " | ".join(headers)
            start = len(full_text)
            full_text += header_text + "\n"
            format_ops.append((start, start + len(header_text), 'bold', None))
            
            # Separator
            full_text += "─" * len(header_text) + "\n"
            
            # Data rows
            for row in rows:
                row_text = " | ".join(row)
                clean, fmts = process_inline_formatting(row_text)
                rstart = len(full_text)
                full_text += clean + "\n"
                for fs, fe, ft in fmts:
                    format_ops.append((rstart + fs, rstart + fe, ft, None))
            
            full_text += "\n"
            continue
    
    # Now build the actual requests
    # 1. Insert all text at index 1
    requests = []
    
    # Google Docs index starts at 1
    offset = 1
    
    requests.append({
        "insertText": {
            "location": {"index": offset},
            "text": full_text
        }
    })
    
    # 2. Apply formatting
    style_requests = []
    
    for start, end, fmt_type, extra in format_ops:
        abs_start = offset + start
        abs_end = offset + end
        
        if fmt_type == 'heading':
            style_requests.append({
                "updateParagraphStyle": {
                    "range": {"startIndex": abs_start, "endIndex": abs_end},
                    "paragraphStyle": {"namedStyleType": extra},
                    "fields": "namedStyleType"
                }
            })
        elif fmt_type == 'bold':
            style_requests.append({
                "updateTextStyle": {
                    "range": {"startIndex": abs_start, "endIndex": abs_end},
                    "textStyle": {"bold": True},
                    "fields": "bold"
                }
            })
        elif fmt_type == 'italic':
            style_requests.append({
                "updateTextStyle": {
                    "range": {"startIndex": abs_start, "endIndex": abs_end},
                    "textStyle": {"italic": True},
                    "fields": "italic"
                }
            })
        elif fmt_type == 'bullet':
            style_requests.append({
                "createParagraphBullets": {
                    "range": {"startIndex": abs_start, "endIndex": abs_end},
                    "bulletPreset": "BULLET_DISC_CIRCLE_SQUARE"
                }
            })
        elif fmt_type == 'numbered':
            style_requests.append({
                "createParagraphBullets": {
                    "range": {"startIndex": abs_start, "endIndex": abs_end},
                    "bulletPreset": "NUMBERED_DECIMAL_ALPHA_ROMAN"
                }
            })
        elif fmt_type == 'color_gray':
            style_requests.append({
                "updateTextStyle": {
                    "range": {"startIndex": abs_start, "endIndex": abs_end},
                    "textStyle": {
                        "foregroundColor": {
                            "color": {"rgbColor": {"red": 0.7, "green": 0.7, "blue": 0.7}}
                        }
                    },
                    "fields": "foregroundColor"
                }
            })
        elif fmt_type == 'font_size_small':
            style_requests.append({
                "updateTextStyle": {
                    "range": {"startIndex": abs_start, "endIndex": abs_end},
                    "textStyle": {
                        "fontSize": {"magnitude": 6, "unit": "PT"}
                    },
                    "fields": "fontSize"
                }
            })
    
    return requests, style_requests


def main():
    print("Step 1: Creating new Google Doc...")
    result = subprocess.run(
        ["gws", "docs", "documents", "create", 
         "--json", json.dumps({"title": "Redesigning the pLTV Onboarding Experience: From 80 Days to Self-Serve"})],
        capture_output=True, text=True
    )
    
    if result.returncode != 0:
        print(f"Failed to create doc: {result.stderr}", file=sys.stderr)
        sys.exit(1)
    
    doc_data = json.loads(result.stdout)
    doc_id = doc_data["documentId"]
    print(f"Created doc: {doc_id}")
    
    print("Step 2: Parsing markdown...")
    elements = parse_markdown("/home/ubuntu/pltv_workplace_delivery/pltv_workplace_post_final.md")
    print(f"Parsed {len(elements)} elements")
    
    print("Step 3: Building requests...")
    insert_requests, style_requests = build_requests(elements)
    
    print(f"Step 4: Inserting text ({len(insert_requests)} insert requests)...")
    result = batch_update(doc_id, insert_requests)
    if result is None:
        print("Failed to insert text!", file=sys.stderr)
        sys.exit(1)
    print("Text inserted successfully")
    
    # Apply styles in batches of 100
    print(f"Step 5: Applying {len(style_requests)} style operations...")
    batch_size = 100
    for i in range(0, len(style_requests), batch_size):
        batch = style_requests[i:i+batch_size]
        print(f"  Applying styles batch {i//batch_size + 1} ({len(batch)} ops)...")
        result = batch_update(doc_id, batch)
        if result is None:
            print(f"  Warning: Style batch {i//batch_size + 1} had errors, continuing...")
    
    doc_url = f"https://docs.google.com/document/d/{doc_id}/edit"
    print(f"\nDone! Document URL: {doc_url}")
    
    # Save URL for reference
    with open("/home/ubuntu/gdoc_url.txt", "w") as f:
        f.write(doc_url + "\n")
    
    return doc_url


if __name__ == "__main__":
    main()
