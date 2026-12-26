---
name: "rar-cat-agent-skills-phi-deidentifier"
description: "Redact the 18 HIPAA Safe Harbor identifiers from clinical text (or produce a Limited Data Set) with consistent pseudonym tokens and an audit manifest of what was removed."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/phi_deidentifier", "rar_sha256": "ef5b3fe4eec01a06d52c029ceeccf96da077ce0534f163599d00f0fb79dd75df", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.1", "author": "Rafael Lopez Alcaraz", "tags": ["healthcare", "hls", "phi", "privacy", "redaction", "hipaa", "compliance", "scripts"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/phi_deidentifier`. The original RAPP
agent is preserved byte-for-byte in `phi_deidentifier_agent.py` and in the RCI capsule.

When Scout can execute local files, resolve this skill directory and run:

```bash
python3 scripts/run_agent.py --preflight
echo '{}' | python3 scripts/run_agent.py
```

Pass the real JSON arguments instead of `{}`. The runner verifies the linked
agent SHA-256 before importing it. If preflight reports a host dependency that
Scout cannot satisfy, use the `brainstem_chat` MCP tool to run the canonical
agent in the user's Brainstem. Never paraphrase the factory or agent into a new
implementation. The generic direct-file commands in the generated Toaster
section are recovery guidance; Scout should prefer the verified runner.

PHI De-identifier — Redact the 18 HIPAA Safe Harbor identifiers from clinical text (or produce a Limited Data Set) with consistent pseudonym tokens and an audit manifest of what was removed.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `phi_deidentifier_agent.py` and embedded as the fenced Python below (sha256 ef5b3fe4eec01a06…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `phi_deidentifier_agent.py` first:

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
PHI De-identifier — Redact the 18 HIPAA Safe Harbor identifiers from clinical text (or produce a Limited Data Set) with consistent pseudonym tokens and an audit manifest of what was removed.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.1.1',
    "display_name": 'PHI De-identifier',
    "description": 'Redact the 18 HIPAA Safe Harbor identifiers from clinical text (or produce a Limited Data Set) with consistent pseudonym tokens and an audit manifest of what was removed.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(PhiDeidentifier().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
