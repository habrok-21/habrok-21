"""Update hero slides (assets/hero-banner.svg) and About Me text (assets/about-card.svg)
without modifying your animated character frames.

Usage:
    1. Edit SLIDES or ABOUT below.
    2. Run: python3 scripts/update_intro.py
    3. Commit & push assets/hero-banner.svg and assets/about-card.svg.
"""
import html
import os
import re
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 1. Edit the 3 Hero Slides in assets/hero-banner.svg:
SLIDES = [
    ("01 / 03 // WELCOME", "#38bdf8", "Welcome to my space.", "Breaking systems to understand how to defend them."),
    ("02 / 03 // MINDSET", "#818cf8", "Build. Break. Secure.", "Turning complex security challenges into automated solutions."),
    ("03 / 03 // EXPLORE", "#34d399", "@habrok-21", "Scroll down to explore my labs, tools & live contributions."),
]

# 2. Edit your About Me text in assets/about-card.svg:
ABOUT = {
    "role": "@habrok-21 · Security Operations, Cloud, IAM & VAPT",
    "tagline": "> I don't just monitor alerts — I automate and break defenses.",
    "lines": [
        "Cybersecurity & Cloud enthusiast focused on VAPT, IAM, threat",
        "detection, incident response, and containment. Passionate about",
        "safeguarding digital identities and securing critical systems,",
        "with hands-on experience in labs & automating SOAR workflows.",
    ],
    "since_year": "2023",
    "pills": ("SOC · VAPT", "CLOUD · IAM", "SOAR AUTOMATION"),
}


