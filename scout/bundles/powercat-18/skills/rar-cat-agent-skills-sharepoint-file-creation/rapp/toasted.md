---
name: "rar-cat-agent-skills-sharepoint-file-creation"
description: "Points to \"SharePoint File Creation\" in \"CAT Agent Skills\" and doesn't do it itself: Generate a requested file, enforce a safe pre-upload size gate, and upload it to SharePoint without streaming bytes through the model."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sharepoint_file_creation", "rar_sha256": "575731809ac65132dbcacb46d0911f4fec9b78e92e28e2758262b5d6d92a7cb8", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.3", "author": "Lewis Baybutt", "tags": ["sharepoint", "files", "upload", "microsoft_365"]}
---

SharePoint File Creation — Points to "SharePoint File Creation" in "CAT Agent Skills" and doesn't do it itself: Generate a requested file, enforce a safe pre-upload size gate, and upload it to SharePoint without streaming bytes through the model.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `sharepoint_file_creation_agent.py` and embedded as the fenced Python below (sha256 575731809ac65132…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `sharepoint_file_creation_agent.py` first:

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
SharePoint File Creation — Points to "SharePoint File Creation" in "CAT Agent Skills" and doesn't do it itself: Generate a requested file, enforce a safe pre-upload size gate, and upload it to SharePoint without streaming bytes through the model.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.0.3',
    "display_name": 'SharePoint File Creation',
    "description": 'Points to "SharePoint File Creation" in "CAT Agent Skills" and doesn\'t do it itself: Generate a requested file, enforce a safe pre-upload size gate, and upload it to SharePoint without streaming bytes through the model.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(SharepointFileCreation().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
