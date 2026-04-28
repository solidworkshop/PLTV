import vtracer
import os
import glob

# Source and output directories
src_dir = "/home/ubuntu/upload"
out_dir = "/home/ubuntu/svg_traced"
os.makedirs(out_dir, exist_ok=True)

# The 11 unique PNGs to trace
files = [
    "before_after.png",
    "architecture.png",
    "lifecycle.png",
    "diagnostics.png",
    "pipeline.png",
    "journey_map.png",
    "problem_statements.png",
    "eligibility_entry_points.png",
    "roas_entry_point.png",
    "diagnostic_card_infographic.png",
    "send_to_developer.png",
]

for f in files:
    src = os.path.join(src_dir, f)
    out = os.path.join(out_dir, f.replace(".png", ".svg"))
    
    if not os.path.exists(src):
        print(f"SKIP (not found): {f}")
        continue
    
    print(f"Tracing: {f} ...", end=" ", flush=True)
    
    vtracer.convert_image_to_svg_py(
        image_path=src,
        out_path=out,
        colormode="color",        # Full color tracing
        hierarchical="stacked",   # Stacked layers for editability
        mode="spline",            # Smooth spline curves
        filter_speckle=4,         # Remove tiny noise speckles
        color_precision=6,        # Higher color precision (more distinct colors)
        layer_difference=16,      # Finer color layer separation
        corner_threshold=60,      # Corner detection threshold
        length_threshold=4.0,     # Minimum path length
        max_iterations=10,        # More iterations for accuracy
        splice_threshold=45,      # Splice angle threshold
        path_precision=3,         # Decimal precision for paths
    )
    
    size_kb = os.path.getsize(out) / 1024
    print(f"Done ({size_kb:.0f} KB)")

print("\n=== All traces complete ===")
print(f"Output directory: {out_dir}")
for f in sorted(os.listdir(out_dir)):
    size = os.path.getsize(os.path.join(out_dir, f)) / 1024
    print(f"  {f}: {size:.0f} KB")
