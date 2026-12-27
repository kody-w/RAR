---
name: "rar-aibast-library-license-renewal-expansion"
description: "Streamline subscription renewal management and expansion planning, turning risk into growth opportunities while increasing win probability."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/license_renewal_expansion", "rar_sha256": "86e73d6d7c46ed3b2a16c356013cbb49af56b8a0b249c6774378916f4e407449", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["license", "renewal", "expansion", "churn", "revenue", "saas"]}
---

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
