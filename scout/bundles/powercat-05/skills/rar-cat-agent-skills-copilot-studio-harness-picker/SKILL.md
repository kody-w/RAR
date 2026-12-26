---
name: "rar-cat-agent-skills-copilot-studio-harness-picker"
description: "Choose the right Copilot Studio harness and build shape; in Cowork, use GPT-5.6 with High effort for Detailed mode, Claude Opus 5 as fallback, or Auto for Quick mode."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_harness_picker", "rar_sha256": "e5a70b7dc1b05742cde5d62b969af9ce41439252aa7fa2a2ffbfb6ba20d1c332", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.3", "author": "Liam O'Grady", "tags": ["copilot_studio", "cowork", "architecture", "agent_design", "governance", "licensing"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/copilot_studio_harness_picker`. The original RAPP
agent is preserved byte-for-byte in `copilot_studio_harness_picker_agent.py` and in the RCI capsule.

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
