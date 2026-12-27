---
name: "rar-cat-agent-skills-call-for-speakers-digest"
description: "Weekly HTML email digest of open conference Call for Speakers (CFP) opportunities matching your topics of interest. Pulls from confs.tech, Papercall, AdatoSystems' CFP tracker, CFP Radar, Sessionize's public user-groups directory, community-specific hubs (like communitydays.org for the Microsoft ecosystem), targeted search of standalone Sessionize conferences and run.events, and general web searc\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/call_for_speakers_digest", "rar_sha256": "36f6e945e6a627293d5ebd2b6b0e277a54d20deb9738f568a0d6530a10eebe22", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Michael Heath", "tags": ["productivity", "speaking", "conference", "automation"]}
---

Call for Speakers Digest — Weekly HTML email digest of open conference Call for Speakers (CFP) opportunities matching your topics of interest. Pulls from confs.tech, Papercall, AdatoSystems' CFP tracker, CFP Radar, Sessionize's public user-groups directory, community-specific hubs (like communitydays.org for the Microsoft ecosystem), targeted search of standalone Sessionize conferences and run.events, and general web searc…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/call-for-speakers-digest/
  Upstream author: Michael Heath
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `call_for_speakers_digest_agent.py` and embedded as the fenced Python below (sha256 36f6e945e6a62729…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `call_for_speakers_digest_agent.py` first:

```bash
python3 call_for_speakers_digest_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 call_for_speakers_digest_agent.py   # or on stdin
python3 call_for_speakers_digest_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/call_for_speakers_digest_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/call_for_speakers_digest_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/call_for_speakers_digest/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Call for Speakers Digest — Weekly HTML email digest of open conference Call for Speakers (CFP) opportunities matching your topics of interest. Pulls from confs.tech, Papercall, AdatoSystems' CFP tracker, CFP Radar, Sessionize's public user-groups directory, community-specific hubs (like communitydays.org for the Microsoft ecosystem), targeted search of standalone Sessionize conferences and run.events, and general web searc…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/call-for-speakers-digest/
  Upstream author: Michael Heath
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/call_for_speakers_digest',
    "version": '3.0.3',
    "display_name": 'Call for Speakers Digest',
    "description": "Weekly HTML email digest of open conference Call for Speakers (CFP) opportunities matching your topics of interest. Pulls from confs.tech, Papercall, AdatoSystems' CFP tracker, CFP Radar, Sessionize's public user-groups directory, community-specific hubs (like communitydays.org for the Microsoft ecosystem), targeted search of standalone Sessionize conferences and run.events, and general web searc…",
    "author": 'Michael Heath',
    "tags": ['productivity', 'speaking', 'conference', 'automation'],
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
        "upstream_slug": 'call-for-speakers-digest',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/call-for-speakers-digest/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8ff7f6a46cb8bc03',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio', 'Scout', 'Cowork'],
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:automation'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class CallForSpeakersDigest(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CallForSpeakersDigest'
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
    print(CallForSpeakersDigest().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
