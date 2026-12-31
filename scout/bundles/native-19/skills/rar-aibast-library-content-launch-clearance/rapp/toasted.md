---
name: "rar-aibast-library-content-launch-clearance"
description: "Points to \"Content Launch Clearance Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Help programming, distribution and rights teams confirm where, when and on which platform a title can launch from a synthetic rights snapshot: the launch clearance by territory and platform with the exact contract clause cited, the distribution window and any holdback that blocks an earlier date, and whether the request is ready for rights-team approval. The agent never schedules or publishes a t\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/content_launch_clearance", "rar_sha256": "444fc51113c02b81642ca259cf4930bd84122704891ee2789262696d985494e7", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["media", "streaming", "rights_and_clearances", "content_distribution", "launch_planning"]}
---

Content Launch Clearance Agent — Points to "Content Launch Clearance Agent" in "AIBAST Agents Library" and doesn't do it itself: Help programming, distribution and rights teams confirm where, when and on which platform a title can launch from a synthetic rights snapshot: the launch clearance by territory and platform with the exact contract clause cited, the distribution window and any holdback that blocks an earlier date, and whether the request is ready for rights-team approval. The agent never schedules or publishes a t…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `content_launch_clearance_agent.py` and embedded as the fenced Python below (sha256 444fc51113c02b81…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `content_launch_clearance_agent.py` first:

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
Content Launch Clearance Agent — Points to "Content Launch Clearance Agent" in "AIBAST Agents Library" and doesn't do it itself: Help programming, distribution and rights teams confirm where, when and on which platform a title can launch from a synthetic rights snapshot: the launch clearance by territory and platform with the exact contract clause cited, the distribution window and any holdback that blocks an earlier date, and whether the request is ready for rights-team approval. The agent never schedules or publishes a t…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Content Launch Clearance Agent',
    "description": 'Points to "Content Launch Clearance Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Help programming, distribution and rights teams confirm where, when and on which platform a title can launch from a synthetic rights snapshot: the launch clearance by territory and platform with the exact contract clause cited, the distribution window and any holdback that blocks an earlier date, and whether the request is ready for rights-team approval. The agent never schedules or publishes a t…',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(ContentLaunchClearance().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
