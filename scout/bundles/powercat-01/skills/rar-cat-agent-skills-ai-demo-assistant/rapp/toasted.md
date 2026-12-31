---
name: "rar-cat-agent-skills-ai-demo-assistant"
description: "Points to \"AI Demo Assistant\" in \"CAT Agent Skills\" and doesn't do it itself: Turns a customer name, line of business, and personas into a ready-to-seed Microsoft 365 Copilot demo \u2014 fictional Word/PowerPoint/Excel example files plus a full delivery and provisioning plan, with optional one-click seeding to OneDrive and Teams."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/ai_demo_assistant", "rar_sha256": "d5b13b30df2f291a908189ae84fbbfe915038647aa211a7b0d09b1f5a53fa3af", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Doak Moore", "tags": ["demo", "copilot", "microsoft_365", "sales_enablement", "content", "productivity"]}
---

AI Demo Assistant — Points to "AI Demo Assistant" in "CAT Agent Skills" and doesn't do it itself: Turns a customer name, line of business, and personas into a ready-to-seed Microsoft 365 Copilot demo — fictional Word/PowerPoint/Excel example files plus a full delivery and provisioning plan, with optional one-click seeding to OneDrive and Teams.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/ai-demo-assistant/
  Upstream author: Doak Moore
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `ai_demo_assistant_agent.py` and embedded as the fenced Python below (sha256 d5b13b30df2f291a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `ai_demo_assistant_agent.py` first:

```bash
python3 ai_demo_assistant_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 ai_demo_assistant_agent.py   # or on stdin
python3 ai_demo_assistant_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/ai_demo_assistant_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/ai_demo_assistant_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/ai_demo_assistant/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
AI Demo Assistant — Points to "AI Demo Assistant" in "CAT Agent Skills" and doesn't do it itself: Turns a customer name, line of business, and personas into a ready-to-seed Microsoft 365 Copilot demo — fictional Word/PowerPoint/Excel example files plus a full delivery and provisioning plan, with optional one-click seeding to OneDrive and Teams.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/ai-demo-assistant/
  Upstream author: Doak Moore
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/ai_demo_assistant',
    "version": '3.0.4',
    "display_name": 'AI Demo Assistant',
    "description": 'Points to "AI Demo Assistant" in "CAT Agent Skills" and doesn\'t do it itself: Turns a customer name, line of business, and personas into a ready-to-seed Microsoft 365 Copilot demo — fictional Word/PowerPoint/Excel example files plus a full delivery and provisioning plan, with optional one-click seeding to OneDrive and Teams.',
    "author": 'Doak Moore',
    "tags": ['demo', 'copilot', 'microsoft_365', 'sales_enablement', 'content', 'productivity'],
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
        "upstream_slug": 'ai-demo-assistant',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/ai-demo-assistant/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'd2522fa50acd22f6',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class AiDemoAssistant(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AiDemoAssistant'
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
    print(AiDemoAssistant().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
