---
name: "rar-cat-agent-skills-sharepoint-file-creation"
description: "Generate a requested file, enforce a safe pre-upload size gate, and upload it to SharePoint without streaming bytes through the model."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sharepoint_file_creation", "rar_sha256": "7b1b57ea4ab72f3c0ace2cf44f0e8811a9663c551a7892be3a7a9357464e5248", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.1", "author": "Lewis Baybutt", "tags": ["sharepoint", "files", "upload", "microsoft_365"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#sharepoint-file-creation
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `sharepoint_file_creation_agent.py` and embedded as the fenced Python below (sha256 7b1b57ea4ab72f3c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `sharepoint_file_creation_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#sharepoint-file-creation
  Upstream author: Lewis Baybutt
  Upstream version: 1.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/sharepoint_file_creation',
    "version": '3.0.1',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#sharepoint-file-creation',
        "upstream_version": '1.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8ede2f22ae89553d',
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
