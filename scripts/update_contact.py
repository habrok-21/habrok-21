"""Update assets/contact-hub.svg ('Contact') from the config below.

Usage:
    1. Edit CONTACT below.
    2. Run: python3 scripts/update_contact.py (or just commit on GitHub and Actions will run it).
"""
import html
import os
import re
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "assets", "contact-hub.svg")

CONTACT = {
    "headline": "Let's build something together.",
    "subtext": "Open to collaborations, open-source & new ideas.",
    "status": "OPEN TO COLLAB · SAY HI",
    "email": "ahirraojay.aj21@gmail.com",
    "linkedin": "/in/jayesh-ahirrao-984047219",
    "github": "habrok-21",
}


def update_contact():
    s = open(PATH).read()
    s = re.sub(
        r'(<text x="80" y="264"[^>]*>)(.*?)(</text>)',
        rf'\g<1>{html.escape(CONTACT["status"])}\g<3>',
        s,
    )
    s = re.sub(
        r'(<text x="442" y="92"[^>]*>)(.*?)(</text>)',
        rf'\g<1>{html.escape(CONTACT["headline"])}\g<3>',
        s,
    )
    s = re.sub(
        r'(<text x="442" y="118"[^>]*>)(.*?)(</text>)',
        rf'\g<1>{html.escape(CONTACT["subtext"])}\g<3>',
        s,
    )
    s = re.sub(
        r'(<text x="630" y="177"[^>]*>)(.*?)(</text>)',
        rf'\g<1>{html.escape(CONTACT["email"])}\g<3>',
        s,
    )
    s = re.sub(
        r'(<text x="630" y="217"[^>]*>)(.*?)(</text>)',
        rf'\g<1>{html.escape(CONTACT["linkedin"])}\g<3>',
        s,
    )
    s = re.sub(
        r'(<text x="630" y="257"[^>]*>)(.*?)(</text>)',
        rf'\g<1>{html.escape(CONTACT["github"])}\g<3>',
        s,
    )
    open(PATH, "w").write(s)
    ET.parse(PATH)
    print(f"Updated {PATH}")


if __name__ == "__main__":
    update_contact()
