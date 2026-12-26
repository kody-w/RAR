---
name: "rar-cat-agent-skills-bc-posting-setup-troubleshooter"
description: "Trace Business Central posting errors to configuration evidence and produce a correction proposal with sandbox retest steps."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/bc_posting_setup_troubleshooter", "rar_sha256": "0952d3ff1d74cfe94d21b9716f18b3d146b47eaa458d5e7390077a002a4af3a7", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.1", "author": "Fernando Artigas", "tags": ["business_central", "finance", "posting_groups", "troubleshooting"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/bc_posting_setup_troubleshooter`. The original RAPP
agent is preserved byte-for-byte in `bc_posting_setup_troubleshooter_agent.py` and in the RCI capsule.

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
