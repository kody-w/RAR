---
name: "rar-cat-agent-skills-what-to-use-when"
description: "Points to \"What to Use When\" in \"CAT Agent Skills\" and doesn't do it itself: Routes single-output requests to the best-fit included Microsoft 365 Copilot 1p agents and reserves Cowork for long-running or multi-output work."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/what_to_use_when", "rar_sha256": "150857fb38c69ff823904a658ca3f7dd201e34255f68993ff766f11207860c36", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Gaurav Mahajan", "tags": ["productivity", "automation", "copilot", "routing"]}
---

What to Use When — Points to "What to Use When" in "CAT Agent Skills" and doesn't do it itself: Routes single-output requests to the best-fit included Microsoft 365 Copilot 1p agents and reserves Cowork for long-running or multi-output work.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/what-to-use-when/
  Upstream author: Gaurav Mahajan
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `what_to_use_when_agent.py` and embedded as the fenced Python below (sha256 150857fb38c69ff8…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `what_to_use_when_agent.py` first:

```bash
python3 what_to_use_when_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 what_to_use_when_agent.py   # or on stdin
python3 what_to_use_when_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/what_to_use_when_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/what_to_use_when_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/what_to_use_when/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
What to Use When — Points to "What to Use When" in "CAT Agent Skills" and doesn't do it itself: Routes single-output requests to the best-fit included Microsoft 365 Copilot 1p agents and reserves Cowork for long-running or multi-output work.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/what-to-use-when/
  Upstream author: Gaurav Mahajan
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/what_to_use_when',
    "version": '3.0.4',
    "display_name": 'What to Use When',
    "description": 'Points to "What to Use When" in "CAT Agent Skills" and doesn\'t do it itself: Routes single-output requests to the best-fit included Microsoft 365 Copilot 1p agents and reserves Cowork for long-running or multi-output work.',
    "author": 'Gaurav Mahajan',
    "tags": ['productivity', 'automation', 'copilot', 'routing'],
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
        "upstream_slug": 'what-to-use-when',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/what-to-use-when/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'ea8a0c69c5b5c80d',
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:automation'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class WhatToUseWhen(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WhatToUseWhen'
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
    print(WhatToUseWhen().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
