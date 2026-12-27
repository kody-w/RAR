---
name: "rar-aibast-library-client-health-score"
description: "Automate client portfolio health monitoring and planning to improve client relationships, protect revenue, and optimize financial performance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/client_health_score", "rar_sha256": "055214fc57f397a7300883cf31153e1cd8782ab4b6c0e2e5da2980e1609a913c", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.1", "author": "AIBAST", "tags": ["client_health", "nps", "retention", "professional_services", "churn"]}
---

Client Health Score Agent — Automate client portfolio health monitoring and planning to improve client relationships, protect revenue, and optimize financial performance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `client_health_score_agent.py` and embedded as the fenced Python below (sha256 055214fc57f397a7…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `client_health_score_agent.py` first:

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
Client Health Score Agent — Automate client portfolio health monitoring and planning to improve client relationships, protect revenue, and optimize financial performance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.1.1',
    "display_name": 'Client Health Score Agent',
    "description": 'Automate client portfolio health monitoring and planning to improve client relationships, protect revenue, and optimize financial performance.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(ClientHealthScore().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
