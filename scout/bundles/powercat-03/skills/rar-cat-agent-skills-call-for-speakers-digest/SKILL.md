---
name: "rar-cat-agent-skills-call-for-speakers-digest"
description: "Weekly HTML email digest of open conference Call for Speakers (CFP) opportunities matching your topics of interest. Pulls from confs.tech, Papercall, AdatoSystems' CFP tracker, CFP Radar, Sessionize's public user-groups directory, community-specific hubs (like communitydays.org for the Microsoft ecosystem), targeted search of standalone Sessionize conferences and run.events, and general web searc\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/call_for_speakers_digest", "rar_sha256": "36f6e945e6a627293d5ebd2b6b0e277a54d20deb9738f568a0d6530a10eebe22", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Michael Heath", "tags": ["productivity", "speaking", "conference", "automation"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/call_for_speakers_digest`. The original RAPP
agent is preserved byte-for-byte in `call_for_speakers_digest_agent.py` and in the RCI capsule.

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
