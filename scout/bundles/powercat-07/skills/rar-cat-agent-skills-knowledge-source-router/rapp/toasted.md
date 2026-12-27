---
name: "rar-cat-agent-skills-knowledge-source-router"
description: "Route country-specific SharePoint questions through Country metadata first, then search only the complete set of matching documents."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/knowledge_source_router", "rar_sha256": "db7a12215fc7ed6b13914f1f00b453d9d99b5e5097b23aaa6f89c1b8faecdbc0", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "4.0.3", "author": "Adi Leibowitz", "tags": ["knowledge", "routing", "sharepoint", "metadata", "grounding"]}
---

Knowledge Source Router — Route country-specific SharePoint questions through Country metadata first, then search only the complete set of matching documents.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `knowledge_source_router_agent.py` and embedded as the fenced Python below (sha256 db7a12215fc7ed6b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `knowledge_source_router_agent.py` first:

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
Knowledge Source Router — Route country-specific SharePoint questions through Country metadata first, then search only the complete set of matching documents.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '4.0.3',
    "display_name": 'Knowledge Source Router',
    "description": 'Route country-specific SharePoint questions through Country metadata first, then search only the complete set of matching documents.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(KnowledgeSourceRouter().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
