---
name: "rar-cat-agent-skills-sharepoint-list-formatter"
description: "Points to \"SharePoint List Formatter\" in \"CAT Agent Skills\" and doesn't do it itself: Turns any SharePoint list data into a clean, consistent markdown table. Dynamic columns based on list type and query, plus a one-click Open link for every row."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sharepoint_list_formatter", "rar_sha256": "b2f4112e8598cef5c2ab957b3f91c58518e0073ce2053053e2900849e4cb2342", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Mathias Salomonsen", "tags": ["sharepoint", "microsoft_365", "productivity", "tables", "data"]}
---

SharePoint List Formatter — Points to "SharePoint List Formatter" in "CAT Agent Skills" and doesn't do it itself: Turns any SharePoint list data into a clean, consistent markdown table. Dynamic columns based on list type and query, plus a one-click Open link for every row.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `sharepoint_list_formatter_agent.py` and embedded as the fenced Python below (sha256 b2f4112e8598cef5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `sharepoint_list_formatter_agent.py` first:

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
SharePoint List Formatter — Points to "SharePoint List Formatter" in "CAT Agent Skills" and doesn't do it itself: Turns any SharePoint list data into a clean, consistent markdown table. Dynamic columns based on list type and query, plus a one-click Open link for every row.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'SharePoint List Formatter',
    "description": 'Points to "SharePoint List Formatter" in "CAT Agent Skills" and doesn\'t do it itself: Turns any SharePoint list data into a clean, consistent markdown table. Dynamic columns based on list type and query, plus a one-click Open link for every row.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(SharepointListFormatter().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
