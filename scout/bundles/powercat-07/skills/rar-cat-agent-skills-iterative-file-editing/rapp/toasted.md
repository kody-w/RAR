---
name: "rar-cat-agent-skills-iterative-file-editing"
description: "In Copilot Studio, re-sending an edited file under the same name fails to deliver it \u2014 the change is made but never reaches the user. This skill gives each iteration a new version-numbered filename (report_v1.docx, report_v2.docx\u2026) so every update actually lands in the chat as its own attachment."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/iterative_file_editing", "rar_sha256": "f0b771bcadeb96d662a962faa1864b9b076f0d326ee5b7fe1bcab97bc730c29b", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Adi Leibowitz", "tags": ["files", "iteration", "workflow", "collaboration", "productivity"]}
---

Iterative File Editing — In Copilot Studio, re-sending an edited file under the same name fails to deliver it — the change is made but never reaches the user. This skill gives each iteration a new version-numbered filename (report_v1.docx, report_v2.docx…) so every update actually lands in the chat as its own attachment.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `iterative_file_editing_agent.py` and embedded as the fenced Python below (sha256 f0b771bcadeb96d6…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `iterative_file_editing_agent.py` first:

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
Iterative File Editing — In Copilot Studio, re-sending an edited file under the same name fails to deliver it — the change is made but never reaches the user. This skill gives each iteration a new version-numbered filename (report_v1.docx, report_v2.docx…) so every update actually lands in the chat as its own attachment.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.3',
    "display_name": 'Iterative File Editing',
    "description": 'In Copilot Studio, re-sending an edited file under the same name fails to deliver it — the change is made but never reaches the user. This skill gives each iteration a new version-numbered filename (report_v1.docx, report_v2.docx…) so every update actually lands in the chat as its own attachment.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(IterativeFileEditing().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
