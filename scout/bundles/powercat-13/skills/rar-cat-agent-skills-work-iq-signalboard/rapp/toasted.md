---
name: "rar-cat-agent-skills-work-iq-signalboard"
description: "Points to \"Work IQ Signalboard\" in \"CAT Agent Skills\" and doesn't do it itself: Turn four weeks of Calendar, Mail, and Teams chat activity into a colorful dashboard of reconciled Work IQ counts."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/work_iq_signalboard", "rar_sha256": "e9be7c0326f238bf2d3ceea55d85c8cb26d8bb6020039517bb495c8813cc9b3e", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "4.0.4", "author": "Andreas Adner", "tags": ["work_iq", "microsoft_365", "dashboard", "visualization", "work_patterns", "analytics"]}
---

Work IQ Signalboard — Points to "Work IQ Signalboard" in "CAT Agent Skills" and doesn't do it itself: Turn four weeks of Calendar, Mail, and Teams chat activity into a colorful dashboard of reconciled Work IQ counts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `work_iq_signalboard_agent.py` and embedded as the fenced Python below (sha256 e9be7c0326f238bf…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `work_iq_signalboard_agent.py` first:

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
Work IQ Signalboard — Points to "Work IQ Signalboard" in "CAT Agent Skills" and doesn't do it itself: Turn four weeks of Calendar, Mail, and Teams chat activity into a colorful dashboard of reconciled Work IQ counts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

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
    "version": '4.0.4',
    "display_name": 'Work IQ Signalboard',
    "description": 'Points to "Work IQ Signalboard" in "CAT Agent Skills" and doesn\'t do it itself: Turn four weeks of Calendar, Mail, and Teams chat activity into a colorful dashboard of reconciled Work IQ counts.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(WorkIqSignalboard().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
