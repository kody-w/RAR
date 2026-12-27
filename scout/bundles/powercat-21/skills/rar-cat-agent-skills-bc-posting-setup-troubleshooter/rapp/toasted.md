---
name: "rar-cat-agent-skills-bc-posting-setup-troubleshooter"
description: "Trace Business Central posting errors to configuration evidence and produce a correction proposal with sandbox retest steps."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/bc_posting_setup_troubleshooter", "rar_sha256": "0952d3ff1d74cfe94d21b9716f18b3d146b47eaa458d5e7390077a002a4af3a7", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.1", "author": "Fernando Artigas", "tags": ["business_central", "finance", "posting_groups", "troubleshooting"]}
---

BC Posting Setup Troubleshooter — Trace Business Central posting errors to configuration evidence and produce a correction proposal with sandbox retest steps.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a diagnose capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/bc-posting-setup-troubleshooter/
  Upstream author: Fernando Artigas
  Upstream version: 0.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `bc_posting_setup_troubleshooter_agent.py` and embedded as the fenced Python below (sha256 0952d3ff1d74cfe9…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `bc_posting_setup_troubleshooter_agent.py` first:

```bash
python3 bc_posting_setup_troubleshooter_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 bc_posting_setup_troubleshooter_agent.py   # or on stdin
python3 bc_posting_setup_troubleshooter_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/bc_posting_setup_troubleshooter_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/bc_posting_setup_troubleshooter_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/bc_posting_setup_troubleshooter/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
BC Posting Setup Troubleshooter — Trace Business Central posting errors to configuration evidence and produce a correction proposal with sandbox retest steps.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a diagnose capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/bc-posting-setup-troubleshooter/
  Upstream author: Fernando Artigas
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/bc_posting_setup_troubleshooter',
    "version": '2.1.1',
    "display_name": 'BC Posting Setup Troubleshooter',
    "description": 'Trace Business Central posting errors to configuration evidence and produce a correction proposal with sandbox retest steps.',
    "author": 'Fernando Artigas',
    "tags": ['business_central', 'finance', 'posting_groups', 'troubleshooting'],
    "category": 'general',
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
        "upstream_slug": 'bc-posting-setup-troubleshooter',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/bc-posting-setup-troubleshooter/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '20536eddb65f6ba6',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork'],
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
_SPEC = {'archetype': 'diagnose', 'checks': ['The symptom is recorded separately from any theory about it.', 'A reliable reproduction exists.', 'Causation was demonstrated by toggling it, not inferred from correlation.', 'A regression check now covers the failure.'], 'confidence': 0.667, 'deliverable': 'A diagnosis: observed symptom, reproduction, the boundary that isolated it, demonstrated cause, fix, and the check that pins it.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'environment': 'Optional. Where it happens, and where it does not.', 'subject': 'The symptom — what was observed, not what you think caused it.'}, 'refined_by': 'rules', 'signals': ['tag:troubleshooting'], 'steps': ['Separate the symptom from the theory. Write down only what was observed, with timestamps.', 'Establish a reliable reproduction. An intermittent bug you cannot trigger is not yet being debugged, it is being guessed at.', 'Find the boundary: the nearest case that works and the nearest that fails. The cause lives between them.', 'Bisect that gap, changing one variable at a time.', 'Confirm the cause by making the failure appear and disappear on demand.', 'Fix the cause, then add the check that would have caught it — otherwise it returns under a different symptom.'], 'subject_label': 'symptom to diagnose', 'verb': 'Diagnose'}


class BcPostingSetupTroubleshooter(BasicAgent):
    """Diagnose agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BcPostingSetupTroubleshooter'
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
    print(BcPostingSetupTroubleshooter().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
