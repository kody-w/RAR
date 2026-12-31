---
name: "rar-cat-agent-skills-grab-my-files"
description: "Points to \"Grab My Files\" in \"CAT Agent Skills\" and doesn't do it itself: One-tap way to bundle every file your Copilot Studio agent produced in a session into a single timestamped .zip and hand it back as a download."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/grab_my_files", "rar_sha256": "69b8973489c1407ae6fa95e658d2c3bcd7a1a34fe005c687de4eed946fa2b9bc", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Rafael Alcaraz", "tags": ["files", "export", "zip", "download", "productivity"]}
---

Grab My Files — Points to "Grab My Files" in "CAT Agent Skills" and doesn't do it itself: One-tap way to bundle every file your Copilot Studio agent produced in a session into a single timestamped .zip and hand it back as a download.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `grab_my_files_agent.py` and embedded as the fenced Python below (sha256 69b8973489c1407a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `grab_my_files_agent.py` first:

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
Grab My Files — Points to "Grab My Files" in "CAT Agent Skills" and doesn't do it itself: One-tap way to bundle every file your Copilot Studio agent produced in a session into a single timestamped .zip and hand it back as a download.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Grab My Files',
    "description": 'Points to "Grab My Files" in "CAT Agent Skills" and doesn\'t do it itself: One-tap way to bundle every file your Copilot Studio agent produced in a session into a single timestamped .zip and hand it back as a download.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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

    def _signpost(self):
        """First in every answer: this file only points to the real one."""
        src = __manifest__["source"]
        return [
            f"This file doesn't do this job. It points to {__manifest__['display_name']} "
            f"in {src['source_name']}: {src['upstream_url']}",
            "Tell your person that, and use the real one from there. Below are only "
            "general steps for this kind of work, not its instructions.",
            "",
        ]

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
            "RAR carries this recipe as its library wrote it. The link above "
            "leads to the source."
            if _SPEC.get("recipe") else
            "RAR only points to this. Open the link above to get the real one.",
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
            return "\n".join(self._signpost() + [self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._signpost() + self._plan(subject, kwargs))

        if op == "run":
            lines = self._signpost() + self._plan(subject, kwargs)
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
