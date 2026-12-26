---
name: "rar-cat-agent-skills-bc-dimensions-policy-designer"
description: "Turn Business Central reporting needs into a dimension policy with defaults, restrictions, tradeoffs, and sandbox validation scenarios."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/bc_dimensions_policy_designer", "rar_sha256": "f965846fba1c72e4eab7ff10c898ac8500835486ec23fdc6a72b0de5260a61cf", "source_kind": "rar-agent", "source_commit": "ee40fb51f0347d0d813ad3d4deb80eaacb3a7509", "version": "2.1.0", "author": "Fernando Artigas", "tags": ["business_central", "finance", "dimensions", "configuration"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/bc_dimensions_policy_designer`. The original RAPP
agent is preserved byte-for-byte in `bc_dimensions_policy_designer_agent.py` and in the RCI capsule.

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#bc-dimensions-policy-designer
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `bc_dimensions_policy_designer_agent.py` and embedded as the fenced Python below (sha256 f965846fba1c72e4…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `bc_dimensions_policy_designer_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#bc-dimensions-policy-designer
  Upstream author: Fernando Artigas
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/bc_dimensions_policy_designer',
    "version": '2.1.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#bc-dimensions-policy-designer',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '4c9cf60f7af14012',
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
