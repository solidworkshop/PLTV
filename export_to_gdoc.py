#!/usr/bin/env python3
"""
Export the pLTV case study markdown to a Google Doc using batchUpdate API.
Builds structured requests for headings, bold text, bullet points, tables, and italic text.
"""

import json
import subprocess
import re

DOC_ID = "1aPTnPqCz0oWsGrVMEAcQpZbTB1qX8VZ7hA7yCXG8WIA"

# Read the markdown file
with open("/home/ubuntu/pltv_workplace_delivery/pltv_workplace_post_final.md", "r") as f:
    content = f.read()

# We'll build a list of operations: each is (text, style_info)
# Then convert to batchUpdate requests

class DocBuilder:
    def __init__(self):
        self.index = 1  # Google Docs starts at index 1
        self.requests = []
        self.pending_styles = []  # (start, end, style_type, style_data)
    
    def insert_text(self, text):
        """Insert plain text at current index."""
        if not text:
            return self.index
        start = self.index
        self.requests.append({
            "insertText": {
                "location": {"index": start},
                "text": text
            }
        })
        self.index += len(text)
        return start
    
    def apply_heading(self, start, end, heading_type):
        """Apply heading style to a paragraph."""
        self.pending_styles.append({
            "updateParagraphStyle": {
                "range": {"startIndex": start, "endIndex": end},
                "paragraphStyle": {"namedStyleType": heading_type},
                "fields": "namedStyleType"
            }
        })
    
    def apply_bold(self, start, end):
        """Apply bold to a range."""
        self.pending_styles.append({
            "updateTextStyle": {
                "range": {"startIndex": start, "endIndex": end},
                "textStyle": {"bold": True},
                "fields": "bold"
            }
        })
    
    def apply_italic(self, start, end):
        """Apply italic to a range."""
        self.pending_styles.append({
            "updateTextStyle": {
                "range": {"startIndex": start, "endIndex": end},
                "textStyle": {"italic": True},
                "fields": "italic"
            }
        })
    
    def apply_bullet(self, start, end):
        """Apply bullet list to a paragraph."""
        self.pending_styles.append({
            "createParagraphBullets": {
                "range": {"startIndex": start, "endIndex": end},
                "bulletPreset": "BULLET_DISC_CIRCLE_SQUARE"
            }
        })
    
    def apply_numbered_list(self, start, end):
        """Apply numbered list to a paragraph."""
        self.pending_styles.append({
            "createParagraphBullets": {
                "range": {"startIndex": start, "endIndex": end},
                "bulletPreset": "NUMBERED_DECIMAL_ALPHA_ROMAN"
            }
        })
    
    def insert_horizontal_rule(self):
        """Insert a horizontal rule (we'll use a thin line of underscores)."""
        start = self.index
        self.insert_text("─" * 50 + "\n")
        self.pending_styles.append({
            "updateTextStyle": {
                "range": {"startIndex": start, "endIndex": self.index - 1},
                "textStyle": {
                    "foregroundColor": {
                        "color": {"rgbColor": {"red": 0.7, "green": 0.7, "blue": 0.7}}
                    },
                    "fontSize": {"magnitude": 6, "unit": "PT"}
                },
                "fields": "foregroundColor,fontSize"
            }
        })
    
    def process_inline_formatting(self, text, base_index):
        """Process **bold** and *italic* markers in text, return clean text and style ranges."""
        result = ""
        i = 0
        bold_ranges = []
        italic_ranges = []
        
        while i < len(text):
            if i < len(text) - 1 and text[i:i+2] == '**':
                # Find closing **
                end = text.find('**', i + 2)
                if end != -1:
                    bold_text = text[i+2:end]
                    start_pos = base_index + len(result)
                    result += bold_text
                    bold_ranges.append((start_pos, start_pos + len(bold_text)))
                    i = end + 2
                    continue
            elif text[i] == '*' and (i == 0 or text[i-1] != '*') and (i + 1 < len(text) and text[i+1] != '*'):
                # Find closing *
                end = text.find('*', i + 1)
                if end != -1 and (end + 1 >= len(text) or text[end+1] != '*'):
                    italic_text = text[i+1:end]
                    start_pos = base_index + len(result)
                    result += italic_text
                    italic_ranges.append((start_pos, start_pos + len(italic_text)))
                    i = end + 1
                    continue
            result += text[i]
            i += 1
        
        return result, bold_ranges, italic_ranges
    
    def insert_table(self, headers, rows):
        """Insert a table."""
        n_rows = len(rows) + 1  # +1 for header
        n_cols = len(headers)
        
        start = self.index
        self.requests.append({
            "insertTable": {
                "rows": n_rows,
                "columns": n_cols,
                "location": {"index": start}
            }
        })
        # Tables in Google Docs: after insertion, the table occupies indices.
        # We need to calculate where each cell starts.
        # A table with R rows and C cols has structure:
        # table_start -> row_start -> cell_start -> paragraph_start -> content
        # Each cell has at minimum a paragraph with a newline
        # Total indices: table(1) + rows * (row(1) + cols * (cell(1) + para(1) + newline(1)))
        # = 1 + R * (1 + C * 3)
        
        table_size = 1 + n_rows * (1 + n_cols * 3)
        self.index += table_size
        
        # Now we need to insert text into each cell
        # Cell indices: table_start + 1 (first row) + 1 (first cell) + 1 (paragraph) = start + 3
        # For cell (r, c): start + 1 + r*(1 + n_cols*3) + 1 + c*3 + 1
        
        all_data = [headers] + rows
        # We need to insert from last cell to first (reverse order) to not shift indices
        cell_inserts = []
        for r in range(n_rows):
            for c in range(n_cols):
                cell_idx = start + 1 + r * (1 + n_cols * 3) + 1 + c * 3 + 1
                cell_text = all_data[r][c].strip() if c < len(all_data[r]) else ""
                if cell_text:
                    cell_inserts.append((cell_idx, cell_text, r == 0))  # is_header for bold
        
        # Insert in reverse order of index
        cell_inserts.sort(key=lambda x: x[0], reverse=True)
        for cell_idx, cell_text, is_header in cell_inserts:
            # Process inline formatting
            clean_text, bold_ranges, italic_ranges = self.process_inline_formatting(cell_text, cell_idx)
            
            self.requests.append({
                "insertText": {
                    "location": {"index": cell_idx},
                    "text": clean_text
                }
            })
            # Shift our main index
            self.index += len(clean_text)
            
            if is_header:
                self.pending_styles.append({
                    "updateTextStyle": {
                        "range": {"startIndex": cell_idx, "endIndex": cell_idx + len(clean_text)},
                        "textStyle": {"bold": True},
                        "fields": "bold"
                    }
                })
            
            for bs, be in bold_ranges:
                self.apply_bold(bs, be)
            for is_, ie in italic_ranges:
                self.apply_italic(is_, ie)
        
        # Add newline after table
        self.insert_text("\n")
    
    def get_all_requests(self):
        """Return all requests in order: inserts first, then styles."""
        return self.requests + self.pending_styles


