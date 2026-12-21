"""Update assets/status-terminal.svg ('What I'm up to') without touching your animated portrait.

Usage:
    1. Edit QUESTS, PIPELINE, or DIALOG below.
    2. Run: python3 scripts/update_status.py (or just commit on GitHub and Actions will run it).
"""
import html
import os
import re
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "assets", "status-terminal.svg")

QUESTS = ["Hunt", "Pentest", "Enrich", "Contain", "Harden"]
COMPLETED_COUNT = 4  # 0..5

PIPELINE_NODES = [
    ("VAPT", "#22d3ee"),
    ("IAM", "#818cf8"),
    ("SOC", "#34d399"),
]
PIPELINE_CAPTION = "TEST WEAKNESSES · ENFORCE POLICY · CONTAIN"

DIALOG = {
    "name": "JAYESH",
    "line1": "Hi traveler! I'm Jayesh — focused on",
    "line2": "SOC, Cloud, IAM & VAPT engineering.",
    "line3": "Automating defense & breaking weaknesses.",
}


def update_status():
    s = open(PATH).read()

    # 1. Update Daily Quests count & pills
    quest_svg = []
    for i, q in enumerate(QUESTS[:5]):
        qx = 384 + i * 114
        done = i < COMPLETED_COUNT
        stroke = "#3b82f6" if done else "#1e2438"
        fill_c = "#0d111d" if done else "#06070c"
        icon = "✓" if done else "○"
        ic_color = "#34d399" if done else "#64748b"
        quest_svg.append(
            f'<rect x="{qx}" y="86" width="104" height="32" rx="6" fill="{fill_c}" stroke="{stroke}" stroke-opacity="0.75"/>'
            f'<text x="{qx + 14}" y="106" fill="{ic_color}" font-size="12.5" font-weight="700" class="mono">{icon}</text>'
            f'<text x="{qx + 32}" y="106" fill="#e2e8f0" font-size="12" font-weight="600" class="sans">{html.escape(q)}</text>'
        )
    bar_w = int(570 * max(0, min(5, COMPLETED_COUNT)) / 5)
    quests_block = (
        f'<text x="954" y="58" text-anchor="end" fill="#60a5fa" font-size="12" font-weight="700" class="mono">{COMPLETED_COUNT}/5 COMPLETE</text>\n    '
        + "".join(quest_svg)
        + f'\n    <rect x="384" y="130" width="570" height="4" rx="2" fill="#141826"/>\n    '
        + f'<rect x="384" y="130" width="{bar_w}" height="4" rx="2" fill="#3b82f6"/>'
    )
    s = re.sub(
        r'<text x="954" y="58"[^>]*>.*?</text>.*?<rect x="384" y="130" width="\d+" height="4" rx="2" fill="#3b82f6"/>',
        quests_block,
        s,
        flags=re.DOTALL,
    )

    # 2. Update Pipeline nodes & caption
    p_xs = [40, 152, 264]
    p_svg = "\n\n    ".join(
        f'<rect x="{px}" y="248" width="56" height="32" rx="7" fill="#0d111d" stroke="{col}" stroke-opacity="0.5"/>\n    '
        f'<text x="{px + 28}" y="268" text-anchor="middle" fill="{col}" font-size="10.5" font-weight="800" class="mono">{html.escape(lbl)}</text>'
        for px, (lbl, col) in zip(p_xs, PIPELINE_NODES[:3])
    )
    s = re.sub(
        r'<rect x="40" y="248".*?<text x="181" y="300"[^>]*>.*?</text>',
        p_svg + f'\n\n    <text x="181" y="300" text-anchor="middle" fill="#64748b" font-size="9.5" class="mono">{html.escape(PIPELINE_CAPTION)}</text>',
        s,
        flags=re.DOTALL,
    )

    # 3. Update Dialog name & 3 lines (portrait untouched)
    s = re.sub(
        r'(<text x="503" y="183"[^>]*>)(.*?)(</text>)',
        rf'\g<1>{html.escape(DIALOG["name"])}\g<3>',
        s,
    )
    s = re.sub(
        r'(<text x="498" y="228"[^>]*>)(.*?)(</text>)',
        rf'\g<1>{html.escape(DIALOG["line1"])}\g<3>',
        s,
    )
    s = re.sub(
        r'(<text x="498" y="254"[^>]*>)(.*?)(</text>)',
        rf'\g<1>{html.escape(DIALOG["line2"])}\g<3>',
        s,
    )
    s = re.sub(
        r'(<text x="498" y="280"[^>]*>)(.*?)(</text>)',
        rf'\g<1>{html.escape(DIALOG["line3"])}\g<3>',
        s,
    )

    open(PATH, "w").write(s)
    ET.parse(PATH)
    print(f"Updated {PATH}")


if __name__ == "__main__":
    update_status()
