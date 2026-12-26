---
name: "rar-cat-agent-skills-work-iq-signalboard"
description: "Turn four weeks of Calendar, Mail, and Teams chat activity into a colorful dashboard of reconciled Work IQ counts."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/work_iq_signalboard", "rar_sha256": "67add967cdead50b73d9ff01e2346b7fee335d4f44a0c1aeeb0f8ec5f399e6f8", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "4.0.3", "author": "Andreas Adner", "tags": ["work_iq", "microsoft_365", "dashboard", "visualization", "work_patterns", "analytics"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/work_iq_signalboard`. The original RAPP
agent is preserved byte-for-byte in `work_iq_signalboard_agent.py` and in the RCI capsule.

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
