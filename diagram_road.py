#!/usr/bin/env python3
"""
Diagram 1: Winding Road Map
A serpentine path with 37 waypoints color-coded by phase.
Shows the long, winding nature of the 80-day journey.
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
import numpy as np
from matplotlib.path import Path
import matplotlib.patheffects as pe

# Phase data
phases = [
    {"num": 1, "name": "Eligibility Assessment\n& Pre-screening", "color": "#4A90D9", "steps": 7,
     "labels": ["Vertical\nRestriction", "Interest\nExpression", "Eligibility\nDashboard", "Volume\nVerification", 
                "CAPI\nCapability", "pLTV Model\nValidation", "Task\nGeneration"]},
    {"num": 2, "name": "Integration &\nTechnical Setup", "color": "#E8A838", "steps": 7,
     "labels": ["Guide\nDistribution", "Budget\nCalculation", "CAPI\nSetup", "AppendValue\nImplementation",
                "Event ID\nConsistency", "External ID\nSetup", "Dataset ID\nConfig"]},
    {"num": 3, "name": "Data Validation\n& Health Checks", "color": "#2ECC71", "steps": 9,
     "labels": ["Status\nUpdate", "Volume\nValidation", "Attribution\nCheck", "Match Rate\nAssessment",
                "EMQ Score\nVerification", "Currency\nCoverage", "Delay\nAnalysis", "Distribution\nReview", "Training\nHealth Check"]},
    {"num": 4, "name": "Campaign Setup\n& Testing", "color": "#E67E22", "steps": 7,
     "labels": ["Advertiser\nAllowlisting", "Budget\nPlanning", "BAU Campaign\nCreation", "Test Campaign\nCreation",
                "A/B Split\nTest Setup", "Config\nVerification", "Campaign\nLaunch"]},
    {"num": 5, "name": "Performance Monitoring\n& Optimization", "color": "#9B59B6", "steps": 7,
     "labels": ["Reporting\nSetup", "Attribution\nWindow", "Performance\nBaseline", "Weekly\nReview",
                "Scaling\nDecision", "Budget\nOptimization", "Portfolio\nBalancing"]},
]

total_steps = sum(p["steps"] for p in phases)

fig, ax = plt.subplots(figsize=(28, 18))
ax.set_xlim(-1, 29)
ax.set_ylim(-1, 19)
ax.set_aspect('equal')
ax.axis('off')
fig.patch.set_facecolor('#FAFBFC')

# Title
ax.text(14, 17.8, "pLTV Implementation Journey", fontsize=28, fontweight='bold',
        ha='center', va='center', color='#1a1a2e', fontfamily='sans-serif')
ax.text(14, 17.1, "37 steps  ·  5 phases  ·  80 days average", fontsize=14,
        ha='center', va='center', color='#666', fontfamily='sans-serif')

# Create a serpentine path - 5 rows (one per phase), alternating direction
row_height = 2.8
start_y = 14.5
road_width = 0.6

for pi, phase in enumerate(phases):
    y_center = start_y - pi * row_height
    n = phase["steps"]
    color = phase["color"]
    
    # Determine direction (alternate)
    left_to_right = (pi % 2 == 0)
    
    if left_to_right:
        x_start = 3.0
        x_end = 26.0
    else:
        x_start = 26.0
        x_end = 3.0
    
    # Draw road/path background
    road_x = min(x_start, x_end) - 0.5
    road_w = abs(x_end - x_start) + 1.0
    road = FancyBboxPatch((road_x, y_center - 0.8), road_w, 1.6,
                          boxstyle="round,pad=0.3", facecolor=color, alpha=0.08,
                          edgecolor=color, linewidth=1.5, linestyle='--')
    ax.add_patch(road)
    
    # Phase label on the left side
    label_x = 0.5
    ax.text(label_x, y_center + 0.3, f"Phase {phase['num']}", fontsize=10, fontweight='bold',
            ha='center', va='center', color='white', fontfamily='sans-serif',
            bbox=dict(boxstyle='round,pad=0.3', facecolor=color, edgecolor='none', alpha=0.9))
    ax.text(label_x, y_center - 0.35, phase["name"], fontsize=7, ha='center', va='center',
            color=color, fontfamily='sans-serif', fontweight='bold')
    
    # Place step nodes along the path
    step_positions = np.linspace(x_start, x_end, n)
    
    for si in range(n):
        x = step_positions[si]
        
        # Node circle
        circle = Circle((x, y_center), 0.45, facecolor='white', edgecolor=color,
                        linewidth=2.5, zorder=5)
        ax.add_patch(circle)
        
        # Step number
        global_step = sum(p["steps"] for p in phases[:pi]) + si + 1
        step_id = f"{phase['num']}.{si+1}"
        ax.text(x, y_center + 0.05, step_id, fontsize=7, fontweight='bold',
                ha='center', va='center', color=color, zorder=6, fontfamily='sans-serif')
        
        # Step label below/above alternating
        label_offset = -1.0 if (pi % 2 == 0) else 1.0
        if pi == 2:  # Phase 3 highlighted
            label_offset = -1.0
        ax.text(x, y_center + label_offset, phase["labels"][si], fontsize=5.5,
                ha='center', va='center', color='#444', fontfamily='sans-serif')
        
        # Connection line between nodes
        if si < n - 1:
            next_x = step_positions[si + 1]
            ax.annotate('', xy=(next_x - 0.5, y_center), xytext=(x + 0.5, y_center),
                       arrowprops=dict(arrowstyle='->', color=color, lw=1.5, alpha=0.4))
    
    # Draw curved connector to next phase
    if pi < len(phases) - 1:
        end_x = x_end
        next_start = x_start  # will be opposite direction
        mid_y = y_center - row_height / 2
        
        # Curved arrow going down
        ax.annotate('', xy=(end_x, y_center - row_height + 0.8),
                   xytext=(end_x, y_center - 0.8),
                   arrowprops=dict(arrowstyle='->', color='#999', lw=2,
                                  connectionstyle='arc3,rad=0.3'))

# Highlight Phase 3
phase3_y = start_y - 2 * row_height
highlight = FancyBboxPatch((2.2, phase3_y - 1.3), 25.0, 2.6,
                           boxstyle="round,pad=0.2", facecolor='#2ECC71', alpha=0.06,
                           edgecolor='#2ECC71', linewidth=3)
ax.add_patch(highlight)
ax.text(27.5, phase3_y, "SIGNALS\nTEAM\nFOCUS", fontsize=8, fontweight='bold',
        ha='center', va='center', color='#2ECC71', fontfamily='sans-serif', alpha=0.8)

# Legend
legend_y = 0.5
legend_x = 3.0
for pi, phase in enumerate(phases):
    x = legend_x + pi * 5.0
    circle = Circle((x, legend_y), 0.25, facecolor=phase["color"], edgecolor='none', alpha=0.8)
    ax.add_patch(circle)
    ax.text(x + 0.5, legend_y, f"Phase {phase['num']}: {phase['steps']} steps",
            fontsize=8, ha='left', va='center', color='#444', fontfamily='sans-serif')

# Day markers
ax.text(3.0, 16.2, "Day 1", fontsize=9, ha='center', color='#999', fontfamily='sans-serif', fontstyle='italic')
ax.text(26.0, start_y - 4 * row_height - 1.5, "Day 80", fontsize=9, ha='center', color='#999', fontfamily='sans-serif', fontstyle='italic')

plt.tight_layout()
fig.savefig('/home/ubuntu/diagram_1_road.png', dpi=150, bbox_inches='tight', facecolor='#FAFBFC')
plt.close()
print("Saved diagram_1_road.png")
