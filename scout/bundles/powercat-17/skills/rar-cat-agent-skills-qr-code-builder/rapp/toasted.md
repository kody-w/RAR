---
name: "rar-cat-agent-skills-qr-code-builder"
description: "Points to \"QR Code Builder\" in \"CAT Agent Skills\" and doesn't do it itself: Make branded, scannable QR codes (PNG, SVG, PDF, JPG, WEBP) for a link, Wi-Fi, contact card, email, SMS, phone, map, or event, with optional shapes, colors, logo, caption, and outer frame."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/qr_code_builder", "rar_sha256": "e7d9a23544d7f80635792d0904e58f22495285078223cd8e67fb90abbc09ab40", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Bobby Chang", "tags": ["qr_code", "design", "productivity", "assets"]}
---

QR Code Builder — Points to "QR Code Builder" in "CAT Agent Skills" and doesn't do it itself: Make branded, scannable QR codes (PNG, SVG, PDF, JPG, WEBP) for a link, Wi-Fi, contact card, email, SMS, phone, map, or event, with optional shapes, colors, logo, caption, and outer frame.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/qr-code-builder/
  Upstream author: Bobby Chang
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
    "constraints": {
      "description": "Optional. Hard constraints \u2014 budget, platform, deadline, compliance.",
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
      "description": "What is being designed.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `qr_code_builder_agent.py` and embedded as the fenced Python below (sha256 e7d9a23544d7f806…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `qr_code_builder_agent.py` first:

```bash
python3 qr_code_builder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 qr_code_builder_agent.py   # or on stdin
python3 qr_code_builder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/qr_code_builder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/qr_code_builder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/qr_code_builder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
QR Code Builder — Points to "QR Code Builder" in "CAT Agent Skills" and doesn't do it itself: Make branded, scannable QR codes (PNG, SVG, PDF, JPG, WEBP) for a link, Wi-Fi, contact card, email, SMS, phone, map, or event, with optional shapes, colors, logo, caption, and outer frame.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/qr-code-builder/
  Upstream author: Bobby Chang
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/qr_code_builder',
    "version": '3.0.2',
    "display_name": 'QR Code Builder',
    "description": 'Points to "QR Code Builder" in "CAT Agent Skills" and doesn\'t do it itself: Make branded, scannable QR codes (PNG, SVG, PDF, JPG, WEBP) for a link, Wi-Fi, contact card, email, SMS, phone, map, or event, with optional shapes, colors, logo, caption, and outer frame.',
    "author": 'Bobby Chang',
    "tags": ['qr_code', 'design', 'productivity', 'assets'],
    "category": 'creative',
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
        "upstream_slug": 'qr-code-builder',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/qr-code-builder/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'dbc4a267eacc3c9e',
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 1.0, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:design'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class QrCodeBuilder(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'QrCodeBuilder'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'constraints': {'description': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being designed.', 'type': 'string'}},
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
    print(QrCodeBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
