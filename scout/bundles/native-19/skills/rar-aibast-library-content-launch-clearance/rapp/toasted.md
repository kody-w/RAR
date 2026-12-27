---
name: "rar-aibast-library-content-launch-clearance"
description: "Help programming, distribution and rights teams confirm where, when and on which platform a title can launch from a synthetic rights snapshot: the launch clearance by territory and platform with the exact contract clause cited, the distribution window and any holdback that blocks an earlier date, and whether the request is ready for rights-team approval. The agent never schedules or publishes a t\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/content_launch_clearance", "rar_sha256": "1a5bfeb1cd0d35f87a9967e5ef82260935479e041686127547417c0b9b1d917d", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["media", "streaming", "rights_and_clearances", "content_distribution", "launch_planning"]}
---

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
