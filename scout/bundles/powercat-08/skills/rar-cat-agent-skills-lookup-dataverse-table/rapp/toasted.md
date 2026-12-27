---
name: "rar-cat-agent-skills-lookup-dataverse-table"
description: "Search any Microsoft Dataverse table, browse matching records, and drill into full record details \u2014 sourced live via the Dataverse MCP Server."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/lookup_dataverse_table", "rar_sha256": "36bd01137abc42f250f6ddc541941377b8fbdf8e8ef16d3d91f27c267f0d73ed", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Chris Garty", "tags": ["dataverse", "mcp", "data_lookup", "power_platform", "crm"]}
---

Dataverse Table Lookup — Search any Microsoft Dataverse table, browse matching records, and drill into full record details — sourced live via the Dataverse MCP Server.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `lookup_dataverse_table_agent.py` and embedded as the fenced Python below (sha256 36bd01137abc42f2…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `lookup_dataverse_table_agent.py` first:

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
Dataverse Table Lookup — Search any Microsoft Dataverse table, browse matching records, and drill into full record details — sourced live via the Dataverse MCP Server.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.3',
    "display_name": 'Dataverse Table Lookup',
    "description": 'Search any Microsoft Dataverse table, browse matching records, and drill into full record details — sourced live via the Dataverse MCP Server.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(LookupDataverseTable().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
