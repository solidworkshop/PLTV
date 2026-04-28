#!/usr/bin/env python3
"""
Diagram 2: Subway/Metro Map
5 "lines" (phases) with 37 "stations" (steps), showing the journey as a transit system.
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle
import numpy as np

phases = [
    {"num": 1, "name": "Eligibility & Pre-screening", "color": "#4A90D9", "steps": 7,
     "labels": ["Vertical\nRestriction", "Interest\nExpression", "Eligibility\nDashboard", "Volume\nVerify", 
                "CAPI\nCapability", "pLTV Model\nValidation", "Task\nGeneration"],
     "blocking": [False, True, True, True, True, True, False]},
    {"num": 2, "name": "Integration & Technical Setup", "color": "#E8A838", "steps": 7,
     "labels": ["Guide\nDistribution", "Budget\nCalculation", "CAPI\nSetup", "AppendValue\nImpl.",
                "Event ID\nConsistency", "External ID\nSetup", "Dataset ID\nConfig"],
     "blocking": [False, False, True, True, True, True, True]},
    {"num": 3, "name": "Data Validation & Health Checks", "color": "#2ECC71", "steps": 9,
     "labels": ["Status\nUpdate", "Volume\nValidation", "Attribution\nCheck", "Match Rate\nAssessment",
                "EMQ Score\nVerify", "Currency\nCoverage", "Delay\nAnalysis", "Distribution\nReview", "Training\nHealth"],
     "blocking": [False, False, True, True, True, True, True, True, True]},
    {"num": 4, "name": "Campaign Setup & Testing", "color": "#E67E22", "steps": 7,
     "labels": ["Advertiser\nAllowlist", "Budget\nPlanning", "BAU Campaign\nCreate", "Test Campaign\nCreate",
                "A/B Split\nTest", "Config\nVerify", "Campaign\nLaunch"],
     "blocking": [True, True, True, False, True, True, True]},
    {"num": 5, "name": "Performance Monitoring", "color": "#9B59B6", "steps": 7,
     "labels": ["Reporting\nSetup", "Attribution\nWindow", "Performance\nBaseline", "Weekly\nReview",
                "Scaling\nDecision", "Budget\nOptimize", "Portfolio\nBalance"],
     "blocking": [False, False, True, False, False, False, False]},
]

fig, ax = plt.subplots(figsize=(32, 20))
ax.set_xlim(-2, 32)
ax.set_ylim(-2, 20)
ax.set_aspect('equal')
ax.axis('off')
fig.patch.set_facecolor('#F8F9FA')

# Title
ax.text(15, 19, "pLTV Onboarding Transit Map", fontsize=30, fontweight='bold',
        ha='center', va='center', color='#1a1a2e', fontfamily='sans-serif')
ax.text(15, 18.2, "37 stations  |  5 lines  |  80-day journey", fontsize=14,
        ha='center', va='center', color='#777', fontfamily='sans-serif')

# Layout: each phase is a horizontal line at different y levels
# Max steps = 9 (Phase 3), so we space across x=1 to x=28
max_x = 28
start_x = 2.5

row_spacing = 3.2
start_y = 15.5

for pi, phase in enumerate(phases):
    y = start_y - pi * row_spacing
    n = phase["steps"]
    color = phase["color"]
    
    # Calculate x positions - spread evenly
    spacing = (max_x - start_x) / (n - 1) if n > 1 else 0
    xs = [start_x + i * spacing for i in range(n)]
    
    # Draw the line (thick colored line)
    ax.plot([xs[0] - 0.8, xs[-1] + 0.8], [y, y], color=color, linewidth=6, solid_capstyle='round', alpha=0.3, zorder=1)
    ax.plot([xs[0] - 0.8, xs[-1] + 0.8], [y, y], color=color, linewidth=3, solid_capstyle='round', alpha=0.7, zorder=2)
    
    # Phase label (left side, like a metro line name)
    line_badge = FancyBboxPatch((-1.8, y - 0.4), 2.0, 0.8,
                                boxstyle="round,pad=0.15", facecolor=color,
                                edgecolor='none', zorder=5)
    ax.add_patch(line_badge)
    ax.text(-0.8, y, f"L{phase['num']}", fontsize=12, fontweight='bold',
            ha='center', va='center', color='white', zorder=6, fontfamily='sans-serif')
    
    # Phase name below the badge
    ax.text(-0.8, y - 0.85, phase["name"], fontsize=6.5, ha='center', va='top',
            color=color, fontweight='bold', fontfamily='sans-serif')
    
    # Draw stations
    for si in range(n):
        x = xs[si]
        is_blocking = phase["blocking"][si]
        
        # Station marker
        if is_blocking:
            # Blocking = filled circle (mandatory stop)
            station = Circle((x, y), 0.35, facecolor='white', edgecolor=color,
                           linewidth=3, zorder=5)
            ax.add_patch(station)
            inner = Circle((x, y), 0.18, facecolor=color, edgecolor='none', zorder=6)
            ax.add_patch(inner)
        else:
            # Async = open circle (express/optional)
            station = Circle((x, y), 0.35, facecolor='white', edgecolor=color,
                           linewidth=3, zorder=5)
            ax.add_patch(station)
        
        # Step ID
        step_id = f"{phase['num']}.{si+1}"
        
        # Labels alternate above/below
        if pi % 2 == 0:
            label_y = y + 0.7
            id_y = y + 1.3
        else:
            label_y = y - 0.7
            id_y = y - 1.3
        
        ax.text(x, label_y, phase["labels"][si], fontsize=5.5, ha='center', va='center',
                color='#333', fontfamily='sans-serif')
        ax.text(x, id_y, step_id, fontsize=6, ha='center', va='center',
                color=color, fontweight='bold', fontfamily='sans-serif', alpha=0.7)
    
    # Transfer connections to next phase
    if pi < len(phases) - 1:
        # Draw a dashed transfer line from last station to first of next phase
        last_x = xs[-1]
        next_y = y - row_spacing
        next_phase = phases[pi + 1]
        next_n = next_phase["steps"]
        next_spacing = (max_x - start_x) / (next_n - 1) if next_n > 1 else 0
        first_next_x = start_x
        
        # Transfer indicator
        ax.plot([last_x, last_x, first_next_x, first_next_x],
                [y - 0.4, (y + next_y) / 2, (y + next_y) / 2, next_y + 0.4],
                color='#BBB', linewidth=1.5, linestyle=':', zorder=1)

# Highlight Phase 3
phase3_y = start_y - 2 * row_spacing
highlight = FancyBboxPatch((-2, phase3_y - 1.6), 33.5, 3.2,
                           boxstyle="round,pad=0.2", facecolor='#2ECC71', alpha=0.05,
                           edgecolor='#2ECC71', linewidth=3, linestyle='-')
ax.add_patch(highlight)
ax.text(30.5, phase3_y + 1.0, "SIGNALS", fontsize=8, fontweight='bold',
        ha='center', va='center', color='#2ECC71', fontfamily='sans-serif')
ax.text(30.5, phase3_y + 0.5, "TEAM", fontsize=8, fontweight='bold',
        ha='center', va='center', color='#2ECC71', fontfamily='sans-serif')
ax.text(30.5, phase3_y + 0.0, "FOCUS", fontsize=8, fontweight='bold',
        ha='center', va='center', color='#2ECC71', fontfamily='sans-serif')

# Legend
legend_x = 2.5
legend_y = -0.5
# Blocking
station = Circle((legend_x, legend_y), 0.25, facecolor='white', edgecolor='#666', linewidth=2, zorder=5)
ax.add_patch(station)
inner = Circle((legend_x, legend_y), 0.12, facecolor='#666', edgecolor='none', zorder=6)
ax.add_patch(inner)
ax.text(legend_x + 0.5, legend_y, "= Blocking (must complete)", fontsize=8, ha='left', va='center', color='#555', fontfamily='sans-serif')

# Async
station2 = Circle((legend_x + 8, legend_y), 0.25, facecolor='white', edgecolor='#666', linewidth=2, zorder=5)
ax.add_patch(station2)
ax.text(legend_x + 8.5, legend_y, "= Async (parallel)", fontsize=8, ha='left', va='center', color='#555', fontfamily='sans-serif')

# Total steps
ax.text(legend_x + 16, legend_y, "Total: 7 + 7 + 9 + 7 + 7 = 37 steps across 80 days",
        fontsize=9, ha='left', va='center', color='#888', fontfamily='sans-serif', fontstyle='italic')

plt.tight_layout()
fig.savefig('/home/ubuntu/diagram_2_subway.png', dpi=150, bbox_inches='tight', facecolor='#F8F9FA')
plt.close()
print("Saved diagram_2_subway.png")
