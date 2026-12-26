---
name: "rar-cat-agent-skills-sharepoint-list-formatter"
description: "Turns any SharePoint list data into a clean, consistent markdown table. Dynamic columns based on list type and query, plus a one-click Open link for every row."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sharepoint_list_formatter", "rar_sha256": "a0bf73f409e4d9c379fe230bda3829e23a769c452b840a9fd750a926a7204b50", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Mathias Salomonsen", "tags": ["sharepoint", "microsoft_365", "productivity", "tables", "data"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/sharepoint_list_formatter`. The original RAPP
agent is preserved byte-for-byte in `sharepoint_list_formatter_agent.py` and in the RCI capsule.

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

SharePoint List Formatter — Turns any SharePoint list data into a clean, consistent markdown table. Dynamic columns based on list type and query, plus a one-click Open link for every row.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/sharepoint-list-formatter/
  Upstream author: Mathias Salomonsen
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
    "data_source": {
      "description": "Optional. Where the evidence comes from.",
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
      "description": "The question to answer, stated as a question.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `sharepoint_list_formatter_agent.py` and embedded as the fenced Python below (sha256 a0bf73f409e4d9c3…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `sharepoint_list_formatter_agent.py` first:

```bash
python3 sharepoint_list_formatter_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 sharepoint_list_formatter_agent.py   # or on stdin
python3 sharepoint_list_formatter_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/sharepoint_list_formatter_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/sharepoint_list_formatter_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/sharepoint_list_formatter/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
SharePoint List Formatter — Turns any SharePoint list data into a clean, consistent markdown table. Dynamic columns based on list type and query, plus a one-click Open link for every row.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/sharepoint-list-formatter/
  Upstream author: Mathias Salomonsen
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/sharepoint_list_formatter',
    "version": '3.0.3',
    "display_name": 'SharePoint List Formatter',
    "description": 'Turns any SharePoint list data into a clean, consistent markdown table. Dynamic columns based on list type and query, plus a one-click Open link for every row.',
    "author": 'Mathias Salomonsen',
    "tags": ['sharepoint', 'microsoft_365', 'productivity', 'tables', 'data'],
    "category": 'pipeline',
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
        "upstream_slug": 'sharepoint-list-formatter',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/sharepoint-list-formatter/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'c71b27e1d3d9bb96',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio', 'Scout'],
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 0.667, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:data'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class SharepointListFormatter(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SharepointListFormatter'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'data_source': {'description': 'Optional. Where the evidence comes from.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The question to answer, stated as a question.', 'type': 'string'}},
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
    print(SharepointListFormatter().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
