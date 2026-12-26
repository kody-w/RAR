---
name: "rar-cat-agent-skills-grab-my-files"
description: "One-tap way to bundle every file your Copilot Studio agent produced in a session into a single timestamped .zip and hand it back as a download."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/grab_my_files", "rar_sha256": "83d29451ff0f007faa3e21f90eef0c9cff5e5ae6e2f81a9b867519510f626719", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Rafael Alcaraz", "tags": ["files", "export", "zip", "download", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/grab_my_files`. The original RAPP
agent is preserved byte-for-byte in `grab_my_files_agent.py` and in the RCI capsule.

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
