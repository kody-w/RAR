---
name: "rar-cat-agent-skills-work-iq-sphere"
description: "Turn your Microsoft 365 work into an interactive 3D Work IQ sphere, a customer-safe view, and a matching PowerPoint slide."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/work_iq_sphere", "rar_sha256": "488cd90b7178e9e2f0ad5358a2bc92e8357f7ddcf7049612bfa2633912fb6608", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "4.0.0", "author": "raemone", "tags": ["productivity", "work_iq", "microsoft_365", "data_visualization", "powerpoint"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/work_iq_sphere`. The original RAPP
agent is preserved byte-for-byte in `work_iq_sphere_agent.py` and in the RCI capsule.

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

Work IQ Sphere — Turn your Microsoft 365 work into an interactive 3D Work IQ sphere, a customer-safe view, and a matching PowerPoint slide.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#work-iq-sphere
  Upstream author: raemone
  Upstream version: 2.0.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `work_iq_sphere_agent.py` and embedded as the fenced Python below (sha256 488cd90b7178e9e2…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `work_iq_sphere_agent.py` first:

```bash
python3 work_iq_sphere_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 work_iq_sphere_agent.py   # or on stdin
python3 work_iq_sphere_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/work_iq_sphere_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/work_iq_sphere_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/work_iq_sphere/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Work IQ Sphere — Turn your Microsoft 365 work into an interactive 3D Work IQ sphere, a customer-safe view, and a matching PowerPoint slide.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#work-iq-sphere
  Upstream author: raemone
  Upstream version: 2.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/work_iq_sphere',
    "version": '4.0.0',
    "display_name": 'Work IQ Sphere',
    "description": 'Turn your Microsoft 365 work into an interactive 3D Work IQ sphere, a customer-safe view, and a matching PowerPoint slide.',
    "author": 'raemone',
    "tags": ['productivity', 'work_iq', 'microsoft_365', 'data_visualization', 'powerpoint'],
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
        "upstream_slug": 'work-iq-sphere',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#work-iq-sphere',
        "upstream_version": '2.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '9f966e540c50d880',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio', 'Scout'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.667, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:powerpoint'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class WorkIqSphere(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WorkIqSphere'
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
    print(WorkIqSphere().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
