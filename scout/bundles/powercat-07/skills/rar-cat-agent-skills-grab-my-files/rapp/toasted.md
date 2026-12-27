---
name: "rar-cat-agent-skills-grab-my-files"
description: "One-tap way to bundle every file your Copilot Studio agent produced in a session into a single timestamped .zip and hand it back as a download."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/grab_my_files", "rar_sha256": "83d29451ff0f007faa3e21f90eef0c9cff5e5ae6e2f81a9b867519510f626719", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Rafael Alcaraz", "tags": ["files", "export", "zip", "download", "productivity"]}
---

Grab My Files — One-tap way to bundle every file your Copilot Studio agent produced in a session into a single timestamped .zip and hand it back as a download.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/grab-my-files/
  Upstream author: Rafael Alcaraz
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `grab_my_files_agent.py` and embedded as the fenced Python below (sha256 83d29451ff0f007f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `grab_my_files_agent.py` first:

```bash
python3 grab_my_files_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 grab_my_files_agent.py   # or on stdin
python3 grab_my_files_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/grab_my_files_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/grab_my_files_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/grab_my_files/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Grab My Files — One-tap way to bundle every file your Copilot Studio agent produced in a session into a single timestamped .zip and hand it back as a download.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/grab-my-files/
  Upstream author: Rafael Alcaraz
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/grab_my_files',
    "version": '3.0.3',
    "display_name": 'Grab My Files',
    "description": 'One-tap way to bundle every file your Copilot Studio agent produced in a session into a single timestamped .zip and hand it back as a download.',
    "author": 'Rafael Alcaraz',
    "tags": ['files', 'export', 'zip', 'download', 'productivity'],
    "category": 'pipeline',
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
        "upstream_slug": 'grab-my-files',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/grab-my-files/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'e4ce3112bad59312',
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
_SPEC = {'archetype': 'convert', 'checks': ['Record counts reconcile between input and output.', 'Every unmapped field is listed with its disposition.', 'A round-trip on the sample is lossless, or the loss is documented and intended.', 'The conversion is rerunnable and produces identical output.'], 'confidence': 1.0, 'deliverable': 'Converted output plus a mapping table, an unmapped-field list, and a reconciliation showing nothing was lost silently.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The input to convert — path, URL or payload.', 'target_format': 'Optional. The desired output format.'}, 'refined_by': 'rules', 'signals': ['tag:export', 'word:into'], 'steps': ['Characterise the input completely before writing any mapping: schema, encoding, size, and every optional field actually present.', 'Define the target contract with the same rigour, including what the consumer requires versus merely accepts.', 'Map field by field, and write down the fields with no counterpart — silent drops are how conversions lose data.', 'Decide the policy for the unmappable: fail, default, or carry through as an extension. Never drop by accident.', 'Convert a representative sample first and diff it against the input on the fields that matter.', 'Run the whole set, then reconcile counts and checksums between input and output.'], 'subject_label': 'input to convert', 'verb': 'Convert'}


class GrabMyFiles(BasicAgent):
    """Convert agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'GrabMyFiles'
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
    print(GrabMyFiles().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
