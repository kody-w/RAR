---
name: "rar-cat-agent-skills-wild-fonts-showcase"
description: "Generate an electric five-page PDF specimen with four bundled Rubik Filtered fonts, or download the included default showcase."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/wild_fonts_showcase", "rar_sha256": "8737180f5c0c696bcb4e3f31ccf440c51660d733a95aed4b7202f6b95b57d20d", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Adi Leibowitz", "tags": ["pdf", "typography", "design", "fonts"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/wild_fonts_showcase`. The original RAPP
agent is preserved byte-for-byte in `wild_fonts_showcase_agent.py` and in the RCI capsule.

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

Wild Fonts Showcase — Generate an electric five-page PDF specimen with four bundled Rubik Filtered fonts, or download the included default showcase.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/wild-fonts-showcase/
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
    "constraints": {
      "description": "Optional. Hard constraints \u2014 budget, platform, deadline, compliance.",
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
      "description": "What is being designed.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `wild_fonts_showcase_agent.py` and embedded as the fenced Python below (sha256 8737180f5c0c696b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `wild_fonts_showcase_agent.py` first:

```bash
python3 wild_fonts_showcase_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 wild_fonts_showcase_agent.py   # or on stdin
python3 wild_fonts_showcase_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/wild_fonts_showcase_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/wild_fonts_showcase_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/wild_fonts_showcase/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Wild Fonts Showcase — Generate an electric five-page PDF specimen with four bundled Rubik Filtered fonts, or download the included default showcase.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/wild-fonts-showcase/
  Upstream author: Adi Leibowitz
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/wild_fonts_showcase',
    "version": '3.0.1',
    "display_name": 'Wild Fonts Showcase',
    "description": 'Generate an electric five-page PDF specimen with four bundled Rubik Filtered fonts, or download the included default showcase.',
    "author": 'Adi Leibowitz',
    "tags": ['pdf', 'typography', 'design', 'fonts'],
    "category": 'creative',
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
        "upstream_slug": 'wild-fonts-showcase',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/wild-fonts-showcase/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '7233f4b22a3552ac',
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 0.667, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:design'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class WildFontsShowcase(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WildFontsShowcase'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'constraints': {'description': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being designed.', 'type': 'string'}},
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
    print(WildFontsShowcase().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
