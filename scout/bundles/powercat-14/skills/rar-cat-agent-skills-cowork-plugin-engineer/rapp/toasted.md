---
name: "rar-cat-agent-skills-cowork-plugin-engineer"
description: "Points to \"Copilot Cowork Plugin Engineer\" in \"CAT Agent Skills\" and doesn't do it itself: Create, import, validate, authenticate, package, evaluate, and troubleshoot Microsoft Copilot Cowork plugins with repeatable engineering guardrails."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/cowork_plugin_engineer", "rar_sha256": "ad64cab8e2b32945b6b5a320f2649064f587add6e96304dc0b910e142a27cb0d", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.2", "author": "Srinivas Varukala", "tags": ["cowork", "plugins", "skills", "mcp", "oauth", "validation", "evaluations", "developer_tools"]}
---

Copilot Cowork Plugin Engineer — Points to "Copilot Cowork Plugin Engineer" in "CAT Agent Skills" and doesn't do it itself: Create, import, validate, authenticate, package, evaluate, and troubleshoot Microsoft Copilot Cowork plugins with repeatable engineering guardrails.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/cowork-plugin-engineer/
  Upstream author: Srinivas Varukala
  Upstream version: 1.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `cowork_plugin_engineer_agent.py` and embedded as the fenced Python below (sha256 ad64cab8e2b32945…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `cowork_plugin_engineer_agent.py` first:

```bash
python3 cowork_plugin_engineer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 cowork_plugin_engineer_agent.py   # or on stdin
python3 cowork_plugin_engineer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/cowork_plugin_engineer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/cowork_plugin_engineer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/cowork_plugin_engineer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Copilot Cowork Plugin Engineer — Points to "Copilot Cowork Plugin Engineer" in "CAT Agent Skills" and doesn't do it itself: Create, import, validate, authenticate, package, evaluate, and troubleshoot Microsoft Copilot Cowork plugins with repeatable engineering guardrails.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/cowork-plugin-engineer/
  Upstream author: Srinivas Varukala
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/cowork_plugin_engineer',
    "version": '3.1.2',
    "display_name": 'Copilot Cowork Plugin Engineer',
    "description": 'Points to "Copilot Cowork Plugin Engineer" in "CAT Agent Skills" and doesn\'t do it itself: Create, import, validate, authenticate, package, evaluate, and troubleshoot Microsoft Copilot Cowork plugins with repeatable engineering guardrails.',
    "author": 'Srinivas Varukala',
    "tags": ['cowork', 'plugins', 'skills', 'mcp', 'oauth', 'validation', 'evaluations', 'developer_tools'],
    "category": 'integrations',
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
        "upstream_slug": 'cowork-plugin-engineer',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/cowork-plugin-engineer/',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'd0ff4d81d8397551',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.375, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:validation', 'word:validate'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class CoworkPluginEngineer(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CoworkPluginEngineer'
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
    print(CoworkPluginEngineer().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
