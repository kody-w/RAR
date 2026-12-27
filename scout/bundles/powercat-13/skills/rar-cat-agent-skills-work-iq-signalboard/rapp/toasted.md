---
name: "rar-cat-agent-skills-work-iq-signalboard"
description: "Turn four weeks of Calendar, Mail, and Teams chat activity into a colorful dashboard of reconciled Work IQ counts."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/work_iq_signalboard", "rar_sha256": "67add967cdead50b73d9ff01e2346b7fee335d4f44a0c1aeeb0f8ec5f399e6f8", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "4.0.3", "author": "Andreas Adner", "tags": ["work_iq", "microsoft_365", "dashboard", "visualization", "work_patterns", "analytics"]}
---

Work IQ Signalboard — Turn four weeks of Calendar, Mail, and Teams chat activity into a colorful dashboard of reconciled Work IQ counts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/work-iq-signalboard/
  Upstream author: Andreas Adner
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `work_iq_signalboard_agent.py` and embedded as the fenced Python below (sha256 67add967cdead50b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `work_iq_signalboard_agent.py` first:

```bash
python3 work_iq_signalboard_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 work_iq_signalboard_agent.py   # or on stdin
python3 work_iq_signalboard_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/work_iq_signalboard_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/work_iq_signalboard_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/work_iq_signalboard/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Work IQ Signalboard — Turn four weeks of Calendar, Mail, and Teams chat activity into a colorful dashboard of reconciled Work IQ counts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/work-iq-signalboard/
  Upstream author: Andreas Adner
  Upstream version: 2.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/work_iq_signalboard',
    "version": '4.0.3',
    "display_name": 'Work IQ Signalboard',
    "description": 'Turn four weeks of Calendar, Mail, and Teams chat activity into a colorful dashboard of reconciled Work IQ counts.',
    "author": 'Andreas Adner',
    "tags": ['work_iq', 'microsoft_365', 'dashboard', 'visualization', 'work_patterns', 'analytics'],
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
        "upstream_slug": 'work-iq-signalboard',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/work-iq-signalboard/',
        "upstream_version": '2.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'f92d0d8c09284a08',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio'],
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


class WorkIqSignalboard(BasicAgent):
    """Convert agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WorkIqSignalboard'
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
    print(WorkIqSignalboard().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
