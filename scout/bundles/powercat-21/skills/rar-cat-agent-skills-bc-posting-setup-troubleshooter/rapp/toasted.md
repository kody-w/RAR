---
name: "rar-cat-agent-skills-bc-posting-setup-troubleshooter"
description: "Points to \"BC Posting Setup Troubleshooter\" in \"CAT Agent Skills\" and doesn't do it itself: Trace Business Central posting errors to configuration evidence and produce a correction proposal with sandbox retest steps."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/bc_posting_setup_troubleshooter", "rar_sha256": "475b856459b616b434a354ae5e175536b2e313ee98b6af156b29e9ce1d01e0b1", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.1.2", "author": "Fernando Artigas", "tags": ["business_central", "finance", "posting_groups", "troubleshooting"]}
---

BC Posting Setup Troubleshooter — Points to "BC Posting Setup Troubleshooter" in "CAT Agent Skills" and doesn't do it itself: Trace Business Central posting errors to configuration evidence and produce a correction proposal with sandbox retest steps.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (diagnose), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `bc_posting_setup_troubleshooter_agent.py` and embedded as the fenced Python below (sha256 475b856459b616b4…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `bc_posting_setup_troubleshooter_agent.py` first:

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
BC Posting Setup Troubleshooter — Points to "BC Posting Setup Troubleshooter" in "CAT Agent Skills" and doesn't do it itself: Trace Business Central posting errors to configuration evidence and produce a correction proposal with sandbox retest steps.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (diagnose), made from the metadata we index.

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
    "version": '2.1.2',
    "display_name": 'BC Posting Setup Troubleshooter',
    "description": 'Points to "BC Posting Setup Troubleshooter" in "CAT Agent Skills" and doesn\'t do it itself: Trace Business Central posting errors to configuration evidence and produce a correction proposal with sandbox retest steps.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(BcPostingSetupTroubleshooter().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
