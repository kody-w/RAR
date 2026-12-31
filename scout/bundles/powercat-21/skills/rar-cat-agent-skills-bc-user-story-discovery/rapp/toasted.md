---
name: "rar-cat-agent-skills-bc-user-story-discovery"
description: "Points to \"Business Central User Story Discovery\" in \"CAT Agent Skills\" and doesn't do it itself: Turn workshop notes into a reviewable Business Central user story with testable acceptance criteria."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/bc_user_story_discovery", "rar_sha256": "4d364fb30a8ce610d91b854b9eb3861b71c3020eeaf44ece1bf8ced3191d005f", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Fernando Artigas Alfonso", "tags": ["business_central", "requirements", "productivity"]}
---

Business Central User Story Discovery — Points to "Business Central User Story Discovery" in "CAT Agent Skills" and doesn't do it itself: Turn workshop notes into a reviewable Business Central user story with testable acceptance criteria.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/bc-user-story-discovery/
  Upstream author: Fernando Artigas Alfonso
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
      "description": "The input to convert \u2014 path, URL or payload.",
      "type": "string"
    },
    "target_format": {
      "description": "Optional. The desired output format.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `bc_user_story_discovery_agent.py` and embedded as the fenced Python below (sha256 4d364fb30a8ce610…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `bc_user_story_discovery_agent.py` first:

```bash
python3 bc_user_story_discovery_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 bc_user_story_discovery_agent.py   # or on stdin
python3 bc_user_story_discovery_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/bc_user_story_discovery_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/bc_user_story_discovery_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/bc_user_story_discovery/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Business Central User Story Discovery — Points to "Business Central User Story Discovery" in "CAT Agent Skills" and doesn't do it itself: Turn workshop notes into a reviewable Business Central user story with testable acceptance criteria.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/bc-user-story-discovery/
  Upstream author: Fernando Artigas Alfonso
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/bc_user_story_discovery',
    "version": '3.0.2',
    "display_name": 'Business Central User Story Discovery',
    "description": 'Points to "Business Central User Story Discovery" in "CAT Agent Skills" and doesn\'t do it itself: Turn workshop notes into a reviewable Business Central user story with testable acceptance criteria.',
    "author": 'Fernando Artigas Alfonso',
    "tags": ['business_central', 'requirements', 'productivity'],
    "category": 'general',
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
        "upstream_slug": 'bc-user-story-discovery',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/bc-user-story-discovery/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'fdcb66d3e16521eb',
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
_SPEC = {'archetype': 'convert', 'checks': ['Record counts reconcile between input and output.', 'Every unmapped field is listed with its disposition.', 'A round-trip on the sample is lossless, or the loss is documented and intended.', 'The conversion is rerunnable and produces identical output.'], 'confidence': 1.0, 'deliverable': 'Converted output plus a mapping table, an unmapped-field list, and a reconciliation showing nothing was lost silently.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The input to convert — path, URL or payload.', 'target_format': 'Optional. The desired output format.'}, 'refined_by': 'rules', 'signals': ['word:into'], 'steps': ['Characterise the input completely before writing any mapping: schema, encoding, size, and every optional field actually present.', 'Define the target contract with the same rigour, including what the consumer requires versus merely accepts.', 'Map field by field, and write down the fields with no counterpart — silent drops are how conversions lose data.', 'Decide the policy for the unmappable: fail, default, or carry through as an extension. Never drop by accident.', 'Convert a representative sample first and diff it against the input on the fields that matter.', 'Run the whole set, then reconcile counts and checksums between input and output.'], 'subject_label': 'input to convert', 'verb': 'Convert'}


class BcUserStoryDiscovery(BasicAgent):
    """Convert agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BcUserStoryDiscovery'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The input to convert — path, URL or payload.', 'type': 'string'}, 'target_format': {'description': 'Optional. The desired output format.', 'type': 'string'}},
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
    print(BcUserStoryDiscovery().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
