"""Auto-sync GitHub profile stats and pinned repositories into README.md and SVGs."""
import html
import json
import os
import re
import urllib.request

USERNAME = os.environ.get("GITHUB_REPOSITORY_OWNER", "habrok-21")
TOKEN = os.environ.get("GITHUB_TOKEN", "")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CUSTOM_CARTS = {
    "aegisvault-aws-security": "aegisvault.svg",
    "llm-shield": "llm-shield.svg",
    "rapidresponse-soar-edr-incident-response-automation-workflow": "rapid-response.svg",
    "shadowaudit": "shadow-audit.svg",
    "triguard": "triguard.svg",
    "endpoint-detection-response-edr-simulation-attack-ingestion-lab": "edr-lab.svg",
}

ACCENTS = ["#22d3ee", "#818cf8", "#34d399", "#38bdf8", "#f59e0b", "#a78bfa"]


def graphql_query(query: str) -> dict:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query}).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {TOKEN}",
            "Content-Type": "application/json",
            "User-Agent": "habrok-profile-sync",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def build_dynamic_cart(repo: dict, idx: int) -> str:
    """Generate a matching Zajno-style animated card for any newly pinned repo."""
    name = repo["name"]
    desc = repo.get("description") or "Security & engineering repository by habrok-21."
    lang = (repo.get("primaryLanguage") or {}).get("name") or "Security"
    stars = repo.get("stargazerCount", 0)
    accent = ACCENTS[idx % len(ACCENTS)]

    words = desc.split()
    l1, l2 = "", ""
    for w in words:
        if len(l1) + len(w) + 1 <= 40:
            l1 = (l1 + " " + w).strip()
        elif len(l2) + len(w) + 1 <= 40:
            l2 = (l2 + " " + w).strip()
        else:
            if not l2.endswith("..."):
                l2 = l2.rstrip("., ") + "..."
            break

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 336" width="320" height="336">
  <defs>
    <clipPath id="cClip"><rect x="2" y="2" width="316" height="332" rx="14"/></clipPath>
    <linearGradient id="cBeam" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0"/>
      <stop offset="50%" stop-color="{accent}" stop-opacity="0.10"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </linearGradient>
    <style>
      .sans {{ font-family: "Calibri", "Carlito", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif; }}
      .mono {{ font-family: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
      @keyframes orbitSpinA {{ 0% {{ transform: rotate(0deg); }} 100% {{ transform: rotate(360deg); }} }}
      @keyframes floatY {{ 0%, 100% {{ transform: translateY(0px); }} 50% {{ transform: translateY(-6px); }} }}
      @keyframes cSweep {{ 0% {{ transform: translate(-180px, -80px); }} 100% {{ transform: translate(440px, 80px); }} }}
      .orbA {{ animation: orbitSpinA 12s linear infinite; }}
      .float3d {{ animation: floatY 3.6s ease-in-out infinite; }}
      .beam {{ animation: cSweep 5.8s ease-in-out infinite; }}
    </style>
  </defs>
  <g clip-path="url(#cClip)">
    <rect x="2" y="2" width="316" height="332" rx="14" fill="#06070c" stroke="{accent}" stroke-opacity="0.35" stroke-width="1.3"/>
    <rect x="2" y="2" width="316" height="3" fill="{accent}"/>
    <text x="20" y="34" fill="{accent}" font-size="16.5" font-weight="800" class="sans">{html.escape(name[:22])}</text>
    <text x="300" y="33" text-anchor="end" fill="{accent}" font-size="10" font-weight="700" class="mono">★ {stars}</text>
    <text x="20" y="56" fill="#cbd5e1" font-size="11.5" class="sans">{html.escape(l1)}</text>
    <text x="20" y="72" fill="#94a3b8" font-size="11.5" class="sans">{html.escape(l2)}</text>
    <g opacity="0.45">
      <line x1="20" y1="98" x2="300" y2="286" stroke="#1e2438" stroke-width="1"/>
      <line x1="300" y1="98" x2="20" y2="286" stroke="#1e2438" stroke-width="1"/>
    </g>
    <g transform="translate(160, 192)">
      <ellipse class="orbA" rx="44" ry="18" fill="none" stroke="{accent}" stroke-width="1.2" transform="rotate(-20)"/>
      <polygon points="0,-24 22,-11 0,2 -22,-11" fill="{accent}" fill-opacity="0.85" class="float3d"/>
      <polygon points="-22,-11 0,2 0,24 -22,11" fill="#0f172a" stroke="{accent}" stroke-width="1" class="float3d"/>
      <polygon points="22,-11 0,2 0,24 22,11" fill="#1e1b4b" stroke="{accent}" stroke-width="1" class="float3d"/>
    </g>
    <rect x="20" y="288" width="116" height="28" rx="6" fill="{accent}" fill-opacity="0.14" stroke="{accent}" stroke-opacity="0.5"/>
    <text x="78" y="306" text-anchor="middle" fill="{accent}" font-size="10.5" font-weight="700" class="sans">Explore Repo →</text>
    <text x="300" y="306" text-anchor="end" fill="#94a3b8" font-size="10" font-weight="600" class="mono">{html.escape(lang)}</text>
    <rect class="beam" x="0" y="-60" width="80" height="440" fill="url(#cBeam)" transform="rotate(22 160 168)"/>
  </g>
</svg>'''


def sync():
    if not TOKEN:
        raise RuntimeError("GITHUB_TOKEN is required")

    query = f'''
    query {{
      user(login: "{USERNAME}") {{
        repositories(privacy: PUBLIC) {{
          totalCount
        }}
        pinnedItems(first: 6, types: REPOSITORY) {{
          nodes {{
            ... on Repository {{
              name
              url
              description
              stargazerCount
              primaryLanguage {{ name }}
            }}
          }}
        }}
      }}
    }}
    '''
    res = graphql_query(query)["data"]["user"]
    repo_count = res["repositories"]["totalCount"]
    pinned = res["pinnedItems"]["nodes"]

    # 1. Update Public repos count in about-card.svg if present
    pc_path = os.path.join(ROOT, "assets", "about-card.svg")
    if os.path.exists(pc_path):
        with open(pc_path, "r") as f:
            pc = f.read()
        pc_new = re.sub(
            r'(<text[^>]*>Public repos</text>\s*<text[^>]*>)(\d+)(</text>)',
            rf'\g<1>{repo_count}\g<3>',
            pc,
        )
        if pc_new != pc:
            with open(pc_path, "w") as f:
                f.write(pc_new)
            print(f"Updated about-card.svg Public repos -> {repo_count}")

    # 2. Update Pinned Projects + repo count in README.md
    links = []
    projects_dir = os.path.join(ROOT, "assets", "projects")
    os.makedirs(projects_dir, exist_ok=True)
    for idx, repo in enumerate(pinned):
        rname = repo["name"]
        key = rname.lower()
        if key in CUSTOM_CARTS and os.path.exists(os.path.join(projects_dir, CUSTOM_CARTS[key])):
            cart_file = CUSTOM_CARTS[key]
        else:
            slug = re.sub(r"[^a-z0-9-]+", "-", key).strip("-")
            cart_file = f"{slug}.svg"
            with open(os.path.join(projects_dir, cart_file), "w") as f:
                f.write(build_dynamic_cart(repo, idx))
            print(f"Generated dynamic card for {rname} -> {cart_file}")
        links.append(f'<a href="{repo["url"]}"><img src="./assets/projects/{cart_file}" width="32%" alt="{html.escape(rname)}"/></a>')

    block = (
        "<!-- PROJECTS:START -->\n"
        + "\n".join(links)
        + f'\n\n<sub>Click a project card to open it. <a href="https://github.com/{USERNAME}?tab=repositories">See all {repo_count} repos →</a></sub>\n'
        + "<!-- PROJECTS:END -->"
    )

    readme_path = os.path.join(ROOT, "README.md")
    with open(readme_path, "r") as f:
        readme = f.read()
    readme_new = re.sub(
        r"<!-- PROJECTS:START -->.*?<!-- PROJECTS:END -->",
        block,
        readme,
        flags=re.DOTALL,
    )
    if readme_new != readme:
        with open(readme_path, "w") as f:
            f.write(readme_new)
        print("Updated README.md pinned projects & repo count")


if __name__ == "__main__":
    sync()
