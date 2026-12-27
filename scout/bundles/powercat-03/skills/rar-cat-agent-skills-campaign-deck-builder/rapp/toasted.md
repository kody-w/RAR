---
name: "rar-cat-agent-skills-campaign-deck-builder"
description: "Turn a short interview into a charming, vibrant 3-slide marketing-campaign deck by filling a bundled PowerPoint template."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/campaign_deck_builder", "rar_sha256": "9163a98ec24c748d0ad78638c1bb00e58bf3d32d5a50a56ed2159edde43b2d8d", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Adi Leibowitz", "tags": ["marketing", "presentations", "powerpoint", "automation", "scripts"]}
---

Campaign Deck Builder — Turn a short interview into a charming, vibrant 3-slide marketing-campaign deck by filling a bundled PowerPoint template.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `campaign_deck_builder_agent.py` and embedded as the fenced Python below (sha256 9163a98ec24c748d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `campaign_deck_builder_agent.py` first:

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
Campaign Deck Builder — Turn a short interview into a charming, vibrant 3-slide marketing-campaign deck by filling a bundled PowerPoint template.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.3',
    "display_name": 'Campaign Deck Builder',
    "description": 'Turn a short interview into a charming, vibrant 3-slide marketing-campaign deck by filling a bundled PowerPoint template.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(CampaignDeckBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
