"""Collect what the site in docs/ needs: the saved demo output as JSON, plus
copies of the landscape and logos. Run after ./run-all.sh.

    python3 tools/build_site_data.py
"""
import json
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ORG = "https://github.com/AAI-Society"

DEMOS = [
    ("01-proof-of-control", "Proof-of-Control", "The standard", True,
     "Evidence that an AI agent stayed within the controls it was given.",
     "Eleven attacks on an agent's evidence trail. Each one succeeds without the requirement and stops with it.",
     [("Standard", f"{ORG}/ov-poc-standard"), ("Reference implementation", f"{ORG}/ov-poc-standard/tree/master/impl")]),
    ("02-vsla", "VSLA", "Disclosure", True,
     "On what basis should one machine believe another machine's bug report?",
     "The sender claims a level. The receiver computes one. The same signed report verifies at L2 with a platform receipt and at L1 without.",
     [("Specification", f"{ORG}/vsla"), ("Paper", f"{ORG}/vsla/blob/main/paper/vsla.pdf")]),
    ("03-transit", "transit", "C4 Authorization", False,
     "Signing the bytes is not signing the deed.",
     "One signed request. The policy engine approves a transfer to one account; the backend pays another.",
     [("Repository", f"{ORG}/transit"), ("Paper", f"{ORG}/transit/blob/main/paper/main.pdf")]),
    ("04-ephemeris", "ephemeris", "Evidence and audit", False,
     "Internal consistency is not evidence.",
     "A rewritten log passes every internal check. Only a root someone else already holds catches it.",
     [("Repository", f"{ORG}/ephemeris"), ("Paper", f"{ORG}/ephemeris/blob/main/paper/main.pdf")]),
    ("05-parallax", "parallax", "C6 Security", False,
     "Which parties must you still trust, and for how long would you not know?",
     "A hardware enclave still leaves five parties to trust. Four of them you would never catch.",
     [("Repository", f"{ORG}/parallax"), ("Paper", f"{ORG}/parallax/blob/main/paper/main.pdf")]),
    ("06-occultation", "occultation", "C5 Identity", False,
     "What does unlinkability cost per action, and what breaks when it runs out?",
     "Ordinary patch drift splits a fleet of 120 until one host is alone. Then the credential pool runs dry under load.",
     [("Repository", f"{ORG}/occultation"), ("Paper", f"{ORG}/occultation/blob/main/paper/main.pdf")]),
    ("07-spectrum", "spectrum", "C1 Provenance", False,
     "A digest is a change detector, not a checkable claim.",
     "It catches a tool that changes after approval. It does not catch poisoned content, and it says so.",
     [("Repository", f"{ORG}/spectrum"), ("Paper", f"{ORG}/spectrum/blob/main/paper/main.pdf")]),
    ("08-poc-audit", "poc-audit", "Evidence and audit", False,
     "What actually backs each claim in an evidence record.",
     "A record that passes validation, audited field by field: 2 established, 1 asserted, the rest unchecked.",
     [("Repository", f"{ORG}/poc-audit")]),
]

out = []
for folder, name, domain, keystone, tagline, caption, links in DEMOS:
    lines = (ROOT / "demos" / folder / "output.txt").read_text().strip("\n").split("\n")
    out.append({
        "id": folder, "num": folder[:2], "name": name, "domain": domain, "keystone": keystone,
        "tagline": tagline, "caption": caption, "lines": lines,
        "links": [{"label": l, "href": h} for l, h in links]
        + [{"label": "Run script", "href": f"{ORG}/demos/blob/main/demos/{folder}/run.sh"},
           {"label": "Full output", "href": f"{ORG}/demos/blob/main/demos/{folder}/output.txt"}],
    })

docs = ROOT / "docs"
(docs / "data").mkdir(parents=True, exist_ok=True)
(docs / "media").mkdir(parents=True, exist_ok=True)
(docs / "data" / "demos.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
for src in ["landscape/landscape.svg", "assets/advanced-ai-society-logo-offwhite.svg",
            "assets/advanced-ai-society-logo-mark-offwhite.svg", "assets/reel-poster.png"]:
    shutil.copy(ROOT / src, docs / "media" / Path(src).name)
print(f"wrote docs/data/demos.json ({len(out)} demos) and copied media")
