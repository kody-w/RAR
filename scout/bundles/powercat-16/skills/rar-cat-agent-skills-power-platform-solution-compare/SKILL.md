---
name: "rar-cat-agent-skills-power-platform-solution-compare"
description: "Compare two Power Platform solution exports and get a release-style change report across all component collections, with breaking-change flags and a deployment checklist."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/power_platform_solution_compare", "rar_sha256": "9b09833189c2528e4f619340663ed6f7bccdb6fee36a2999de755a8a0c730558", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Arindam Choudhury", "tags": ["power_platform", "dataverse", "alm", "solutions", "change_review", "python", "scripts"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/power-platform-solution-compare/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `power_platform_solution_compare_agent.py` and embedded as the fenced Python below (sha256 9b09833189c2528e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `power_platform_solution_compare_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/power-platform-solution-compare/
  Upstream author: Arindam Choudhury
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/power_platform_solution_compare',
    "version": '3.0.1',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/power-platform-solution-compare/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '254dbcdbe5882364',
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
