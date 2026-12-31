---
name: "rar-cat-agent-skills-fsi-commercial-banking"
description: "Points to \"Commercial Banking\" in \"CAT Agent Skills\" and doesn't do it itself: Spreads, credit memos, annual review packets, covenant checks, borrower research, and RM call prep for commercial banking credit and coverage teams."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/fsi_commercial_banking", "rar_sha256": "2647d9b34640a3cb79746d015602b85d90f481ff8695880696aca33954546a9e", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.3", "author": "Microsoft", "tags": ["financial_services", "commercial_banking", "credit", "covenants", "spreading"]}
---

Commercial Banking — Points to "Commercial Banking" in "CAT Agent Skills" and doesn't do it itself: Spreads, credit memos, annual review packets, covenant checks, borrower research, and RM call prep for commercial banking credit and coverage teams.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/fsi-commercial-banking/
  Upstream author: Microsoft
  Upstream version: 1.0.1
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `fsi_commercial_banking_agent.py` and embedded as the fenced Python below (sha256 2647d9b34640a3cb…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `fsi_commercial_banking_agent.py` first:

```bash
python3 fsi_commercial_banking_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 fsi_commercial_banking_agent.py   # or on stdin
python3 fsi_commercial_banking_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/fsi_commercial_banking_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/fsi_commercial_banking_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/fsi_commercial_banking/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Commercial Banking — Points to "Commercial Banking" in "CAT Agent Skills" and doesn't do it itself: Spreads, credit memos, annual review packets, covenant checks, borrower research, and RM call prep for commercial banking credit and coverage teams.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/fsi-commercial-banking/
  Upstream author: Microsoft
  Upstream version: 1.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/fsi_commercial_banking',
    "version": '3.0.3',
    "display_name": 'Commercial Banking',
    "description": 'Points to "Commercial Banking" in "CAT Agent Skills" and doesn\'t do it itself: Spreads, credit memos, annual review packets, covenant checks, borrower research, and RM call prep for commercial banking credit and coverage teams.',
    "author": 'Microsoft',
    "tags": ['financial_services', 'commercial_banking', 'credit', 'covenants', 'spreading'],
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
        "upstream_slug": 'fsi-commercial-banking',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/fsi-commercial-banking/',
        "upstream_version": '1.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '2154c8b8056b866b',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class FsiCommercialBanking(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'FsiCommercialBanking'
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
    print(FsiCommercialBanking().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
