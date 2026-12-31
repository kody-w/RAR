---
name: "rar-aibast-library-account-messaging"
description: "Points to \"Account Messaging\" in \"AIBAST Agents Library\" and doesn't do it itself: Generates personalized outreach, follow-ups, and campaign sequences for enterprise accounts."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/account_messaging", "rar_sha256": "5782551ccf7901a8172401fce5d63f3887718a05f9781d217058635dd7e8dace", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "messaging", "outreach", "email_sequences"]}
---

Account Messaging — Points to "Account Messaging" in "AIBAST Agents Library" and doesn't do it itself: Generates personalized outreach, follow-ups, and campaign sequences for enterprise accounts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `account_messaging_agent.py` and embedded as the fenced Python below (sha256 5782551ccf7901a8…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `account_messaging_agent.py` first:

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
Account Messaging — Points to "Account Messaging" in "AIBAST Agents Library" and doesn't do it itself: Generates personalized outreach, follow-ups, and campaign sequences for enterprise accounts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Account Messaging',
    "description": 'Points to "Account Messaging" in "AIBAST Agents Library" and doesn\'t do it itself: Generates personalized outreach, follow-ups, and campaign sequences for enterprise accounts.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(AccountMessaging().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
