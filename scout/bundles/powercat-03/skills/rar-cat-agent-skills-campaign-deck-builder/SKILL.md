---
name: "rar-cat-agent-skills-campaign-deck-builder"
description: "Turn a short interview into a charming, vibrant 3-slide marketing-campaign deck by filling a bundled PowerPoint template."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/campaign_deck_builder", "rar_sha256": "9163a98ec24c748d0ad78638c1bb00e58bf3d32d5a50a56ed2159edde43b2d8d", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Adi Leibowitz", "tags": ["marketing", "presentations", "powerpoint", "automation", "scripts"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/campaign_deck_builder`. The original RAPP
agent is preserved byte-for-byte in `campaign_deck_builder_agent.py` and in the RCI capsule.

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
