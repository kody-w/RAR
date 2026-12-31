---
name: "rar-aibast-library-client-health-score"
description: "Points to \"Client Health Score Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Automate client portfolio health monitoring and planning to improve client relationships, protect revenue, and optimize financial performance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/client_health_score", "rar_sha256": "5cd0f7b152ee10d433f1d6d9874e2c3325aa624afb6350a736271a6688763a38", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.2", "author": "AIBAST", "tags": ["client_health", "nps", "retention", "professional_services", "churn"]}
---

Client Health Score Agent — Points to "Client Health Score Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate client portfolio health monitoring and planning to improve client relationships, protect revenue, and optimize financial performance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/professional_services_stacks/client_health_score_stack/client_health_score_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.1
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `client_health_score_agent.py` and embedded as the fenced Python below (sha256 5cd0f7b152ee10d4…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `client_health_score_agent.py` first:

```bash
python3 client_health_score_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 client_health_score_agent.py   # or on stdin
python3 client_health_score_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/client_health_score_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/client_health_score_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/client_health_score/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Client Health Score Agent — Points to "Client Health Score Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate client portfolio health monitoring and planning to improve client relationships, protect revenue, and optimize financial performance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/professional_services_stacks/client_health_score_stack/client_health_score_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.1
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/client_health_score',
    "version": '3.1.2',
    "display_name": 'Client Health Score Agent',
    "description": 'Points to "Client Health Score Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Automate client portfolio health monitoring and planning to improve client relationships, protect revenue, and optimize financial performance.',
    "author": 'AIBAST',
    "tags": ['client_health', 'nps', 'retention', 'professional_services', 'churn'],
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
        "upstream_slug": 'client-health-score',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/professional_services_stacks/client_health_score_stack/client_health_score_agent.py',
        "upstream_version": '1.1.1',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '27dc7d0e50a047f8',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/professional_services_stacks/client_health_score_stack/client_health_score_agent.py'},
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


class ClientHealthScore(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ClientHealthScore'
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
    print(ClientHealthScore().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
