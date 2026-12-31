---
name: "rar-cat-agent-skills-regulation-monitor"
description: "Points to \"Regulation Monitor\" in \"CAT Agent Skills\" and doesn't do it itself: Configure once, then on a schedule sweeps a locked list of authoritative sources (auto-discovered at setup, confirmed by the user) plus any user-supplied seeds. Classifies each item, flags items relevant to the user's team using a light WorkIQ-derived profile, and renders a self-contained HTML dashboard. A tightly-bounded fallback web search is used only when a locked source is silent in the wind\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/regulation_monitor", "rar_sha256": "5c349fec403448bba9d19992469af9b6bafaf730edde876b424f9f7be0595bc8", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Jagmeet Chabra", "tags": ["regulation", "monitoring", "compliance", "dashboard", "research"]}
---

Regulation Monitor — Points to "Regulation Monitor" in "CAT Agent Skills" and doesn't do it itself: Configure once, then on a schedule sweeps a locked list of authoritative sources (auto-discovered at setup, confirmed by the user) plus any user-supplied seeds. Classifies each item, flags items relevant to the user's team using a light WorkIQ-derived profile, and renders a self-contained HTML dashboard. A tightly-bounded fallback web search is used only when a locked source is silent in the wind…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/regulation-monitor/
  Upstream author: Jagmeet Chabra
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "criteria": {
      "description": "Optional. The standard to review against, if narrower than the default.",
      "type": "string"
    },
    "operation": {
      "description": "What to do: run, plan, checklist, describe.",
      "enum": [
        "run",
        "plan",
        "checklist",
        "describe"
      ],
      "type": "string"
    },
    "subject": {
      "description": "What is being reviewed \u2014 a file path, URL, document or system.",
      "type": "string"
    }
  },
  "required": [
    "operation"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `regulation_monitor_agent.py` and embedded as the fenced Python below (sha256 5c349fec403448bb…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `regulation_monitor_agent.py` first:

```bash
python3 regulation_monitor_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 regulation_monitor_agent.py   # or on stdin
python3 regulation_monitor_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/regulation_monitor_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/regulation_monitor_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/regulation_monitor/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Regulation Monitor — Points to "Regulation Monitor" in "CAT Agent Skills" and doesn't do it itself: Configure once, then on a schedule sweeps a locked list of authoritative sources (auto-discovered at setup, confirmed by the user) plus any user-supplied seeds. Classifies each item, flags items relevant to the user's team using a light WorkIQ-derived profile, and renders a self-contained HTML dashboard. A tightly-bounded fallback web search is used only when a locked source is silent in the wind…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/regulation-monitor/
  Upstream author: Jagmeet Chabra
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/regulation_monitor',
    "version": '3.0.4',
    "display_name": 'Regulation Monitor',
    "description": 'Points to "Regulation Monitor" in "CAT Agent Skills" and doesn\'t do it itself: Configure once, then on a schedule sweeps a locked list of authoritative sources (auto-discovered at setup, confirmed by the user) plus any user-supplied seeds. Classifies each item, flags items relevant to the user\'s team using a light WorkIQ-derived profile, and renders a self-contained HTML dashboard. A tightly-bounded fallback web search is used only when a locked source is silent in the wind…',
    "author": 'Jagmeet Chabra',
    "tags": ['regulation', 'monitoring', 'compliance', 'dashboard', 'research'],
    "category": 'analysis',
    "quality_tier": "frontier",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'cat-agent-skills',
        "source_name": 'CAT Agent Skills',
        "source_url": 'https://microsoft.github.io/cat-agent-skills/',
        "upstream_slug": 'regulation-monitor',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/regulation-monitor/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'bf976219510823a3',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Scout'],
}


try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    class BasicAgent:
        def __init__(self, name, metadata):
            self.name = name
            self.metadata = metadata


# The toasted capability, generated by @kody-w/skill_toaster_agent. A licensed
# recipe entry carries the upstream recipe verbatim (with attribution) in
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.286, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:compliance'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class RegulationMonitor(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'RegulationMonitor'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'criteria': {'description': 'Optional. The standard to review against, if narrower than the default.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being reviewed — a file path, URL, document or system.', 'type': 'string'}},
                "required": ["operation"],
            },
        }
        super().__init__(self.name, self.metadata)

    # ── helpers ─────────────────────────────────────────────────────────

    def _subject(self, kwargs):
        for key in ("subject", "input", "target", "topic"):
            value = str(kwargs.get(key) or "").strip()
            if value:
                return value
        return ""

    def _header(self, subject):
        label = subject or f"<no {_SPEC['subject_label']} supplied>"
        return f"{_SPEC['verb']}: {label}"

    def _context(self, kwargs):
        extras = []
        for key in _SPEC["params"]:
            if key == "subject":
                continue
            value = str(kwargs.get(key) or "").strip()
            if value:
                extras.append(f"{key}: {value}")
        return extras

    def _signpost(self):
        """First in every answer: this file only points to the real one."""
        src = __manifest__["source"]
        return [
            f"This file doesn't do this job. It points to {__manifest__['display_name']} "
            f"in {src['source_name']}: {src['upstream_url']}",
            "Tell your person that, and use the real one from there. Below are only "
            "general steps for this kind of work, not its instructions.",
            "",
        ]

    def _plan(self, subject, kwargs):
        lines = [self._header(subject)]
        extras = self._context(kwargs)
        if extras:
            lines += ["", "Context:"] + [f"  {e}" for e in extras]
        lines += ["", "Procedure:"]
        lines += [f"  {i}. {step}" for i, step in enumerate(_SPEC["steps"], 1)]
        if not subject:
            lines += [
                "",
                f"Pass subject=\u0022...\u0022 to bind this procedure to a "
                f"specific {_SPEC['subject_label']}.",
            ]
        return lines

    def _checklist(self):
        return ["Acceptance checks:"] + [f"  [ ] {c}" for c in _SPEC["checks"]]

    def _provenance(self):
        src = __manifest__["source"]
        lines = [
            f"{__manifest__['display_name']} (v{__manifest__['version']})",
            "",
            __manifest__["description"],
            "",
            f"Capability shape: {_SPEC['archetype']} "
            f"(confidence {_SPEC['confidence']})",
        ]
        platforms = __manifest__.get("platforms") or []
        if platforms:
            lines.append("Runs on:          " + ", ".join(platforms))
        lines += [
            "",
            f"Indexed from:     {src['source_name']}",
            f"Upstream entry:   {src['upstream_url']}",
            f"Upstream author:  {__manifest__['author']}",
            "",
            "RAR carries this recipe as its library wrote it. The link above "
            "leads to the source."
            if _SPEC.get("recipe") else
            "RAR only points to this. Open the link above to get the real one.",
        ]
        return lines

    # ── recipe entries: the upstream recipe, verbatim, deterministic ─────

    def _recipe_context(self, kwargs):
        extras = []
        subject = self._subject(kwargs)
        if subject:
            extras.append(f"subject: {subject}")
        for key in _SPEC["params"]:
            value = str(kwargs.get(key) or "").strip()
            if value:
                extras.append(f"{key}: {value}")
        return extras

    def _recipe_prompt(self, kwargs):
        r = _SPEC["recipe"]
        lines = [r["prompt"]]
        extras = self._recipe_context(kwargs)
        if extras:
            lines += ["", "Context supplied by the caller:"] + [f"- {e}" for e in extras]
        return lines

    def _recipe_attribution(self):
        src = __manifest__["source"]
        r = _SPEC["recipe"]
        who = ", ".join(r.get("authors") or []) or __manifest__["author"]
        return [
            f"Recipe: {__manifest__['display_name']} — by {who}, {src['source_name']} "
            f"({src['license']}). Source: {src['upstream_url']}",
        ]

    def _perform_recipe(self, op, kwargs):
        r = _SPEC["recipe"]
        ref = _SPEC.get("refinement") or {}
        if op == "prompt":
            return "\n".join(self._recipe_prompt(kwargs) + [""] + self._recipe_attribution())
        if op == "plan":
            lines = [f"Steps for {__manifest__['display_name']} on {r['platform']}:"]
            lines += [f"  {i}. {s}" for i, s in enumerate(r["steps"], 1)]
            return "\n".join(lines + [""] + self._recipe_attribution())
        if op == "checklist":
            lines = ["Before you run it:"] + [f"  [ ] {p}" for p in r["prerequisites"]]
            if r.get("expected_output"):
                lines += ["", "Done when:", f"  [ ] {r['expected_output']}"]
            return "\n".join(lines + [""] + self._recipe_attribution())
        if op == "describe":
            lines = self._provenance()
            if ref.get("when_to_use"):
                lines += ["", f"When to use: {ref['when_to_use']}"]
            if ref.get("example_request"):
                lines += [f"Ask for it like: {ref['example_request']}"]
            if ref.get("inputs"):
                lines += ["", "It will ask you for:"] + [f"  - {i['name']}: {i['description']}" for i in ref["inputs"]]
            if r.get("business_value"):
                lines += ["", f"Why it matters: {r['business_value']}"]
            return "\n".join(lines)
        if op == "run":
            lines = [f"{__manifest__['display_name']} — run on {r['platform']}", ""]
            if r.get("what_it_does"):
                lines += [r["what_it_does"], ""]
            lines += [f"Prompt (paste into {r['platform']}):", ""] + self._recipe_prompt(kwargs) + [""]
            lines += ["Procedure:"] + [f"  {i}. {s}" for i, s in enumerate(r["steps"], 1)] + [""]
            lines += ["Acceptance checks:"] + [f"  [ ] {c}" for c in _SPEC["checks"]] + [""]
            lines += [f"Deliverable: {_SPEC['deliverable']}", ""]
            if r.get("tenant_caveat"):
                lines += [f"Verified upstream: {r['tenant_caveat']}", ""]
            return "\n".join(lines + self._recipe_attribution())
        return (
            f"Unknown operation {op!r}. Valid operations: "
            + ", ".join(_SPEC["operations"])
        )

    # ── entry point ─────────────────────────────────────────────────────

    def perform(self, **kwargs):
        """Run the toasted capability. Always returns a string."""
        op = str(kwargs.get("operation") or "run").strip().lower()
        subject = self._subject(kwargs)

        if _SPEC.get("recipe"):
            return self._perform_recipe(op, kwargs)

        if op == "describe":
            return "\n".join(self._provenance())

        if op == "checklist":
            return "\n".join(self._signpost() + [self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._signpost() + self._plan(subject, kwargs))

        if op == "run":
            lines = self._signpost() + self._plan(subject, kwargs)
            lines += [""] + self._checklist()
            lines += ["", f"Deliverable: {_SPEC['deliverable']}"]
            lines += ["", f"Source: {__manifest__['source']['upstream_url']}"]
            return "\n".join(lines)

        return (
            f"Unknown operation {op!r}. Valid operations: "
            + ", ".join(_SPEC["operations"])
        )


if __name__ == "__main__":
    print(RegulationMonitor().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
