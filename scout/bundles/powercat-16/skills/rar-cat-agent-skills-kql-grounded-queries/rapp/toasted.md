---
name: "rar-cat-agent-skills-kql-grounded-queries"
description: "Points to \"KQL Grounded Queries\" in \"CAT Agent Skills\" and doesn't do it itself: Writes KQL for Sentinel, Log Analytics and Defender XDR without inventing table or column names \u2014 checks every identifier against its real source, Microsoft documentation or your own tenant's schema, and stops instead of guessing."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/kql_grounded_queries", "rar_sha256": "929035cdfc24258b9e5ffaf0333b3ac7e0023ebedca2fc8ccebf3068ed215407", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Shashank Raina", "tags": ["kql", "sentinel", "defender_xdr", "log_analytics", "security", "threat_hunting", "detection_engineering", "grounding"]}
---

KQL Grounded Queries — Points to "KQL Grounded Queries" in "CAT Agent Skills" and doesn't do it itself: Writes KQL for Sentinel, Log Analytics and Defender XDR without inventing table or column names — checks every identifier against its real source, Microsoft documentation or your own tenant's schema, and stops instead of guessing.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/kql-grounded-queries/
  Upstream author: Shashank Raina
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `kql_grounded_queries_agent.py` and embedded as the fenced Python below (sha256 929035cdfc24258b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `kql_grounded_queries_agent.py` first:

```bash
python3 kql_grounded_queries_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 kql_grounded_queries_agent.py   # or on stdin
python3 kql_grounded_queries_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/kql_grounded_queries_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/kql_grounded_queries_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/kql_grounded_queries/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
KQL Grounded Queries — Points to "KQL Grounded Queries" in "CAT Agent Skills" and doesn't do it itself: Writes KQL for Sentinel, Log Analytics and Defender XDR without inventing table or column names — checks every identifier against its real source, Microsoft documentation or your own tenant's schema, and stops instead of guessing.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/kql-grounded-queries/
  Upstream author: Shashank Raina
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/kql_grounded_queries',
    "version": '3.0.2',
    "display_name": 'KQL Grounded Queries',
    "description": 'Points to "KQL Grounded Queries" in "CAT Agent Skills" and doesn\'t do it itself: Writes KQL for Sentinel, Log Analytics and Defender XDR without inventing table or column names — checks every identifier against its real source, Microsoft documentation or your own tenant\'s schema, and stops instead of guessing.',
    "author": 'Shashank Raina',
    "tags": ['kql', 'sentinel', 'defender_xdr', 'log_analytics', 'security', 'threat_hunting', 'detection_engineering', 'grounding'],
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
        "upstream_slug": 'kql-grounded-queries',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/kql-grounded-queries/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'a91a0fc68b17d955',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:security', 'word:against'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class KqlGroundedQueries(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'KqlGroundedQueries'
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
    print(KqlGroundedQueries().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
