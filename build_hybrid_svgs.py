"""
Build hybrid SVGs: embedded isometric icon PNGs + editable text + vector layout.
Icons are base64-encoded so SVGs are self-contained.
"""
import os, base64
from pathlib import Path

ICON_DIR = "/home/ubuntu/icons"
OUT_DIR = "/home/ubuntu/svg_hybrid"
os.makedirs(OUT_DIR, exist_ok=True)

def b64img(subdir, name):
    """Return base64 data URI for an icon PNG."""
    path = f"{ICON_DIR}/{subdir}/{name}.png"
    if not os.path.exists(path):
        print(f"  WARNING: missing {path}")
        return ""
    with open(path, "rb") as f:
        data = base64.b64encode(f.read()).decode()
    return f"data:image/png;base64,{data}"

def save_svg(name, content):
    path = f"{OUT_DIR}/{name}.svg"
    with open(path, "w") as f:
        f.write(content)
    size = os.path.getsize(path) / 1024
    print(f"  Saved: {path} ({size:.0f} KB)")

# ============================================================
# Common SVG header/defs
# ============================================================
DEFS = """  <defs>
    <filter id="shadow" x="-4%" y="-4%" width="108%" height="108%">
      <feDropShadow dx="1" dy="2" stdDeviation="3" flood-opacity="0.10"/>
    </filter>
    <linearGradient id="blueGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#B8CEE6"/>
      <stop offset="100%" stop-color="#8BADD4"/>
    </linearGradient>
    <linearGradient id="coralGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#E8826A"/>
      <stop offset="100%" stop-color="#D4654E"/>
    </linearGradient>
    <linearGradient id="greenGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#6FA87A"/>
      <stop offset="100%" stop-color="#5A8E64"/>
    </linearGradient>
    <marker id="arr" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#888"/>
    </marker>
    <marker id="arrCoral" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#D4654E"/>
    </marker>
  </defs>"""

BG = '#EEEDF2'  # Matching original background

