---
name: "rar-aibast-library-client-health-score"
description: "Automate client portfolio health monitoring and planning to improve client relationships, protect revenue, and optimize financial performance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/client_health_score", "rar_sha256": "055214fc57f397a7300883cf31153e1cd8782ab4b6c0e2e5da2980e1609a913c", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.1", "author": "AIBAST", "tags": ["client_health", "nps", "retention", "professional_services", "churn"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/client_health_score`. The original RAPP
agent is preserved byte-for-byte in `client_health_score_agent.py` and in the RCI capsule.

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
