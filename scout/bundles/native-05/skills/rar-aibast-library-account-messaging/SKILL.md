---
name: "rar-aibast-library-account-messaging"
description: "Generates personalized outreach, follow-ups, and campaign sequences for enterprise accounts."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/account_messaging", "rar_sha256": "bd2491aea4b0bf402104cc2c7b6fa0e0192c0065e6759f206523c4966d4a4f17", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "messaging", "outreach", "email_sequences"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/account_messaging`. The original RAPP
agent is preserved byte-for-byte in `account_messaging_agent.py` and in the RCI capsule.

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
