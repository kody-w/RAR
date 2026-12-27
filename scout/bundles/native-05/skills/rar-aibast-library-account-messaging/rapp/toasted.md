---
name: "rar-aibast-library-account-messaging"
description: "Generates personalized outreach, follow-ups, and campaign sequences for enterprise accounts."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/account_messaging", "rar_sha256": "bd2491aea4b0bf402104cc2c7b6fa0e0192c0065e6759f206523c4966d4a4f17", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "messaging", "outreach", "email_sequences"]}
---

Account Messaging — Generates personalized outreach, follow-ups, and campaign sequences for enterprise accounts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/messaging_agent.py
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
      "description": "What to apply this capability to.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `account_messaging_agent.py` and embedded as the fenced Python below (sha256 bd2491aea4b0bf40…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `account_messaging_agent.py` first:

```bash
python3 account_messaging_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 account_messaging_agent.py   # or on stdin
python3 account_messaging_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/account_messaging_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/account_messaging_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/account_messaging/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Account Messaging — Generates personalized outreach, follow-ups, and campaign sequences for enterprise accounts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/messaging_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/account_messaging',
    "version": '3.0.0',
    "display_name": 'Account Messaging',
    "description": 'Generates personalized outreach, follow-ups, and campaign sequences for enterprise accounts.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'messaging', 'outreach', 'email_sequences'],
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
        "upstream_slug": 'account-messaging',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/messaging_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '6d243dffc11d7269',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/messaging_agent.py'},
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
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class AccountMessaging(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AccountMessaging'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to apply this capability to.', 'type': 'string'}},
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
    print(AccountMessaging().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
