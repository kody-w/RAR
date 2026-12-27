---
name: "rar-cat-agent-skills-scrollytelling-data"
description: "Turns data into a scroll-driven HTML story."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/scrollytelling_data", "rar_sha256": "cf30fd1c44a02e706b070376c24615dd437407f7c6b35f7288aa1e04e1be9184", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "AndrewHessMSFT", "tags": ["data", "visualization", "storytelling", "reporting"]}
---

Scrollytelling Data — Turns data into a scroll-driven HTML story.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/scrollytelling-data/
  Upstream author: AndrewHessMSFT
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
    "data_source": {
      "description": "Optional. Where the evidence comes from.",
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
      "description": "The question to answer, stated as a question.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `scrollytelling_data_agent.py` and embedded as the fenced Python below (sha256 cf30fd1c44a02e70…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `scrollytelling_data_agent.py` first:

```bash
python3 scrollytelling_data_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 scrollytelling_data_agent.py   # or on stdin
python3 scrollytelling_data_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/scrollytelling_data_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/scrollytelling_data_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/scrollytelling_data/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Scrollytelling Data — Turns data into a scroll-driven HTML story.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/scrollytelling-data/
  Upstream author: AndrewHessMSFT
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/scrollytelling_data',
    "version": '3.0.3',
    "display_name": 'Scrollytelling Data',
    "description": 'Turns data into a scroll-driven HTML story.',
    "author": 'AndrewHessMSFT',
    "tags": ['data', 'visualization', 'storytelling', 'reporting'],
    "category": 'pipeline',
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
        "upstream_slug": 'scrollytelling-data',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/scrollytelling-data/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '74dd3cfc29312513',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio'],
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 0.8, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:data', 'tag:reporting'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class ScrollytellingData(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ScrollytellingData'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'data_source': {'description': 'Optional. Where the evidence comes from.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The question to answer, stated as a question.', 'type': 'string'}},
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
    print(ScrollytellingData().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