def parse_table(lines, start_idx):
    """Parse a markdown table starting at start_idx. Returns (headers, rows, end_idx)."""
    headers = [h.strip() for h in lines[start_idx].strip().strip('|').split('|')]
    # Skip separator line
    rows = []
    i = start_idx + 2  # skip header and separator
    while i < len(lines) and lines[i].strip().startswith('|'):
        row = [c.strip() for c in lines[i].strip().strip('|').split('|')]
        rows.append(row)
        i += 1
    return headers, rows, i


def main():
    with open("/home/ubuntu/pltv_workplace_delivery/pltv_workplace_post_final.md", "r") as f:
        lines = f.readlines()
    
    builder = DocBuilder()
    
    i = 0
    # Skip the first line (title) since the doc already has a title
    # Actually, let's include everything
    
    while i < len(lines):
        line = lines[i]
        stripped = line.strip()
        
        # Skip image references
        if stripped.startswith('!['):
            i += 1
            # Skip caption line if it follows (starts with *)
            if i < len(lines) and lines[i].strip().startswith('*') and lines[i].strip().endswith('*'):
                # Insert as italic caption
                caption = lines[i].strip().strip('*')
                start = builder.insert_text(caption + "\n\n")
                builder.apply_italic(start, start + len(caption))
                i += 1
            continue
        
        # Horizontal rule
        if stripped == '---':
            builder.insert_horizontal_rule()
            i += 1
            continue
        
        # Empty line
        if stripped == '':
            i += 1
            continue
        
        # Headings
        if stripped.startswith('# ') and not stripped.startswith('## '):
            text = stripped[2:]
            clean, bolds, italics = builder.process_inline_formatting(text, builder.index)
            start = builder.insert_text(clean + "\n")
            builder.apply_heading(start, builder.index - 1, "HEADING_1")
            for bs, be in bolds:
                builder.apply_bold(bs, be)
            for is_, ie in italics:
                builder.apply_italic(is_, ie)
            i += 1
            continue
        
        if stripped.startswith('## '):
            text = stripped[3:]
            clean, bolds, italics = builder.process_inline_formatting(text, builder.index)
            start = builder.insert_text(clean + "\n")
            builder.apply_heading(start, builder.index - 1, "HEADING_2")
            for bs, be in bolds:
                builder.apply_bold(bs, be)
            for is_, ie in italics:
                builder.apply_italic(is_, ie)
            i += 1
            continue
        
        if stripped.startswith('### '):
            text = stripped[4:]
            clean, bolds, italics = builder.process_inline_formatting(text, builder.index)
            start = builder.insert_text(clean + "\n")
            builder.apply_heading(start, builder.index - 1, "HEADING_3")
            for bs, be in bolds:
                builder.apply_bold(bs, be)
            for is_, ie in italics:
                builder.apply_italic(is_, ie)
            i += 1
            continue
        
        # Table
        if stripped.startswith('|') and i + 1 < len(lines) and '---' in lines[i+1]:
            headers, rows, end_idx = parse_table(lines, i)
            builder.insert_table(headers, rows)
            i = end_idx
            continue
        
        # Bullet list (- item)
        if stripped.startswith('- '):
            text = stripped[2:]
            clean, bolds, italics = builder.process_inline_formatting(text, builder.index)
            start = builder.insert_text(clean + "\n")
            builder.apply_bullet(start, builder.index - 1)
            for bs, be in bolds:
                builder.apply_bold(bs, be)
            for is_, ie in italics:
                builder.apply_italic(is_, ie)
            i += 1
            continue
        
        # Numbered list
        if re.match(r'^\d+\.\s', stripped):
            text = re.sub(r'^\d+\.\s', '', stripped)
            clean, bolds, italics = builder.process_inline_formatting(text, builder.index)
            start = builder.insert_text(clean + "\n")
            builder.apply_numbered_list(start, builder.index - 1)
            for bs, be in bolds:
                builder.apply_bold(bs, be)
            for is_, ie in italics:
                builder.apply_italic(is_, ie)
            i += 1
            continue
        
        # Regular paragraph (may span multiple lines)
        para_text = stripped
        clean, bolds, italics = builder.process_inline_formatting(para_text, builder.index)
        start = builder.insert_text(clean + "\n\n")
        for bs, be in bolds:
            builder.apply_bold(bs, be)
        for is_, ie in italics:
            builder.apply_italic(is_, ie)
        i += 1
    
    # Get all requests
    all_requests = builder.get_all_requests()
    
    # Split into batches of ~50 requests to avoid API limits
    batch_size = 50
    for batch_num in range(0, len(all_requests), batch_size):
        batch = all_requests[batch_num:batch_num + batch_size]
        payload = json.dumps({"requests": batch})
        
        # Write payload to temp file to avoid shell escaping issues
        temp_file = f"/home/ubuntu/batch_{batch_num}.json"
        with open(temp_file, "w") as f:
            f.write(payload)
        
        cmd = f'gws docs documents batchUpdate --params \'{{"documentId": "{DOC_ID}"}}\' --json @{temp_file}'
        print(f"Executing batch {batch_num // batch_size + 1} ({len(batch)} requests)...")
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"Error in batch {batch_num // batch_size + 1}:")
            print(result.stderr[:500])
            # Try to continue with remaining batches
        else:
            print(f"Batch {batch_num // batch_size + 1} succeeded")
    
    print(f"\nDone! Document URL: https://docs.google.com/document/d/{DOC_ID}/edit")

if __name__ == "__main__":
    main()
