#!/usr/bin/env python3
"""Find all inline images and their positions in the Google Doc."""

import json
import subprocess
import sys

DOC_ID = "14UDpkIL4XWJQ0jIa4_BuZwiPhqGHyD9KSIxLmdBQMe0"

result = subprocess.run(
    ["gws", "docs", "documents", "get",
     "--params", json.dumps({"documentId": DOC_ID})],
    capture_output=True, text=True
)
doc = json.loads(result.stdout)

body = doc.get("body", {})
if not body:
    tabs = doc.get("tabs", [])
    if tabs:
        body = tabs[0].get("documentTab", {}).get("body", {})

content = body.get("content", [])

# Find all elements and their types
print("=== All elements with images or near caption text ===")
for i, element in enumerate(content):
    elem_start = element.get("startIndex", 0)
    elem_end = element.get("endIndex", 0)
    
    if "paragraph" in element:
        para = element["paragraph"]
        for pe in para.get("elements", []):
            if "inlineObjectElement" in pe:
                obj_id = pe["inlineObjectElement"].get("inlineObjectId", "")
                print(f"IMAGE at index {pe.get('startIndex')}-{pe.get('endIndex')}, objectId={obj_id}, para={elem_start}-{elem_end}")
            if "textRun" in pe:
                text = pe["textRun"]["content"].strip()
                if text and ("journey" in text.lower() or "37-step" in text.lower() or "5-phase" in text.lower()):
                    print(f"TEXT at index {pe.get('startIndex')}-{pe.get('endIndex')}: '{text[:80]}'")

print("\n=== All images in document ===")
for i, element in enumerate(content):
    if "paragraph" in element:
        para = element["paragraph"]
        for pe in para.get("elements", []):
            if "inlineObjectElement" in pe:
                obj_id = pe["inlineObjectElement"].get("inlineObjectId", "")
                # Find nearby text
                nearby = ""
                for j in range(max(0, i-2), min(len(content), i+3)):
                    if "paragraph" in content[j]:
                        for pe2 in content[j]["paragraph"].get("elements", []):
                            if "textRun" in pe2:
                                t = pe2["textRun"]["content"].strip()
                                if t:
                                    nearby += t[:50] + " | "
                print(f"Image at para index {i}, startIdx={pe.get('startIndex')}, objId={obj_id}")
                print(f"  Nearby text: {nearby[:200]}")
