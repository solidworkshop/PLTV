#!/usr/bin/env python3
"""
Generate the pLTV Implementation Journey Map diagram with all 37 steps across 5 phases.
Phase 3 is highlighted. Uses matplotlib for high-quality rendering.
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Rectangle
import matplotlib.patheffects as path_effects
import numpy as np

# ============================================================
# DATA
# ============================================================

phases = [
    {
        "num": 1,
        "title": "Eligibility Assessment & Pre-screening",
        "color": "#4A90D9",  # Blue
        "bg": "#F0F6FF",
        "highlight": False,
        "steps": [
            {"id": "1.1", "title": "Vertical Restriction\nCheck", "status": "async", "details": "Manual verification\nagainst exclusion list", "owner": "BPM", "duration": "1 min"},
            {"id": "1.2", "title": "Initial Interest\nExpression", "status": "blocking", "details": "Butterfly\nScreening Form", "owner": "Sales · CSM · BPM", "duration": "15-30 min"},
            {"id": "1.3", "title": "Eligibility\nDashboard Check", "status": "blocking", "details": "pLTV Health\nDashboard", "owner": "Sales · BE", "duration": "10 min"},
            {"id": "1.4", "title": "Volume\nVerification", "status": "blocking", "details": "pLTV Health Dashboard\n(Pixel ID + Ad Acct ID)", "owner": "Sales · BE", "duration": "1 min"},
            {"id": "1.5", "title": "CAPI Capability\nAssessment", "status": "blocking", "details": "Events Manager\nreview", "owner": "Sales · BE", "duration": "30 min"},
            {"id": "1.6", "title": "pLTV Model\nValidation", "status": "blocking", "details": "Client interview/\nstakeholder review", "owner": "Sales · Advertiser", "duration": "1-2 days"},
            {"id": "1.7", "title": "Task Generation\n& Assignment", "status": "async", "details": "Butterfly system\nautomation", "owner": "System · Sales", "duration": "Immediate"},
        ],
        "requirements": [
            "Existing valid CAPI integration",
            "Trusted pLTV model for budget decisions",
            "Minimum 3 unique, positive pLTV values",
            ">100 acquisition events/week (7CT)",
            "Exclusions: H&E, US FinServ, Sensitive Data",
        ]
    },
    {
        "num": 2,
        "title": "Integration & Technical Setup",
        "color": "#E8A838",  # Orange/amber
        "bg": "#FFF8EE",
        "highlight": False,
        "steps": [
            {"id": "2.1", "title": "Integration Guide\nDistribution", "status": "async", "details": "Sales pLTV Guide +\nAdvertiser Guide", "owner": "Sales · SE", "duration": "1 hour"},
            {"id": "2.2", "title": "Budget Requirements\nCalculation", "status": "blocking", "details": "CPA analysis + budget\nformula application", "owner": "Sales", "duration": "2-4 hours"},
            {"id": "2.3", "title": "CAPI Integration\nSetup", "status": "blocking", "details": "Events Manager +\nConversions API setup", "owner": "Advertiser · BE", "duration": "3-5 days"},
            {"id": "2.4", "title": "AppendValue Event\nImplementation", "status": "blocking", "details": "CAPI payload config\nw/ required params", "owner": "Advertiser · Devs", "duration": "5-10 days"},
            {"id": "2.5", "title": "Event ID/Order ID\nConsistency Setup", "status": "blocking", "details": "Cross-event identifier\nimplementation", "owner": "Advertiser · Devs", "duration": "2-5 days"},
            {"id": "2.6", "title": "External ID\nImplementation", "status": "async", "details": "Advanced matching\nparameter setup", "owner": "Advertiser · Devs", "duration": "1-2 days"},
            {"id": "2.7", "title": "Same Dataset ID\nConfiguration", "status": "blocking", "details": "Events Manager dataset\nalignment verification", "owner": "Advertiser · BE", "duration": "1 day"},
        ],
        "requirements": [
            "AppendValue: predicted_ltv, currency, original_event_data",
            "Timing: AppendValue within 7 days of acquisition",
            "ID consistency: Event/Order ID must match",
            "EMQ: >6.5-7.7 for acquisition events",
        ]
    },
    {
        "num": 3,
        "title": "Data Validation & Health Checks",
        "color": "#2ECC71",  # Green - highlighted
        "bg": "#EAFAF1",
        "highlight": True,
        "subtitle": "Signals team focus area",
        "steps": [
            {"id": "3.1", "title": "Integration\nStatus Update", "status": "async", "details": "Communication between\nMeta and advertiser", "owner": "Advertiser · BE", "duration": "Ongoing"},
            {"id": "3.2", "title": "Raw Volume\nValidation", "status": "blocking", "details": "Validation\nDashboard", "owner": "Advertiser", "duration": "Days-weeks"},
            {"id": "3.3", "title": "Attribution\nVolume Check", "status": "blocking", "details": "Validation Dashboard\n(>100 events/week)", "owner": "BE", "duration": "2-3 days"},
            {"id": "3.4", "title": "Match Rate\nAssessment", "status": "blocking", "details": "Validation Dashboard\n(>90% match rate)", "owner": "BE", "duration": "1 min"},
            {"id": "3.5", "title": "EMQ Score\nVerification", "status": "blocking", "details": "Events Manager +\nEvent Quality tab", "owner": "BE", "duration": "1 min"},
            {"id": "3.6", "title": "Currency\nCoverage Check", "status": "blocking", "details": "Validation Dashboard\n(100% coverage)", "owner": "BE", "duration": "1 min"},
            {"id": "3.7", "title": "Delay\nAnalysis", "status": "blocking", "details": "Validation Dashboard\n(P95 <7 days)", "owner": "BE", "duration": "1 min"},
            {"id": "3.8", "title": "Data Distribution\nReview", "status": "blocking", "details": "ML analysis +\ndistribution comparison", "owner": "MLE", "duration": "2-3 days"},
            {"id": "3.9", "title": "Training Data\nHealth Check", "status": "blocking", "details": "Final Training Data\nHealth Dashboard", "owner": "MLE", "duration": "1-2 days"},
        ],
        "requirements": [
            ">100 attributed acquisition events/week (7CT)",
            ">100 raw AppendValue events/week",
            "Valid currency code (100% coverage)",
            ">0 positive, non-zero pLTV values",
            ">80% Event/Order ID match rate",
            "<7 day delay for 95% of events (P95)",
            ">100 attributed predicted LTV events",
        ]
    },
    {
        "num": 4,
        "title": "Campaign Setup & Testing",
        "color": "#E67E22",  # Orange
        "bg": "#FEF5E7",
        "highlight": False,
        "steps": [
            {"id": "4.1", "title": "Advertiser\nAllowlisting", "status": "blocking", "details": "Task notification to\nBE/Product team", "owner": "BE · Product", "duration": "1-2 days"},
            {"id": "4.2", "title": "Budget Allocation\nPlanning", "status": "blocking", "details": "Budget consultation\nusing CPA formulas", "owner": "Advertiser · Sales", "duration": "1 day"},
            {"id": "4.3", "title": "BAU Campaign\nCreation", "status": "blocking", "details": "Ads Manager +\nCampaign setup", "owner": "Advertiser", "duration": "2-4 hours"},
            {"id": "4.4", "title": "Test Campaign\nCreation", "status": "async", "details": "Ads Manager + Campaign\nsetup w/ pLTV opt.", "owner": "Advertiser", "duration": "2-4 hours"},
            {"id": "4.5", "title": "A/B Split\nTest Setup", "status": "blocking", "details": "Ads Manager +\nA/B Test tool", "owner": "Advertiser", "duration": "1 hour"},
            {"id": "4.6", "title": "Campaign Config\nVerification", "status": "blocking", "details": "Campaign\nsettings audit", "owner": "BE · Sales", "duration": "2-4 hours"},
            {"id": "4.7", "title": "Campaign\nLaunch", "status": "blocking", "details": "Ads Manager\ncampaign activation", "owner": "Advertiser", "duration": "15 min"},
        ],
        "requirements": [
            "Naming: 'pLTV test BAU/TEST (name)'",
            "Goal: BAU=Max conversions; TEST=Max value",
            "Budget: CPA<$100=$30k; CPA>$100=CPAx100x2wk",
            "Attribution: 1-day or 7-day click",
            "Duration: Minimum 21 days",
            "Web campaigns only; A/B split test only",
        ]
    },
    {
        "num": 5,
        "title": "Performance Monitoring & Optimization",
        "color": "#9B59B6",  # Purple
        "bg": "#F5EEF8",
        "highlight": False,
        "steps": [
            {"id": "5.1", "title": "Reporting\nColumn Setup", "status": "async", "details": "Ads Manager: Customize\nColumns + pLTV & ROAS", "owner": "Advertiser", "duration": "30 min"},
            {"id": "5.2", "title": "Attribution Window\nAdjustment", "status": "blocking", "details": "Ads Manager +\nAttribution Settings", "owner": "Advertiser", "duration": "15 min"},
            {"id": "5.3", "title": "Performance Baseline\nEstablishment", "status": "blocking", "details": "Data collection for\nmeaningful metrics", "owner": "Sales · Advertiser", "duration": "7-14 days"},
            {"id": "5.4", "title": "Weekly Performance\nReview", "status": "async", "details": "Ads Manager\nreporting analysis", "owner": "Advertiser · Sales", "duration": "1-2 hrs/wk"},
            {"id": "5.5", "title": "Scaling Decision\nFramework", "status": "async", "details": "Performance assessment\nagainst ROAS goals", "owner": "Advertiser · Sales", "duration": "2-4 hours"},
            {"id": "5.6", "title": "Budget\nOptimization", "status": "async", "details": "20% weekly increments\nif targets met", "owner": "Advertiser", "duration": "30 min/wk"},
            {"id": "5.7", "title": "Campaign Portfolio\nBalancing", "status": "async", "details": "Multi-campaign\noptimization strategy", "owner": "Advertiser · Sales", "duration": "4-6 hours"},
        ],
        "requirements": [
            "Learning Period: 2-3 weeks for model",
            "Reporting Delay: attr window + AV delay",
            "Scaling: Start select campaigns, >3 weeks",
            "Budget Growth: Max 50% above min, then 20%/wk",
            "Success: ROAS improvement vs. BAU",
        ]
    },
]

# ============================================================
# LAYOUT CONSTANTS
# ============================================================

# Figure dimensions
FIG_WIDTH = 48  # inches
PHASE_HEIGHT = 3.8  # height per phase row
PHASE_GAP = 0.6
TOP_MARGIN = 0.5
BOTTOM_MARGIN = 0.5

total_height = TOP_MARGIN + len(phases) * PHASE_HEIGHT + (len(phases) - 1) * PHASE_GAP + BOTTOM_MARGIN

# Card dimensions
CARD_W = 3.2
CARD_H = 2.8
CARD_GAP = 0.25
REQ_W = 8.0  # requirements box width

# Colors
STATUS_COLORS = {
    "blocking": "#E74C3C",
    "async": "#2ECC71",
}

# ============================================================
# DRAWING
# ============================================================

fig, ax = plt.subplots(1, 1, figsize=(FIG_WIDTH, total_height))
ax.set_xlim(0, FIG_WIDTH)
ax.set_ylim(0, total_height)
ax.set_aspect('equal')
ax.axis('off')
fig.patch.set_facecolor('white')

def draw_rounded_rect(ax, x, y, w, h, color, radius=0.15, alpha=1.0, edgecolor=None, linewidth=1):
    """Draw a rounded rectangle."""
    fancy = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad={radius}",
        facecolor=color,
        edgecolor=edgecolor or color,
        linewidth=linewidth,
        alpha=alpha,
        zorder=2
    )
    ax.add_patch(fancy)
    return fancy

def draw_status_badge(ax, x, y, status):
    """Draw a small status badge."""
    color = STATUS_COLORS.get(status, "#999")
    label = "Blocking" if status == "blocking" else "Async"
    badge_w = 0.95
    badge_h = 0.22
    draw_rounded_rect(ax, x, y, badge_w, badge_h, color, radius=0.08)
    ax.text(x + badge_w/2, y + badge_h/2, label,
            fontsize=5.5, fontweight='bold', color='white',
            ha='center', va='center', zorder=3,
            fontfamily='sans-serif')

def draw_phase_header(ax, x, y, phase):
    """Draw the phase header pill."""
    color = phase["color"]
    # Phase number pill
    pill_w = 1.2
    pill_h = 0.35
    draw_rounded_rect(ax, x, y, pill_w, pill_h, color, radius=0.12)
    ax.text(x + pill_w/2, y + pill_h/2, f"Phase {phase['num']}",
            fontsize=8, fontweight='bold', color='white',
            ha='center', va='center', zorder=3,
            fontfamily='sans-serif')
    
    # Phase title
    title_x = x + pill_w + 0.3
    ax.text(title_x, y + pill_h/2, phase["title"],
            fontsize=14, fontweight='bold', color='#2C3E50',
            ha='left', va='center', zorder=3,
            fontfamily='sans-serif')
    
    # Subtitle if exists
    if "subtitle" in phase:
        ax.text(title_x, y + pill_h/2 - 0.35, f"({phase['subtitle']})",
                fontsize=9, fontstyle='italic', color=color,
                ha='left', va='center', zorder=3,
                fontfamily='sans-serif')

def draw_step_card(ax, x, y, step, phase_color, is_highlighted=False):
    """Draw a single step card."""
    # Card background
    bg_color = 'white'
    edge_color = '#E0E0E0'
    lw = 1.0
    if is_highlighted:
        edge_color = phase_color
        lw = 2.0
    
    draw_rounded_rect(ax, x, y, CARD_W, CARD_H, bg_color, radius=0.12,
                      edgecolor=edge_color, linewidth=lw)
    
    # Step ID and status badge
    ax.text(x + 0.15, y + CARD_H - 0.25, step["id"],
            fontsize=8, fontweight='bold', color='#2C3E50',
            ha='left', va='center', zorder=3,
            fontfamily='sans-serif')
    
    draw_status_badge(ax, x + 0.55, y + CARD_H - 0.36, step["status"])
    
    # Second status badge if needed (some have both)
    # Title
    ax.text(x + 0.15, y + CARD_H - 0.7, step["title"],
            fontsize=8, fontweight='bold', color='#1A1A1A',
            ha='left', va='top', zorder=3,
            fontfamily='sans-serif', linespacing=1.2)
    
    # Details (lighter)
    detail_y = y + CARD_H - 1.35
    ax.text(x + 0.15, detail_y, step["details"],
            fontsize=6.5, color='#666666',
            ha='left', va='top', zorder=3,
            fontfamily='sans-serif', linespacing=1.2)
    
    # Owner
    owner_y = y + 0.55
    ax.text(x + 0.15, owner_y, step["owner"],
            fontsize=6, color='#888888',
            ha='left', va='center', zorder=3,
            fontfamily='sans-serif')
    
    # Duration
    dur_y = y + 0.22
    ax.text(x + 0.15, dur_y, step["duration"],
            fontsize=6, color='#999999',
            ha='left', va='center', zorder=3,
            fontfamily='sans-serif', fontstyle='italic')

def draw_requirements_box(ax, x, y, reqs, phase_color, is_highlighted=False):
    """Draw the key requirements box."""
    req_h = CARD_H
    bg_color = 'white'
    edge_color = '#E0E0E0'
    lw = 1.0
    if is_highlighted:
        edge_color = phase_color
        lw = 2.0
        bg_color = '#FAFFFE'
    
    draw_rounded_rect(ax, x, y, REQ_W, req_h, bg_color, radius=0.12,
                      edgecolor=edge_color, linewidth=lw)
    
    # Header
    ax.text(x + 0.2, y + req_h - 0.3, "Key Requirements",
            fontsize=9, fontweight='bold', color=phase_color,
            ha='left', va='center', zorder=3,
            fontfamily='sans-serif')
    
    # Bullet points
    for j, req in enumerate(reqs):
        req_text_y = y + req_h - 0.65 - j * 0.3
        if req_text_y < y + 0.1:
            break
        ax.text(x + 0.3, req_text_y, f"•  {req}",
                fontsize=6.5, color='#444444',
                ha='left', va='center', zorder=3,
                fontfamily='sans-serif')


# ============================================================
# MAIN DRAWING LOOP
# ============================================================

for pi, phase in enumerate(phases):
    # Y position (top to bottom)
    phase_y = total_height - TOP_MARGIN - (pi + 1) * PHASE_HEIGHT - pi * PHASE_GAP
    
    # Phase background
    bg_alpha = 0.5 if not phase["highlight"] else 0.8
    phase_bg_w = FIG_WIDTH - 0.4
    phase_bg_h = PHASE_HEIGHT - 0.1
    
    if phase["highlight"]:
        # Highlighted phase gets a stronger border and background
        draw_rounded_rect(ax, 0.2, phase_y, phase_bg_w, phase_bg_h,
                         phase["bg"], radius=0.2, alpha=0.9,
                         edgecolor=phase["color"], linewidth=3)
    else:
        draw_rounded_rect(ax, 0.2, phase_y, phase_bg_w, phase_bg_h,
                         phase["bg"], radius=0.2, alpha=0.4,
                         edgecolor='#E8E8E8', linewidth=1)
    
    # Phase header
    header_y = phase_y + phase_bg_h - 0.55
    draw_phase_header(ax, 0.5, header_y, phase)
    
    # Step cards
    cards_y = phase_y + 0.25
    n_steps = len(phase["steps"])
    
    # Calculate starting x to fit all cards + requirements box
    total_cards_w = n_steps * CARD_W + (n_steps - 1) * CARD_GAP
    total_w = total_cards_w + CARD_GAP * 2 + REQ_W
    start_x = 0.5
    
    for si, step in enumerate(phase["steps"]):
        card_x = start_x + si * (CARD_W + CARD_GAP)
        draw_step_card(ax, card_x, cards_y, step, phase["color"],
                      is_highlighted=phase["highlight"])
    
    # Requirements box
    req_x = start_x + n_steps * (CARD_W + CARD_GAP) + CARD_GAP
    draw_requirements_box(ax, req_x, cards_y, phase["requirements"],
                         phase["color"], is_highlighted=phase["highlight"])

# ============================================================
# SAVE
# ============================================================

plt.tight_layout(pad=0.2)
output_path = "/home/ubuntu/journey_map_full.png"
fig.savefig(output_path, dpi=200, bbox_inches='tight',
            facecolor='white', edgecolor='none')
plt.close()
print(f"Saved to {output_path}")

# Also save a version without title for the doc
print("Done!")
