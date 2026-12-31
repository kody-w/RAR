---
name: "rar-cat-agent-skills-call-for-speakers-digest"
description: "Points to \"Call for Speakers Digest\" in \"CAT Agent Skills\" and doesn't do it itself: Weekly HTML email digest of open conference Call for Speakers (CFP) opportunities matching your topics of interest. Pulls from confs.tech, Papercall, AdatoSystems' CFP tracker, CFP Radar, Sessionize's public user-groups directory, community-specific hubs (like communitydays.org for the Microsoft ecosystem), targeted search of standalone Sessionize conferences and run.events, and general web searc\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/call_for_speakers_digest", "rar_sha256": "6f4a29b3efa9e36571ae92a1363f13b250c9a1afce4806e0b07654266dc5a259", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Michael Heath", "tags": ["productivity", "speaking", "conference", "automation"]}
---

Call for Speakers Digest — Points to "Call for Speakers Digest" in "CAT Agent Skills" and doesn't do it itself: Weekly HTML email digest of open conference Call for Speakers (CFP) opportunities matching your topics of interest. Pulls from confs.tech, Papercall, AdatoSystems' CFP tracker, CFP Radar, Sessionize's public user-groups directory, community-specific hubs (like communitydays.org for the Microsoft ecosystem), targeted search of standalone Sessionize conferences and run.events, and general web searc…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `call_for_speakers_digest_agent.py` and embedded as the fenced Python below (sha256 6f4a29b3efa9e365…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `call_for_speakers_digest_agent.py` first:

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
Call for Speakers Digest — Points to "Call for Speakers Digest" in "CAT Agent Skills" and doesn't do it itself: Weekly HTML email digest of open conference Call for Speakers (CFP) opportunities matching your topics of interest. Pulls from confs.tech, Papercall, AdatoSystems' CFP tracker, CFP Radar, Sessionize's public user-groups directory, community-specific hubs (like communitydays.org for the Microsoft ecosystem), targeted search of standalone Sessionize conferences and run.events, and general web searc…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Call for Speakers Digest',
    "description": 'Points to "Call for Speakers Digest" in "CAT Agent Skills" and doesn\'t do it itself: Weekly HTML email digest of open conference Call for Speakers (CFP) opportunities matching your topics of interest. Pulls from confs.tech, Papercall, AdatoSystems\' CFP tracker, CFP Radar, Sessionize\'s public user-groups directory, community-specific hubs (like communitydays.org for the Microsoft ecosystem), targeted search of standalone Sessionize conferences and run.events, and general web searc…',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(CallForSpeakersDigest().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
