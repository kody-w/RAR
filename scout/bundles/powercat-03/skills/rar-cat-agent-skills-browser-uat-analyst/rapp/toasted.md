---
name: "rar-cat-agent-skills-browser-uat-analyst"
description: "Points to \"Browser UAT Analyst\" in \"CAT Agent Skills\" and doesn't do it itself: Run evidence-driven UAT on any browser-based app \u2014 Copilot Studio, Power Platform, Dataverse, Dynamics 365, admin centres, or a custom web app \u2014 with Playwright execution, a screenshot evidence ledger, and failure classification that separates product defects from tenant config."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/browser_uat_analyst", "rar_sha256": "700a6ff594a17f94c45771f030bc97ab1e5dcb673b165b19258f7c8fe51fa3cd", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Al Macey", "tags": ["testing", "uat", "playwright", "quality", "copilot_studio", "power_platform", "automation"]}
---

Browser UAT Analyst — Points to "Browser UAT Analyst" in "CAT Agent Skills" and doesn't do it itself: Run evidence-driven UAT on any browser-based app — Copilot Studio, Power Platform, Dataverse, Dynamics 365, admin centres, or a custom web app — with Playwright execution, a screenshot evidence ledger, and failure classification that separates product defects from tenant config.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/browser-uat-analyst/
  Upstream author: Al Macey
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `browser_uat_analyst_agent.py` and embedded as the fenced Python below (sha256 700a6ff594a17f94…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `browser_uat_analyst_agent.py` first:

```bash
python3 browser_uat_analyst_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 browser_uat_analyst_agent.py   # or on stdin
python3 browser_uat_analyst_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/browser_uat_analyst_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/browser_uat_analyst_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/browser_uat_analyst/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Browser UAT Analyst — Points to "Browser UAT Analyst" in "CAT Agent Skills" and doesn't do it itself: Run evidence-driven UAT on any browser-based app — Copilot Studio, Power Platform, Dataverse, Dynamics 365, admin centres, or a custom web app — with Playwright execution, a screenshot evidence ledger, and failure classification that separates product defects from tenant config.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/browser-uat-analyst/
  Upstream author: Al Macey
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/browser_uat_analyst',
    "version": '3.0.4',
    "display_name": 'Browser UAT Analyst',
    "description": 'Points to "Browser UAT Analyst" in "CAT Agent Skills" and doesn\'t do it itself: Run evidence-driven UAT on any browser-based app — Copilot Studio, Power Platform, Dataverse, Dynamics 365, admin centres, or a custom web app — with Playwright execution, a screenshot evidence ledger, and failure classification that separates product defects from tenant config.',
    "author": 'Al Macey',
    "tags": ['testing', 'uat', 'playwright', 'quality', 'copilot_studio', 'power_platform', 'automation'],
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
        "upstream_slug": 'browser-uat-analyst',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/browser-uat-analyst/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'b1c05be5463ed326',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.571, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:quality', 'tag:testing'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class BrowserUatAnalyst(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BrowserUatAnalyst'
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
    print(BrowserUatAnalyst().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
