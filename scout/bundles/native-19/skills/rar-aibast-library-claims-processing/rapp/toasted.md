---
name: "rar-aibast-library-claims-processing"
description: "Points to \"Claims Processing Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Automate claims processing workflows to deliver faster, consistent, and more compliant claim outcomes."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/claims_processing", "rar_sha256": "c9cdcf0960642fa78fd408300ad81a7134e0e550f685ae5a8bde7144d2dd47b3", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["claims", "insurance", "adjudication", "fraud", "settlement", "financial_services"]}
---

Claims Processing Agent — Points to "Claims Processing Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate claims processing workflows to deliver faster, consistent, and more compliant claim outcomes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/claims_processing_stack/claims_processing_agent.py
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
      "description": "The process to automate.",
      "type": "string"
    },
    "trigger": {
      "description": "Optional. What starts it \u2014 schedule, event or manual.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `claims_processing_agent.py` and embedded as the fenced Python below (sha256 c9cdcf0960642fa7…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `claims_processing_agent.py` first:

```bash
python3 claims_processing_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 claims_processing_agent.py   # or on stdin
python3 claims_processing_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/claims_processing_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/claims_processing_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/claims_processing/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Claims Processing Agent — Points to "Claims Processing Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate claims processing workflows to deliver faster, consistent, and more compliant claim outcomes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/claims_processing_stack/claims_processing_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/claims_processing',
    "version": '3.0.1',
    "display_name": 'Claims Processing Agent',
    "description": 'Points to "Claims Processing Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Automate claims processing workflows to deliver faster, consistent, and more compliant claim outcomes.',
    "author": 'AIBAST',
    "tags": ['claims', 'insurance', 'adjudication', 'fraud', 'settlement', 'financial_services'],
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
        "upstream_slug": 'claims-processing',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/claims_processing_stack/claims_processing_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '8720e1bfdde5578b',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/financial_services_stacks/claims_processing_stack/claims_processing_agent.py'},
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['word:automate'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class ClaimsProcessing(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ClaimsProcessing'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The process to automate.', 'type': 'string'}, 'trigger': {'description': 'Optional. What starts it — schedule, event or manual.', 'type': 'string'}},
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
    print(ClaimsProcessing().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
