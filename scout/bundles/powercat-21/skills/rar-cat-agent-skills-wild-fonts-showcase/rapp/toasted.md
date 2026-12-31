---
name: "rar-cat-agent-skills-wild-fonts-showcase"
description: "Points to \"Wild Fonts Showcase\" in \"CAT Agent Skills\" and doesn't do it itself: Generate an electric five-page PDF specimen with four bundled Rubik Filtered fonts, or download the included default showcase."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/wild_fonts_showcase", "rar_sha256": "fd6297de55c91a252fb9e4743f4e30239dc708579cb0b5f345470ded9b5bf702", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Adi Leibowitz", "tags": ["pdf", "typography", "design", "fonts"]}
---

Wild Fonts Showcase — Points to "Wild Fonts Showcase" in "CAT Agent Skills" and doesn't do it itself: Generate an electric five-page PDF specimen with four bundled Rubik Filtered fonts, or download the included default showcase.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `wild_fonts_showcase_agent.py` and embedded as the fenced Python below (sha256 fd6297de55c91a25…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `wild_fonts_showcase_agent.py` first:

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
Wild Fonts Showcase — Points to "Wild Fonts Showcase" in "CAT Agent Skills" and doesn't do it itself: Generate an electric five-page PDF specimen with four bundled Rubik Filtered fonts, or download the included default showcase.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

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
    "version": '3.0.2',
    "display_name": 'Wild Fonts Showcase',
    "description": 'Points to "Wild Fonts Showcase" in "CAT Agent Skills" and doesn\'t do it itself: Generate an electric five-page PDF specimen with four bundled Rubik Filtered fonts, or download the included default showcase.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(WildFontsShowcase().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
