#!/usr/bin/env python3
"""
Find caption text positions in the Google Doc and insert images before each caption.
"""

import json
import subprocess
import sys

DOC_ID = "14UDpkIL4XWJQ0jIa4_BuZwiPhqGHyD9KSIxLmdBQMe0"

# Map caption text fragments to image URLs
IMAGE_MAP = {
    "The old process was a tangled web": "https://files.manuscdn.com/user_upload_by_module/session_file/310519663320226397/VnxSUfAwYqmCDHRf.png",
    "5-phase, 37-step journey map": "https://files.manuscdn.com/user_upload_by_module/session_file/310519663320226397/EbDxXTlQQSAMtsgp.png",
    "8 core problem statements I defined": "https://files.manuscdn.com/user_upload_by_module/session_file/310519663320226397/NaXsYKweifHeSwjl.png",
    "eligibility check I designed": "https://files.manuscdn.com/user_upload_by_module/session_file/310519663320226397/IPYfypgqWJanJNsv.png",
    "ROAS optimizations column": "https://files.manuscdn.com/user_upload_by_module/session_file/310519663320226397/VbwEhDBGpWlEUgmI.png",
    "6-stage lifecycle I designed": "https://files.manuscdn.com/user_upload_by_module/session_file/310519663320226397/kJDqgEvrsmSjRenU.png",
    "lifecycle tracker UI showing real-time": "https://files.manuscdn.com/user_upload_by_module/session_file/310519663320226397/hObUCLsjYFWDYOdE.gif",
    "framework I created, mapping 12 issue": "https://files.manuscdn.com/user_upload_by_module/session_file/310519663320226397/QTpMEPbDJDEzzHpI.png",
    "example diagnostic card in action": "https://files.manuscdn.com/user_upload_by_module/session_file/310519663320226397/tKOsALVikrTcyXOL.png",
    "structured handoff flow": "https://files.manuscdn.com/user_upload_by_module/session_file/310519663320226397/LqbuIVHalmhdavXB.png",
    "AppendValue architecture I documented": "https://files.manuscdn.com/user_upload_by_module/session_file/310519663320226397/QRlMSQSCIgDXDQmy.png",
    "5-stage pipeline: Ingestion": "https://files.manuscdn.com/user_upload_by_module/session_file/310519663320226397/oquqZpdVEyuKxmnQ.png",
}

def get_doc_text():
    """Get the full text content of the document with positions."""
    with open("/home/ubuntu/gdoc_structure.json", "r") as f:
        doc = json.load(f)
    
    # Extract text content with positions from the document body
    body = doc.get("body", {})
    if not body:
        # Check tabs structure
        tabs = doc.get("tabs", [])
        if tabs:
            body = tabs[0].get("documentTab", {}).get("body", {})
    
    content = body.get("content", [])
    text_positions = []
    
    for element in content:
        if "paragraph" in element:
            para = element["paragraph"]
            para_start = element.get("startIndex", 0)
            for pe in para.get("elements", []):
                if "textRun" in pe:
                    text = pe["textRun"]["content"]
                    start = pe.get("startIndex", 0)
                    text_positions.append((start, text))
    
    return text_positions


def find_caption_positions(text_positions):
    """Find the start index of each caption line to insert images before."""
    results = []
    
    for caption_fragment, image_url in IMAGE_MAP.items():
        found = False
        for start_idx, text in text_positions:
            if caption_fragment in text:
                results.append({
                    "caption_fragment": caption_fragment,
                    "insert_index": start_idx,
                    "image_url": image_url
                })
                found = True
                break
        if not found:
            print(f"WARNING: Caption not found: '{caption_fragment}'", file=sys.stderr)
    
    # Sort by index descending (insert from bottom to top to preserve indices)
    results.sort(key=lambda x: x["insert_index"], reverse=True)
    return results


def batch_update(doc_id, requests):
    """Send a batchUpdate request."""
    payload = json.dumps({"requests": requests})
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


def main():
    print("Step 1: Reading document structure...")
    text_positions = get_doc_text()
    print(f"Found {len(text_positions)} text elements")
    
    print("Step 2: Finding caption positions...")
    insertions = find_caption_positions(text_positions)
    print(f"Found {len(insertions)} image insertion points")
    
    for ins in insertions:
        print(f"  - '{ins['caption_fragment'][:40]}...' at index {ins['insert_index']}")
    
    # Insert images one at a time (from bottom to top to preserve indices)
    print("Step 3: Inserting images...")
    for i, ins in enumerate(insertions):
        print(f"  Inserting image {i+1}/{len(insertions)}: {ins['caption_fragment'][:40]}...")
        
        # Insert a newline before the caption, then insert the image before the newline
        # Actually, we insert the image at the caption's start index
        requests = [
            {
                "insertInlineImage": {
                    "location": {"index": ins["insert_index"]},
                    "uri": ins["image_url"],
                    "objectSize": {
                        "width": {
                            "magnitude": 468,
                            "unit": "PT"
                        }
                    }
                }
            },
            {
                "insertText": {
                    "location": {"index": ins["insert_index"]},
                    "text": "\n"
                }
            }
        ]
        
        result = batch_update(DOC_ID, requests)
        if result is None:
            print(f"  ERROR: Failed to insert image for '{ins['caption_fragment'][:40]}'")
        else:
            print(f"  Success!")
        
        # After each insertion, we need to re-read the document to get updated indices
        # because insertions shift everything. But since we're going bottom-to-top, 
        # earlier indices should still be valid.
        # Actually, each insertion adds characters, shifting indices above. 
        # Since we go from bottom to top, lower indices are not affected.
    
    print(f"\nDone! Document: https://docs.google.com/document/d/{DOC_ID}/edit")


if __name__ == "__main__":
    main()
