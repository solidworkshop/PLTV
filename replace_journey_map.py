#!/usr/bin/env python3
"""
Find the old journey map image in the Google Doc and replace it with the new one.
Strategy: Find the caption text, locate the inline image before it, delete it, insert new one.
"""

import json
import subprocess
import sys

DOC_ID = "14UDpkIL4XWJQ0jIa4_BuZwiPhqGHyD9KSIxLmdBQMe0"
NEW_IMAGE_URL = "https://files.manuscdn.com/user_upload_by_module/session_file/310519663320226397/lvFYErjKvcBTwzSP.png"
CAPTION_FRAGMENT = "5-phase, 37-step journey map"

def get_doc():
    """Get the full document."""
    result = subprocess.run(
        ["gws", "docs", "documents", "get",
         "--params", json.dumps({"documentId": DOC_ID})],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        print(f"Error getting doc: {result.stderr[:500]}", file=sys.stderr)
        sys.exit(1)
    return json.loads(result.stdout)

def batch_update(requests):
    """Send a batchUpdate request."""
    payload = json.dumps({"requests": requests})
    cmd = [
        "gws", "docs", "documents", "batchUpdate",
        "--params", json.dumps({"documentId": DOC_ID}),
        "--json", payload
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"BatchUpdate error: {result.stderr[:500]}", file=sys.stderr)
        return None
    return json.loads(result.stdout)

def find_elements_near_caption(doc, caption_fragment):
    """Find inline images near the caption text."""
    body = doc.get("body", {})
    if not body:
        tabs = doc.get("tabs", [])
        if tabs:
            body = tabs[0].get("documentTab", {}).get("body", {})
    
    content = body.get("content", [])
    
    # Find the caption paragraph index
    caption_start = None
    for element in content:
        if "paragraph" in element:
            para = element["paragraph"]
            for pe in para.get("elements", []):
                if "textRun" in pe:
                    text = pe["textRun"]["content"]
                    if caption_fragment in text:
                        caption_start = element.get("startIndex", 0)
                        print(f"Found caption at index {caption_start}: '{text.strip()[:60]}...'")
                        break
    
    if caption_start is None:
        print(f"Caption not found: '{caption_fragment}'")
        return None, None
    
    # Find the inline image just before the caption
    # Look for paragraphs with inlineObjectElement before the caption
    prev_image_element = None
    for element in content:
        elem_start = element.get("startIndex", 0)
        elem_end = element.get("endIndex", 0)
        
        if elem_start >= caption_start:
            break
        
        if "paragraph" in element:
            para = element["paragraph"]
            for pe in para.get("elements", []):
                if "inlineObjectElement" in pe:
                    prev_image_element = {
                        "startIndex": pe.get("startIndex"),
                        "endIndex": pe.get("endIndex"),
                        "objectId": pe["inlineObjectElement"].get("inlineObjectId"),
                        "para_startIndex": element.get("startIndex"),
                        "para_endIndex": element.get("endIndex"),
                    }
    
    if prev_image_element:
        print(f"Found image before caption at index {prev_image_element['startIndex']}-{prev_image_element['endIndex']}")
        print(f"  Object ID: {prev_image_element['objectId']}")
        print(f"  Paragraph range: {prev_image_element['para_startIndex']}-{prev_image_element['para_endIndex']}")
    
    return prev_image_element, caption_start


def main():
    print("Step 1: Getting document structure...")
    doc = get_doc()
    
    print("Step 2: Finding old journey map image...")
    image_elem, caption_start = find_elements_near_caption(doc, CAPTION_FRAGMENT)
    
    if image_elem is None:
        print("Could not find the old journey map image!")
        sys.exit(1)
    
    # Strategy: Replace the image using replaceImage request
    print("Step 3: Replacing image...")
    
    # Use replaceImage to swap the image content
    requests = [
        {
            "replaceImage": {
                "imageObjectId": image_elem["objectId"],
                "uri": NEW_IMAGE_URL,
                "imageReplaceMethod": "CENTER_CROP"
            }
        }
    ]
    
    result = batch_update(requests)
    if result:
        print("Image replaced successfully!")
    else:
        print("Failed to replace image, trying delete+insert approach...")
        
        # Alternative: delete the old image paragraph and insert new one
        # First delete the paragraph containing the old image
        delete_requests = [
            {
                "deleteContentRange": {
                    "range": {
                        "startIndex": image_elem["para_startIndex"],
                        "endIndex": image_elem["para_endIndex"]
                    }
                }
            }
        ]
        result = batch_update(delete_requests)
        if result is None:
            print("Failed to delete old image!")
            sys.exit(1)
        
        # Now insert new image at the same position
        insert_requests = [
            {
                "insertInlineImage": {
                    "location": {"index": image_elem["para_startIndex"]},
                    "uri": NEW_IMAGE_URL,
                    "objectSize": {
                        "width": {"magnitude": 468, "unit": "PT"}
                    }
                }
            },
            {
                "insertText": {
                    "location": {"index": image_elem["para_startIndex"]},
                    "text": "\n"
                }
            }
        ]
        result = batch_update(insert_requests)
        if result:
            print("New image inserted successfully!")
        else:
            print("Failed to insert new image!")
            sys.exit(1)
    
    print(f"\nDone! Check: https://docs.google.com/document/d/{DOC_ID}/edit")


if __name__ == "__main__":
    main()
