---
name: "rar-cat-agent-skills-lookup-dataverse-table"
description: "Points to \"Dataverse Table Lookup\" in \"CAT Agent Skills\" and doesn't do it itself: Search any Microsoft Dataverse table, browse matching records, and drill into full record details \u2014 sourced live via the Dataverse MCP Server."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/lookup_dataverse_table", "rar_sha256": "0726484e3026d794dd9b4eb59b92e037f1e01ea671ec359ce094eb2b13439e64", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Chris Garty", "tags": ["dataverse", "mcp", "data_lookup", "power_platform", "crm"]}
---

Dataverse Table Lookup — Points to "Dataverse Table Lookup" in "CAT Agent Skills" and doesn't do it itself: Search any Microsoft Dataverse table, browse matching records, and drill into full record details — sourced live via the Dataverse MCP Server.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/lookup-dataverse-table/
  Upstream author: Chris Garty
  Upstream version: 1.0.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `lookup_dataverse_table_agent.py` and embedded as the fenced Python below (sha256 0726484e3026d794…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `lookup_dataverse_table_agent.py` first:

```bash
python3 lookup_dataverse_table_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 lookup_dataverse_table_agent.py   # or on stdin
python3 lookup_dataverse_table_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/lookup_dataverse_table_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/lookup_dataverse_table_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/lookup_dataverse_table/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Dataverse Table Lookup — Points to "Dataverse Table Lookup" in "CAT Agent Skills" and doesn't do it itself: Search any Microsoft Dataverse table, browse matching records, and drill into full record details — sourced live via the Dataverse MCP Server.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/lookup-dataverse-table/
  Upstream author: Chris Garty
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/lookup_dataverse_table',
    "version": '3.0.4',
    "display_name": 'Dataverse Table Lookup',
    "description": 'Points to "Dataverse Table Lookup" in "CAT Agent Skills" and doesn\'t do it itself: Search any Microsoft Dataverse table, browse matching records, and drill into full record details — sourced live via the Dataverse MCP Server.',
    "author": 'Chris Garty',
    "tags": ['dataverse', 'mcp', 'data_lookup', 'power_platform', 'crm'],
    "category": 'integrations',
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
        "upstream_slug": 'lookup-dataverse-table',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/lookup-dataverse-table/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '151495b0ea38cab6',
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 0.667, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:mcp'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class LookupDataverseTable(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'LookupDataverseTable'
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
    print(LookupDataverseTable().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
