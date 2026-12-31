---
name: "rar-aibast-library-deal-progression"
description: "Points to \"Deal Progression Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Automate sales pipeline management to keep deals moving, increase forecast confidence, and improve team productivity."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/deal_progression", "rar_sha256": "e0d105ee2863aa974c6b39cb9decec4b2a3d1acea828c30a3d9939fd877e1015", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "deal_progression", "pipeline", "forecasting"]}
---

Deal Progression Agent — Points to "Deal Progression Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate sales pipeline management to keep deals moving, increase forecast confidence, and improve team productivity.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_progression_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `deal_progression_agent.py` and embedded as the fenced Python below (sha256 e0d105ee2863aa97…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `deal_progression_agent.py` first:

```bash
python3 deal_progression_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 deal_progression_agent.py   # or on stdin
python3 deal_progression_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/deal_progression_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/deal_progression_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/deal_progression/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Deal Progression Agent — Points to "Deal Progression Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate sales pipeline management to keep deals moving, increase forecast confidence, and improve team productivity.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_progression_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/deal_progression',
    "version": '3.0.1',
    "display_name": 'Deal Progression Agent',
    "description": 'Points to "Deal Progression Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Automate sales pipeline management to keep deals moving, increase forecast confidence, and improve team productivity.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'deal_progression', 'pipeline', 'forecasting'],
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
        "upstream_slug": 'deal-progression',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_progression_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '3293c19fe46ed769',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/deal_progression_agent.py'},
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:pipeline', 'word:automate', 'word:pipeline'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class DealProgression(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'DealProgression'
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
    print(DealProgression().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
