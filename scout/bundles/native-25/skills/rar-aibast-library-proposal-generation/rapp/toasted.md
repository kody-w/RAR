---
name: "rar-aibast-library-proposal-generation"
description: "Points to \"Proposal Generation Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Automate proposal creation to accelerate deal cycles, improve win rates, and deliver consistent, high-quality responses."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/proposal_generation", "rar_sha256": "a85b3a032327e503d99f32fa534f6cc4d075377fd72b8a8dd161700476855d04", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "proposal", "rfp", "pricing", "competitive_positioning"]}
---

Proposal Generation Agent — Points to "Proposal Generation Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate proposal creation to accelerate deal cycles, improve win rates, and deliver consistent, high-quality responses.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/proposal_generation_stack/proposal_generation_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `proposal_generation_agent.py` and embedded as the fenced Python below (sha256 a85b3a032327e503…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `proposal_generation_agent.py` first:

```bash
python3 proposal_generation_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 proposal_generation_agent.py   # or on stdin
python3 proposal_generation_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/proposal_generation_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/proposal_generation_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/proposal_generation/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Proposal Generation Agent — Points to "Proposal Generation Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate proposal creation to accelerate deal cycles, improve win rates, and deliver consistent, high-quality responses.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/proposal_generation_stack/proposal_generation_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/proposal_generation',
    "version": '3.0.1',
    "display_name": 'Proposal Generation Agent',
    "description": 'Points to "Proposal Generation Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Automate proposal creation to accelerate deal cycles, improve win rates, and deliver consistent, high-quality responses.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'proposal', 'rfp', 'pricing', 'competitive_positioning'],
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
        "upstream_slug": 'proposal-generation',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/proposal_generation_stack/proposal_generation_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '57b7e5f12f22d707',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/proposal_generation_stack/proposal_generation_agent.py'},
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


class ProposalGeneration(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ProposalGeneration'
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
    print(ProposalGeneration().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
