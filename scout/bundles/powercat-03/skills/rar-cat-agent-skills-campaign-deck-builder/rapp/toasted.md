---
name: "rar-cat-agent-skills-campaign-deck-builder"
description: "Points to \"Campaign Deck Builder\" in \"CAT Agent Skills\" and doesn't do it itself: Turn a short interview into a charming, vibrant 3-slide marketing-campaign deck by filling a bundled PowerPoint template."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/campaign_deck_builder", "rar_sha256": "405e427ae829136ea2c5c33d4fe906671994d07449c0c15f7b42eb6bb85d3467", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Adi Leibowitz", "tags": ["marketing", "presentations", "powerpoint", "automation", "scripts"]}
---

Campaign Deck Builder — Points to "Campaign Deck Builder" in "CAT Agent Skills" and doesn't do it itself: Turn a short interview into a charming, vibrant 3-slide marketing-campaign deck by filling a bundled PowerPoint template.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/campaign-deck-builder/
  Upstream author: Adi Leibowitz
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `campaign_deck_builder_agent.py` and embedded as the fenced Python below (sha256 405e427ae829136e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `campaign_deck_builder_agent.py` first:

```bash
python3 campaign_deck_builder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 campaign_deck_builder_agent.py   # or on stdin
python3 campaign_deck_builder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/campaign_deck_builder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/campaign_deck_builder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/campaign_deck_builder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Campaign Deck Builder — Points to "Campaign Deck Builder" in "CAT Agent Skills" and doesn't do it itself: Turn a short interview into a charming, vibrant 3-slide marketing-campaign deck by filling a bundled PowerPoint template.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/campaign-deck-builder/
  Upstream author: Adi Leibowitz
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/campaign_deck_builder',
    "version": '3.0.4',
    "display_name": 'Campaign Deck Builder',
    "description": 'Points to "Campaign Deck Builder" in "CAT Agent Skills" and doesn\'t do it itself: Turn a short interview into a charming, vibrant 3-slide marketing-campaign deck by filling a bundled PowerPoint template.',
    "author": 'Adi Leibowitz',
    "tags": ['marketing', 'presentations', 'powerpoint', 'automation', 'scripts'],
    "category": 'devtools',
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
        "upstream_slug": 'campaign-deck-builder',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/campaign-deck-builder/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '38f4f3da2e1ff143',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:powerpoint', 'tag:presentations', 'word:deck'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class CampaignDeckBuilder(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CampaignDeckBuilder'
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
    print(CampaignDeckBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
