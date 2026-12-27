---
name: "rar-cat-agent-skills-bc-dimensions-policy-designer"
description: "Turn Business Central reporting needs into a dimension policy with defaults, restrictions, tradeoffs, and sandbox validation scenarios."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/bc_dimensions_policy_designer", "rar_sha256": "007ed9f32b5a08c1ab4fea879b4e3e9a54417216b37858eebfc5ebba6cdeeacf", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.1", "author": "Fernando Artigas", "tags": ["business_central", "finance", "dimensions", "configuration"]}
---

BC Dimensions Policy Designer — Turn Business Central reporting needs into a dimension policy with defaults, restrictions, tradeoffs, and sandbox validation scenarios.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/bc-dimensions-policy-designer/
  Upstream author: Fernando Artigas
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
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
      "description": "The input to convert \u2014 path, URL or payload.",
      "type": "string"
    },
    "target_format": {
      "description": "Optional. The desired output format.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `bc_dimensions_policy_designer_agent.py` and embedded as the fenced Python below (sha256 007ed9f32b5a08c1…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `bc_dimensions_policy_designer_agent.py` first:

```bash
python3 bc_dimensions_policy_designer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 bc_dimensions_policy_designer_agent.py   # or on stdin
python3 bc_dimensions_policy_designer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/bc_dimensions_policy_designer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/bc_dimensions_policy_designer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/bc_dimensions_policy_designer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
BC Dimensions Policy Designer — Turn Business Central reporting needs into a dimension policy with defaults, restrictions, tradeoffs, and sandbox validation scenarios.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/bc-dimensions-policy-designer/
  Upstream author: Fernando Artigas
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/bc_dimensions_policy_designer',
    "version": '2.1.1',
    "display_name": 'BC Dimensions Policy Designer',
    "description": 'Turn Business Central reporting needs into a dimension policy with defaults, restrictions, tradeoffs, and sandbox validation scenarios.',
    "author": 'Fernando Artigas',
    "tags": ['business_central', 'finance', 'dimensions', 'configuration'],
    "category": 'general',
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
        "upstream_slug": 'bc-dimensions-policy-designer',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/bc-dimensions-policy-designer/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '4bbbb08a918af2d5',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork'],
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
_SPEC = {'archetype': 'convert', 'checks': ['Record counts reconcile between input and output.', 'Every unmapped field is listed with its disposition.', 'A round-trip on the sample is lossless, or the loss is documented and intended.', 'The conversion is rerunnable and produces identical output.'], 'confidence': 1.0, 'deliverable': 'Converted output plus a mapping table, an unmapped-field list, and a reconciliation showing nothing was lost silently.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The input to convert — path, URL or payload.', 'target_format': 'Optional. The desired output format.'}, 'refined_by': 'rules', 'signals': ['word:into'], 'steps': ['Characterise the input completely before writing any mapping: schema, encoding, size, and every optional field actually present.', 'Define the target contract with the same rigour, including what the consumer requires versus merely accepts.', 'Map field by field, and write down the fields with no counterpart — silent drops are how conversions lose data.', 'Decide the policy for the unmappable: fail, default, or carry through as an extension. Never drop by accident.', 'Convert a representative sample first and diff it against the input on the fields that matter.', 'Run the whole set, then reconcile counts and checksums between input and output.'], 'subject_label': 'input to convert', 'verb': 'Convert'}


class BcDimensionsPolicyDesigner(BasicAgent):
    """Convert agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BcDimensionsPolicyDesigner'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The input to convert — path, URL or payload.', 'type': 'string'}, 'target_format': {'description': 'Optional. The desired output format.', 'type': 'string'}},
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
    print(BcDimensionsPolicyDesigner().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