# ============================================================
# 1. BEFORE_AFTER
# ============================================================
def build_before_after():
    print("Building before_after.svg...")
    d = "before_after"
    before_icons = ["lock_icon","hourglass_icon","cloud_person_icon","paper_icon","chain_icon","question_person_icon"]
    before_labels = ["No self-serve\neligibility","80-day integration\ntime","No progress\nvisibility","Generic\ndiagnostics","Informal developer\nhandoffs","Manual BE support\nrequired"]
    after_icons = ["gate_icon","slider_icon","path_pins_icon","checklist_cards_icon","envelope_check_icon","rocket_icon"]
    after_labels = ["Automated eligibility\nfrom 3 entry points","Real-time lifecycle\ntracking","Step-by-step progress\nvisibility","12+ actionable\ndiagnostic cards","Structured Send\nto Developer","Fully self-serve\nonboarding"]

    items = []
    # Before items: 2 cols x 3 rows
    positions_b = [(90,120),(310,120),(90,290),(310,290),(90,460),(310,460)]
    for i,(x,y) in enumerate(positions_b):
        icon = b64img(d, before_icons[i])
        lines = before_labels[i].split("\n")
        label_svg = "".join(f'<text x="{x+75}" y="{y+145+j*14}" text-anchor="middle" font-size="11" fill="#333">{l}</text>' for j,l in enumerate(lines))
        items.append(f'''  <g filter="url(#shadow)">
    <rect x="{x}" y="{y}" width="150" height="130" rx="12" fill="url(#coralGrad)" opacity="0.15"/>
    <rect x="{x}" y="{y}" width="150" height="130" rx="12" fill="none" stroke="#D4654E" stroke-width="1.5" opacity="0.4"/>
    <image href="{icon}" x="{x+25}" y="{y+5}" width="100" height="100"/>
    {label_svg}
  </g>''')

    # After items
    positions_a = [(750,120),(970,120),(750,290),(970,290),(750,460),(970,460)]
    for i,(x,y) in enumerate(positions_a):
        icon = b64img(d, after_icons[i])
        lines = after_labels[i].split("\n")
        label_svg = "".join(f'<text x="{x+75}" y="{y+145+j*14}" text-anchor="middle" font-size="11" fill="#333">{l}</text>' for j,l in enumerate(lines))
        items.append(f'''  <g filter="url(#shadow)">
    <rect x="{x}" y="{y}" width="150" height="130" rx="12" fill="url(#greenGrad)" opacity="0.15"/>
    <rect x="{x}" y="{y}" width="150" height="130" rx="12" fill="none" stroke="#5A8E64" stroke-width="1.5" opacity="0.4"/>
    <image href="{icon}" x="{x+25}" y="{y+5}" width="100" height="100"/>
    {label_svg}
  </g>''')

    # Curved arrows from before to after
    arrows = []
    for i in range(6):
        bx = positions_b[i][0]+150
        by = positions_b[i][1]+65
        ax = positions_a[i][0]
        ay = positions_a[i][1]+65
        mx = (bx+ax)/2
        arrows.append(f'  <path d="M {bx} {by} C {mx} {by}, {mx} {ay}, {ax} {ay}" stroke="#BBB" stroke-width="1.2" fill="none" marker-end="url(#arr)" opacity="0.5"/>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 680" font-family="Inter, Helvetica, Arial, sans-serif">
{DEFS}
  <rect width="1200" height="680" rx="12" fill="{BG}"/>
  <text x="600" y="48" text-anchor="middle" font-size="26" font-weight="700" fill="#1E2432">The Transformation</text>
  <text x="260" y="95" text-anchor="middle" font-size="16" font-weight="600" fill="#C0564A">Before</text>
  <text x="935" y="95" text-anchor="middle" font-size="16" font-weight="600" fill="#5A8E64">After</text>
  <!-- Center arrow -->
  <line x1="500" y1="350" x2="700" y2="350" stroke="#999" stroke-width="2" stroke-dasharray="8,4"/>
  <polygon points="700,345 715,350 700,355" fill="#999"/>
  <rect x="540" y="335" width="120" height="28" rx="14" fill="#E8E9ED"/>
  <text x="600" y="354" text-anchor="middle" font-size="11" font-weight="600" fill="#555">Transformation</text>
{"".join(items)}
{"".join(arrows)}
</svg>'''
    save_svg("before_after", svg)


# ============================================================
# 2. ARCHITECTURE
# ============================================================
def build_architecture():
    print("Building architecture.svg...")
    d = "architecture"
    nodes = [
        ("shopping_cart", "User Purchase", 30),
        ("servers_globe", "Conversions API\n(CAPI)", 185),
        ("satellite_dish", "Acquisition Event", 340),
        ("calculator_abacus", "pLTV Calculation", 495),
        ("robotic_arm", "AppendValue", 650),
        ("stopwatch_gears", "Processing Pipeline", 830),
        ("road_intersection", "A2A Attribution", 985),
    ]
    items = []
    for i,(icon_name, label, x) in enumerate(nodes):
        icon = b64img(d, icon_name)
        is_coral = icon_name == "robotic_arm"
        fill = "url(#coralGrad)" if is_coral else "url(#blueGrad)"
        w = 140 if is_coral else 130
        lines = label.split("\n")
        label_svg = "".join(f'<text x="{x+w//2}" y="{265+j*14}" text-anchor="middle" font-size="10" font-weight="600" fill="#fff">{l}</text>' for j,l in enumerate(lines))
        items.append(f'''  <g filter="url(#shadow)">
    <rect x="{x}" y="{180}" width="{w}" height="110" rx="12" fill="{fill}"/>
    <image href="{icon}" x="{x+w//2-45}" y="{185}" width="90" height="65"/>
    {label_svg}
  </g>''')
        # Arrow to next
        if i < len(nodes)-1:
            nx = nodes[i+1][2]
            items.append(f'  <line x1="{x+w}" y1="235" x2="{nx}" y2="235" stroke="#8AA8CC" stroke-width="1.5" marker-end="url(#arr)"/>')

    # Branch: A2A → ML Training (upper right)
    ml_icon = b64img(d, "brain_digital")
    target_icon = b64img(d, "target_arrow")
    chart_icon = b64img(d, "bar_chart_3d")
    items.append(f'''  <line x1="1115" y1="200" x2="1160" y2="130" stroke="#8AA8CC" stroke-width="1.5" marker-end="url(#arr)"/>
  <g filter="url(#shadow)">
    <rect x="1160" y="80" width="130" height="100" rx="12" fill="url(#blueGrad)"/>
    <image href="{ml_icon}" x="1185" y="82" width="80" height="60"/>
    <text x="1225" y="160" text-anchor="middle" font-size="10" font-weight="600" fill="#fff">ML Training</text>
  </g>
  <line x1="1115" y1="270" x2="1160" y2="330" stroke="#8AA8CC" stroke-width="1.5" marker-end="url(#arr)"/>
  <g filter="url(#shadow)">
    <rect x="1160" y="310" width="130" height="100" rx="12" fill="url(#blueGrad)"/>
    <image href="{target_icon}" x="1185" y="312" width="80" height="60"/>
    <text x="1225" y="390" text-anchor="middle" font-size="10" font-weight="600" fill="#fff">Ad Optimization</text>
  </g>
  <line x1="1225" y1="410" x2="1225" y2="440" stroke="#8AA8CC" stroke-width="1.5" marker-end="url(#arr)"/>
  <g filter="url(#shadow)">
    <rect x="1160" y="445" width="130" height="100" rx="12" fill="url(#blueGrad)"/>
    <image href="{chart_icon}" x="1185" y="447" width="80" height="60"/>
    <text x="1225" y="525" text-anchor="middle" font-size="10" font-weight="600" fill="#fff">Reporting</text>
  </g>''')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1320 570" font-family="Inter, Helvetica, Arial, sans-serif">
{DEFS}
  <rect width="1320" height="570" rx="12" fill="{BG}"/>
  <text x="660" y="45" text-anchor="middle" font-size="26" font-weight="700" fill="#1E2432">AppendValue System Architecture</text>
{"".join(items)}
</svg>'''
    save_svg("architecture", svg)


# ============================================================
# 3. LIFECYCLE
# ============================================================
def build_lifecycle():
    print("Building lifecycle.svg...")
    d = "lifecycle"
    
    # Row 1: 3 entry points
    entry = [
        ("monitor_charts", "Dataset Overview", 250),
        ("bar_chart_3d", "ROAS Tab", 470),
        ("megaphone", "L2 Ad Creation", 690),
    ]
    # Row 3: 5 integration steps
    steps = [
        ("satellite_dish_lc", "Acquisition\nEvents", 60),
        ("robotic_arm_lc", "AppendValue\nEvents", 270),
        ("clipboard_magnifier", "Data Quality\nValidation", 480),
        ("puzzle_pieces", "Match Rate\nCheck", 690),
        ("stopwatch_gears_lc", "Delay\nCompliance", 900),
    ]

    items = []
    # Entry points
    for icon_name, label, x in entry:
        icon = b64img(d, icon_name)
        items.append(f'''  <g filter="url(#shadow)">
    <rect x="{x}" y="75" width="155" height="95" rx="10" fill="url(#blueGrad)"/>
    <image href="{icon}" x="{x+30}" y="77" width="95" height="65"/>
    <text x="{x+77}" y="155" text-anchor="middle" font-size="10" font-weight="600" fill="#fff">{label}</text>
  </g>''')

    # Arrows from entry to eligibility
    items.append('  <line x1="327" y1="170" x2="547" y2="210" stroke="#888" stroke-width="1.2" marker-end="url(#arr)"/>')
    items.append('  <line x1="547" y1="170" x2="547" y2="210" stroke="#888" stroke-width="1.2" marker-end="url(#arr)"/>')
    items.append('  <line x1="767" y1="170" x2="547" y2="210" stroke="#888" stroke-width="1.2" marker-end="url(#arr)"/>')

    # Eligibility Check
    beacon = b64img(d, "beacon_light")
    items.append(f'''  <g filter="url(#shadow)">
    <rect x="470" y="215" width="155" height="95" rx="10" fill="url(#coralGrad)"/>
    <image href="{beacon}" x="500" y="217" width="95" height="65"/>
    <text x="547" y="295" text-anchor="middle" font-size="10" font-weight="600" fill="#fff">Eligibility Check</text>
  </g>''')

    # Not Eligible
    xmark = b64img(d, "x_mark")
    items.append(f'''  <line x1="470" y1="262" x2="380" y2="262" stroke="#888" stroke-width="1.2" marker-end="url(#arr)"/>
  <g filter="url(#shadow)">
    <rect x="230" y="230" width="145" height="70" rx="10" fill="url(#coralGrad)"/>
    <image href="{xmark}" x="240" y="232" width="55" height="50"/>
    <text x="302" y="275" text-anchor="middle" font-size="10" font-weight="600" fill="#fff">Not Eligible</text>
  </g>''')

    # Arrow down to integration row
    items.append('  <path d="M 520 310 L 520 350 L 137 350 L 137 370" stroke="#888" stroke-width="1.2" fill="none" marker-end="url(#arr)"/>')

    # Integration steps
    for icon_name, label, x in steps:
        icon = b64img(d, icon_name)
        lines = label.split("\n")
        label_svg = "".join(f'<text x="{x+77}" y="{465+j*13}" text-anchor="middle" font-size="9" font-weight="600" fill="#fff">{l}</text>' for j,l in enumerate(lines))
        items.append(f'''  <g filter="url(#shadow)">
    <rect x="{x}" y="375" width="155" height="105" rx="10" fill="url(#blueGrad)"/>
    <image href="{icon}" x="{x+30}" y="377" width="95" height="65"/>
    {label_svg}
  </g>''')

    # Arrows between steps
    for i in range(4):
        x1 = steps[i][2]+155
        x2 = steps[i+1][2]
        items.append(f'  <line x1="{x1}" y1="427" x2="{x2}" y2="427" stroke="#888" stroke-width="1.2" marker-end="url(#arr)"/>')

    # Diagnostics
    wrench = b64img(d, "wrench_gear")
    items.append(f'''  <g filter="url(#shadow)">
    <rect x="1100" y="375" width="145" height="105" rx="10" fill="url(#coralGrad)"/>
    <image href="{wrench}" x="1125" y="377" width="95" height="65"/>
    <text x="1172" y="465" text-anchor="middle" font-size="10" font-weight="600" fill="#fff">Diagnostics</text>
  </g>''')
    # Dashed arrows from diagnostics
    items.append('  <line x1="1100" y1="410" x2="425" y2="410" stroke="#D4654E" stroke-width="1" stroke-dasharray="6,3" marker-end="url(#arrCoral)"/>')
    items.append('  <line x1="1100" y1="430" x2="635" y2="430" stroke="#D4654E" stroke-width="1" stroke-dasharray="6,3"/>')
    items.append('  <line x1="1100" y1="450" x2="845" y2="450" stroke="#D4654E" stroke-width="1" stroke-dasharray="6,3" marker-end="url(#arrCoral)"/>')

    # Integration Complete
    trophy = b64img(d, "trophy")
    items.append(f'''  <line x1="977" y1="480" x2="977" y2="520" stroke="#888" stroke-width="1.2" marker-end="url(#arr)"/>
  <g filter="url(#shadow)">
    <rect x="900" y="525" width="155" height="105" rx="10" fill="url(#greenGrad)"/>
    <image href="{trophy}" x="930" y="527" width="95" height="65"/>
    <text x="977" y="615" text-anchor="middle" font-size="10" font-weight="600" fill="#fff">Integration Complete</text>
  </g>''')

    # Campaign Ready
    rocket = b64img(d, "rocket_lc")
    items.append(f'''  <line x1="977" y1="630" x2="977" y2="660" stroke="#888" stroke-width="1.2" marker-end="url(#arr)"/>
  <g filter="url(#shadow)">
    <rect x="900" y="665" width="155" height="105" rx="10" fill="url(#coralGrad)"/>
    <image href="{rocket}" x="930" y="667" width="95" height="65"/>
    <text x="977" y="755" text-anchor="middle" font-size="10" font-weight="600" fill="#fff">Campaign Ready</text>
  </g>''')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 790" font-family="Inter, Helvetica, Arial, sans-serif">
{DEFS}
  <rect width="1280" height="790" rx="12" fill="{BG}"/>
  <text x="640" y="48" text-anchor="middle" font-size="26" font-weight="700" fill="#1E2432">pLTV Onboarding Lifecycle</text>
{"".join(items)}
</svg>'''
    save_svg("lifecycle", svg)


# ============================================================
# 4. DIAGNOSTICS
# ============================================================
def build_diagnostics():
    print("Building diagnostics.svg...")
    d = "diagnostics"
    step_icons = ["satellite_dish_dg","clipboard_magnifier_dg","puzzle_pieces_dg"]
    step_labels = ["Step 1:\nAcquisition Event IDs","Step 2:\nData Quality","Step 3:\nEvent Matching"]
    issue_icons = [
        ["key_arrow","folder_dup","id_card"],
        ["server_cross","question_mark","warning_triangle","minus_circle"],
        ["clock_icon","down_arrow_doc","folder_missing","gear_id"],
    ]
    issue_labels = [
        ["Low join key coverage","Duplicate Event IDs","Placeholder IDs"],
        ["Invalid pLTV value","Missing currency","Incorrect formats","Negative values"],
        ["Low lookback rate","Dropped events","Missing data","Mismatched IDs"],
    ]

    items = []
    y_starts = [90, 300, 530]
    
    for si in range(3):
        sy = y_starts[si]
        icon = b64img(d, step_icons[si])
        lines = step_labels[si].split("\n")
        label_svg = "".join(f'<text x="90" y="{sy+130+j*15}" text-anchor="middle" font-size="10" font-weight="700" fill="#333">{l}</text>' for j,l in enumerate(lines))
        items.append(f'''  <g filter="url(#shadow)">
    <rect x="20" y="{sy}" width="140" height="110" rx="10" fill="url(#blueGrad)"/>
    <image href="{icon}" x="30" y="{sy+5}" width="120" height="85"/>
    <text x="90" y="{sy+105}" text-anchor="middle" font-size="9" font-weight="600" fill="#fff">Step {si+1}</text>
  </g>
  {label_svg}''')

        # Issues for this step
        n_issues = len(issue_icons[si])
        for ii in range(n_issues):
            iy = sy + ii * 48
            iicon = b64img(d, issue_icons[si][ii])
            items.append(f'''  <line x1="160" y1="{sy+55}" x2="210" y2="{iy+20}" stroke="#AAA" stroke-width="1" marker-end="url(#arr)"/>
  <g filter="url(#shadow)">
    <rect x="215" y="{iy}" width="200" height="40" rx="6" fill="#D6E2F0"/>
    <image href="{iicon}" x="220" y="{iy+3}" width="34" height="34"/>
    <text x="262" y="{iy+25}" font-size="10" fill="#333">{issue_labels[si][ii]}</text>
  </g>''')
            # Arrow from issue to diagnostic card
            items.append(f'  <line x1="415" y1="{iy+20}" x2="620" y2="380" stroke="#CCC" stroke-width="0.8" marker-end="url(#arr)" opacity="0.5"/>')

    # Diagnostic Card
    wrench = b64img(d, "wrench_gear_dg")
    items.append(f'''  <g filter="url(#shadow)">
    <rect x="625" y="290" width="220" height="180" rx="14" fill="url(#coralGrad)"/>
    <image href="{wrench}" x="660" y="300" width="150" height="110"/>
    <text x="735" y="435" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">Diagnostic Card</text>
    <text x="735" y="453" text-anchor="middle" font-size="9" fill="#FFE0D6">Issue + Fix steps + Sample data</text>
  </g>''')

    # Arrow to Send to Developer
    envelope = b64img(d, "envelope_airplane")
    items.append(f'''  <line x1="845" y1="380" x2="890" y2="380" stroke="#888" stroke-width="2" marker-end="url(#arr)"/>
  <g filter="url(#shadow)">
    <rect x="895" y="320" width="180" height="120" rx="14" fill="url(#coralGrad)"/>
    <image href="{envelope}" x="925" y="325" width="120" height="70"/>
    <text x="985" y="415" text-anchor="middle" font-size="12" font-weight="600" fill="#fff">Send to Developer</text>
  </g>''')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1100 770" font-family="Inter, Helvetica, Arial, sans-serif">
{DEFS}
  <rect width="1100" height="770" rx="12" fill="{BG}"/>
  <text x="550" y="48" text-anchor="middle" font-size="26" font-weight="700" fill="#1E2432">Diagnostic Mapping Framework</text>
{"".join(items)}
</svg>'''
    save_svg("diagnostics", svg)


# ============================================================
# 5. PIPELINE
# ============================================================
def build_pipeline():
    print("Building pipeline.svg...")
    d = "pipeline"
    stages = [
        ("funnel_bits","Ingestion","Event reception,\nFormat validation,\nDeduplication","#C2D6EE","#A8C2DE"),
        ("checklist_magnifier","Validation","Key verification,\nValue range checks,\nCurrency validation","#A3BFE0","#88ABCF"),
        ("ruby_gem_tag","Enrichment","pLTV score append,\nSegment tagging,\nConfidence scoring","#E8826A","#D4654E"),
        ("chain_links","Matching","Session ID matching,\nCross-device linking,\nAttribution window","#7BA1CC","#6090BB"),
        ("pipe_arrows","Distribution","ML model training,\nAd delivery optimization,\nReporting pipelines","#5A82A8","#476D91"),
    ]
    items = []
    for i,(icon_name,title,desc,c1,c2) in enumerate(stages):
        x = 40 + i*240
        icon = b64img(d, icon_name)
        items.append(f'''  <g filter="url(#shadow)">
    <rect x="{x}" y="90" width="210" height="140" rx="12" fill="{c1}"/>
    <image href="{icon}" x="{x+40}" y="92" width="130" height="95"/>
    <text x="{x+105}" y="205" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">{title}</text>
  </g>''')
        # Description box
        lines = desc.split("\n")
        desc_svg = "".join(f'<text x="{x+20}" y="{275+j*16}" font-size="10" fill="#555">{l}</text>' for j,l in enumerate(lines))
        items.append(f'''  <rect x="{x}" y="245" width="210" height="75" rx="8" fill="#fff" stroke="#DDD" stroke-width="1"/>
  <text x="{x+20}" y="262" font-size="18" font-weight="700" fill="#333">{i+1}</text>
  {desc_svg}''')
        # Arrow
        if i < 4:
            items.append(f'  <line x1="{x+210}" y1="160" x2="{x+240}" y2="160" stroke="#AAA" stroke-width="2" marker-end="url(#arr)"/>')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1250 350" font-family="Inter, Helvetica, Arial, sans-serif">
{DEFS}
  <rect width="1250" height="350" rx="12" fill="{BG}"/>
  <text x="625" y="48" text-anchor="middle" font-size="26" font-weight="700" fill="#1E2432">Signals Processing Pipeline</text>
{"".join(items)}
</svg>'''
    save_svg("pipeline", svg)


# ============================================================
# 6. JOURNEY_MAP
# ============================================================
def build_journey_map():
    print("Building journey_map.svg...")
    d = "journey_map"
    phases = [
        ("clipboard_pencil","Phase 1","Eligibility Assessment","7 steps, ~2 hours"),
        ("gear_wrench","Phase 2","Integration &\nTechnical Setup","7 steps, ~3-5 days"),
        ("magnifier_check","Phase 3","Data Validation &\nHealth Checks","9 steps, ~1-3 weeks"),
        ("rocket_jm","Phase 4","Campaign Setup &\nTesting","7 steps, ~1-2 weeks"),
        ("chart_monitor","Phase 5","Performance\nMonitoring","7 steps, ongoing"),
    ]
    items = []
    for i,(icon_name,phase,title,time) in enumerate(phases):
        x = 40 + i*240
        icon = b64img(d, icon_name)
        items.append(f'''  <g filter="url(#shadow)">
    <rect x="{x}" y="90" width="210" height="130" rx="12" fill="url(#blueGrad)"/>
    <image href="{icon}" x="{x+40}" y="92" width="130" height="85"/>
    <text x="{x+105}" y="200" text-anchor="middle" font-size="12" font-weight="700" fill="#fff">{phase}</text>
  </g>''')
        lines = title.split("\n")
        title_svg = "".join(f'<text x="{x+105}" y="{240+j*15}" text-anchor="middle" font-size="11" font-weight="700" fill="#333">{l}</text>' for j,l in enumerate(lines))
        items.append(f'{title_svg}\n  <text x="{x+105}" y="{240+len(lines)*15}" text-anchor="middle" font-size="10" fill="#777">{time}</text>')
        if i < 4:
            items.append(f'  <line x1="{x+210}" y1="155" x2="{x+240}" y2="155" stroke="#999" stroke-width="2" marker-end="url(#arr)"/>')

    # Progress bar
    items.append('''  <rect x="100" y="320" width="1050" height="50" rx="25" fill="#E0E2E8"/>
  <rect x="100" y="320" width="700" height="50" rx="25" fill="#E07A5F"/>
  <rect x="750" y="320" width="50" height="50" fill="#E07A5F"/>
  <text x="625" y="352" text-anchor="middle" font-size="14" font-weight="700" fill="#fff">37 total steps across 80 days</text>''')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1250 400" font-family="Inter, Helvetica, Arial, sans-serif">
{DEFS}
  <rect width="1250" height="400" rx="12" fill="{BG}"/>
  <text x="625" y="48" text-anchor="middle" font-size="26" font-weight="700" fill="#1E2432">pLTV Implementation Journey</text>
{"".join(items)}
</svg>'''
    save_svg("journey_map", svg)


# ============================================================
# 7. PROBLEM_STATEMENTS
# ============================================================
def build_problem_statements():
    print("Building problem_statements.svg...")
    d = "problem_statements"
    icons = ["compass","tangled_ropes","person_chart","torn_paper_question","clock_x","broken_chain","puzzle_scattered","hourglass_arrow"]
    labels = [
        "Advertisers cannot determine\npLTV eligibility without BE help",
        "No clear integration path\nfrom start to finish",
        "Zero visibility into\nintegration progress or status",
        "Generic error messages provide\nno actionable guidance",
        "Integration stalls with no\nnotification or next steps",
        "Developer handoff lacks\ntechnical specificity",
        "Multiple disconnected touchpoints\nacross EM and AM",
        "80-day average timeline with\nno way to self-accelerate",
    ]
    items = []
    for i in range(8):
        col = i % 4
        row = i // 4
        x = 40 + col * 290
        y = 80 + row * 280
        icon = b64img(d, icons[i])
        lines = labels[i].split("\n")
        label_svg = "".join(f'<text x="{x+130}" y="{y+195+j*15}" text-anchor="middle" font-size="10" fill="#333">{l}</text>' for j,l in enumerate(lines))
        items.append(f'''  <g filter="url(#shadow)">
    <rect x="{x}" y="{y}" width="260" height="250" rx="12" fill="#fff" stroke="#E0E2E8" stroke-width="1"/>
    <image href="{icon}" x="{x+65}" y="{y+15}" width="130" height="130"/>
    <text x="{x+130}" y="{y+170}" text-anchor="middle" font-size="14" font-weight="700" fill="#E07A5F">P{i+1}:</text>
    {label_svg}
  </g>''')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 660" font-family="Inter, Helvetica, Arial, sans-serif">
{DEFS}
  <rect width="1200" height="660" rx="12" fill="{BG}"/>
  <text x="600" y="48" text-anchor="middle" font-size="26" font-weight="700" fill="#1E2432">8 Core Problem Statements</text>
{"".join(items)}
</svg>'''
    save_svg("problem_statements", svg)


# ============================================================
# 8. ELIGIBILITY_ENTRY_POINTS
# ============================================================
def build_eligibility_entry_points():
    print("Building eligibility_entry_points.svg...")
    d = "eligibility_entry_points"
    entries = [
        ("data_table","Dataset Overview","Monitor data sources",130),
        ("dollar_chart","ROAS Tab","Return on ad spend analysis",300),
        ("browser_create","L2 Ad Creation","Discovers disabled pLTV option",470),
    ]
    checks = [
        "1. Existing valid CAPI integration",
        "2. Trusted pLTV model (no budget deviation)",
        "3. Minimum 3 unique positive pLTV values",
        "4. >100 acquisition events/week (7CT window)",
        "5. Not H&E, US FinServ, or Sensitive Data",
        "6. Valid currency codes",
        "7. Event ID consistency >65-77%",
    ]
    items = []
    for icon_name, label, sublabel, y in entries:
        icon = b64img(d, icon_name)
        items.append(f'''  <g filter="url(#shadow)">
    <rect x="40" y="{y}" width="170" height="110" rx="10" fill="url(#blueGrad)"/>
    <image href="{icon}" x="55" y="{y+5}" width="140" height="75"/>
    <text x="125" y="{y+100}" text-anchor="middle" font-size="10" font-weight="600" fill="#fff">{label}</text>
  </g>
  <text x="125" y="{y+125}" text-anchor="middle" font-size="9" fill="#777">{sublabel}</text>''')
        items.append(f'  <line x1="210" y1="{y+55}" x2="380" y2="345" stroke="#888" stroke-width="1.2" marker-end="url(#arr)"/>')

    # Eligibility Check
    elig = b64img(d, "eligibility_cube")
    items.append(f'''  <g filter="url(#shadow)">
    <rect x="385" y="280" width="190" height="130" rx="14" fill="url(#coralGrad)"/>
    <image href="{elig}" x="415" y="282" width="130" height="85"/>
    <text x="480" y="390" text-anchor="middle" font-size="13" font-weight="700" fill="#fff">Eligibility Check</text>
  </g>''')

    # Criteria
    for i, check in enumerate(checks):
        cy = 115 + i * 55
        items.append(f'  <line x1="575" y1="345" x2="640" y2="{cy+18}" stroke="#888" stroke-width="1.2" marker-end="url(#arr)"/>')
        items.append(f'''  <g filter="url(#shadow)">
    <rect x="645" y="{cy}" width="400" height="38" rx="8" fill="#fff" stroke="#DDD" stroke-width="1"/>
    <circle cx="668" cy="{cy+19}" r="11" fill="#4A90D9"/>
    <text x="668" y="{cy+23}" text-anchor="middle" font-size="11" fill="#fff" font-weight="700">✓</text>
    <text x="690" y="{cy+23}" font-size="11" fill="#333">{check}</text>
  </g>''')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 620" font-family="Inter, Helvetica, Arial, sans-serif">
{DEFS}
  <rect width="1080" height="620" rx="12" fill="{BG}"/>
  <text x="540" y="45" text-anchor="middle" font-size="26" font-weight="700" fill="#1E2432">Eligibility &amp; Entry Points</text>
{"".join(items)}
</svg>'''
    save_svg("eligibility_entry_points", svg)


# ============================================================
# 9. ROAS_ENTRY_POINT
# ============================================================
def build_roas_entry_point():
    print("Building roas_entry_point.svg...")
    d = "roas_entry_point"
    roas_block = b64img(d, "roas_isometric_block")

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 520" font-family="Inter, Helvetica, Arial, sans-serif">
{DEFS}
  <rect width="1200" height="520" rx="12" fill="{BG}"/>
  <text x="600" y="45" text-anchor="middle" font-size="26" font-weight="700" fill="#1E2432">ROAS Optimizations Entry Point</text>

  <!-- Ads Manager Table -->
  <g filter="url(#shadow)">
    <rect x="50" y="80" width="580" height="280" rx="10" fill="#fff" stroke="#D1D5DB" stroke-width="1"/>
    <text x="75" y="110" font-size="14" font-weight="700" fill="#333">Ads Manager</text>
    <rect x="50" y="120" width="580" height="34" fill="#F5F6F8"/>
    <text x="100" y="142" font-size="11" font-weight="600" fill="#555">Campaign</text>
    <text x="230" y="142" font-size="11" font-weight="600" fill="#555">Status</text>
    <text x="330" y="142" font-size="11" font-weight="600" fill="#555">ROAS</text>
    <rect x="400" y="120" width="230" height="34" fill="#E07A5F"/>
    <text x="515" y="142" text-anchor="middle" font-size="11" font-weight="600" fill="#fff">pLTV Optimizations</text>
    <line x1="50" y1="154" x2="630" y2="154" stroke="#E5E7EB" stroke-width="1"/>
    <text x="100" y="182" font-size="11" fill="#333">Campaign A</text>
    <text x="230" y="182" font-size="11" fill="#555">Active</text>
    <text x="330" y="182" font-size="11" fill="#333" font-weight="600">3.5x</text>
    <rect x="410" y="168" width="190" height="26" rx="13" fill="#E07A5F"/>
    <text x="505" y="186" text-anchor="middle" font-size="10" font-weight="600" fill="#fff">Eligible - Start Setup</text>
    <line x1="50" y1="200" x2="630" y2="200" stroke="#E5E7EB" stroke-width="1"/>
    <text x="100" y="228" font-size="11" fill="#333">Campaign B</text>
    <text x="230" y="228" font-size="11" fill="#555">Active</text>
    <text x="330" y="228" font-size="11" fill="#333" font-weight="600">4.2x</text>
    <text x="415" y="224" font-size="10" fill="#333">In Progress - Step 3/6</text>
    <rect x="415" y="232" width="160" height="7" rx="3" fill="#E1E5EB"/>
    <rect x="415" y="232" width="80" height="7" rx="3" fill="#3B82F6"/>
    <line x1="50" y1="250" x2="630" y2="250" stroke="#E5E7EB" stroke-width="1"/>
    <text x="100" y="278" font-size="11" fill="#333">Campaign C</text>
    <text x="230" y="278" font-size="11" fill="#555">Active</text>
    <text x="330" y="278" font-size="11" fill="#333" font-weight="600">5.1x</text>
    <circle cx="423" cy="274" r="8" fill="#22C55E"/>
    <text x="423" y="278" text-anchor="middle" font-size="9" fill="#fff" font-weight="700">✓</text>
    <text x="440" y="278" font-size="10" fill="#333">Active - Optimizing</text>
  </g>

  <!-- Arrow -->
  <line x1="640" y1="220" x2="700" y2="220" stroke="#888" stroke-width="2" marker-end="url(#arr)"/>

  <!-- Isometric block -->
  <g filter="url(#shadow)">
    <rect x="710" y="140" width="170" height="160" rx="14" fill="url(#blueGrad)"/>
    <image href="{roas_block}" x="720" y="142" width="150" height="130"/>
  </g>

  <!-- Description -->
  <text x="920" y="200" font-size="12" fill="#555">Advertisers see pLTV status</text>
  <text x="920" y="218" font-size="12" fill="#555">right where they check ROAS,</text>
  <text x="920" y="236" font-size="12" fill="#555">creating a natural discovery</text>
  <text x="920" y="254" font-size="12" fill="#555">moment</text>

  <!-- Bottom text -->
  <text x="340" y="400" text-anchor="middle" font-size="11" fill="#777">Advertisers encounter pLTV optimization status directly in their campaign performance view</text>
</svg>'''
    save_svg("roas_entry_point", svg)


# ============================================================
# 10. DIAGNOSTIC_CARD_INFOGRAPHIC
# ============================================================
def build_diagnostic_card_infographic():
    print("Building diagnostic_card_infographic.svg...")
    d = "diagnostic_card_infographic"
    warn = b64img(d, "warning_alert")
    bulb = b64img(d, "lightbulb")
    checklist = b64img(d, "checklist_fix")
    browser = b64img(d, "browser_doc")
    envelope = b64img(d, "envelope_coral")
    book = b64img(d, "book_blue")

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 780" font-family="Inter, Helvetica, Arial, sans-serif">
{DEFS}
  <rect width="800" height="780" rx="12" fill="{BG}"/>
  <text x="400" y="42" text-anchor="middle" font-size="24" font-weight="700" fill="#1E2432">Actionable Diagnostic Cards</text>

  <!-- Main Card -->
  <g filter="url(#shadow)">
    <rect x="100" y="65" width="600" height="590" rx="14" fill="#fff" stroke="#E0E2E8" stroke-width="1"/>

    <!-- Coral Header -->
    <rect x="100" y="65" width="600" height="65" rx="14" fill="url(#coralGrad)"/>
    <rect x="100" y="100" width="600" height="30" fill="url(#coralGrad)"/>
    <image href="{warn}" x="125" y="72" width="50" height="50"/>
    <text x="185" y="103" font-size="13" fill="#fff">Issue Identified: </text>
    <text x="305" y="103" font-size="13" font-weight="700" fill="#fff">Low Match Rate (23%)</text>

    <!-- Why It Matters -->
    <image href="{bulb}" x="125" y="150" width="55" height="50"/>
    <text x="195" y="170" font-size="13" font-weight="700" fill="#333">Why It Matters</text>
    <text x="195" y="192" font-size="11" fill="#555">Match rate below 50% means most pLTV data</text>
    <text x="195" y="207" font-size="11" fill="#555">cannot be attributed to ad interactions,</text>
    <text x="195" y="222" font-size="11" fill="#555">reducing optimization accuracy.</text>

    <line x1="130" y1="240" x2="670" y2="240" stroke="#EAEAEA" stroke-width="1"/>

    <!-- Fix Steps -->
    <image href="{checklist}" x="125" y="255" width="55" height="50"/>
    <text x="195" y="275" font-size="13" font-weight="700" fill="#333">Fix Steps</text>
    <text x="195" y="298" font-size="11" fill="#555">1. Verify Event ID consistency across acquisition</text>
    <text x="207" y="313" font-size="11" fill="#555">and AppendValue events</text>
    <text x="195" y="333" font-size="11" fill="#555">2. Check that External ID parameters are passed</text>
    <text x="207" y="348" font-size="11" fill="#555">correctly</text>
    <text x="195" y="368" font-size="11" fill="#555">3. Ensure lookback window covers full attribution</text>
    <text x="207" y="383" font-size="11" fill="#555">period</text>

    <line x1="130" y1="400" x2="670" y2="400" stroke="#EAEAEA" stroke-width="1"/>

    <!-- Sample Data -->
    <image href="{browser}" x="125" y="415" width="55" height="50"/>
    <text x="195" y="435" font-size="13" font-weight="700" fill="#333">Sample Data</text>
    <rect x="195" y="450" width="470" height="175" rx="6" fill="#F5F6F8" stroke="#E0E2E8" stroke-width="1"/>
    <text x="215" y="472" font-size="11" fill="#555" font-family="monospace">{{</text>
    <text x="230" y="490" font-size="11" fill="#555" font-family="monospace">"event_id": "purchase_12345",</text>
    <text x="230" y="508" font-size="11" fill="#555" font-family="monospace">"user_id": "user_abc789",</text>
    <text x="230" y="526" font-size="11" fill="#555" font-family="monospace">"external_id": "ext_xyz123",</text>
    <text x="230" y="544" font-size="11" fill="#555" font-family="monospace">"event_type": "purchase",</text>
    <text x="230" y="562" font-size="11" fill="#555" font-family="monospace">"value": 49.99,</text>
    <text x="230" y="580" font-size="11" fill="#555" font-family="monospace">"currency": "USD",</text>
    <text x="230" y="598" font-size="11" fill="#555" font-family="monospace">"timestamp": "2024-07-26T14:30:00Z"</text>
    <text x="215" y="616" font-size="11" fill="#555" font-family="monospace">}}</text>
  </g>

  <!-- Buttons -->
  <g filter="url(#shadow)">
    <rect x="190" y="680" width="200" height="44" rx="22" fill="url(#coralGrad)"/>
    <image href="{envelope}" x="210" y="688" width="30" height="28"/>
    <text x="310" y="707" text-anchor="middle" font-size="12" font-weight="600" fill="#fff">Send to Developer</text>
  </g>
  <g filter="url(#shadow)">
    <rect x="420" y="680" width="200" height="44" rx="22" fill="url(#blueGrad)"/>
    <image href="{book}" x="440" y="688" width="30" height="28"/>
    <text x="540" y="707" text-anchor="middle" font-size="12" font-weight="600" fill="#fff">View Documentation</text>
  </g>
</svg>'''
    save_svg("diagnostic_card_infographic", svg)


# ============================================================
# 11. SEND_TO_DEVELOPER
# ============================================================
def build_send_to_developer():
    print("Building send_to_developer.svg...")
    d = "send_to_developer"
    icons = ["person_warning","code_paper","envelope_checkmark","wrench_checkmark"]
    titles = ["Advertiser\nIdentifies Issue","Auto-Generated\nSummary","Send to\nDeveloper","Issue\nResolved"]
    subtitles = [
        "Diagnostic card surfaces\nspecific problem",
        "Technical details, sample data,\nfix steps packaged automatically",
        "One-click handoff with\nfull technical context",
        "Developer receives actionable\nbrief, no BE middleman needed",
    ]
    fills = ["url(#blueGrad)","url(#blueGrad)","url(#coralGrad)","url(#greenGrad)"]
    card_fills = ["#fff","#fff","url(#coralGrad)","#fff"]
    text_fills = ["#333","#333","#fff","#333"]
    sub_fills = ["#777","#777","#FFE0D6","#777"]

    items = []
    for i in range(4):
        x = 50 + i*280
        icon = b64img(d, icons[i])
        tlines = titles[i].split("\n")
        slines = subtitles[i].split("\n")
        title_svg = "".join(f'<text x="{x+125}" y="{245+j*17}" text-anchor="middle" font-size="13" font-weight="700" fill="{text_fills[i]}">{l}</text>' for j,l in enumerate(tlines))
        sub_svg = "".join(f'<text x="{x+125}" y="{290+j*14}" text-anchor="middle" font-size="10" fill="{sub_fills[i]}">{l}</text>' for j,l in enumerate(slines))
        
        items.append(f'''  <g filter="url(#shadow)">
    <rect x="{x}" y="80" width="250" height="260" rx="12" fill="{card_fills[i]}" stroke="#E0E2E8" stroke-width="1"/>
    <image href="{icon}" x="{x+55}" y="90" width="140" height="140"/>
    {title_svg}
    {sub_svg}
  </g>''')
        if i < 3:
            items.append(f'  <line x1="{x+250}" y1="210" x2="{x+280}" y2="210" stroke="#AAA" stroke-width="2" marker-end="url(#arr)"/>')

    # Before/After bar
    items.append('''  <!-- Before/After bar -->
  <rect x="80" y="390" width="540" height="50" rx="25" fill="#E55B4E"/>
  <rect x="600" y="390" width="20" height="50" fill="#E55B4E"/>
  <rect x="600" y="390" width="20" height="50" fill="#3E7A3E"/>
  <rect x="600" y="390" width="520" height="50" rx="25" fill="#3E7A3E"/>
  <text x="120" y="420" font-size="15" fill="#fff" font-weight="700">✕</text>
  <text x="145" y="420" font-size="11" fill="#fff" font-weight="700">Before: </text>
  <text x="200" y="420" font-size="10" fill="#FFD4D0">Advertiser → BE → Investigation → Translation → Developer</text>
  <text x="640" y="420" font-size="15" fill="#fff" font-weight="700">✓</text>
  <text x="665" y="420" font-size="11" fill="#fff" font-weight="700">After: </text>
  <text x="710" y="420" font-size="10" fill="#D4F5D4">Advertiser → Send to Developer → Done</text>''')

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 470" font-family="Inter, Helvetica, Arial, sans-serif">
{DEFS}
  <rect width="1200" height="470" rx="12" fill="{BG}"/>
  <text x="600" y="45" text-anchor="middle" font-size="26" font-weight="700" fill="#1E2432">Structured Developer Handoff</text>
{"".join(items)}
</svg>'''
    save_svg("send_to_developer", svg)


# ============================================================
# BUILD ALL
# ============================================================
if __name__ == "__main__":
    build_before_after()
    build_architecture()
    build_lifecycle()
    build_diagnostics()
    build_pipeline()
    build_journey_map()
    build_problem_statements()
    build_eligibility_entry_points()
    build_roas_entry_point()
    build_diagnostic_card_infographic()
    build_send_to_developer()
    print("\n=== ALL 11 HYBRID SVGs COMPLETE ===")
    for f in sorted(os.listdir(OUT_DIR)):
        size = os.path.getsize(f"{OUT_DIR}/{f}") / 1024
        print(f"  {f}: {size:.0f} KB")
