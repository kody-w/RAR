---
name: "rar-cat-agent-skills-sharepoint-file-creation"
description: "Generate a requested file, enforce a safe pre-upload size gate, and upload it to SharePoint without streaming bytes through the model."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sharepoint_file_creation", "rar_sha256": "4884885dcf1128cc24ea5a2ad2abcf796496dce0b4d3b2bb98012c6efb0229c6", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.2", "author": "Lewis Baybutt", "tags": ["sharepoint", "files", "upload", "microsoft_365"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/sharepoint_file_creation`. The original RAPP
agent is preserved byte-for-byte in `sharepoint_file_creation_agent.py` and in the RCI capsule.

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
