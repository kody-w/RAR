---
name: "rar-cat-agent-skills-d365-fo-batch-job-health"
description: "Turn a Dynamics 365 Finance & Operations batch job history export into a prioritized health report: busiest hours, overloaded and long-running jobs, failure hot spots, error bursts, colliding jobs and schedule fixes, with every finding backed by the numbers."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/d365_fo_batch_job_health", "rar_sha256": "bb79cc6f4829fb694a567d42465f15c5c2943db8e807459dafd0274cd4f34cb0", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Brandon Ward", "tags": ["dynamics_365", "finance_and_operations", "erp", "batch_jobs", "performance", "monitoring", "diagnostics", "operations"]}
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
