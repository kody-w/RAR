---
name: "rar-cat-agent-skills-sharepoint-list-formatter"
description: "Turns any SharePoint list data into a clean, consistent markdown table. Dynamic columns based on list type and query, plus a one-click Open link for every row."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sharepoint_list_formatter", "rar_sha256": "a0bf73f409e4d9c379fe230bda3829e23a769c452b840a9fd750a926a7204b50", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Mathias Salomonsen", "tags": ["sharepoint", "microsoft_365", "productivity", "tables", "data"]}
---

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
