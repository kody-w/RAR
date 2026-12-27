---
name: "rar-cat-agent-skills-copilot-studio-harness-picker"
description: "Choose the right Copilot Studio harness and build shape; in Cowork, use GPT-5.6 with High effort for Detailed mode, Claude Opus 5 as fallback, or Auto for Quick mode."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_harness_picker", "rar_sha256": "e5a70b7dc1b05742cde5d62b969af9ce41439252aa7fa2a2ffbfb6ba20d1c332", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.3", "author": "Liam O'Grady", "tags": ["copilot_studio", "cowork", "architecture", "agent_design", "governance", "licensing"]}
---

Copilot Studio Harness Picker — Choose the right Copilot Studio harness and build shape; in Cowork, use GPT-5.6 with High effort for Detailed mode, Claude Opus 5 as fallback, or Auto for Quick mode.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-harness-picker/
  Upstream author: Liam O'Grady
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "constraints": {
      "description": "Optional. Hard constraints \u2014 budget, platform, deadline, compliance.",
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
      "description": "What is being designed.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_harness_picker_agent.py` and embedded as the fenced Python below (sha256 e5a70b7dc1b05742…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_harness_picker_agent.py` first:

```bash
python3 copilot_studio_harness_picker_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 copilot_studio_harness_picker_agent.py   # or on stdin
python3 copilot_studio_harness_picker_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/copilot_studio_harness_picker_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/copilot_studio_harness_picker_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/copilot_studio_harness_picker/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Copilot Studio Harness Picker — Choose the right Copilot Studio harness and build shape; in Cowork, use GPT-5.6 with High effort for Detailed mode, Claude Opus 5 as fallback, or Auto for Quick mode.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-harness-picker/
  Upstream author: Liam O'Grady
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/copilot_studio_harness_picker',
    "version": '3.1.3',
    "display_name": 'Copilot Studio Harness Picker',
    "description": 'Choose the right Copilot Studio harness and build shape; in Cowork, use GPT-5.6 with High effort for Detailed mode, Claude Opus 5 as fallback, or Auto for Quick mode.',
    "author": "Liam O'Grady",
    "tags": ['copilot_studio', 'cowork', 'architecture', 'agent_design', 'governance', 'licensing'],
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
        "upstream_slug": 'copilot-studio-harness-picker',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-harness-picker/',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '2cfbe1a43cedec43',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio'],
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 0.6, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:architecture', 'word:shape'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class CopilotStudioHarnessPicker(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CopilotStudioHarnessPicker'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'constraints': {'description': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being designed.', 'type': 'string'}},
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
    print(CopilotStudioHarnessPicker().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
