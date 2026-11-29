---
name: "rar-cat-agent-skills-power-platform-solution-compare"
description: "Compare two Power Platform solution exports and get a release-style change report across all component collections, with breaking-change flags and a deployment checklist."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/power_platform_solution_compare", "rar_sha256": "4e04a599a3550cd6b7f7a6d29e89b703ad74272a43d2afd1b9fcd285c7191d71", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.0", "author": "Arindam Choudhury", "tags": ["power_platform", "dataverse", "alm", "solutions", "change_review", "python", "scripts"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/power_platform_solution_compare`. The original RAPP
agent is preserved byte-for-byte in `power_platform_solution_compare_agent.py` and in the RCI capsule.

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

Power Platform Solution Compare — Compare two Power Platform solution exports and get a release-style change report across all component collections, with breaking-change flags and a deployment checklist.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#power-platform-solution-compare
  Upstream author: Arindam Choudhury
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `power_platform_solution_compare_agent.py` and embedded as the fenced Python below (sha256 4e04a599a3550cd6…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `power_platform_solution_compare_agent.py` first:

```bash
python3 power_platform_solution_compare_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 power_platform_solution_compare_agent.py   # or on stdin
python3 power_platform_solution_compare_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/power_platform_solution_compare_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/power_platform_solution_compare_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/power_platform_solution_compare/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Power Platform Solution Compare — Compare two Power Platform solution exports and get a release-style change report across all component collections, with breaking-change flags and a deployment checklist.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#power-platform-solution-compare
  Upstream author: Arindam Choudhury
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/power_platform_solution_compare',
    "version": '3.0.0',
    "display_name": 'Power Platform Solution Compare',
    "description": 'Compare two Power Platform solution exports and get a release-style change report across all component collections, with breaking-change flags and a deployment checklist.',
    "author": 'Arindam Choudhury',
    "tags": ['power_platform', 'dataverse', 'alm', 'solutions', 'change_review', 'python', 'scripts'],
    "category": 'devtools',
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
        "upstream_slug": 'power-platform-solution-compare',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#power-platform-solution-compare',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '13a3515c8493b0c9',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Scout'],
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 0.667, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:scripts'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class PowerPlatformSolutionCompare(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PowerPlatformSolutionCompare'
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
    print(PowerPlatformSolutionCompare().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
