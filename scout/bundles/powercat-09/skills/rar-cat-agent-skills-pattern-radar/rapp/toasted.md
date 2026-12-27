---
name: "rar-cat-agent-skills-pattern-radar"
description: "Scans your recent Microsoft 365 signals to surface recurring patterns worth productizing \u2014 things you keep explaining (blog candidates) or multi-step tasks you keep doing by hand (automation candidates)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/pattern_radar", "rar_sha256": "24ee0eca80e51b2ffdec5e9e13eb119ab6c333a6c496d2c37f8d56968d441c87", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Srinivas Varukala", "tags": ["productivity", "automation", "content", "email", "teams", "insights"]}
---

Pattern Radar — Scans your recent Microsoft 365 signals to surface recurring patterns worth productizing — things you keep explaining (blog candidates) or multi-step tasks you keep doing by hand (automation candidates).

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/pattern-radar/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `pattern_radar_agent.py` and embedded as the fenced Python below (sha256 24ee0eca80e51b2f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `pattern_radar_agent.py` first:

```bash
python3 pattern_radar_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 pattern_radar_agent.py   # or on stdin
python3 pattern_radar_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/pattern_radar_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/pattern_radar_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/pattern_radar/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Pattern Radar — Scans your recent Microsoft 365 signals to surface recurring patterns worth productizing — things you keep explaining (blog candidates) or multi-step tasks you keep doing by hand (automation candidates).

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/pattern-radar/
  Upstream author: Srinivas Varukala
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/pattern_radar',
    "version": '3.0.3',
    "display_name": 'Pattern Radar',
    "description": 'Scans your recent Microsoft 365 signals to surface recurring patterns worth productizing — things you keep explaining (blog candidates) or multi-step tasks you keep doing by hand (automation candidates).',
    "author": 'Srinivas Varukala',
    "tags": ['productivity', 'automation', 'content', 'email', 'teams', 'insights'],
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
        "upstream_slug": 'pattern-radar',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/pattern-radar/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '7cf8673aaf166cca',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:email'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class PatternRadar(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PatternRadar'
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
    print(PatternRadar().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
