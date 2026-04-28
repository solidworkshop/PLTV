"""
Extract ONLY the icon object from the icon image, removing both the 
background AND the isometric platform base.

Strategy for lock_icon:
1. Remove the light gray diagram background (flood fill from edges)
2. Remove the coral/salmon platform base by color range masking
3. Auto-crop to tight bounding box
"""
from PIL import Image
import numpy as np
from scipy import ndimage

def remove_background(arr, tolerance=30):
    """Remove connected background from edges."""
    h, w = arr.shape[:2]
    corners = [arr[0:10, 0:10, :3], arr[0:10, w-10:w, :3],
               arr[h-10:h, 0:10, :3], arr[h-10:h, w-10:w, :3]]
    bg_color = np.mean(np.concatenate([c.reshape(-1, 3) for c in corners], axis=0), axis=0)
    
    diff = np.sqrt(np.sum((arr[:, :, :3].astype(float) - bg_color) ** 2, axis=2))
    bg_mask = diff < tolerance
    
    seed = np.zeros_like(bg_mask)
    seed[0, :] = bg_mask[0, :]
    seed[-1, :] = bg_mask[-1, :]
    seed[:, 0] = bg_mask[:, 0]
    seed[:, -1] = bg_mask[:, -1]
    
    labeled, _ = ndimage.label(bg_mask)
    border_labels = set(labeled[seed].flatten()) - {0}
    flood_mask = np.isin(labeled, list(border_labels))
    
    arr[flood_mask, 3] = 0
    return arr

def remove_platform(arr):
    """
    Remove the isometric platform base. The platform is the large coral/salmon 
    colored shape at the bottom of the icon. We identify it by:
    1. It's in the bottom ~60% of the image
    2. It's coral/salmon colored (R > 170, G in 100-170, B in 80-150)
    3. It forms a large connected region
    """
    h, w = arr.shape[:2]
    r, g, b, a = arr[:,:,0], arr[:,:,1], arr[:,:,2], arr[:,:,3]
    
    # Identify coral/salmon platform pixels
    # The platform has colors roughly: R:180-220, G:120-170, B:100-150
    # Also include the darker edges: R:140-180, G:90-130, B:70-110
    # And the outline: R:100-140, G:70-100, B:50-80
    coral_mask = (
        (a > 0) &  # visible pixels only
        (r.astype(float) > g.astype(float) * 1.1) &  # R dominant over G
        (r.astype(float) > b.astype(float) * 1.2) &  # R dominant over B
        (r > 120) &  # not too dark
        (g > 60) & (g < 200) &
        (b > 40) & (b < 180)
    )
    
    # Only consider bottom 65% of image (platform is always at bottom)
    cutoff = int(h * 0.35)
    coral_mask[:cutoff, :] = False
    
    # Find largest connected coral region (that's the platform)
    labeled, num_features = ndimage.label(coral_mask)
    if num_features == 0:
        print("  No platform detected")
        return arr
    
    # Get sizes of each labeled region
    sizes = ndimage.sum(coral_mask, labeled, range(1, num_features + 1))
    largest_label = np.argmax(sizes) + 1
    platform_mask = labeled == largest_label
    
    # Expand platform mask to catch anti-aliased edges and outlines
    platform_mask = ndimage.binary_dilation(platform_mask, iterations=3)
    
    arr[platform_mask, 3] = 0
    removed_fill = np.sum(platform_mask)
    
    # Also remove any remaining dark outline strokes in the bottom portion
    # These are the thin border lines of the platform (dark brown/gray)
    outline_mask = (
        (a > 0) &  # still visible
        (r < 160) & (g < 130) & (b < 110) &  # dark pixels
        (r > 50)  # not pure black
    )
    # Only in bottom 55% of image
    outline_cutoff = int(h * 0.45)
    outline_mask[:outline_cutoff, :] = False
    
    # Must be near already-removed platform pixels (within 8px)
    near_platform = ndimage.binary_dilation(platform_mask, iterations=8)
    outline_mask = outline_mask & near_platform
    
    arr[outline_mask, 3] = 0
    removed_outline = np.sum(outline_mask)
    
    # Final pass: remove any isolated small clusters of pixels in bottom region
    # that are now disconnected from the main icon
    remaining_visible = arr[:, :, 3] > 0
    labeled_remaining, num_remaining = ndimage.label(remaining_visible)
    if num_remaining > 1:
        sizes = ndimage.sum(remaining_visible, labeled_remaining, range(1, num_remaining + 1))
        largest = np.argmax(sizes) + 1
        # Remove all small disconnected fragments
        for lbl in range(1, num_remaining + 1):
            if lbl != largest and sizes[lbl - 1] < 100:
                arr[labeled_remaining == lbl, 3] = 0
    
    print(f"  Removed {removed_fill} fill + {removed_outline} outline pixels")
    return arr

def auto_crop(arr, padding=4):
    """Crop to non-transparent bounding box with padding."""
    h, w = arr.shape[:2]
    alpha = arr[:, :, 3]
    rows = np.any(alpha > 0, axis=1)
    cols = np.any(alpha > 0, axis=0)
    
    if not np.any(rows) or not np.any(cols):
        return arr
    
    rmin, rmax = np.where(rows)[0][[0, -1]]
    cmin, cmax = np.where(cols)[0][[0, -1]]
    
    rmin = max(0, rmin - padding)
    rmax = min(h - 1, rmax + padding)
    cmin = max(0, cmin - padding)
    cmax = min(w - 1, cmax + padding)
    
    return arr[rmin:rmax+1, cmin:cmax+1]

# Process lock_icon
input_path = "/home/ubuntu/icons/before_after/lock_icon.png"
output_path = "/home/ubuntu/icon_kit/lock_icon/reference.png"

img = Image.open(input_path).convert("RGBA")
arr = np.array(img)
print(f"Original: {arr.shape[1]}x{arr.shape[0]}")

# Step 1: Remove background
arr = remove_background(arr, tolerance=30)
print("  Background removed")

# Step 2: Remove platform
arr = remove_platform(arr)

# Step 3: Auto-crop
arr = auto_crop(arr)
print(f"  Final size: {arr.shape[1]}x{arr.shape[0]}")

result = Image.fromarray(arr)
result.save(output_path)
print(f"  Saved: {output_path}")
