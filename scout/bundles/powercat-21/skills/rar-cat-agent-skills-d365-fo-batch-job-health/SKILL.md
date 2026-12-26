---
name: "rar-cat-agent-skills-d365-fo-batch-job-health"
description: "Turn a Dynamics 365 Finance & Operations batch job history export into a prioritized health report: busiest hours, overloaded and long-running jobs, failure hot spots, error bursts, colliding jobs and schedule fixes, with every finding backed by the numbers."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/d365_fo_batch_job_health", "rar_sha256": "ec341e6fea2489808a9d528b96d8553578f9de7e17d14a21b9f871cabf7a403c", "source_kind": "rar-agent", "source_commit": "ee40fb51f0347d0d813ad3d4deb80eaacb3a7509", "version": "3.0.0", "author": "Brandon Ward", "tags": ["dynamics_365", "finance_and_operations", "erp", "batch_jobs", "performance", "monitoring", "diagnostics", "operations"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/d365_fo_batch_job_health`. The original RAPP
agent is preserved byte-for-byte in `d365_fo_batch_job_health_agent.py` and in the RCI capsule.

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

D365 F&O Batch Job Health — Turn a Dynamics 365 Finance & Operations batch job history export into a prioritized health report: busiest hours, overloaded and long-running jobs, failure hot spots, error bursts, colliding jobs and schedule fixes, with every finding backed by the numbers.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a diagnose capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#d365-fo-batch-job-health
  Upstream author: Brandon Ward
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
    "environment": {
      "description": "Optional. Where it happens, and where it does not.",
      "type": "string"
    },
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
      "description": "The symptom \u2014 what was observed, not what you think caused it.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `d365_fo_batch_job_health_agent.py` and embedded as the fenced Python below (sha256 ec341e6fea248980…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `d365_fo_batch_job_health_agent.py` first:

```bash
python3 d365_fo_batch_job_health_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 d365_fo_batch_job_health_agent.py   # or on stdin
python3 d365_fo_batch_job_health_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/d365_fo_batch_job_health_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/d365_fo_batch_job_health_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/d365_fo_batch_job_health/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
D365 F&O Batch Job Health — Turn a Dynamics 365 Finance & Operations batch job history export into a prioritized health report: busiest hours, overloaded and long-running jobs, failure hot spots, error bursts, colliding jobs and schedule fixes, with every finding backed by the numbers.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a diagnose capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#d365-fo-batch-job-health
  Upstream author: Brandon Ward
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/d365_fo_batch_job_health',
    "version": '3.0.0',
    "display_name": 'D365 F&O Batch Job Health',
    "description": 'Turn a Dynamics 365 Finance & Operations batch job history export into a prioritized health report: busiest hours, overloaded and long-running jobs, failure hot spots, error bursts, colliding jobs and schedule fixes, with every finding backed by the numbers.',
    "author": 'Brandon Ward',
    "tags": ['dynamics_365', 'finance_and_operations', 'erp', 'batch_jobs', 'performance', 'monitoring', 'diagnostics', 'operations'],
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
        "upstream_slug": 'd365-fo-batch-job-health',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#d365-fo-batch-job-health',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'b33aa58c638ee9de',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio', 'Cowork', 'Scout'],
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
_SPEC = {'archetype': 'diagnose', 'checks': ['The symptom is recorded separately from any theory about it.', 'A reliable reproduction exists.', 'Causation was demonstrated by toggling it, not inferred from correlation.', 'A regression check now covers the failure.'], 'confidence': 0.545, 'deliverable': 'A diagnosis: observed symptom, reproduction, the boundary that isolated it, demonstrated cause, fix, and the check that pins it.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'environment': 'Optional. Where it happens, and where it does not.', 'subject': 'The symptom — what was observed, not what you think caused it.'}, 'refined_by': 'rules', 'signals': ['tag:diagnostics', 'tag:monitoring', 'word:error', 'word:failure'], 'steps': ['Separate the symptom from the theory. Write down only what was observed, with timestamps.', 'Establish a reliable reproduction. An intermittent bug you cannot trigger is not yet being debugged, it is being guessed at.', 'Find the boundary: the nearest case that works and the nearest that fails. The cause lives between them.', 'Bisect that gap, changing one variable at a time.', 'Confirm the cause by making the failure appear and disappear on demand.', 'Fix the cause, then add the check that would have caught it — otherwise it returns under a different symptom.'], 'subject_label': 'symptom to diagnose', 'verb': 'Diagnose'}


class D365FoBatchJobHealth(BasicAgent):
    """Diagnose agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'D365FoBatchJobHealth'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'environment': {'description': 'Optional. Where it happens, and where it does not.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The symptom — what was observed, not what you think caused it.', 'type': 'string'}},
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
    print(D365FoBatchJobHealth().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
