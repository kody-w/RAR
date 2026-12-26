---
name: "rar-cat-agent-skills-lookup-dataverse-table"
description: "Search any Microsoft Dataverse table, browse matching records, and drill into full record details \u2014 sourced live via the Dataverse MCP Server."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/lookup_dataverse_table", "rar_sha256": "36bd01137abc42f250f6ddc541941377b8fbdf8e8ef16d3d91f27c267f0d73ed", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Chris Garty", "tags": ["dataverse", "mcp", "data_lookup", "power_platform", "crm"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/lookup_dataverse_table`. The original RAPP
agent is preserved byte-for-byte in `lookup_dataverse_table_agent.py` and in the RCI capsule.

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
