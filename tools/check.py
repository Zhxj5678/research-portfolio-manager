"""Offline checks for the release layout, links, and evaluation cases."""

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NAME = "research-portfolio-manager"
SKILL = ROOT / "skills" / NAME


def require(ok, message):
    if not ok:
        raise SystemExit(message)


def main():
    body = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    header = body.split("---\n", 2)
    require(len(header) == 3 and not header[0], "Missing frontmatter")
    fields = dict(re.findall(r"^([a-z]+): (.+)$", header[1], re.M))
    require(fields.get("name") == NAME, "Skill name mismatch")
    require(0 < len(fields.get("description", "")) <= 1024, "Invalid description")
    ui = (SKILL / "agents/openai.yaml").read_text(encoding="utf-8")
    require("$" + NAME in ui, "Default prompt must name the skill")

    for doc in [ROOT / "README.md", ROOT / "README.zh-CN.md", SKILL / "SKILL.md",
                *SKILL.glob("references/*.md")]:
        text = doc.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)]+)\)", text):
            if link.startswith("https://"):
                continue
            target = (doc.parent / link.partition("#")[0]).resolve()
            require(target.is_relative_to(ROOT) and target.exists(), f"Bad link: {link}")

    data = json.loads((ROOT / "evals/evals.json").read_text(encoding="utf-8"))
    require(data["skill_name"] == NAME, "Wrong evaluation target")
    seen = set()
    for case in data["evals"]:
        require(isinstance(case["id"], int) and case["id"] not in seen, "Invalid ID")
        seen.add(case["id"])
        require(case["prompt"].strip() and case["expected_output"].strip(), "Empty case")
        checks = case["assertions"]
        require(isinstance(checks, list) and checks and all(c.strip() for c in checks),
                "Missing assertions")
    require(seen, "No cases")
    print(f"Layout and local links OK; {len(seen)} cases parsed (not model-tested).")


if __name__ == "__main__":
    main()
