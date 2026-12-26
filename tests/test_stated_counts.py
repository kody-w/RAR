"""A number about RAR is right, or it isn't written down. (Taken over from the AIBAST library, where the same thing happened.)

On 26 December 2026 the FAQ said 133 agents, the pitch 138, the file that AIs read 180, and the README 1,798. RAR had 401.
A page that shows a count reads it from the registry when it opens. A page from another day says which day that was.
"""
import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
READ = sorted([*ROOT.glob("*.html"), *ROOT.glob("*.md"), ROOT / "llms.txt", *(ROOT / "docs").glob("*.html"), ROOT / "cards" / "index.html"])
# Sentences that count something else than what RAR has.
OTHER = ("instantiate 50 agents at startup", "~5,000 agents with zero changes", "Beyond 5,000 agents",
         "10,000 publishers × 100 agents each = 1,000,000 agents", "On 2026-11-29 the 41 stacks")
COUNT = re.compile(r"(?<![\w.#/-])(\d[\d,]{1,6})\+? (agents|publishers|categories|stacks)\b", re.I)


def true_counts():
    reg = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))
    agents, stacks = reg["agents"], reg["stack_packs"]
    away = sum(1 for a in agents if (a.get("source") or {}).get("aggregated"))
    gated = sum(1 for a in agents if a.get("type") == "stub")
    return {"agents": {len(agents), len(agents) - gated, away, len(agents) - away, len(agents) - away - gated},
            "publishers": {len({a["name"].split("/")[0] for a in agents})},
            "categories": {len({a["category"] for a in agents})},
            "stacks": {len(stacks), sum(1 for p in stacks if p["status"] == "current")}}


@pytest.mark.parametrize("page", READ, ids=lambda p: p.relative_to(ROOT).as_posix())
def test_a_stated_count_is_the_real_one(page):
    raw = page.read_text(encoding="utf-8")
    if "data-as-of=" in raw or page.name.startswith(("CENSUS", "CHANGELOG")):
        return
    text = re.sub(r"<(script|style)\b.*?</\1>|<!--.*?-->", " ", raw, flags=re.S | re.I) if page.suffix == ".html" else raw
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", text) if page.suffix == ".html" else text)
    for other in OTHER:
        text = text.replace(other, "")
    true, wrong = true_counts(), []
    for found in COUNT.finditer(text):
        if int(found[1].replace(",", "")) not in true[found[2].lower()]:
            wrong.append(text[max(0, found.start() - 40):found.end() + 30])
    assert not wrong, f"{page.name} states a count that isn't RAR's: {wrong}"


REFUSES = ("RAR refuses a file that calls os.system(), opens the computer's own password or settings files (/etc, /proc, .env, .ssh, passwd), "
           "or has a password or key written into it. It allows eval(), exec() and starting other programs.")


@pytest.mark.parametrize("page", ["faq.html", "CONTRIBUTING.md"])
def test_a_page_says_what_the_builder_really_refuses(page):
    """On 26 December 2026 both pages said that RAR refuses eval, exec and subprocess. It allowed them, and 43 of
    its own 137 agents call subprocess. Who changes DANGEROUS_PATTERNS changes this sentence, here and on both pages."""
    from build_registry import CAPABILITY_PATTERNS, DANGEROUS_PATTERNS
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>|`", "", (ROOT / page).read_text(encoding="utf-8")))
    assert text.count(REFUSES) == 1
    refused = ["os.system('x')", "open('/etc/passwd')", "password = 'abcdefgh'"]
    assert [sum(bool(re.search(p, code)) for p, _ in DANGEROUS_PATTERNS) for code in refused] == [1, 1, 1] and len(DANGEROUS_PATTERNS) == 3
    assert all(any(re.search(p, code) for p, _ in CAPABILITY_PATTERNS) for code in ("exec('x')", "eval('x')"))
