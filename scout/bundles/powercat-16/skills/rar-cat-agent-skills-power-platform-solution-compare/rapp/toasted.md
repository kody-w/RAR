---
name: "rar-cat-agent-skills-power-platform-solution-compare"
description: "Compare two Power Platform solution exports and get a release-style change report across all component collections, with breaking-change flags and a deployment checklist."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/power_platform_solution_compare", "rar_sha256": "9b09833189c2528e4f619340663ed6f7bccdb6fee36a2999de755a8a0c730558", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Arindam Choudhury", "tags": ["power_platform", "dataverse", "alm", "solutions", "change_review", "python", "scripts"]}
---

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
