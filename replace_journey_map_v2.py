#!/usr/bin/env python3
"""Replace the journey map image in the Google Doc using replaceImage."""

import json
import subprocess
import sys

DOC_ID = "14UDpkIL4XWJQ0jIa4_BuZwiPhqGHyD9KSIxLmdBQMe0"
NEW_IMAGE_URL = "https://files.manuscdn.com/user_upload_by_module/session_file/310519663320226397/lvFYErjKvcBTwzSP.png"
IMAGE_OBJECT_ID = "kix.mvrpflmv4uec"  # The journey map image

def batch_update(requests):
    payload = json.dumps({"requests": requests})
    cmd = [
        "gws", "docs", "documents", "batchUpdate",
        "--params", json.dumps({"documentId": DOC_ID}),
        "--json", payload
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error: {result.stderr[:500]}", file=sys.stderr)
        print(f"Stdout: {result.stdout[:500]}", file=sys.stderr)
        return None
    return json.loads(result.stdout)

print("Attempting replaceImage...")
result = batch_update([{
    "replaceImage": {
        "imageObjectId": IMAGE_OBJECT_ID,
        "uri": NEW_IMAGE_URL,
        "imageReplaceMethod": "CENTER_CROP"
    }
}])

if result:
    print("Success!")
else:
    print("replaceImage failed. Trying delete + insert approach...")
    
    # Delete the paragraph containing the image (index 2740-2854)
    # But first, we need the exact current indices
    doc_result = subprocess.run(
        ["gws", "docs", "documents", "get",
         "--params", json.dumps({"documentId": DOC_ID})],
        capture_output=True, text=True
    )
    doc = json.loads(doc_result.stdout)
    
    body = doc.get("body", {})
    if not body:
        tabs = doc.get("tabs", [])
        if tabs:
            body = tabs[0].get("documentTab", {}).get("body", {})
    
    content = body.get("content", [])
    
    # Find the image paragraph
    for element in content:
        if "paragraph" in element:
            for pe in element["paragraph"].get("elements", []):
                if "inlineObjectElement" in pe:
                    if pe["inlineObjectElement"].get("inlineObjectId") == IMAGE_OBJECT_ID:
                        para_start = element["startIndex"]
                        para_end = element["endIndex"]
                        print(f"Found image paragraph: {para_start}-{para_end}")
                        
                        # Delete the image element only (not the whole paragraph with caption)
                        img_start = pe["startIndex"]
                        img_end = pe["endIndex"]
                        print(f"Image element: {img_start}-{img_end}")
                        
                        # Delete the image
                        result = batch_update([{
                            "deleteContentRange": {
                                "range": {
                                    "startIndex": img_start,
                                    "endIndex": img_end
                                }
                            }
                        }])
                        
                        if result:
                            print("Deleted old image. Inserting new one...")
                            result = batch_update([{
                                "insertInlineImage": {
                                    "location": {"index": img_start},
                                    "uri": NEW_IMAGE_URL,
                                    "objectSize": {
                                        "width": {"magnitude": 468, "unit": "PT"}
                                    }
                                }
                            }])
                            if result:
                                print("New image inserted!")
                            else:
                                print("Failed to insert new image")
                        break

print(f"\nDone! Check: https://docs.google.com/document/d/{DOC_ID}/edit")
