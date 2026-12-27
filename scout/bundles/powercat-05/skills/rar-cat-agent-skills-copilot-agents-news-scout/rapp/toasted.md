---
name: "rar-cat-agent-skills-copilot-agents-news-scout"
description: "A Monday-morning Scout automation that scans authoritative Microsoft sources for the past week's Copilot, Copilot Studio, and agent news and posts a concise, linked digest to Teams."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_agents_news_scout", "rar_sha256": "385dabdb91c1d566cbd2555cce90955b5d031dccf8c14d4b437b0733b247eb87", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Elliot Margot", "tags": ["news", "copilot", "agent", "digest", "automation", "weekly", "teams"]}
---

Copilot & Agents News Scout — A Monday-morning Scout automation that scans authoritative Microsoft sources for the past week's Copilot, Copilot Studio, and agent news and posts a concise, linked digest to Teams.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-agents-news-scout/
  Upstream author: Elliot Margot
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
      "description": "The process to automate.",
      "type": "string"
    },
    "trigger": {
      "description": "Optional. What starts it \u2014 schedule, event or manual.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_agents_news_scout_agent.py` and embedded as the fenced Python below (sha256 385dabdb91c1d566…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_agents_news_scout_agent.py` first:

```bash
python3 copilot_agents_news_scout_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 copilot_agents_news_scout_agent.py   # or on stdin
python3 copilot_agents_news_scout_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/copilot_agents_news_scout_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/copilot_agents_news_scout_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/copilot_agents_news_scout/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Copilot & Agents News Scout — A Monday-morning Scout automation that scans authoritative Microsoft sources for the past week's Copilot, Copilot Studio, and agent news and posts a concise, linked digest to Teams.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-agents-news-scout/
  Upstream author: Elliot Margot
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/copilot_agents_news_scout',
    "version": '3.0.3',
    "display_name": 'Copilot & Agents News Scout',
    "description": "A Monday-morning Scout automation that scans authoritative Microsoft sources for the past week's Copilot, Copilot Studio, and agent news and posts a concise, linked digest to Teams.",
    "author": 'Elliot Margot',
    "tags": ['news', 'copilot', 'agent', 'digest', 'automation', 'weekly', 'teams'],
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
        "upstream_slug": 'copilot-agents-news-scout',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/copilot-agents-news-scout/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8788508bf8b6f1d2',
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:automation', 'kind:automation'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class CopilotAgentsNewsScout(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CopilotAgentsNewsScout'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The process to automate.', 'type': 'string'}, 'trigger': {'description': 'Optional. What starts it — schedule, event or manual.', 'type': 'string'}},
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
    print(CopilotAgentsNewsScout().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
