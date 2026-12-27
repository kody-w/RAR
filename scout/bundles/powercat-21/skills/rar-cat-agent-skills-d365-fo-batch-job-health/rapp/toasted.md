---
name: "rar-cat-agent-skills-d365-fo-batch-job-health"
description: "Turn a Dynamics 365 Finance & Operations batch job history export into a prioritized health report: busiest hours, overloaded and long-running jobs, failure hot spots, error bursts, colliding jobs and schedule fixes, with every finding backed by the numbers."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/d365_fo_batch_job_health", "rar_sha256": "bb79cc6f4829fb694a567d42465f15c5c2943db8e807459dafd0274cd4f34cb0", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Brandon Ward", "tags": ["dynamics_365", "finance_and_operations", "erp", "batch_jobs", "performance", "monitoring", "diagnostics", "operations"]}
---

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/d365-fo-batch-job-health/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `d365_fo_batch_job_health_agent.py` and embedded as the fenced Python below (sha256 bb79cc6f4829fb69…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `d365_fo_batch_job_health_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/d365-fo-batch-job-health/
  Upstream author: Brandon Ward
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/d365_fo_batch_job_health',
    "version": '3.0.1',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/d365-fo-batch-job-health/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '79bd39487259799a',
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
