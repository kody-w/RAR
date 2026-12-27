---
name: "rar-cat-agent-skills-regulation-monitor"
description: "Configure once, then on a schedule sweeps a locked list of authoritative sources (auto-discovered at setup, confirmed by the user) plus any user-supplied seeds. Classifies each item, flags items relevant to the user's team using a light WorkIQ-derived profile, and renders a self-contained HTML dashboard. A tightly-bounded fallback web search is used only when a locked source is silent in the wind\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/regulation_monitor", "rar_sha256": "90b6858f31a2665cee3f137beae2d72a099c19a55400085857fca8a491d0dbb9", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Jagmeet Chabra", "tags": ["regulation", "monitoring", "compliance", "dashboard", "research"]}
---

Regulation Monitor — Configure once, then on a schedule sweeps a locked list of authoritative sources (auto-discovered at setup, confirmed by the user) plus any user-supplied seeds. Classifies each item, flags items relevant to the user's team using a light WorkIQ-derived profile, and renders a self-contained HTML dashboard. A tightly-bounded fallback web search is used only when a locked source is silent in the wind…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `regulation_monitor_agent.py` and embedded as the fenced Python below (sha256 90b6858f31a2665c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `regulation_monitor_agent.py` first:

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
Regulation Monitor — Configure once, then on a schedule sweeps a locked list of authoritative sources (auto-discovered at setup, confirmed by the user) plus any user-supplied seeds. Classifies each item, flags items relevant to the user's team using a light WorkIQ-derived profile, and renders a self-contained HTML dashboard. A tightly-bounded fallback web search is used only when a locked source is silent in the wind…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.3',
    "display_name": 'Regulation Monitor',
    "description": "Configure once, then on a schedule sweeps a locked list of authoritative sources (auto-discovered at setup, confirmed by the user) plus any user-supplied seeds. Classifies each item, flags items relevant to the user's team using a light WorkIQ-derived profile, and renders a self-contained HTML dashboard. A tightly-bounded fallback web search is used only when a locked source is silent in the wind…",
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
            "RAR indexes this capability and implements its method; the "
            "upstream library remains the authority for its own instructions. "
            "Open the link above to get those from the source.",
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
            return "\n".join([self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._plan(subject, kwargs))

        if op == "run":
            lines = self._plan(subject, kwargs)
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
