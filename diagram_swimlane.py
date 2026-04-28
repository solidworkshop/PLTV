#!/usr/bin/env python3
"""
Diagram 4: Swim Lane Flow Diagram
5 horizontal phase lanes with steps flowing left to right, showing handoffs between owners.
Emphasizes the number of different people/teams involved and the handoff complexity.
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
import numpy as np

# Owner categories
OWNERS = {
    "Sales": "#3498DB",
    "BE": "#E74C3C", 
    "Advertiser": "#2ECC71",
    "MLE": "#9B59B6",
    "System": "#95A5A6",
    "Product": "#E67E22",
}

phases = [
    {"num": 1, "name": "Phase 1: Eligibility Assessment & Pre-screening", "color": "#4A90D9",
     "steps": [
        {"id": "1.1", "name": "Vertical\nRestriction", "owners": ["Sales"], "blocking": False},
        {"id": "1.2", "name": "Interest\nExpression", "owners": ["Sales"], "blocking": True},
        {"id": "1.3", "name": "Eligibility\nDashboard", "owners": ["Sales", "BE"], "blocking": True},
        {"id": "1.4", "name": "Volume\nVerification", "owners": ["Sales", "BE"], "blocking": True},
        {"id": "1.5", "name": "CAPI\nCapability", "owners": ["Sales", "BE"], "blocking": True},
        {"id": "1.6", "name": "pLTV Model\nValidation", "owners": ["Sales", "Advertiser"], "blocking": True},
        {"id": "1.7", "name": "Task\nGeneration", "owners": ["System"], "blocking": False},
     ]},
    {"num": 2, "name": "Phase 2: Integration & Technical Setup", "color": "#E8A838",
     "steps": [
        {"id": "2.1", "name": "Guide\nDistribution", "owners": ["Sales"], "blocking": False},
        {"id": "2.2", "name": "Budget\nCalculation", "owners": ["Sales"], "blocking": False},
        {"id": "2.3", "name": "CAPI\nSetup", "owners": ["Advertiser", "BE"], "blocking": True},
        {"id": "2.4", "name": "AppendValue\nImpl.", "owners": ["Advertiser"], "blocking": True},
        {"id": "2.5", "name": "Event ID\nConsistency", "owners": ["Advertiser"], "blocking": True},
        {"id": "2.6", "name": "External ID\nSetup", "owners": ["Advertiser"], "blocking": True},
        {"id": "2.7", "name": "Dataset ID\nConfig", "owners": ["Advertiser", "BE"], "blocking": True},
     ]},
    {"num": 3, "name": "Phase 3: Data Validation & Health Checks  (Signals Team Focus)", "color": "#2ECC71",
     "steps": [
        {"id": "3.1", "name": "Status\nUpdate", "owners": ["Advertiser", "BE"], "blocking": False},
        {"id": "3.2", "name": "Volume\nValidation", "owners": ["Advertiser"], "blocking": False},
        {"id": "3.3", "name": "Attribution\nCheck", "owners": ["BE"], "blocking": True},
        {"id": "3.4", "name": "Match Rate", "owners": ["BE"], "blocking": True},
        {"id": "3.5", "name": "EMQ Score", "owners": ["BE"], "blocking": True},
        {"id": "3.6", "name": "Currency\nCoverage", "owners": ["BE"], "blocking": True},
        {"id": "3.7", "name": "Delay\nAnalysis", "owners": ["BE"], "blocking": True},
        {"id": "3.8", "name": "Distribution\nReview", "owners": ["MLE"], "blocking": True},
        {"id": "3.9", "name": "Training\nHealth", "owners": ["MLE"], "blocking": True},
     ]},
    {"num": 4, "name": "Phase 4: Campaign Setup & Testing", "color": "#E67E22",
     "steps": [
        {"id": "4.1", "name": "Advertiser\nAllowlist", "owners": ["BE", "Product"], "blocking": True},
        {"id": "4.2", "name": "Budget\nPlanning", "owners": ["Advertiser", "Sales"], "blocking": True},
        {"id": "4.3", "name": "BAU Campaign", "owners": ["Advertiser"], "blocking": True},
        {"id": "4.4", "name": "Test Campaign", "owners": ["Advertiser"], "blocking": False},
        {"id": "4.5", "name": "A/B Split\nTest", "owners": ["Advertiser"], "blocking": True},
        {"id": "4.6", "name": "Config\nVerify", "owners": ["BE", "Sales"], "blocking": True},
        {"id": "4.7", "name": "Campaign\nLaunch", "owners": ["Advertiser"], "blocking": True},
     ]},
    {"num": 5, "name": "Phase 5: Performance Monitoring & Optimization", "color": "#9B59B6",
     "steps": [
        {"id": "5.1", "name": "Reporting\nSetup", "owners": ["Advertiser"], "blocking": False},
        {"id": "5.2", "name": "Attribution\nWindow", "owners": ["Advertiser"], "blocking": False},
        {"id": "5.3", "name": "Performance\nBaseline", "owners": ["Sales", "Advertiser"], "blocking": True},
        {"id": "5.4", "name": "Weekly\nReview", "owners": ["Advertiser", "Sales"], "blocking": False},
        {"id": "5.5", "name": "Scaling\nDecision", "owners": ["Advertiser", "Sales"], "blocking": False},
        {"id": "5.6", "name": "Budget\nOptimize", "owners": ["Advertiser"], "blocking": False},
        {"id": "5.7", "name": "Portfolio\nBalance", "owners": ["Advertiser", "Sales"], "blocking": False},
     ]},
]

fig, ax = plt.subplots(figsize=(34, 22))
fig.patch.set_facecolor('#FAFBFC')

# Title
ax.text(17, 21.5, "pLTV Onboarding: Handoff Complexity", fontsize=28, fontweight='bold',
        ha='center', va='center', color='#1a1a2e', fontfamily='sans-serif')
ax.text(17, 20.7, "37 steps  |  6 teams  |  80 days  |  Constant context-switching between owners",
        fontsize=13, ha='center', va='center', color='#777', fontfamily='sans-serif')

# Layout
phase_height = 3.5
start_y = 18.5
node_w = 2.2
node_h = 1.4

for pi, phase in enumerate(phases):
    y_top = start_y - pi * phase_height
    y_center = y_top - phase_height / 2 + 0.5
    color = phase["color"]
    n = len(phase["steps"])
    
    # Phase background
    bg_alpha = 0.08 if phase["num"] != 3 else 0.12
    edge_lw = 3 if phase["num"] == 3 else 0.5
    edge_c = color if phase["num"] == 3 else '#E0E0E0'
    bg = FancyBboxPatch((0, y_top - phase_height + 0.3), 34, phase_height - 0.4,
                        boxstyle="round,pad=0.2", facecolor=color, alpha=bg_alpha,
                        edgecolor=edge_c, linewidth=edge_lw)
    ax.add_patch(bg)
    
    # Phase label
    ax.text(0.5, y_top - 0.15, phase["name"], fontsize=11, fontweight='bold',
            ha='left', va='center', color=color, fontfamily='sans-serif')
    
    # Steps
    max_steps = 9
    spacing = 30.0 / max_steps
    start_x = 2.0
    
    for si, step in enumerate(phase["steps"]):
        x = start_x + si * spacing
        y = y_center
        
        # Node box
        border_w = 2.5 if step["blocking"] else 1.5
        border_style = '-' if step["blocking"] else '--'
        node = FancyBboxPatch((x, y - node_h/2), node_w, node_h,
                              boxstyle="round,pad=0.1", facecolor='white',
                              edgecolor=color, linewidth=border_w,
                              linestyle=border_style, zorder=5)
        ax.add_patch(node)
        
        # Step ID
        ax.text(x + node_w/2, y + node_h/2 - 0.2, step["id"], fontsize=7,
                ha='center', va='center', color=color, fontweight='bold',
                zorder=6, fontfamily='sans-serif')
        
        # Step name
        ax.text(x + node_w/2, y - 0.05, step["name"], fontsize=6.5,
                ha='center', va='center', color='#333', zorder=6, fontfamily='sans-serif')
        
        # Owner dots at bottom of card
        owner_y = y - node_h/2 + 0.2
        total_owners = len(step["owners"])
        dot_spacing = 0.4
        dot_start_x = x + node_w/2 - (total_owners - 1) * dot_spacing / 2
        for oi, owner in enumerate(step["owners"]):
            dot_x = dot_start_x + oi * dot_spacing
            dot = Circle((dot_x, owner_y), 0.1, facecolor=OWNERS[owner],
                        edgecolor='white', linewidth=0.5, zorder=7)
            ax.add_patch(dot)
        
        # Arrow to next step
        if si < n - 1:
            ax.annotate('', xy=(x + node_w + spacing - node_w - 0.1, y),
                       xytext=(x + node_w + 0.1, y),
                       arrowprops=dict(arrowstyle='->', color=color, lw=1.2, alpha=0.4),
                       zorder=3)

# Owner legend at bottom
legend_y = -0.5
legend_x = 2.0
ax.text(legend_x - 1, legend_y, "Teams:", fontsize=10, fontweight='bold',
        ha='left', va='center', color='#333', fontfamily='sans-serif')
for i, (owner, color) in enumerate(OWNERS.items()):
    x = legend_x + i * 4.5 + 2
    dot = Circle((x, legend_y), 0.18, facecolor=color, edgecolor='white', linewidth=1, zorder=5)
    ax.add_patch(dot)
    ax.text(x + 0.4, legend_y, owner, fontsize=9, ha='left', va='center',
            color='#444', fontfamily='sans-serif')

# Blocking legend
ax.text(legend_x - 1, legend_y - 0.8, "Solid border = Blocking  |  Dashed border = Async",
        fontsize=9, ha='left', va='center', color='#888', fontfamily='sans-serif')

ax.set_xlim(-1, 35)
ax.set_ylim(-2, 22.5)
ax.set_aspect('equal')
ax.axis('off')

plt.tight_layout()
fig.savefig('/home/ubuntu/diagram_4_swimlane.png', dpi=150, bbox_inches='tight', facecolor='#FAFBFC')
plt.close()
print("Saved diagram_4_swimlane.png")
