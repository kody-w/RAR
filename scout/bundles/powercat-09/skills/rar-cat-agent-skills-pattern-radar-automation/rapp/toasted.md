---
name: "rar-cat-agent-skills-pattern-radar-automation"
description: "Points to \"Pattern Radar (Scheduled)\" in \"CAT Agent Skills\" and doesn't do it itself: Twice a week, scans your recent Microsoft 365 signals and posts a Teams summary of recurring patterns worth productizing \u2014 things you keep explaining (blog candidates) and multi-step tasks you keep doing by hand (automation candidates). Read-only and privacy-aware."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/pattern_radar_automation", "rar_sha256": "ded42e2001f632e275576c91ce928393cadcc273e3c1384097f9b1695de0458a", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Srinivas Varukala", "tags": ["automation", "productivity", "teams", "email", "content", "insights"]}
---

Pattern Radar (Scheduled) — Points to "Pattern Radar (Scheduled)" in "CAT Agent Skills" and doesn't do it itself: Twice a week, scans your recent Microsoft 365 signals and posts a Teams summary of recurring patterns worth productizing — things you keep explaining (blog candidates) and multi-step tasks you keep doing by hand (automation candidates). Read-only and privacy-aware.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/pattern-radar-automation/
  Upstream author: Srinivas Varukala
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `pattern_radar_automation_agent.py` and embedded as the fenced Python below (sha256 ded42e2001f632e2…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `pattern_radar_automation_agent.py` first:

```bash
python3 pattern_radar_automation_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 pattern_radar_automation_agent.py   # or on stdin
python3 pattern_radar_automation_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/pattern_radar_automation_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/pattern_radar_automation_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/pattern_radar_automation/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Pattern Radar (Scheduled) — Points to "Pattern Radar (Scheduled)" in "CAT Agent Skills" and doesn't do it itself: Twice a week, scans your recent Microsoft 365 signals and posts a Teams summary of recurring patterns worth productizing — things you keep explaining (blog candidates) and multi-step tasks you keep doing by hand (automation candidates). Read-only and privacy-aware.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/pattern-radar-automation/
  Upstream author: Srinivas Varukala
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/pattern_radar_automation',
    "version": '3.0.4',
    "display_name": 'Pattern Radar (Scheduled)',
    "description": 'Points to "Pattern Radar (Scheduled)" in "CAT Agent Skills" and doesn\'t do it itself: Twice a week, scans your recent Microsoft 365 signals and posts a Teams summary of recurring patterns worth productizing — things you keep explaining (blog candidates) and multi-step tasks you keep doing by hand (automation candidates). Read-only and privacy-aware.',
    "author": 'Srinivas Varukala',
    "tags": ['automation', 'productivity', 'teams', 'email', 'content', 'insights'],
    "category": 'productivity',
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
        "upstream_slug": 'pattern-radar-automation',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/pattern-radar-automation/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8614d273b0009475',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Scout'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.421, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:email'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class PatternRadarAutomation(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PatternRadarAutomation'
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
    print(PatternRadarAutomation().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
