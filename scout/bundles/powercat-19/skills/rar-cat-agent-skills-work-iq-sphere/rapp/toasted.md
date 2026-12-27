---
name: "rar-cat-agent-skills-work-iq-sphere"
description: "Turn your Microsoft 365 work into an interactive 3D Work IQ sphere, a customer-safe view, and a matching PowerPoint slide."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/work_iq_sphere", "rar_sha256": "261d50ca70ad33a78976bfeb6ebeef3c1e85ca5a5ba8649df5dde9491474d31f", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "4.0.1", "author": "raemone", "tags": ["productivity", "work_iq", "microsoft_365", "data_visualization", "powerpoint"]}
---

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/work-iq-sphere/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `work_iq_sphere_agent.py` and embedded as the fenced Python below (sha256 261d50ca70ad33a7…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `work_iq_sphere_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/work-iq-sphere/
  Upstream author: raemone
  Upstream version: 2.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/work_iq_sphere',
    "version": '4.0.1',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/work-iq-sphere/',
        "upstream_version": '2.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '4a98c25ca97a133b',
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
