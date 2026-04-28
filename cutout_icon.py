"""
Remove background from icon crops and tightly auto-crop to transparent PNG.
Uses flood-fill from corners to remove the consistent light gray background.
"""
from PIL import Image, ImageDraw
import numpy as np

def remove_background(input_path, output_path, tolerance=30):
    """
    Remove background by flood-filling from corners with transparency,
    then auto-crop to tight bounding box.
    """
    img = Image.open(input_path).convert("RGBA")
    arr = np.array(img)
    
    # Sample background color from corners (average of 4 corners, 10x10 patches)
    h, w = arr.shape[:2]
    corners = [
        arr[0:10, 0:10, :3],
        arr[0:10, w-10:w, :3],
        arr[h-10:h, 0:10, :3],
        arr[h-10:h, w-10:w, :3],
    ]
    bg_color = np.mean(np.concatenate([c.reshape(-1, 3) for c in corners], axis=0), axis=0)
    print(f"  Detected background color: RGB({bg_color[0]:.0f}, {bg_color[1]:.0f}, {bg_color[2]:.0f})")
    
    # Create mask: pixels close to background color
    diff = np.sqrt(np.sum((arr[:, :, :3].astype(float) - bg_color) ** 2, axis=2))
    bg_mask = diff < tolerance
    
    # Flood fill from all 4 corners to only remove connected background
    # (preserves any internal areas that happen to match bg color)
    from scipy import ndimage
    
    # Create seed mask (corners)
    seed = np.zeros_like(bg_mask)
    seed[0, 0] = True
    seed[0, -1] = True
    seed[-1, 0] = True
    seed[-1, -1] = True
    
    # Also seed entire border
    seed[0, :] = bg_mask[0, :]
    seed[-1, :] = bg_mask[-1, :]
    seed[:, 0] = bg_mask[:, 0]
    seed[:, -1] = bg_mask[:, -1]
    
    # Flood fill: propagate from seeds through connected bg pixels
    labeled, _ = ndimage.label(bg_mask)
    border_labels = set(labeled[seed].flatten()) - {0}
    flood_mask = np.isin(labeled, list(border_labels))
    
    # Set background pixels to transparent
    arr[flood_mask, 3] = 0
    
    # Auto-crop to non-transparent bounding box
    alpha = arr[:, :, 3]
    rows = np.any(alpha > 0, axis=1)
    cols = np.any(alpha > 0, axis=0)
    
    if not np.any(rows) or not np.any(cols):
        print("  WARNING: entire image became transparent!")
        return
    
    rmin, rmax = np.where(rows)[0][[0, -1]]
    cmin, cmax = np.where(cols)[0][[0, -1]]
    
    # Add small padding (4px)
    pad = 4
    rmin = max(0, rmin - pad)
    rmax = min(h - 1, rmax + pad)
    cmin = max(0, cmin - pad)
    cmax = min(w - 1, cmax + pad)
    
    cropped = Image.fromarray(arr[rmin:rmax+1, cmin:cmax+1])
    cropped.save(output_path)
    print(f"  Saved: {output_path} ({cropped.width}x{cropped.height})")

# Test with lock_icon
remove_background(
    "/home/ubuntu/icons/before_after/lock_icon.png",
    "/home/ubuntu/icon_kit/lock_icon/reference.png"
)
