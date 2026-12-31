---
name: "rar-cat-agent-skills-d365-fo-batch-job-health"
description: "Points to \"D365 F&O Batch Job Health\" in \"CAT Agent Skills\" and doesn't do it itself: Turn a Dynamics 365 Finance & Operations batch job history export into a prioritized health report: busiest hours, overloaded and long-running jobs, failure hot spots, error bursts, colliding jobs and schedule fixes, with every finding backed by the numbers."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/d365_fo_batch_job_health", "rar_sha256": "b9f8c79297a7ed9099d8765a4950bf7bb38b981ff6c23de0d8f03d42384be0ee", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Brandon Ward", "tags": ["dynamics_365", "finance_and_operations", "erp", "batch_jobs", "performance", "monitoring", "diagnostics", "operations"]}
---

D365 F&O Batch Job Health — Points to "D365 F&O Batch Job Health" in "CAT Agent Skills" and doesn't do it itself: Turn a Dynamics 365 Finance & Operations batch job history export into a prioritized health report: busiest hours, overloaded and long-running jobs, failure hot spots, error bursts, colliding jobs and schedule fixes, with every finding backed by the numbers.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (diagnose), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `d365_fo_batch_job_health_agent.py` and embedded as the fenced Python below (sha256 b9f8c79297a7ed90…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `d365_fo_batch_job_health_agent.py` first:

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
D365 F&O Batch Job Health — Points to "D365 F&O Batch Job Health" in "CAT Agent Skills" and doesn't do it itself: Turn a Dynamics 365 Finance & Operations batch job history export into a prioritized health report: busiest hours, overloaded and long-running jobs, failure hot spots, error bursts, colliding jobs and schedule fixes, with every finding backed by the numbers.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (diagnose), made from the metadata we index.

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
    "version": '3.0.2',
    "display_name": 'D365 F&O Batch Job Health',
    "description": 'Points to "D365 F&O Batch Job Health" in "CAT Agent Skills" and doesn\'t do it itself: Turn a Dynamics 365 Finance & Operations batch job history export into a prioritized health report: busiest hours, overloaded and long-running jobs, failure hot spots, error bursts, colliding jobs and schedule fixes, with every finding backed by the numbers.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(D365FoBatchJobHealth().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
