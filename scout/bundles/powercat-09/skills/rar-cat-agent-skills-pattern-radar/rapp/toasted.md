---
name: "rar-cat-agent-skills-pattern-radar"
description: "Points to \"Pattern Radar\" in \"CAT Agent Skills\" and doesn't do it itself: Scans your recent Microsoft 365 signals to surface recurring patterns worth productizing \u2014 things you keep explaining (blog candidates) or multi-step tasks you keep doing by hand (automation candidates)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/pattern_radar", "rar_sha256": "141182565be64bac15665126593d4f3e95c7a5f602110d68de296176b4385952", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Srinivas Varukala", "tags": ["productivity", "automation", "content", "email", "teams", "insights"]}
---

Pattern Radar — Points to "Pattern Radar" in "CAT Agent Skills" and doesn't do it itself: Scans your recent Microsoft 365 signals to surface recurring patterns worth productizing — things you keep explaining (blog candidates) or multi-step tasks you keep doing by hand (automation candidates).

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/pattern-radar/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `pattern_radar_agent.py` and embedded as the fenced Python below (sha256 141182565be64bac…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `pattern_radar_agent.py` first:

```bash
python3 pattern_radar_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 pattern_radar_agent.py   # or on stdin
python3 pattern_radar_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/pattern_radar_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/pattern_radar_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/pattern_radar/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Pattern Radar — Points to "Pattern Radar" in "CAT Agent Skills" and doesn't do it itself: Scans your recent Microsoft 365 signals to surface recurring patterns worth productizing — things you keep explaining (blog candidates) or multi-step tasks you keep doing by hand (automation candidates).

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/pattern-radar/
  Upstream author: Srinivas Varukala
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/pattern_radar',
    "version": '3.0.4',
    "display_name": 'Pattern Radar',
    "description": 'Points to "Pattern Radar" in "CAT Agent Skills" and doesn\'t do it itself: Scans your recent Microsoft 365 signals to surface recurring patterns worth productizing — things you keep explaining (blog candidates) or multi-step tasks you keep doing by hand (automation candidates).',
    "author": 'Srinivas Varukala',
    "tags": ['productivity', 'automation', 'content', 'email', 'teams', 'insights'],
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
        "upstream_slug": 'pattern-radar',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/pattern-radar/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '7cf8673aaf166cca',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Scout'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:email'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class PatternRadar(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PatternRadar'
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
    print(PatternRadar().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
