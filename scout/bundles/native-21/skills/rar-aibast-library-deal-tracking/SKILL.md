---
name: "rar-aibast-library-deal-tracking"
description: "Tracks pipeline, deal movement, stage velocity, and forecast accuracy for enterprise sales."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/deal_tracking", "rar_sha256": "611ea305e02428024a7df722afe0f9bf543c34b680b8d6cdc136c4ecb97ca147", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "deal_tracking", "pipeline", "forecasting"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/deal_tracking`. The original RAPP
agent is preserved byte-for-byte in `deal_tracking_agent.py` and in the RCI capsule.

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

Deal Tracking — Tracks pipeline, deal movement, stage velocity, and forecast accuracy for enterprise sales.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/deal_tracking_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `deal_tracking_agent.py` and embedded as the fenced Python below (sha256 611ea305e0242802…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `deal_tracking_agent.py` first:

```bash
python3 deal_tracking_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 deal_tracking_agent.py   # or on stdin
python3 deal_tracking_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/deal_tracking_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/deal_tracking_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/deal_tracking/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Deal Tracking — Tracks pipeline, deal movement, stage velocity, and forecast accuracy for enterprise sales.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/deal_tracking_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/deal_tracking',
    "version": '3.0.0',
    "display_name": 'Deal Tracking',
    "description": 'Tracks pipeline, deal movement, stage velocity, and forecast accuracy for enterprise sales.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'deal_tracking', 'pipeline', 'forecasting'],
    "category": 'general',
    "quality_tier": 'frontier',
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'aibast-agents-library',
        "source_name": 'AIBAST Agents Library',
        "source_url": 'https://microsoft.github.io/aibast-agents-library/',
        "upstream_slug": 'deal-tracking',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/deal_tracking_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '48e3978f77966507',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/deal_tracking_agent.py'},
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['rapp-brainstem'],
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:pipeline', 'word:pipeline'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class DealTracking(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'DealTracking'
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
    print(DealTracking().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/7V6aZOjRrfmX9HU/WD70t2AQCz9hiMuYhFaQAhJSOB2tFmSReyrAF//90lUqmr32H5nJmJG3VHFcvLs5zknlfX7i902YV69fH7h1kvueHr58OKB2q2ioonyDD4+VbYb17MiKkASZeDDzAN2MkvzDqQgaz7M6sYOwKwDSe5GzfBhZmfezM8r4Np1M7Ndt4Xrh+nJDJKDqqiiGsxqOwH1JygL9HZawOuXz7/8+uElgtcvn39/cRO7ho9eBCjqIT/KAkic2PDX55digBpn8L4AFeSbwkce8GfPux9rkPgfZv/5n/HdroL6p89fstnz8+Vl+qe32awJwazJoYbAm7l2YTtRApX/NOOSuz3Uswo0bZXVMxtaV0HZn15XfuOUF7Ofp3c/vgr5FIDmxy8vOVTBntz25eWnGTT4y0vVTtefJi7Fjz99SvI7qH786RufunVuwG0mZlDrT1+f90+2kPAbaeTPvh41kX/Kgg6GEYHM/2Tf9HlV/cnu6ZKvr8Q/5sWH2d9znuz5Ger7GnoH8v17ttAHcOXLp1seZT8+ZVQwFTI7c8GPP/0TWzcEbpxEdfN/xPeXV8YhsD3oradLfvrwCN+vM+Rp2zvPfxZbwIT5v7EEkr+Je3fUP/F+RPZ/YT3VR/0ey79l93cLkJ9nv/yjbf9uwYeZ/wXWSBJ1MO+cBHye/f5IkV9+8L49/OHXPyDr/y2bY95W7oPD19TOIh/Uzdevv/xQPx7/8OsvP7QFzGJgp1/bKvk7nn/n14ec7zz4pPrx+7VQ/jmLs/yezd5raPZ7XvyP6o9PM8NOIu/b8/rz7M+VOH2Q2WTEm9BXF/ypGmuo65/8+NPLHxBpMmhN6z5eQ/z4j/+YKZFb5XXuN7Ojm7fNDAa4iVIwKX8Ko3oG/0+oUQHo1zqCjn3SwfyfIjxpnPuz3/7LjhyIKx+TyKnsakAntPzaPDHst0+zE+SRV1EQZRBFdU7TvmQQP7Nm4l9UoAZVBzHJGRrwEZbux+liFmWz377j8/Wx5FMx/PaA2+gV0HR+PYFZ3Sbg06T2JQTZU0nXzmagB24LuUGghqL9CKLuB2hOnScdBMPJxDqOkmTmRRAumrwaHryhGz5PzH777TdoV/gle0VfYvbaI2oUEryrM/v4EdrgJ1EQNl8y4Ib57Iff//hh9t+zf7fqwXySoUHUfzoZarg57tUZLJp26jPQ/zBiEBEeTv79j6cnIZsMVLD7VJEfgdfFMOli4L259ShzH+cLauaAqSnNYIfJqwa6cBY1n2Zrf/auLxQ6vZpAP8xh6/JAATIPZLB5NaENzXn3ZJY3sIE1Ue3DdtfW4CH1Nxjuh4oprF67+W2m8BpsMXkCf0xqPojg4jyLoPvfg/76HDKpfqhnyzcWn2bqlGazwq7sIqzspwzffo0LbC1vyyFze5aB+5ds6p2PlvzI+Vf3QCLoGfcZ0o9TzGdunsIC9+o32Q8ae2qEp0dDrL5k9TOf7WoKhQvxHQoN2sibUP5fz5Sqw7xNvIf/oKYTp2cUvGdUHjk4dfDZWwuffWnnGE7O/j+OFJNMbrXSxRV3EoWZqJ5089UXbg5poc9e5x3I98HgkfffJoC3Kn8Duy/Zs47/9Ur58OCT5hVA2goarHP6gz8MH/TFxPeRXVO2VNWUl/aX7A1VoTmzB4RAB0MDYapOGfImcHr7pmkI6226/9ZhH9GovMkhMINmReskMLo+AJ4DPQq1qqYKeXoZphqYquUeRm74nVWT22BEIf8ZVCKCOQ+R9+E6NYdmwkD5VZ5+I4+miQhq4bUu1DYEFfg0u8AknwJdw8qCY81EA73ww4PVLAXQx1DFdw/XoV28KpNX8ZuC9hSLPIW59+cIPF9+S8uHLpP6kKvt2Q305X3CRA/0r5F91/MZK6hsOhXSY9H34X7aOvsz/P/rS/bQ8R2GYX0mU+f8k3NmMM3S+pGIE7zUECJS8EwgmAmPJvnptc+9NtJ3XT7PXufqGRc8YGz3fP5j+tZvHq3p/H1oPs/CpinqzygaRE3YOp9g1aLvK9Bnj3loXL+3GifJHXSyHH19gf7XP9DNna+PavkKCw0WIgpLKofd7iuEE5BAMISgB17foX/fdr7T+NXDb3Z+9+qZ559n+CfsEza92kXuxP2tF3+eKevT5DcdfAv4MysmnEwG2Arfm8YbCdQjqEAwEb+qVE+95w7b3QM1YUi+ZO9J8SwZCMpZMHW8Ov9TKT+6J4zKawTfwR2+yhoo25uGqABMG5VkUrwGL5+zNkk+vGR2Cv66QZnwGmYptHraxcCKgSNIE4HH3fs4Mt18v8V61BIEAS//PJXUh9k0On6YvU+BE0C+zuWPLVPWwi3PL9MEOomEpPDXO+37/s0BL3BH1QzFpOfrNmYafJ4D6V+VmCoJauyCqQfn76U5SfwLE3gRBKD6K5P948JOnvgAc2jqqFHzVtU11NOD88mHGYwUrDZYQBAXW7jgr2KgnAqULWxd3mTuN/99Myt/teWPhxua173g7y9vOPGMwXM6g+Qw+z/WU/NCYT5CgfD+NX/gu387tz1pIYrBUQISUzgObAJbAGxOzhn4w6Y9n57PbR9gPuv4C5JwCdKhGMxhPMr1XJygXBK4Dku7Nk7SkN9rxn2dunE0yadtG6N9nyDdBcvYCwoQjI/ZDOXPGeAwtEtRPmWzLv5tKVTMexr1asTksfcRcjL+advvLw5FQkqZrNfc64dHEcOmr7ubWjhsRfmccmPi0Q3PGzb1skTqaMYp6FT38HPiejUSN7d7KZx1XqrN813nY+JYdg1ihosgy46+4/Lo8pTssTixC8WxQLWzNG555dDxRhCHAln76Mg6aKBLlJ8tqN0BM7GyjH3JSNoeM+MjwhMeL6cNlq7D07YSCc8JcJBateBSR1PfIyBbdE1kJ1sgXRv+pFGq1qvJihbnVoSNidTsk84Qe01fSaKZ6rUnSCclxE5Io54Eo91GW2tMb4VZ1NXmMoRK1XKtyArM5dx6Zi7vR9kiVUwxJzpF3+sN640NWjXaSB6zocPYmzs3ryTa7Vh1q3vOuo4uzJhpclg5O4lEwC4p0H0Tx2kvOZJulMf0LtJ15hbFxievyTWOTjdnztwIremXdxPZsYOBk5XZNO2BwlPgDgO2yPVxszEEmsiwLS35zA1vNu0atONZG67bM513glKvia2knLKzAy4NHPdvoWFvq0u13++cvRKGQdyFMt2OEbvatVaNoPGyoO+6g+0Lf+GH9I3YQoBjV+qpZK8af1PYdidGGuKFSFOyTqauR9ovsyxeHsidu+voYLmPqVQJ8xKre3FhRagXnw3JlnfrtQLGSTcdJQXNOuaeWrPKndf2Hd0x671ZUzeKC+Qhwah7HeTn9f3GKXJC9X22NTbXbrDQUOE0PN1U5zLfXMEg62606xX9os/3i2xlxEPcSmrV0MSpRhI0KhmcVoX5mYwwosV516Sb3WJxYBDFzlLFH0nIcsGg+cCt9RQJlU5eltjIkHMW9QjWjEGibE6FVG3US+/SbhlirhOYQnzxvW0VqbvOFDeCyG8MV9/xUhzyvI5ZFOC5/gosq6rLQkk4XM7ZfdfRC5JFr0VIeF3vNJ2Gj4zHRPtVnyonYUUvVTqJleq0P5u31E3xUxtYaLTttqPqLMSq1Ru6rOjKPMbKPV8PWyXw67shmZq42SyO90t9FPYi7w7Qw4fjmg4yIhc8Zam729G1uyASYhDwlyhPyj2BnygiWN6oPdOGiXFMRdfgLW1rJoLMM8TWo8SwTtbV9cybwjblr82mPlZFrXISK8+ZxeIoEYssPQgILe3QXbHLnU0nuKQ8n/dDPa9XJHVYd+woWqbOOsllL2gi2+s2P+Y5XsmqbBICoxxqfiPyBGOHl0oltuOeEBcCYNRzRqljY5U750Id5ge9NUi5alRsS4an2h7irUIHzdL0r8dLpfnZzVRVOrhJQKSvnUaJwY3fj9wFn+PujQgbIZ0L1YZM3DvNq3qgM3bqWxTCA1c9NvNj1u1ojmF4/Yht8kOCDj1RB3ypacn2IjT4SqYByjJ1o+pOOVqSpCpIql1XHMYDECwzhaj4q6JpdwrY0MDN3GQLXCNETEKJlV9Jri/x0UqKN/UNiIMl1YJ9iC6bvg3X7dWX8x2Cm7bvUsWpUVkqk7BbvGPWV6CpQB90G5GZHeMSVsjK+eFmpGxOBUefpWuP3K2QM3XHV+Xau/GeTbW2Izg32zh7lS/ZQy8X4c2o2qXAMZF/jeodJ6yaiD/TcXrxyGMYisfLHWzOl4tQrOI66kxD4MtGKg33WtqRASK01p0Tcsd0a69X6cY+SJ1FUuPyphFacaZDx7/ptCbNOXQ+lLs+W+ypsgV9k8QRSzXbC+cSFCZvKTfeIdxFb6RKv1jYxSXsLov3Q+/tK8Xqa22p3rL47IPcvZDzgmB3cEaRyKazD2u1IueIRV9c1dLK2EC2vLHst9UhqlzOFW+Fi54RY0TOq6oPCm/jzOthMELN1O/361KjjwzC7ZTm7vbNSmcohxNQXMxU97AiSxRovdebgXpB75IcHLV1hR8OMrjjWuZuUWuNbNyrXpYyRziD7lGkZpjk3hRH/eQedtdrZG0Xu8w9iAd51arIUh9b37w60mJBanspM9aklsqddBwXBeZ07A6zb/f1EtEEzLp0AuRwl2+Hc1+Ag2Gr54EA6roXHSM1+MSdb212I8uZcjyyShupNIWSZX7d3EkKD1D6YNAChACLxyoZ5UiGc9ISI0B9sxVrfSPWvmvig7osh0Ixj95+Tt9P9tk6ttqKCtbhpqWCvc1xpCORPuqkhAOu9NhvpXxxX+F7xm3Ty2FTDWskBy6OZyYdFly0tNJFlAv+sa8wJZIFBPOaSN0IVdyhC+D7lJzQqN/J4yJkUZZuWNBph4wtFH4nFTwm05IyMhd/Z9mxFddNdiSv7LAV+nMrqjHcCwCu2mAemYg5W5IGVuzII/TnsdDXFH4TBOq6ZbFDWfJDHa8kLwjGlaFE3BlPznJ+15FdfDsV5/w2IGsHw21GuFS8FuCGkWTrQkpW6ZzVtmRJLEJlw4Rpgp0te9BSoCxjeyDhRpWMUjm+UFJaUXc54KUBK/DF8Xp05zvZbixRUsPdVUkujNkKsBVGPFFHwLDj0G20S2CAdqfclWygq9Vm16OrNb4Sd1qAuSPmr4pu7WiHlhnj0I+O8k2Mbt5JPq4uEsJZripJQYmjy6Jb0RrnOuY52bPuXNTBfFV75RoWcxe7TGZEZyfljqZKdSzwSqW4Mthme9CPGo1R6DKRD1G3Ik1qdUuI7aFnxNhqh/287i/90q0WdwvYruEUw53QOoBszogY7dcHulhespNNz8uNlm8i0eTWrBOcT3XvOpIn7RKQYIdD0XH6USq8rIIjaX8hSVceJLe3HX8Qgyol9ALVALLebeYHRCBXADP96BxlMq7G7fpm6k1tS8utdV4cXBqcbtFV52+runZ5RzAtsjeME84Ra2HMw/lpQY9C6VtuKWu9PLRkuO18EeLBCXMWJ/KyIraRyOcyHxr4GqtIXivXSDA03cKep5tgubqHRECMMs7hEWVhertd3gHZq6c+GoNEyHerw/ZU3i6iXo6LGIWLZb0/tWeBNtIFDw7LFbnmSTuH6bBwus0e9qBdfhS3OagxnTQO2Rnn3DTkCp7d4hthbnrb/abb8KtYuJjnwRDPSHIvdsZJLJphbux62PUSWkJ80bbJZQYgAkraZXNFMn49uoKeBsy2rtyiu1g7Ax8SnNiHsECozqvW/nzU5ta4G1y77ObyaMr6HtW3Ng5H3Hz0JMGsllV/9lWLXxDq3kMcpcOvuHHGNNEEFo6VOVPJyMpAt0k+lz0lmF+jAd+0XS1ZfETmkbM9GQwpDsGZFG7jkYYpkyxv2SlOK9Yi44V9zaqYlOmQC9p1PffMq9YzmDC/YUSc3WrdzdTiWl2dKCOLrVhGgk6FVHk+BHpfXKqsSBZ5wvGUeFIw2TrTw+4+rM7uadUf8lOciHp/E/hbJFi9TtWIu7mGDX7h+sVuzSXalT/hqo5w5c71xLJg1XORCNhNN7ZSzbdLyi0tRG8WHBbwMKUPcKI9Hge6WFf89rhn14q8CskjnNlyTa6O8XJ+3coJbMKXgU4YNSBOBJZ3B8Ps7WI+5+1VySy9dmekyeY+OFHYWoe10oHjUBV0zixoKpJ33PkGe0fmLGUXCHSLOpKik1dRTAYb2WKVtECKvVKfZQsuik/U/lQR6piz622shsF+tUzuu3PED/7qrLgyqYTOGoKRfHTTzrGwea2ZYsm1+1K8kpx2JZZmV6ojNzdk3OOtNZX5gurBXeFmywb92je2jVglBp/dyINRHa7HaK3s1PN4bA5tia+tS3IJ48GRkGrYwK2uTeK7RSVS/K7CTp6kS0eS5UKj74W5UxiJ1UJn9mDUbpizYnwV3cwTA78Gre0ZKEG1i/kS4UuE2FkZGxd9Vp8uCEox/Q2XxJ3q1SWN3LBEn+fzlWABRahd7qREYlBcCY8kGKVZz5PSdpQq4OVOtmIZ2R/VY4Sy1Xlrp4Gpxl7cGklV+0tkY+wyf5MhK5zz9wJ9um/pHBxX1R2NNf3EXNkgN92l7HfgUI9sgFeCf9nPrRuJCUkSIauD7WWjjRj09WK7t5GRWdlbwJLTDcZlsZLlt+aKxUda7eiE8+eGGYtDy3DWNlxuctGP7mWiLD1UGfLifJCkK8tfdQUW7QLZLvbHM7dcpeMtXJuWtpY320UAs+d8m4+8cxpvR9Y9KdflYK5uG2tBNdQeBAyN7XRDya0l4WTMmLSOSRyTmxMTzSZRGZirtQ/2APUCoCWcUKyTLeejayTq2ntaHs1xM9xdUotZ2l6h64S5yeoav+5Pt8wmVrisbpHqHrjIobxENEXZ6q3Cqe0cs+XUlude0pbXxmRoPQ9KMewTrsY5aZ8K4ciIGE23hBZd0iCi28R0zksnAZ5p6HOrsedosrClI+HctkuJBqV8dlV6Q8uVv3VgOz9wNNLXOFiKXX+BevDmkezhnL1ZWMpCPNQ6BtKs33N9ypGiwN3DFu59cMEVcX9wu6tSj9Z6yZjjaRGSxpxL+Xlwymhzf9uo94LtC7IJeyGXxvVKaoJMi8SEPlMjct3hC4ZNYjNsSWFhrnAryHdMoRsWomHr9XppnkxBux82+74IzAujDTRVMRrtcHAYaEaaZfb7Lmj2axAuGRFxt7jlNFWtHwnRAyMuVr06rs1dUu/nV88Z4ayUxSILi4hXmdU1pOAnqmK023fyyoHjdXRaLWiO6DOxhTuDyxUX/JAxm73TchlQdx5DCLiJL62qDQTzqvKOmiZbUi74cqhap0r0k7dvqHmpmzYc8Odrsm1zEnT4cFewiuPyltpvTxWsX5FRhO2SFrq+9E5pHmJIlkdnbmGoF4um46NzNStCUXxSLdSiJ2Vtcbt054WLq5pd+aq8wC8EKHeZjMCNqHdCxmBPoYSpmkRzz92FJ0bFxiOG/qB696rs4q6h9eba3RWKnd9piqGRoNoKx2uVraTrpnH6UCe5BWmXi5K2Moh8SGiEZKhjtHGJ74uzL8jnbNEZwqmK5jbFLOs715L0uBX8sRhOcJqUzke7iCxO3dihcEH6lFgFx8wtUPvig8Vtv7v295YJchm6dsj9TOXjC92xS15kqI47HleKxqzPoHWYi3kMrZw+n4C9FwgGrdyFtMHQe8RrxThHevw0IkcnKxQLxvQAZ+2Ut/a4PjcN/KZ0aFm16y7n0D0mIpxEj9HhNuj8NibDPd3WOnpOMMUEi2hP8Dc/s31MRKvOjwagq81+kbiL4gA6B7DEpmv1rvCEREYrYx9SqXm8n/KOEOaEr4TJCACSXHWksgsMLVgyl00fJ4FI6Chp1JsGX1aGZ91y7xIGrrYMBwfYBZy/mLkx95VNs+mvOKLai+Nuaax2FuYWDtPQTZ10XaxjtzaXIpQqhjQoCkdulkumBGEl+iN7uZCBlOHlxZDITcsoe7OkRdy8DpWt9xRam2RnZ6HE+ox9XlpXE8OUnLZl5YJ6qmmdW0YCrKadgIidETTuymqfd7KxskTWjLAAWNwoh57IyxcdbmCMCme1mLj7/vlaXruFKqr0aR5f17gjBpRGGIutb+miZ1jxqqoGPzsuTtdl6YyDcQd7B1QpSBRwXaj2xjetcLwXvU4DUszbYzaXw6RQQhuJqvqA4Esf1enq3JRDGLGMkpbERQMNRTW7I3K9Slu/oOFe9LiRjbsQuimf2WS1cGJERXSN33a3lXZUQlEKgQkHOvUWpFyVExmVRL3hVaeh5Tgds1BhOK9Gx2FIK6nPcT7aEPgKzsHRU+g1lobcV5yPmdQlIlb7HPQmI+BH74LIscECDcKG7CzqEitPlcNSoTbfMoHNJ5fY6Q2mTky00NA8plW0wARvflB2RHBWF4yQyvRQSKhTnNxCOns4hlduivS+29za07jTXV9xXc9J9i1e4lHLrPR7nS6uNKx6QjbXCnOv+hO7v7PZqIi07KNw0xcGxvKsErWcUfi6P2aDRbiXOSMNOJC8DcGxeGnw3Dbw2+upjfG7pAvLM46JoZkucraFc5qHO85YYeI6vTXqcmjd0d6AQ1PeckpLNsgh2jgrPztcZRmoq2W3hyC59MO0oz1mtRZ22snsqiQj9vVFYHImSw4gvh6xPqyZAYn6RIvdUKqRbSm2ZpVb2MYQSMQIr/6eQbWuum9dPTyomevnpYr0UsieCru9qH2Cltn12DaUFy4PKY6rbrvfght617xkM+hgdDmO+/nnlw8v00HO8zjm70+rpq/M/599c//6JfvbgezjHAbY3ueHrM//IP/XDy+VG0Hpr8cOddIGb1/cf3fo8HFa//FPhw718PoHBdOBcN+8nT01djD9vdyLM3cmmukk73Hq8/2Bxdvp+uSh59n59ALq8jyVgyoQ07Hcyx//ExTsEkQFKAAA -->
