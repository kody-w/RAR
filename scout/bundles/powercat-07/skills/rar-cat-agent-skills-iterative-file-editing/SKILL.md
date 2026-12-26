---
name: "rar-cat-agent-skills-iterative-file-editing"
description: "In Copilot Studio, re-sending an edited file under the same name fails to deliver it \u2014 the change is made but never reaches the user. This skill gives each iteration a new version-numbered filename (report_v1.docx, report_v2.docx\u2026) so every update actually lands in the chat as its own attachment."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/iterative_file_editing", "rar_sha256": "f0b771bcadeb96d662a962faa1864b9b076f0d326ee5b7fe1bcab97bc730c29b", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Adi Leibowitz", "tags": ["files", "iteration", "workflow", "collaboration", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/iterative_file_editing`. The original RAPP
agent is preserved byte-for-byte in `iterative_file_editing_agent.py` and in the RCI capsule.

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
