#!/usr/bin/env python3
"""
Diagram 3: Gantt-style Timeline
Horizontal bars across an 80-day timeline showing overlap, dependencies, and blocking gates.
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Rectangle
import numpy as np

# Approximate day ranges for each step (estimated from durations)
steps = [
    # Phase 1: Eligibility (Days 1-5)
    {"id": "1.1", "name": "Vertical Restriction Check", "phase": 1, "start": 0, "dur": 0.1, "blocking": False},
    {"id": "1.2", "name": "Interest Expression", "phase": 1, "start": 0, "dur": 0.5, "blocking": True},
    {"id": "1.3", "name": "Eligibility Dashboard", "phase": 1, "start": 0.5, "dur": 0.2, "blocking": True},
    {"id": "1.4", "name": "Volume Verification", "phase": 1, "start": 0.7, "dur": 0.1, "blocking": True},
    {"id": "1.5", "name": "CAPI Capability Assessment", "phase": 1, "start": 0.8, "dur": 0.5, "blocking": True},
    {"id": "1.6", "name": "pLTV Model Validation", "phase": 1, "start": 1.5, "dur": 2, "blocking": True},
    {"id": "1.7", "name": "Task Generation", "phase": 1, "start": 3.5, "dur": 0.1, "blocking": False},
    # Phase 2: Integration (Days 5-25)
    {"id": "2.1", "name": "Guide Distribution", "phase": 2, "start": 4, "dur": 0.1, "blocking": False},
    {"id": "2.2", "name": "Budget Calculation", "phase": 2, "start": 4, "dur": 0.5, "blocking": False},
    {"id": "2.3", "name": "CAPI Integration Setup", "phase": 2, "start": 5, "dur": 5, "blocking": True},
    {"id": "2.4", "name": "AppendValue Implementation", "phase": 2, "start": 10, "dur": 10, "blocking": True},
    {"id": "2.5", "name": "Event ID Consistency", "phase": 2, "start": 15, "dur": 5, "blocking": True},
    {"id": "2.6", "name": "External ID (Optional)", "phase": 2, "start": 18, "dur": 2, "blocking": True},
    {"id": "2.7", "name": "Dataset ID Config", "phase": 2, "start": 22, "dur": 1, "blocking": True},
    # Phase 3: Validation (Days 25-50)
    {"id": "3.1", "name": "Integration Status Update", "phase": 3, "start": 24, "dur": 20, "blocking": False},
    {"id": "3.2", "name": "Raw Volume Validation", "phase": 3, "start": 24, "dur": 14, "blocking": False},
    {"id": "3.3", "name": "Attribution Volume Check", "phase": 3, "start": 30, "dur": 3, "blocking": True},
    {"id": "3.4", "name": "Match Rate Assessment", "phase": 3, "start": 33, "dur": 0.5, "blocking": True},
    {"id": "3.5", "name": "EMQ Score Verification", "phase": 3, "start": 33.5, "dur": 0.5, "blocking": True},
    {"id": "3.6", "name": "Currency Coverage Check", "phase": 3, "start": 34, "dur": 0.5, "blocking": True},
    {"id": "3.7", "name": "Delay Analysis", "phase": 3, "start": 34.5, "dur": 0.5, "blocking": True},
    {"id": "3.8", "name": "Data Distribution Review", "phase": 3, "start": 36, "dur": 3, "blocking": True},
    {"id": "3.9", "name": "Training Data Health", "phase": 3, "start": 39, "dur": 2, "blocking": True},
    # Phase 4: Campaign (Days 50-65)
    {"id": "4.1", "name": "Advertiser Allowlisting", "phase": 4, "start": 42, "dur": 2, "blocking": True},
    {"id": "4.2", "name": "Budget Allocation Planning", "phase": 4, "start": 44, "dur": 1, "blocking": True},
    {"id": "4.3", "name": "BAU Campaign Creation", "phase": 4, "start": 45, "dur": 0.5, "blocking": True},
    {"id": "4.4", "name": "Test Campaign Creation", "phase": 4, "start": 45, "dur": 0.5, "blocking": False},
    {"id": "4.5", "name": "A/B Split Test Setup", "phase": 4, "start": 45.5, "dur": 0.2, "blocking": True},
    {"id": "4.6", "name": "Campaign Config Verify", "phase": 4, "start": 46, "dur": 0.5, "blocking": True},
    {"id": "4.7", "name": "Campaign Launch", "phase": 4, "start": 47, "dur": 0.1, "blocking": True},
    # Phase 5: Monitoring (Days 50-80)
    {"id": "5.1", "name": "Reporting Column Setup", "phase": 5, "start": 47, "dur": 0.5, "blocking": False},
    {"id": "5.2", "name": "Attribution Window Adj.", "phase": 5, "start": 47.5, "dur": 0.3, "blocking": False},
    {"id": "5.3", "name": "Performance Baseline", "phase": 5, "start": 48, "dur": 14, "blocking": True},
    {"id": "5.4", "name": "Weekly Performance Review", "phase": 5, "start": 55, "dur": 20, "blocking": False},
    {"id": "5.5", "name": "Scaling Decision", "phase": 5, "start": 62, "dur": 3, "blocking": False},
    {"id": "5.6", "name": "Budget Optimization", "phase": 5, "start": 65, "dur": 10, "blocking": False},
    {"id": "5.7", "name": "Portfolio Balancing", "phase": 5, "start": 70, "dur": 10, "blocking": False},
]

phase_colors = {1: "#4A90D9", 2: "#E8A838", 3: "#2ECC71", 4: "#E67E22", 5: "#9B59B6"}
phase_names = {1: "Eligibility Assessment", 2: "Integration & Technical Setup", 
               3: "Data Validation & Health Checks", 4: "Campaign Setup & Testing",
               5: "Performance Monitoring"}

n_steps = len(steps)
fig, ax = plt.subplots(figsize=(30, 22))

# Layout
bar_height = 0.45
bar_gap = 0.08
y_positions = list(range(n_steps - 1, -1, -1))  # top to bottom

# Background
fig.patch.set_facecolor('#FAFBFC')

# Title
ax.text(40, n_steps + 2.5, "pLTV Implementation Timeline", fontsize=28, fontweight='bold',
        ha='center', va='center', color='#1a1a2e', fontfamily='sans-serif')
ax.text(40, n_steps + 1.5, "37 steps across 80 days  |  Blocking dependencies shown in bold",
        fontsize=13, ha='center', va='center', color='#777', fontfamily='sans-serif')

# Draw phase backgrounds
phase_ranges = {}
for s in steps:
    p = s["phase"]
    idx = steps.index(s)
    y = y_positions[idx]
    if p not in phase_ranges:
        phase_ranges[p] = {"min_y": y, "max_y": y}
    phase_ranges[p]["min_y"] = min(phase_ranges[p]["min_y"], y)
    phase_ranges[p]["max_y"] = max(phase_ranges[p]["max_y"], y)

for p, r in phase_ranges.items():
    color = phase_colors[p]
    bg = FancyBboxPatch((-1, r["min_y"] - 0.4), 82, r["max_y"] - r["min_y"] + 0.8,
                        boxstyle="round,pad=0.2", facecolor=color, alpha=0.03,
                        edgecolor=color if p == 3 else '#E0E0E0',
                        linewidth=3 if p == 3 else 0.5)
    ax.add_patch(bg)

# Draw grid lines (every 10 days)
for day in range(0, 81, 10):
    ax.axvline(x=day, color='#E0E0E0', linewidth=0.5, zorder=0)
    ax.text(day, n_steps + 0.5, f"Day {day}", fontsize=8, ha='center', va='center',
            color='#999', fontfamily='sans-serif')

# Draw bars
for i, step in enumerate(steps):
    y = y_positions[i]
    color = phase_colors[step["phase"]]
    
    # Minimum visible width
    width = max(step["dur"], 0.5)
    
    # Bar
    alpha = 0.9 if step["blocking"] else 0.5
    bar = FancyBboxPatch((step["start"], y - bar_height/2), width, bar_height,
                         boxstyle="round,pad=0.05", facecolor=color, alpha=alpha,
                         edgecolor=color, linewidth=1.5 if step["blocking"] else 0.5,
                         zorder=3)
    ax.add_patch(bar)
    
    # Blocking indicator
    if step["blocking"]:
        ax.plot(step["start"] + width + 0.3, y, 's', color='#E74C3C', markersize=4, zorder=4)
    
    # Label on the left
    ax.text(-1.5, y, f'{step["id"]}  {step["name"]}', fontsize=7, ha='right', va='center',
            color='#333', fontfamily='sans-serif',
            fontweight='bold' if step["blocking"] else 'normal')

# Phase labels on far left
for p, r in phase_ranges.items():
    mid_y = (r["min_y"] + r["max_y"]) / 2
    color = phase_colors[p]
    badge = FancyBboxPatch((-15, mid_y - 0.5), 3.5, 1.0,
                           boxstyle="round,pad=0.15", facecolor=color,
                           edgecolor='none', zorder=5)
    ax.add_patch(badge)
    ax.text(-13.25, mid_y, f"Phase {p}", fontsize=9, fontweight='bold',
            ha='center', va='center', color='white', zorder=6, fontfamily='sans-serif')

# Phase 3 highlight label
ax.text(82, (phase_ranges[3]["min_y"] + phase_ranges[3]["max_y"]) / 2,
        "SIGNALS\nTEAM\nFOCUS", fontsize=9, fontweight='bold',
        ha='center', va='center', color='#2ECC71', fontfamily='sans-serif')

# Legend
ax.text(0, -2, "Blocking step", fontsize=9, ha='left', va='center', color='#333',
        fontweight='bold', fontfamily='sans-serif')
ax.plot(-0.5, -2, 's', color='#E74C3C', markersize=6)
ax.text(15, -2, "Async step (can run in parallel)", fontsize=9, ha='left', va='center',
        color='#888', fontfamily='sans-serif')

ax.set_xlim(-16, 84)
ax.set_ylim(-3, n_steps + 4)
ax.axis('off')

plt.tight_layout()
fig.savefig('/home/ubuntu/diagram_3_gantt.png', dpi=150, bbox_inches='tight', facecolor='#FAFBFC')
plt.close()
print("Saved diagram_3_gantt.png")
