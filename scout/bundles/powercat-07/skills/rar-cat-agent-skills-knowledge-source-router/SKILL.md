---
name: "rar-cat-agent-skills-knowledge-source-router"
description: "Route country-specific SharePoint questions through Country metadata first, then search only the complete set of matching documents."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/knowledge_source_router", "rar_sha256": "db7a12215fc7ed6b13914f1f00b453d9d99b5e5097b23aaa6f89c1b8faecdbc0", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "4.0.3", "author": "Adi Leibowitz", "tags": ["knowledge", "routing", "sharepoint", "metadata", "grounding"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/knowledge_source_router`. The original RAPP
agent is preserved byte-for-byte in `knowledge_source_router_agent.py` and in the RCI capsule.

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
