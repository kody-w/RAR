---
name: "rar-cat-agent-skills-browser-uat-analyst"
description: "Run evidence-driven UAT on any browser-based app \u2014 Copilot Studio, Power Platform, Dataverse, Dynamics 365, admin centres, or a custom web app \u2014 with Playwright execution, a screenshot evidence ledger, and failure classification that separates product defects from tenant config."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/browser_uat_analyst", "rar_sha256": "96f6f700499b0a034a5fbc6082eaa896881be010b0dc0c5b4446181ce7b21984", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Al Macey", "tags": ["testing", "uat", "playwright", "quality", "copilot_studio", "power_platform", "automation"]}
---

Browser UAT Analyst — Run evidence-driven UAT on any browser-based app — Copilot Studio, Power Platform, Dataverse, Dynamics 365, admin centres, or a custom web app — with Playwright execution, a screenshot evidence ledger, and failure classification that separates product defects from tenant config.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `browser_uat_analyst_agent.py` and embedded as the fenced Python below (sha256 96f6f700499b0a03…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `browser_uat_analyst_agent.py` first:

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
Browser UAT Analyst — Run evidence-driven UAT on any browser-based app — Copilot Studio, Power Platform, Dataverse, Dynamics 365, admin centres, or a custom web app — with Playwright execution, a screenshot evidence ledger, and failure classification that separates product defects from tenant config.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.3',
    "display_name": 'Browser UAT Analyst',
    "description": 'Run evidence-driven UAT on any browser-based app — Copilot Studio, Power Platform, Dataverse, Dynamics 365, admin centres, or a custom web app — with Playwright execution, a screenshot evidence ledger, and failure classification that separates product defects from tenant config.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(BrowserUatAnalyst().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
