---
name: "rar-cat-agent-skills-bc-dimensions-policy-designer"
description: "Turn Business Central reporting needs into a dimension policy with defaults, restrictions, tradeoffs, and sandbox validation scenarios."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/bc_dimensions_policy_designer", "rar_sha256": "007ed9f32b5a08c1ab4fea879b4e3e9a54417216b37858eebfc5ebba6cdeeacf", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.1", "author": "Fernando Artigas", "tags": ["business_central", "finance", "dimensions", "configuration"]}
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
