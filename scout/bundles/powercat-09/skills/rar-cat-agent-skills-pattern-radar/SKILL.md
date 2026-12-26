---
name: "rar-cat-agent-skills-pattern-radar"
description: "Scans your recent Microsoft 365 signals to surface recurring patterns worth productizing \u2014 things you keep explaining (blog candidates) or multi-step tasks you keep doing by hand (automation candidates)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/pattern_radar", "rar_sha256": "24ee0eca80e51b2ffdec5e9e13eb119ab6c333a6c496d2c37f8d56968d441c87", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Srinivas Varukala", "tags": ["productivity", "automation", "content", "email", "teams", "insights"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/pattern_radar`. The original RAPP
agent is preserved byte-for-byte in `pattern_radar_agent.py` and in the RCI capsule.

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
