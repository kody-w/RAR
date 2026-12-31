---
name: "rar-cat-agent-skills-legal-for-cowork"
description: "Points to \"Legal\" in \"CAT Agent Skills\" and doesn't do it itself: Understand, organize, review, and prepare legal documents."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/legal_for_cowork", "rar_sha256": "59edf10cabaf5b3d6655f355cfe39db6e4e75266e4c328381e8aa80e6a17dfae", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.12", "author": "Microsoft", "tags": ["legal", "contracts", "document_review"]}
---

Legal — Points to "Legal" in "CAT Agent Skills" and doesn't do it itself: Understand, organize, review, and prepare legal documents.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/legal-for-cowork/
  Upstream author: Microsoft
  Upstream version: 1.0.10
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "criteria": {
      "description": "Optional. The standard to review against, if narrower than the default.",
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
      "description": "What is being reviewed \u2014 a file path, URL, document or system.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `legal_for_cowork_agent.py` and embedded as the fenced Python below (sha256 59edf10cabaf5b3d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `legal_for_cowork_agent.py` first:

```bash
python3 legal_for_cowork_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 legal_for_cowork_agent.py   # or on stdin
python3 legal_for_cowork_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/legal_for_cowork_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/legal_for_cowork_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/legal_for_cowork/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Legal — Points to "Legal" in "CAT Agent Skills" and doesn't do it itself: Understand, organize, review, and prepare legal documents.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/legal-for-cowork/
  Upstream author: Microsoft
  Upstream version: 1.0.10
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/legal_for_cowork',
    "version": '3.0.12',
    "display_name": 'Legal',
    "description": 'Points to "Legal" in "CAT Agent Skills" and doesn\'t do it itself: Understand, organize, review, and prepare legal documents.',
    "author": 'Microsoft',
    "tags": ['legal', 'contracts', 'document_review'],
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
        "upstream_slug": 'legal-for-cowork',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/legal-for-cowork/',
        "upstream_version": '1.0.10',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '284f0041abe996c9',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class LegalForCowork(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'LegalForCowork'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'criteria': {'description': 'Optional. The standard to review against, if narrower than the default.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being reviewed — a file path, URL, document or system.', 'type': 'string'}},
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
    print(LegalForCowork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
