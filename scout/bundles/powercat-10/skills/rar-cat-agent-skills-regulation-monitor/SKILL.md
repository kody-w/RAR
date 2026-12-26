---
name: "rar-cat-agent-skills-regulation-monitor"
description: "Configure once, then on a schedule sweeps a locked list of authoritative sources (auto-discovered at setup, confirmed by the user) plus any user-supplied seeds. Classifies each item, flags items relevant to the user's team using a light WorkIQ-derived profile, and renders a self-contained HTML dashboard. A tightly-bounded fallback web search is used only when a locked source is silent in the wind\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/regulation_monitor", "rar_sha256": "90b6858f31a2665cee3f137beae2d72a099c19a55400085857fca8a491d0dbb9", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Jagmeet Chabra", "tags": ["regulation", "monitoring", "compliance", "dashboard", "research"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/regulation_monitor`. The original RAPP
agent is preserved byte-for-byte in `regulation_monitor_agent.py` and in the RCI capsule.

When Scout can execute local files, resolve this skill directory and run:

```bash
python3 scripts/run_agent.py --preflight
echo '{}' | python3 scripts/run_agent.py
```

Pass the real JSON arguments instead of `{}`. The runner verifies the linked
agent SHA-256 before importing it. If preflight reports a host dependency that
Scout cannot satisfy, use the `brainstem_chat` MCP tool to run the canonical
agent in the user's Brainstem. Never paraphrase the factory or agent into a new
implementation. The generic direct-file commands in the generated Toaster
section are recovery guidance; Scout should prefer the verified runner.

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
