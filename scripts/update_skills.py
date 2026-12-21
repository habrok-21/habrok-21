"""Regenerate assets/skills-matrix.svg from the SKILLS list below.

Usage:
    1. Edit the pillar titles or skill items in SKILLS below (e.g. add Docker, Kubernetes, Terraform).
    2. Run: python3 scripts/update_skills.py
    3. Commit & push assets/skills-matrix.svg (and optionally update README.md alt text).
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_PATH = os.path.join(ROOT, "assets", "skills-matrix.svg")

SANS_FONT = '"Calibri", "Carlito", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif'
MONO_FONT = '"JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace'

# Edit your skill pillars and items here:
SKILLS = [
    (
        "SOC, DETECTION &amp; VAPT",
        "#22d3ee",
        32,
        [
            "SIEM", "SOAR", "EDR", "VAPT",
            "Incident Response", "Alert Triage", "MITRE ATT&amp;CK",
            "NIST CSF", "Threat Hunting", "Chronicle", "LimaCharlie",
            "Splunk", "Sentinel", "Sysmon",
        ],
    ),
    (
        "CLOUD &amp; IAM",
        "#818cf8",
        352,
        [
            "AWS", "Azure", "Active Directory", "PAM",
            "Just-In-Time", "RBAC / ABAC", "IGA", "LDAP / OpenLDAP",
            "Kerberos", "NTLM", "CyberArk", "AWS IAM",
            "Microsoft Entra ID",
        ],
    ),
    (
        "TOOLS, NET &amp; CODE",
        "#34d399",
        672,
        [
            "Python", "C++ / C", "SQL",
            "TCP/IP &amp; TLS", "DPI / NGFW", "FortiGate",
            "Snort IDS/IPS", "Wireshark", "Nmap", "Burp Suite",
            "WireGuard VPN",
        ],
    ),
]


def build_skills_matrix():
    cols_svg = []
    for idx, (title, accent, x, items) in enumerate(SKILLS):
        pills = []
        px, py = x + 18, 98
        for p_i, item in enumerate(items):
            plain = item.replace("&amp;", "&")
            pw = max(66, len(plain) * 7.6 + 24)
            if px + pw > x + 282:
                px = x + 18
                py += 34
            delay = (idx * 0.35 + p_i * 0.14) % 2.8
            pills.append(
                f'<g>'
                f'<rect x="{px:.0f}" y="{py}" width="{pw:.0f}" height="26" rx="6" fill="{accent}" fill-opacity="0.08" stroke="{accent}" stroke-opacity="0.4"/>'
                f'<circle cx="{px + 10:.0f}" cy="{py + 13}" r="2.2" fill="{accent}" style="animation: pillPulse 2.4s ease-in-out {delay:.2f}s infinite;"/>'
                f'<text x="{px + pw / 2 + 4:.1f}" y="{py + 17}" text-anchor="middle" fill="#f1f5f9" font-size="11.2" font-weight="600" class="sans">{item}</text>'
                f'</g>'
            )
            px += pw + 8

        cx_orb = x + 26
        cy_orb = 56
        cols_svg.append(
            f'''<g>
  <rect x="{x}" y="26" width="296" height="318" rx="14" fill="#06070c" stroke="{accent}" stroke-opacity="0.35" stroke-width="1.3"/>
  <rect x="{x}" y="26" width="296" height="3" fill="{accent}"/>
  <g style="animation: orbitSpin 8s linear infinite; transform-origin: {cx_orb}px {cy_orb}px;">
    <ellipse cx="{cx_orb}" cy="{cy_orb}" rx="12" ry="5" fill="none" stroke="{accent}" stroke-width="1.2"/>
    <ellipse cx="{cx_orb}" cy="{cy_orb}" rx="12" ry="5" fill="none" stroke="{accent}" stroke-opacity="0.45" stroke-width="1" transform="rotate(60 {cx_orb} {cy_orb})"/>
  </g>
  <circle cx="{cx_orb}" cy="{cy_orb}" r="2.8" fill="{accent}"/>
  <text x="{x + 46}" y="60" fill="{accent}" font-size="12.5" font-weight="800" letter-spacing="1.4" class="mono">{title}</text>
  <line x1="{x + 18}" y1="78" x2="{x + 278}" y2="78" stroke="{accent}" stroke-opacity="0.2" stroke-width="1"/>
  {"".join(pills)}
</g>'''
        )

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 370" width="1000" height="370">
  <defs>
    <clipPath id="stClip"><rect x="2" y="2" width="996" height="366" rx="16"/></clipPath>
    <linearGradient id="diagBeam" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="50%" stop-color="#93c5fd" stop-opacity="0.07"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <style>
      .sans {{ font-family: {SANS_FONT}; }}
      .mono {{ font-family: {MONO_FONT}; }}
      @keyframes orbitSpin {{ 0% {{ transform: rotate(0deg); }} 100% {{ transform: rotate(360deg); }} }}
      @keyframes pillPulse {{ 0%, 100% {{ opacity: 0.35; }} 50% {{ opacity: 1; }} }}
      @keyframes packetMove {{ 0% {{ stroke-dashoffset: 64; }} 100% {{ stroke-dashoffset: 0; }} }}
      @keyframes beamSweep {{ 0% {{ transform: translate(-300px, -80px); }} 100% {{ transform: translate(1150px, 80px); }} }}
      .bus {{ stroke-dasharray: 6 6; animation: packetMove 1.4s linear infinite; }}
      .beam {{ animation: beamSweep 6s ease-in-out infinite; }}
    </style>
  </defs>
  <g clip-path="url(#stClip)">
    <rect x="2" y="2" width="996" height="366" rx="16" fill="#040508" stroke="#1e2438" stroke-width="1.5"/>
    <g stroke="#111522" stroke-width="1">
      <line x1="250" y1="2" x2="250" y2="368"/>
      <line x1="500" y1="2" x2="500" y2="368"/>
      <line x1="750" y1="2" x2="750" y2="368"/>
      <line x1="2" y1="130" x2="998" y2="130"/>
      <line x1="2" y1="250" x2="998" y2="250"/>
    </g>
    <line x1="328" y1="185" x2="352" y2="185" stroke="#3b82f6" stroke-width="2" class="bus"/>
    <line x1="648" y1="185" x2="672" y2="185" stroke="#6366f1" stroke-width="2" class="bus"/>
    {"".join(cols_svg)}
    <rect class="beam" x="0" y="-60" width="110" height="500" fill="url(#diagBeam)" transform="rotate(20 500 185)"/>
  </g>
</svg>'''
    with open(OUT_PATH, "w") as f:
        f.write(svg)
    print(f"Updated {OUT_PATH}")


if __name__ == "__main__":
    build_skills_matrix()
