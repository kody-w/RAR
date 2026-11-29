---
name: "rar-aibast-library-content-launch-clearance"
description: "Help programming, distribution and rights teams confirm where, when and on which platform a title can launch from a synthetic rights snapshot: the launch clearance by territory and platform with the exact contract clause cited, the distribution window and any holdback that blocks an earlier date, and whether the request is ready for rights-team approval. The agent never schedules or publishes a t\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/content_launch_clearance", "rar_sha256": "1a5bfeb1cd0d35f87a9967e5ef82260935479e041686127547417c0b9b1d917d", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["media", "streaming", "rights_and_clearances", "content_distribution", "launch_planning"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/content_launch_clearance`. The original RAPP
agent is preserved byte-for-byte in `content_launch_clearance_agent.py` and in the RCI capsule.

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

Content Launch Clearance Agent — Help programming, distribution and rights teams confirm where, when and on which platform a title can launch from a synthetic rights snapshot: the launch clearance by territory and platform with the exact contract clause cited, the distribution window and any holdback that blocks an earlier date, and whether the request is ready for rights-team approval. The agent never schedules or publishes a t…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/telecom_media_gaming_stacks/content_launch_clearance_stack/content_launch_clearance_agent.py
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
      "description": "What to apply this capability to.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `content_launch_clearance_agent.py` and embedded as the fenced Python below (sha256 1a5bfeb1cd0d35f8…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `content_launch_clearance_agent.py` first:

```bash
python3 content_launch_clearance_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 content_launch_clearance_agent.py   # or on stdin
python3 content_launch_clearance_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/content_launch_clearance_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/content_launch_clearance_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/content_launch_clearance/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Content Launch Clearance Agent — Help programming, distribution and rights teams confirm where, when and on which platform a title can launch from a synthetic rights snapshot: the launch clearance by territory and platform with the exact contract clause cited, the distribution window and any holdback that blocks an earlier date, and whether the request is ready for rights-team approval. The agent never schedules or publishes a t…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/telecom_media_gaming_stacks/content_launch_clearance_stack/content_launch_clearance_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/content_launch_clearance',
    "version": '3.0.0',
    "display_name": 'Content Launch Clearance Agent',
    "description": 'Help programming, distribution and rights teams confirm where, when and on which platform a title can launch from a synthetic rights snapshot: the launch clearance by territory and platform with the exact contract clause cited, the distribution window and any holdback that blocks an earlier date, and whether the request is ready for rights-team approval. The agent never schedules or publishes a t…',
    "author": 'AIBAST',
    "tags": ['media', 'streaming', 'rights_and_clearances', 'content_distribution', 'launch_planning'],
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
        "upstream_slug": 'content-launch-clearance',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/telecom_media_gaming_stacks/content_launch_clearance_stack/content_launch_clearance_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'ebe14e19945f19c3',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/telecom_media_gaming_stacks/content_launch_clearance_stack/content_launch_clearance_agent.py'},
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
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class ContentLaunchClearance(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ContentLaunchClearance'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to apply this capability to.', 'type': 'string'}},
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
    print(ContentLaunchClearance().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