def update_hero():
    path = os.path.join(ROOT, "assets", "hero-banner.svg")
    s = open(path).read()
    # Replace slides 1, 2, 3 inside <g clip-path="url(#slideArea)"> ... </g>
    slides_block = f'''<g clip-path="url(#slideArea)">
      <!-- Slide 1: Cyber Shield + Orbital Ring -->
      <g class="sl1">
        <text x="488" y="108" fill="{SLIDES[0][1]}" font-size="11" font-weight="700" letter-spacing="2" class="mono">{html.escape(SLIDES[0][0])}</text>
        <g transform="translate(902, 104)">
          <ellipse rx="42" ry="16" fill="none" stroke="#38bdf8" stroke-opacity="0.45" stroke-width="1.2" transform="rotate(-24)"/>
          <ellipse rx="42" ry="16" fill="none" stroke="#22d3ee" stroke-opacity="0.45" stroke-width="1.2" transform="rotate(24)"/>
          <path d="M 0 -22 L 18 -14 V 2 C 18 12 0 22 0 22 C 0 22 -18 12 -18 2 V -14 Z" fill="#0f172a" stroke="#38bdf8" stroke-width="1.8"/>
          <circle cx="0" cy="0" r="4.5" fill="#22d3ee"/>
        </g>
        <text x="488" y="200" fill="url(#heroGrad)" font-size="42" font-weight="800" class="sans">{html.escape(SLIDES[0][2])}</text>
        <text x="488" y="242" fill="#94a3b8" font-size="16.5" font-weight="600" class="sans">{html.escape(SLIDES[0][3])}</text>
      </g>

      <!-- Slide 2: Security Crosshair + Core -->
      <g class="sl2">
        <text x="488" y="108" fill="{SLIDES[1][1]}" font-size="11" font-weight="700" letter-spacing="2" class="mono">{html.escape(SLIDES[1][0])}</text>
        <g transform="translate(902, 104)">
          <circle r="30" fill="none" stroke="#818cf8" stroke-opacity="0.5" stroke-width="1.5" stroke-dasharray="7 5"/>
          <circle r="17" fill="#0f172a" stroke="#22d3ee" stroke-width="1.6"/>
          <line x1="-38" y1="0" x2="-21" y2="0" stroke="#34d399" stroke-width="1.8"/>
          <line x1="21" y1="0" x2="38" y2="0" stroke="#34d399" stroke-width="1.8"/>
          <line x1="0" y1="-38" x2="0" y2="-21" stroke="#34d399" stroke-width="1.8"/>
          <line x1="0" y1="21" x2="0" y2="38" stroke="#34d399" stroke-width="1.8"/>
          <circle r="4.5" fill="#34d399"/>
        </g>
        <text x="488" y="200" fill="#f8fafc" font-size="42" font-weight="800" class="sans">Build. <tspan fill="#22d3ee">Break.</tspan> <tspan fill="#34d399">Secure.</tspan></text>
        <text x="488" y="242" fill="#94a3b8" font-size="16.5" font-weight="600" class="sans">{html.escape(SLIDES[1][3])}</text>
      </g>

      <!-- Slide 3: Cyber Terminal Prompt -->
      <g class="sl3">
        <text x="488" y="108" fill="{SLIDES[2][1]}" font-size="11" font-weight="700" letter-spacing="2" class="mono">{html.escape(SLIDES[2][0])}</text>
        <g transform="translate(902, 104)">
          <circle r="34" fill="none" stroke="#34d399" stroke-opacity="0.3" stroke-width="1.2" stroke-dasharray="4 6"/>
          <rect x="-22" y="-17" width="44" height="34" rx="7" fill="#0f172a" stroke="#34d399" stroke-width="1.6"/>
          <circle cx="-13" cy="-9" r="2" fill="#38bdf8"/>
          <circle cx="-7" cy="-9" r="2" fill="#818cf8"/>
          <circle cx="-1" cy="-9" r="2" fill="#34d399"/>
          <line x1="-22" y1="-3" x2="22" y2="-3" stroke="#1e293b" stroke-width="1"/>
          <path d="M -12 2 L -5 6.5 L -12 11" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
          <line x1="-1" y1="11" x2="11" y2="11" stroke="#22d3ee" stroke-width="2" stroke-linecap="round"/>
        </g>
        <text x="488" y="200" fill="url(#heroGrad)" font-size="44" font-weight="800" class="mono">{html.escape(SLIDES[2][2])}</text>
        <text x="488" y="242" fill="#94a3b8" font-size="16.5" font-weight="600" class="sans">{html.escape(SLIDES[2][3])}</text>
      </g>
    </g>'''
    s_new = re.sub(
        r'<g clip-path="url\(#slideArea\)">.*?</g>\s*</g>\s*(?=<!-- Bottom Slide Progress Bar -->)',
        slides_block + "\n\n    ",
        s,
        flags=re.DOTALL,
    )
    open(path, "w").write(s_new)
    ET.parse(path)
    print(f"Updated {path}")


def update_about():
    path = os.path.join(ROOT, "assets", "about-card.svg")
    s = open(path).read()
    y_positions = [214, 237, 260, 283]
    lines_svg = "\n".join(
        f'  <text x="396" y="{y}" fill="#e2e8f0" font-size="14" font-weight="600" class="sans">{html.escape(line)}</text>'
        for y, line in zip(y_positions, ABOUT["lines"])
    )
    s_new = re.sub(
        r'(<text x="396" y="132"[^>]*>)(.*?)(</text>)',
        rf'\g<1>{html.escape(ABOUT["role"])}\g<3>',
        s,
    )
    s_new = re.sub(
        r'(<text x="396" y="168"[^>]*>)(.*?)(</text>)',
        rf'\g<1>{html.escape(ABOUT["tagline"])}\g<3>',
        s_new,
    )
    s_new = re.sub(
        r'(<!-- Balanced 4-line summary[^>]*-->\s*)(?:<text x="396" y="2\d\d"[^>]*>.*?</text>\s*)+',
        rf'\g<1>{lines_svg}\n\n  ',
        s_new,
    )
    open(path, "w").write(s_new)
    ET.parse(path)
    print(f"Updated {path}")


if __name__ == "__main__":
    update_hero()
    update_about()
