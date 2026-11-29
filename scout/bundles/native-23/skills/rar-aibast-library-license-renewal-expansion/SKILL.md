---
name: "rar-aibast-library-license-renewal-expansion"
description: "Streamline subscription renewal management and expansion planning, turning risk into growth opportunities while increasing win probability."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/license_renewal_expansion", "rar_sha256": "86e73d6d7c46ed3b2a16c356013cbb49af56b8a0b249c6774378916f4e407449", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["license", "renewal", "expansion", "churn", "revenue", "saas"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/license_renewal_expansion`. The original RAPP
agent is preserved byte-for-byte in `license_renewal_expansion_agent.py` and in the RCI capsule.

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

License Renewal and Expansion Agent — Streamline subscription renewal management and expansion planning, turning risk into growth opportunities while increasing win probability.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/software_dp_stacks/license_renewal_expansion_stack/license_renewal_expansion_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `license_renewal_expansion_agent.py` and embedded as the fenced Python below (sha256 86e73d6d7c46ed3b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `license_renewal_expansion_agent.py` first:

```bash
python3 license_renewal_expansion_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 license_renewal_expansion_agent.py   # or on stdin
python3 license_renewal_expansion_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/license_renewal_expansion_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/license_renewal_expansion_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/license_renewal_expansion/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
License Renewal and Expansion Agent — Streamline subscription renewal management and expansion planning, turning risk into growth opportunities while increasing win probability.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/software_dp_stacks/license_renewal_expansion_stack/license_renewal_expansion_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/license_renewal_expansion',
    "version": '3.0.0',
    "display_name": 'License Renewal and Expansion Agent',
    "description": 'Streamline subscription renewal management and expansion planning, turning risk into growth opportunities while increasing win probability.',
    "author": 'AIBAST',
    "tags": ['license', 'renewal', 'expansion', 'churn', 'revenue', 'saas'],
    "category": 'general',
    "quality_tier": 'frontier',
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'aibast-agents-library',
        "source_name": 'AIBAST Agents Library',
        "source_url": 'https://microsoft.github.io/aibast-agents-library/',
        "upstream_slug": 'license-renewal-expansion',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/software_dp_stacks/license_renewal_expansion_stack/license_renewal_expansion_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '2106a9c4fa651503',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/software_dp_stacks/license_renewal_expansion_stack/license_renewal_expansion_agent.py'},
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['rapp-brainstem'],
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


class LicenseRenewalExpansion(BasicAgent):
    """Convert agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'LicenseRenewalExpansion'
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
    print(LicenseRenewalExpansion().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
