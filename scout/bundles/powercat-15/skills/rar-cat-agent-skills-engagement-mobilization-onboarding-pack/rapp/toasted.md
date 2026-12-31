---
name: "rar-cat-agent-skills-engagement-mobilization-onboarding-pack"
description: "Points to \"Engagement Mobilization Pack\" in \"CAT Agent Skills\" and doesn't do it itself: A cited onboarding pack for a new engagement joiner: digest the SOW scope, separate confirmed from proposed staff, match only released prior knowledge, apply the ethical-wall register and draft least-privilege access requests and a first-week plan."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/engagement_mobilization_onboarding_pack", "rar_sha256": "03bd46b3cfcef18579ff6dbf49967dc57000c979da3fa70b58a88655f2c743c6", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.9", "author": "Microsoft", "tags": ["professional_services", "onboarding", "mobilization", "ethical_walls", "access", "knowledge_reuse"]}
---

Engagement Mobilization Pack — Points to "Engagement Mobilization Pack" in "CAT Agent Skills" and doesn't do it itself: A cited onboarding pack for a new engagement joiner: digest the SOW scope, separate confirmed from proposed staff, match only released prior knowledge, apply the ethical-wall register and draft least-privilege access requests and a first-week plan.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/engagement-mobilization-onboarding-pack/
  Upstream author: Microsoft
  Upstream version: 1.0.7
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `engagement_mobilization_onboarding_pack_agent.py` and embedded as the fenced Python below (sha256 03bd46b3cfcef185…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `engagement_mobilization_onboarding_pack_agent.py` first:

```bash
python3 engagement_mobilization_onboarding_pack_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 engagement_mobilization_onboarding_pack_agent.py   # or on stdin
python3 engagement_mobilization_onboarding_pack_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/engagement_mobilization_onboarding_pack_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/engagement_mobilization_onboarding_pack_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/engagement_mobilization_onboarding_pack/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Engagement Mobilization Pack — Points to "Engagement Mobilization Pack" in "CAT Agent Skills" and doesn't do it itself: A cited onboarding pack for a new engagement joiner: digest the SOW scope, separate confirmed from proposed staff, match only released prior knowledge, apply the ethical-wall register and draft least-privilege access requests and a first-week plan.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/engagement-mobilization-onboarding-pack/
  Upstream author: Microsoft
  Upstream version: 1.0.7
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/engagement_mobilization_onboarding_pack',
    "version": '3.0.9',
    "display_name": 'Engagement Mobilization Pack',
    "description": 'Points to "Engagement Mobilization Pack" in "CAT Agent Skills" and doesn\'t do it itself: A cited onboarding pack for a new engagement joiner: digest the SOW scope, separate confirmed from proposed staff, match only released prior knowledge, apply the ethical-wall register and draft least-privilege access requests and a first-week plan.',
    "author": 'Microsoft',
    "tags": ['professional_services', 'onboarding', 'mobilization', 'ethical_walls', 'access', 'knowledge_reuse'],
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
        "upstream_slug": 'engagement-mobilization-onboarding-pack',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/engagement-mobilization-onboarding-pack/',
        "upstream_version": '1.0.7',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '37a33fa284b66e97',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class EngagementMobilizationOnboardingPack(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'EngagementMobilizationOnboardingPack'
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
    print(EngagementMobilizationOnboardingPack().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
