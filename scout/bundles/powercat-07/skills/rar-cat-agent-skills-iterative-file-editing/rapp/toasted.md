---
name: "rar-cat-agent-skills-iterative-file-editing"
description: "Points to \"Iterative File Editing\" in \"CAT Agent Skills\" and doesn't do it itself: In Copilot Studio, re-sending an edited file under the same name fails to deliver it \u2014 the change is made but never reaches the user. This skill gives each iteration a new version-numbered filename (report_v1.docx, report_v2.docx\u2026) so every update actually lands in the chat as its own attachment."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/iterative_file_editing", "rar_sha256": "876610dd12ac600eef249403c547a7a404a366d7d3f2a1fa5e0c97f50ae45115", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Adi Leibowitz", "tags": ["files", "iteration", "workflow", "collaboration", "productivity"]}
---

Iterative File Editing — Points to "Iterative File Editing" in "CAT Agent Skills" and doesn't do it itself: In Copilot Studio, re-sending an edited file under the same name fails to deliver it — the change is made but never reaches the user. This skill gives each iteration a new version-numbered filename (report_v1.docx, report_v2.docx…) so every update actually lands in the chat as its own attachment.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/iterative-file-editing/
  Upstream author: Adi Leibowitz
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `iterative_file_editing_agent.py` and embedded as the fenced Python below (sha256 876610dd12ac600e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `iterative_file_editing_agent.py` first:

```bash
python3 iterative_file_editing_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 iterative_file_editing_agent.py   # or on stdin
python3 iterative_file_editing_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/iterative_file_editing_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/iterative_file_editing_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/iterative_file_editing/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Iterative File Editing — Points to "Iterative File Editing" in "CAT Agent Skills" and doesn't do it itself: In Copilot Studio, re-sending an edited file under the same name fails to deliver it — the change is made but never reaches the user. This skill gives each iteration a new version-numbered filename (report_v1.docx, report_v2.docx…) so every update actually lands in the chat as its own attachment.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/iterative-file-editing/
  Upstream author: Adi Leibowitz
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/iterative_file_editing',
    "version": '3.0.4',
    "display_name": 'Iterative File Editing',
    "description": 'Points to "Iterative File Editing" in "CAT Agent Skills" and doesn\'t do it itself: In Copilot Studio, re-sending an edited file under the same name fails to deliver it — the change is made but never reaches the user. This skill gives each iteration a new version-numbered filename (report_v1.docx, report_v2.docx…) so every update actually lands in the chat as its own attachment.',
    "author": 'Adi Leibowitz',
    "tags": ['files', 'iteration', 'workflow', 'collaboration', 'productivity'],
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
        "upstream_slug": 'iterative-file-editing',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/iterative-file-editing/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'e1644f6beeca3d75',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio'],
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:workflow'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class IterativeFileEditing(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'IterativeFileEditing'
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
    print(IterativeFileEditing().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
