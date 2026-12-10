"""Intake sorter: one controller that sorts every agent submission the same way, using RAR's existing pieces.

For each submission, in order:
  1. it lands in incubator/ only (incubator/agents/@publisher/<file>), never on a main shelf;
  2. it is sorted to exactly one existing shelf (a registry category) by what it does;
  3. duplicate check: the same name, near-duplicate code, or the same job as an entry
     (scripts/check_near_duplicates.py) gives "merge with X", not a second copy;
  4. the shared fields are checked (scripts/rar_resolve.py; missing ones are listed) and the
     security scan runs (build_registry.py DANGEROUS_PATTERNS; risky code is held);
  5. one plain answer: "accepted to staging", "merge with X", "fix these N things", or a question
     when the shelf is unclear. Every decision is appended to state/intake_log.jsonl.

It never merges, never notarizes and never moves anything to agents/. That stays Kody's review
(the proven-winner rule); notarization stays the GitHub Issue workflow.

Standard library only. Usage:
  python scripts/intake_sorter_agent.py <agent.py> [...]      sort files (lands copies in incubator/)
  python scripts/intake_sorter_agent.py --incubator            sort what is in incubator/agents (report)
  python scripts/intake_sorter_agent.py --issue-event <event.json>   sort an Issue submission, print the answer
"""
from __future__ import annotations

import ast
import json
import re
import shutil
import sys
import time
from pathlib import Path

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/intake_sorter",
    "version": "1.0.0",
    "display_name": "Intake sorter",
    "description": "Sorts each agent submission into incubator/, one shelf, a duplicate check, a field and safety check, and one plain answer.",
    "author": "KodySI",
    "tags": ["registry", "intake", "review"],
    "category": "meta",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "platforms": ["rapp-brainstem"],
}

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

import check_near_duplicates as near  # noqa: E402
import rar_resolve  # noqa: E402

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    class BasicAgent:
        def __init__(self, name=None, metadata=None):
            self.name, self.metadata = name, metadata or {}

CODE_SIMILAR = 0.85      # shingle overlap that counts as the same code
SHELF_MARGIN = 1.25      # the best shelf must beat the next one by this much
VAGUE_SHELVES = {"general", "uncategorized", ""}


def _dangerous_patterns():
    try:
        from build_registry import DANGEROUS_PATTERNS
        return DANGEROUS_PATTERNS
    except Exception:
        return []


def manifest_of(code: str) -> dict | None:
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return None
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "__manifest__" for t in node.targets):
            try:
                return ast.literal_eval(node.value)
            except (TypeError, ValueError):
                return None
    return None


def _shingles(code: str) -> set:
    toks = re.findall(r"[A-Za-z_][A-Za-z0-9_]*|\S", re.sub(r"#.*", "", code))
    return {" ".join(toks[i:i + 5]) for i in range(max(0, len(toks) - 4))}


