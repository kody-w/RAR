---
name: "rar-cat-agent-skills-phi-deidentifier"
description: "Points to \"PHI De-identifier\" in \"CAT Agent Skills\" and doesn't do it itself: Redact the 18 HIPAA Safe Harbor identifiers from clinical text (or produce a Limited Data Set) with consistent pseudonym tokens and an audit manifest of what was removed."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/phi_deidentifier", "rar_sha256": "71776ab7cc07ab34dcc1d74227066a6c2815c0da0d6192df9adc64e9e82420e4", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.2", "author": "Rafael Lopez Alcaraz", "tags": ["healthcare", "hls", "phi", "privacy", "redaction", "hipaa", "compliance", "scripts"]}
---

PHI De-identifier — Points to "PHI De-identifier" in "CAT Agent Skills" and doesn't do it itself: Redact the 18 HIPAA Safe Harbor identifiers from clinical text (or produce a Limited Data Set) with consistent pseudonym tokens and an audit manifest of what was removed.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/phi-deidentifier/
  Upstream author: Rafael Lopez Alcaraz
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `phi_deidentifier_agent.py` and embedded as the fenced Python below (sha256 71776ab7cc07ab34…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `phi_deidentifier_agent.py` first:

```bash
python3 phi_deidentifier_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 phi_deidentifier_agent.py   # or on stdin
python3 phi_deidentifier_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/phi_deidentifier_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/phi_deidentifier_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/phi_deidentifier/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
PHI De-identifier — Points to "PHI De-identifier" in "CAT Agent Skills" and doesn't do it itself: Redact the 18 HIPAA Safe Harbor identifiers from clinical text (or produce a Limited Data Set) with consistent pseudonym tokens and an audit manifest of what was removed.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/phi-deidentifier/
  Upstream author: Rafael Lopez Alcaraz
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/phi_deidentifier',
    "version": '3.1.2',
    "display_name": 'PHI De-identifier',
    "description": 'Points to "PHI De-identifier" in "CAT Agent Skills" and doesn\'t do it itself: Redact the 18 HIPAA Safe Harbor identifiers from clinical text (or produce a Limited Data Set) with consistent pseudonym tokens and an audit manifest of what was removed.',
    "author": 'Rafael Lopez Alcaraz',
    "tags": ['healthcare', 'hls', 'phi', 'privacy', 'redaction', 'hipaa', 'compliance', 'scripts'],
    "category": 'devtools',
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
        "upstream_slug": 'phi-deidentifier',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/phi-deidentifier/',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '1e5026a48518e594',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio', 'Scout'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:compliance', 'word:audit'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class PhiDeidentifier(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PhiDeidentifier'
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
    print(PhiDeidentifier().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
