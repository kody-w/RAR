---
name: "rar-cat-agent-skills-knowledge-source-router"
description: "Points to \"Knowledge Source Router\" in \"CAT Agent Skills\" and doesn't do it itself: Route country-specific SharePoint questions through Country metadata first, then search only the complete set of matching documents."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/knowledge_source_router", "rar_sha256": "79ef4fa1cdd5e812c856a6bb294e744cb4e150868730812957f9d64e08bf327b", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "4.0.4", "author": "Adi Leibowitz", "tags": ["knowledge", "routing", "sharepoint", "metadata", "grounding"]}
---

Knowledge Source Router — Points to "Knowledge Source Router" in "CAT Agent Skills" and doesn't do it itself: Route country-specific SharePoint questions through Country metadata first, then search only the complete set of matching documents.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/knowledge-source-router/
  Upstream author: Adi Leibowitz
  Upstream version: 2.0.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `knowledge_source_router_agent.py` and embedded as the fenced Python below (sha256 79ef4fa1cdd5e812…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `knowledge_source_router_agent.py` first:

```bash
python3 knowledge_source_router_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 knowledge_source_router_agent.py   # or on stdin
python3 knowledge_source_router_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/knowledge_source_router_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/knowledge_source_router_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/knowledge_source_router/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Knowledge Source Router — Points to "Knowledge Source Router" in "CAT Agent Skills" and doesn't do it itself: Route country-specific SharePoint questions through Country metadata first, then search only the complete set of matching documents.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/knowledge-source-router/
  Upstream author: Adi Leibowitz
  Upstream version: 2.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/knowledge_source_router',
    "version": '4.0.4',
    "display_name": 'Knowledge Source Router',
    "description": 'Points to "Knowledge Source Router" in "CAT Agent Skills" and doesn\'t do it itself: Route country-specific SharePoint questions through Country metadata first, then search only the complete set of matching documents.',
    "author": 'Adi Leibowitz',
    "tags": ['knowledge', 'routing', 'sharepoint', 'metadata', 'grounding'],
    "category": 'integrations',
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
        "upstream_slug": 'knowledge-source-router',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/knowledge-source-router/',
        "upstream_version": '2.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '93c1669415468e23',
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
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class KnowledgeSourceRouter(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'KnowledgeSourceRouter'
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
    print(KnowledgeSourceRouter().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