class Sorter:
    def __init__(self, root: Path = ROOT, log: Path | None = None):
        self.root = Path(root)
        self.log = log or self.root / "state" / "intake_log.jsonl"
        reg = json.loads((self.root / "registry.json").read_text(encoding="utf-8"))
        self.agents = [a for a in reg.get("agents", []) if a.get("name")]
        self.shelves = sorted({a.get("category") for a in self.agents if a.get("category")} - VAGUE_SHELVES)
        self.profiles = [near.profile(a) for a in self.agents]

    # 2. one shelf
    def shelf(self, m: dict) -> tuple[str | None, list]:
        declared = m.get("category")
        if declared in self.shelves:
            return declared, []
        words = near.tokens(" ".join([m.get("description", ""), m.get("display_name", ""), " ".join(m.get("tags") or [])]))
        score = {}
        for a, p in zip(self.agents, self.profiles):
            c = a.get("category")
            if c in self.shelves:
                score[c] = score.get(c, 0) + len(words & p["desc_tokens"])
        ranked = sorted(score.items(), key=lambda kv: -kv[1])
        if ranked and ranked[0][1] > 0 and (len(ranked) == 1 or ranked[0][1] >= SHELF_MARGIN * max(ranked[1][1], 1)):
            return ranked[0][0], []
        return None, [c for c, _ in ranked[:3]] or self.shelves[:3]

    # 3. duplicates
    def duplicate(self, m: dict, code: str) -> tuple[str | None, str | None]:
        name = m.get("name")
        if any(a["name"] == name for a in self.agents):
            return name, "the same name is already in RAR"
        mine = _shingles(code)
        for a in self.agents:
            f = self.root / "api" / "v1" / "agent" / f"{rar_resolve.agent_id(a['name'])}.py"
            if mine and f.exists():
                theirs = _shingles(f.read_text(encoding="utf-8", errors="replace"))
                if theirs and len(mine & theirs) / len(mine | theirs) >= CODE_SIMILAR:
                    return a["name"], "the code is nearly the same"
        p = near.profile(m)
        for q in self.profiles:
            hit = near.rhyme(p, q)
            if hit and not near.declared(p, q):
                return q["name"], "it does the same job (shares: %s)" % ", ".join(hit["shared"][:5])
        return None, None

    # 4. fields + security
    def fixes(self, m: dict, code: str) -> tuple[list, list]:
        f = rar_resolve.entry_fields(dict(m, status=m.get("status") or "staging"))
        fixes = ["add the field %s to __manifest__" % k.replace("one_line", "description") for k in f["missing"]]
        fixes += ["make the description one line of %d characters or fewer" % rar_resolve.ONE_LINE_MAX
                  for _ in f["problems"]]
        risky = []
        for pattern, label in _dangerous_patterns():
            if re.search(pattern, code):
                risky.append(label)
        return fixes, risky

    def sort(self, code: str, filename: str, submitter: str = "") -> dict:
        m = manifest_of(code)
        if not m or not str(m.get("name", "")).startswith("@") or "/" not in str(m.get("name", "")):
            decision = {"outcome": "fix", "fixes": ["add a __manifest__ with a name like @you/my_agent"]}
            return self._answer(decision, None, filename, submitter)
        # 1. incubator only
        pub = m["name"].split("/")[0]
        dest = self.root / "incubator" / "agents" / pub / Path(filename).name
        dest.parent.mkdir(parents=True, exist_ok=True)
        if not dest.exists() or dest.read_text(encoding="utf-8") != code:
            dest.write_text(code, encoding="utf-8")
        shelf, choices = self.shelf(m)
        dup, why = self.duplicate(m, code)
        fixes, risky = self.fixes(m, code)
        if dup:
            decision = {"outcome": "merge", "merge_with": dup, "why": why}
        elif risky:
            decision = {"outcome": "hold", "fixes": ["remove risky code: %s" % r for r in risky] + fixes}
        elif fixes:
            decision = {"outcome": "fix", "fixes": fixes}
        elif not shelf:
            decision = {"outcome": "ask", "choices": choices}
        else:
            decision = {"outcome": "accept"}
        decision.update({"shelf": shelf, "incubator_path": dest.relative_to(self.root).as_posix()})
        return self._answer(decision, m, filename, submitter)

    def _answer(self, d: dict, m: dict | None, filename: str, submitter: str) -> dict:
        o = d["outcome"]
        if o == "accept":
            line = "Accepted to staging on the %s shelf. It waits in incubator/ for Kody's review." % d["shelf"]
        elif o == "merge":
            line = "Merge with %s: %s. Send your change as an update to it, not a second copy." % (d["merge_with"], d["why"])
        elif o == "ask":
            line = "Which shelf fits it best: %s? Set category in __manifest__ to one of these." % ", ".join(d["choices"])
        else:
            n = len(d["fixes"])
            line = "Fix these %d thing%s, then send it again: %s." % (n, "" if n == 1 else "s", "; ".join(d["fixes"]))
            if o == "hold":
                line = "Held for safety. " + line
        d["line"] = line
        record = {"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "file": Path(filename).name,
                  "name": (m or {}).get("name"), "submitter": submitter, **d}
        self.log.parent.mkdir(parents=True, exist_ok=True)
        with open(self.log, "a", encoding="utf-8") as f:   # append-only: never rewritten
            f.write(json.dumps(record, sort_keys=True) + "\n")
        return record


class IntakeSorterAgent(BasicAgent):
    def __init__(self):
        self.name = "IntakeSorter"
        self.metadata = {
            "name": self.name,
            "description": __manifest__["description"],
            "parameters": {"type": "object", "properties": {
                "code": {"type": "string", "description": "The submitted agent file."},
                "filename": {"type": "string", "description": "Its file name, like my_agent.py."}},
                "required": ["code", "filename"]},
        }
        super().__init__(self.name, self.metadata)

    def perform(self, code="", filename="submitted_agent.py", **kwargs):
        return Sorter().sort(code, filename, kwargs.get("submitter", ""))["line"]


def _issue_code(event: dict) -> tuple[str, str, str]:
    issue = event.get("issue") or {}
    body = issue.get("body") or ""
    user = (issue.get("user") or {}).get("login", "")
    m = re.search(r"```(?:python|py)\s*\n(.*?)```", body, re.S)
    code = m.group(1) if m else ""
    if not code:
        try:
            data = json.loads(re.search(r"```json\s*\n(.*?)```", body, re.S).group(1))
            code = (data.get("artifact") or data.get("payload") or {}).get("code", "") or data.get("code", "")
        except Exception:
            code = ""
    man = manifest_of(code) or {}
    slug = str(man.get("name", "submitted")).split("/")[-1]
    return code, f"{slug}_agent.py" if not slug.endswith("_agent") else f"{slug}.py", user


def main(argv: list[str]) -> int:
    s = Sorter()
    if argv[:1] == ["--issue-event"]:
        code, filename, user = _issue_code(json.loads(Path(argv[1]).read_text(encoding="utf-8")))
        if not code:
            print("No agent code in this issue; nothing sorted.")
            return 0
        print(s.sort(code, filename, user)["line"])
        return 0
    files = argv
    if argv[:1] == ["--incubator"]:
        s.log = Path("/dev/null") if len(argv) < 2 or argv[1] != "--log" else s.log
        files = sorted(str(p) for p in (ROOT / "incubator" / "agents").rglob("*_agent.py"))
    for f in files:
        r = s.sort(Path(f).read_text(encoding="utf-8"), Path(f).name)
        print(f"{Path(f).name}: {r['line']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
