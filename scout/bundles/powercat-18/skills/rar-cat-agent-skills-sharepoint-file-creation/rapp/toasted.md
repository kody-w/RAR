---
name: "rar-cat-agent-skills-sharepoint-file-creation"
description: "Generate a requested file, enforce a safe pre-upload size gate, and upload it to SharePoint without streaming bytes through the model."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sharepoint_file_creation", "rar_sha256": "4884885dcf1128cc24ea5a2ad2abcf796496dce0b4d3b2bb98012c6efb0229c6", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.2", "author": "Lewis Baybutt", "tags": ["sharepoint", "files", "upload", "microsoft_365"]}
---

SharePoint File Creation — Generate a requested file, enforce a safe pre-upload size gate, and upload it to SharePoint without streaming bytes through the model.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/sharepoint-file-creation/
  Upstream author: Lewis Baybutt
  Upstream version: 1.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "audience": {
      "description": "Optional. Who reads it \u2014 this drives register, length and what can be assumed.",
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
      "description": "What to produce, and about what.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `sharepoint_file_creation_agent.py` and embedded as the fenced Python below (sha256 4884885dcf1128cc…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `sharepoint_file_creation_agent.py` first:

```bash
python3 sharepoint_file_creation_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 sharepoint_file_creation_agent.py   # or on stdin
python3 sharepoint_file_creation_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/sharepoint_file_creation_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/sharepoint_file_creation_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/sharepoint_file_creation/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
SharePoint File Creation — Generate a requested file, enforce a safe pre-upload size gate, and upload it to SharePoint without streaming bytes through the model.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/sharepoint-file-creation/
  Upstream author: Lewis Baybutt
  Upstream version: 1.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/sharepoint_file_creation',
    "version": '3.0.2',
    "display_name": 'SharePoint File Creation',
    "description": 'Generate a requested file, enforce a safe pre-upload size gate, and upload it to SharePoint without streaming bytes through the model.',
    "author": 'Lewis Baybutt',
    "tags": ['sharepoint', 'files', 'upload', 'microsoft_365'],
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
        "upstream_slug": 'sharepoint-file-creation',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/sharepoint-file-creation/',
        "upstream_version": '1.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '60c16ee5072a90b7',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:generate'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class SharepointFileCreation(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SharepointFileCreation'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'audience': {'description': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to produce, and about what.', 'type': 'string'}},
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
    print(SharepointFileCreation().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
