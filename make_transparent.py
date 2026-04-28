"""
Remove white/near-white backgrounds from diagram PNGs to create true transparency.
Works by converting all pixels that are close to pure white into transparent pixels.
Uses flood-fill from corners to only remove connected background regions.
"""
import numpy as np
from PIL import Image
from scipy.ndimage import label
import sys
import os

def make_transparent(input_path, output_path, threshold=30):
    """
    Remove white background by flood-filling from corners.
    threshold: how far from pure white (255,255,255) a pixel can be and still count as background.
    """
    img = Image.open(input_path).convert("RGBA")
    data = np.array(img)
    
    # Create mask of "near-white" pixels
    r, g, b, a = data[:,:,0], data[:,:,1], data[:,:,2], data[:,:,3]
    white_mask = (
        (r.astype(int) + g.astype(int) + b.astype(int)) > (255*3 - threshold*3)
    ) & (
        np.abs(r.astype(int) - g.astype(int)) < 15
    ) & (
        np.abs(r.astype(int) - b.astype(int)) < 15
    ) & (
        np.abs(g.astype(int) - b.astype(int)) < 15
    )
    
    # Label connected components in the white mask
    labeled, num_features = label(white_mask)
    
    # Find which labels touch the border (these are background)
    h, w = white_mask.shape
    border_labels = set()
    border_labels.update(labeled[0, :].tolist())      # top row
    border_labels.update(labeled[-1, :].tolist())     # bottom row
    border_labels.update(labeled[:, 0].tolist())      # left column
    border_labels.update(labeled[:, -1].tolist())     # right column
    border_labels.discard(0)  # 0 means not white
    
    # Create background mask: only white pixels connected to borders
    bg_mask = np.isin(labeled, list(border_labels))
    
    # Set background pixels to transparent
    data[bg_mask, 3] = 0
    
    # Also soften edges: for pixels adjacent to background, reduce alpha slightly
    from scipy.ndimage import binary_dilation
    edge_mask = binary_dilation(bg_mask, iterations=1) & ~bg_mask
    # For edge pixels that are very light, make semi-transparent
    light_edge = edge_mask & (r > 230) & (g > 230) & (b > 230)
    data[light_edge, 3] = 128
    
    result = Image.fromarray(data)
    result.save(output_path)
    print(f"  ✓ {os.path.basename(output_path)} — removed {bg_mask.sum()} bg pixels")

if __name__ == "__main__":
    input_dir = "/home/ubuntu/diagrams_white_bg"
    output_dir = "/home/ubuntu/diagrams_transparent"
    os.makedirs(output_dir, exist_ok=True)
    
    for f in sorted(os.listdir(input_dir)):
        if f.endswith(".png"):
            print(f"Processing {f}...")
            make_transparent(
                os.path.join(input_dir, f),
                os.path.join(output_dir, f),
                threshold=25
            )
    
    print(f"\nDone! {len(os.listdir(output_dir))} transparent PNGs in {output_dir}")
