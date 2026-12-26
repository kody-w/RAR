---
name: "rar-cat-agent-skills-pattern-radar-automation"
description: "Twice a week, scans your recent Microsoft 365 signals and posts a Teams summary of recurring patterns worth productizing \u2014 things you keep explaining (blog candidates) and multi-step tasks you keep doing by hand (automation candidates). Read-only and privacy-aware."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/pattern_radar_automation", "rar_sha256": "ebf98f34af392520aac948ac4d8d1dd8e92f7cb247fcead99bccbbc4e0d1ee1f", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Srinivas Varukala", "tags": ["automation", "productivity", "teams", "email", "content", "insights"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/pattern_radar_automation`. The original RAPP
agent is preserved byte-for-byte in `pattern_radar_automation_agent.py` and in the RCI capsule.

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

Pattern Radar (Scheduled) — Twice a week, scans your recent Microsoft 365 signals and posts a Teams summary of recurring patterns worth productizing — things you keep explaining (blog candidates) and multi-step tasks you keep doing by hand (automation candidates). Read-only and privacy-aware.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/pattern-radar-automation/
  Upstream author: Srinivas Varukala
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
    "audience": {
      "description": "Optional. Who reads it \u2014 this drives register, length and what can be assumed.",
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
      "description": "What to produce, and about what.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `pattern_radar_automation_agent.py` and embedded as the fenced Python below (sha256 ebf98f34af392520…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `pattern_radar_automation_agent.py` first:

```bash
python3 pattern_radar_automation_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 pattern_radar_automation_agent.py   # or on stdin
python3 pattern_radar_automation_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/pattern_radar_automation_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/pattern_radar_automation_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/pattern_radar_automation/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Pattern Radar (Scheduled) — Twice a week, scans your recent Microsoft 365 signals and posts a Teams summary of recurring patterns worth productizing — things you keep explaining (blog candidates) and multi-step tasks you keep doing by hand (automation candidates). Read-only and privacy-aware.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/pattern-radar-automation/
  Upstream author: Srinivas Varukala
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/pattern_radar_automation',
    "version": '3.0.3',
    "display_name": 'Pattern Radar (Scheduled)',
    "description": 'Twice a week, scans your recent Microsoft 365 signals and posts a Teams summary of recurring patterns worth productizing — things you keep explaining (blog candidates) and multi-step tasks you keep doing by hand (automation candidates). Read-only and privacy-aware.',
    "author": 'Srinivas Varukala',
    "tags": ['automation', 'productivity', 'teams', 'email', 'content', 'insights'],
    "category": 'productivity',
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
        "upstream_slug": 'pattern-radar-automation',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/pattern-radar-automation/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8614d273b0009475',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Scout'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.421, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:email'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class PatternRadarAutomation(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PatternRadarAutomation'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'audience': {'description': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to produce, and about what.', 'type': 'string'}},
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
    print(PatternRadarAutomation().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
