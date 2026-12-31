---
name: "rar-aibast-library-ai-customer-assistant"
description: "Points to \"Customer Escalations Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Automate back-office contact center escalation workflows to deliver better service outcomes and retention rates."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/ai_customer_assistant", "rar_sha256": "87aaf2b45644831837f978896346159d05688107de8b1373bf72420b3a62a380", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["customer_service", "support", "knowledge_base", "escalation", "satisfaction"]}
---

Customer Escalations Agent — Points to "Customer Escalations Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate back-office contact center escalation workflows to deliver better service outcomes and retention rates.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (diagnose), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/ai_customer_assistant_stack/ai_customer_assistant_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "environment": {
      "description": "Optional. Where it happens, and where it does not.",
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
      "description": "The symptom \u2014 what was observed, not what you think caused it.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `ai_customer_assistant_agent.py` and embedded as the fenced Python below (sha256 87aaf2b456448318…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `ai_customer_assistant_agent.py` first:

```bash
python3 ai_customer_assistant_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 ai_customer_assistant_agent.py   # or on stdin
python3 ai_customer_assistant_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/ai_customer_assistant_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/ai_customer_assistant_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/ai_customer_assistant/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Customer Escalations Agent — Points to "Customer Escalations Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate back-office contact center escalation workflows to deliver better service outcomes and retention rates.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (diagnose), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/ai_customer_assistant_stack/ai_customer_assistant_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/ai_customer_assistant',
    "version": '3.1.1',
    "display_name": 'Customer Escalations Agent',
    "description": 'Points to "Customer Escalations Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Automate back-office contact center escalation workflows to deliver better service outcomes and retention rates.',
    "author": 'AIBAST',
    "tags": ['customer_service', 'support', 'knowledge_base', 'escalation', 'satisfaction'],
    "category": 'general',
    "quality_tier": 'frontier',
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'aibast-agents-library',
        "source_name": 'AIBAST Agents Library',
        "source_url": 'https://microsoft.github.io/aibast-agents-library/',
        "upstream_slug": 'ai-customer-assistant',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/ai_customer_assistant_stack/ai_customer_assistant_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '4858bd5fafa5141e',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/general_stacks/ai_customer_assistant_stack/ai_customer_assistant_agent.py'},
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['rapp-brainstem'],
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
_SPEC = {'archetype': 'diagnose', 'checks': ['The symptom is recorded separately from any theory about it.', 'A reliable reproduction exists.', 'Causation was demonstrated by toggling it, not inferred from correlation.', 'A regression check now covers the failure.'], 'confidence': 0.667, 'deliverable': 'A diagnosis: observed symptom, reproduction, the boundary that isolated it, demonstrated cause, fix, and the check that pins it.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'environment': 'Optional. Where it happens, and where it does not.', 'subject': 'The symptom — what was observed, not what you think caused it.'}, 'refined_by': 'rules', 'signals': ['tag:support'], 'steps': ['Separate the symptom from the theory. Write down only what was observed, with timestamps.', 'Establish a reliable reproduction. An intermittent bug you cannot trigger is not yet being debugged, it is being guessed at.', 'Find the boundary: the nearest case that works and the nearest that fails. The cause lives between them.', 'Bisect that gap, changing one variable at a time.', 'Confirm the cause by making the failure appear and disappear on demand.', 'Fix the cause, then add the check that would have caught it — otherwise it returns under a different symptom.'], 'subject_label': 'symptom to diagnose', 'verb': 'Diagnose'}


class AiCustomerAssistant(BasicAgent):
    """Diagnose agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AiCustomerAssistant'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'environment': {'description': 'Optional. Where it happens, and where it does not.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The symptom — what was observed, not what you think caused it.', 'type': 'string'}},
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
    print(AiCustomerAssistant().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/916aZObWJfmX9Hkl3I1LrMLcMcbMawCCQESSCDKFQ52EPsqoKL++1xlpu2q7qrumYn5NLIjUnc75znrPSeufn/xxiGtu5fPL6zCsab18vEljPqgy5ohqyswbdRZNfSbod58eeHHfqjLqNuIfeAV3nNHv2GTqBq+vGyyCux4I/I212/UzO+8bgGLXhVuwjrqq58G8HeTDeB/HxXx5w07ApLeEG18L8h/qeM4C6JNUFeDFwybAJAB7KLv7DaPusvjon68IgqjIpvAuh8Nz2191E3P0/U4BABm/8q1iwZA5Hm0A1z6T0DAaPbKpoj6l8+//vbxJQPfXz7//hIUXt8/9ZB9E5Pt+6wfvGoAZwqvSsBiswBtVWDcRF1cdyWYCqN48z768BTp4+bf/i1/eF3S//z5S7V5/3x5ef47j9VmSCOA3euHKNwEXuP5WZENy6cNWzy8pX/iHTugVm/TD11WJZ/eTv6gVDebfz3XPrwx+ZREw4cvLzWA8KqhLy8/b+oO8OvG5/dPTyrNh58/AZ1F3Yeff9DpR/8eAR0DYgD1p6/v43eyYOOPrVm8+WoaIv/Oq4uCrIkA8T/J9/y8QX8n966Sr2+bP9TNx83fU37K8y+A983tfED378kCHYCTL5/uwCE/vPPo6imqvCqIPvz8T2SDNAryAtjx/4BunyVVU/fDh5830ObXt7k08kKgwHct/fzx1aK/gfW35e9s/hlJA3zo/xbEu7yAwjcE39X5T+xe7f8fuBVZBcLiu8X/Nzn8HQ3oX5tf/1ED/9WBj5v4y4vwFrieX0SfN7+/+tavP4U/Jn/67Q9A+r8lY9ZjF7xS+Fp6VRZH/fD1668/9a/TP/32609jA9w/8sqvY1f8Hc2/0/4rn78o9X3Xh7+eBfwvVV7Vj2rzPfg2v9fN/+j++LS5ekUW/pjvP2/+HMLPD7R5CvGN6ZsK/hTGPcD6Jz3+/PIHyFQVkGYMXpdB4vnnbLz5MmIISmz+f8vdT6Owu91Z3LGWKGxEzTrfPm2s9I3pU/C32wzk0w1IPiDVZv2fcuwGjJ7Z95tXfKmKNyH//W1nnBXRtz1vmh47kKTP7PlNKOAY3SvdbPi0UYCEXtdlT6hfqm/u9xHkbSBV/8Rc1EEOjgNZvzF8rn5Dmnp9+hz/yGFA3KDuwqfkXyqwMPpFFmziKAqf6gWoAInwm2mrugLKijePNAvSv0i1AdS75Ul/A0AAU22Ai76qzvou5J/M+Tx6r/1XgZrv/vKcBcQKQCL6+GqL/nk59TU43/XAAwC5CAi6gLUeXCyfNloNdFglm7iryx9YsueFBkQMxwCoIo06EK1v6o2a/ulKXhgCBXbRlwq4HfD9V479D+v1qde8CQqcZ/MhzLykqvsI5N8S5OM3bk+CZTR4oTd4mwcwYRVG86e3CH5LEZt3Q2+Az/6dl28+lFnQ1X0dD69Bd/mrLj9v0mFo+s8wnGRDOvqfgIvC30/AXuaD6/wX75XkL++sYL+ofbgETgO/LcD/8+/3vcv9FVQaQd4DYl+D91D96n0rQN4W/2Htld6nZvkL8LdA+CbuX5be/fPzBv2EfkKeSyqIvKcDvn8+b46K9VTfOXoD9yxVvLdYz0A0F8vGXzZvRWIPf9sCcCRdlDw3v0HqASbgn9GrozyN9KX67hfvrh6koKyK+o9Px/oRgk93e/rtWx4HYVZV9bDpwVI1AN7hM28k0bOSK57A++jlczUWxceXyiujf6zgGq8DyyDX9M9qD/gkSLVDFr2OomrKuroqAYPn8K8VsP76xSs+beynAz+9FjhlAxi/Rcbj2+wzqkBgDk9kw9I8obzVcM/k/T2z/2cGduoNrymx/rwBt/bHzfMW/rj5fqF+3HyrjV6r12oEZeevz/v9KRXYCv583/u9fvejl9/+Bsb73f6fQTyzaL+UDdDbtxzzeOJ6PPOI/0zPUfjxKd3b9FKPT4tVOTDP2EdPg/2N2IBhF7VjBtLoE/IPHfyAVr/h+eNVlOGtpv795Vs4v5vqueUNJgiZX/oA3BIw8F3AEIzfvA2sfQuwb5H1t+HyfgbkFYzcgkM05Xkx5hPkliBoHKVxKmYomma2OLFFSSZEyC1NowgVRrSP4hTuxxRGYIiPe1vMw+knhjc//QqSQpk9cTAIFlM06gUxESIxQuMxhnlEQJBIRJHbLQ3SeID7YfjjaA5S1rtwb8I8Ndd00Zvan0p4l/H3F39LgJ0y0Svs24eHoau/xRV/Jh3ovo1rOabZXGGF5VbdJdXyNNOyhHbIy+XSXrxrLWmHm3fiBqH0d7iF8JfrPJKmvKRyacYHAJGoOTMsfccL7cZsz0cGq1b4QhUzyTwmChooOFPxnpqoOT/nN/zRmMYque3QePubkTnjfKUVVFlvaN5i8tYnQodOxtwvzfOxmfyGDKS+Z84jv2LpGaZ1oxQdD/cVvr8utWViAY7cb1XHW0fPvB/DY5lU9+1N1neYU4z3nRoJbVrTqM0HO0T0yygJ1zVXUdM5uES/0+9aSGon3s+WmzVEhhWisalZyuRL0MJYutZ3WNzDoe0HlzTwFXzvMnrj+Ks27AsGHteVZPSBUCq3vydW2doua4ZbdTZD12DE9NLdsGsTT75Maad74Bpy6nPM2Gi53aJceaGdFVYeBJHnGapZsKTXA7RAGFHVqt1AO4qFXN3UyP2a7Q43EeXHzoYVrS4zXbr2s40Kij74x6NUnvfwfhdMLgZXfhciC0RwPJOcPOJyJYKmoMca4X2f953czqdHTraFc15LDvfsPoaitB3NbFvYuXtdbQteUo4uSTVlOKIwA3u4Dbq9o26WHYm07db2DtAS+wESKQXGJDhN1GEPBQhyM3RrGbcD7u+aPX66JPX+tqyn3lql5JSW0gOm9+1FyWnd5eAHEfBbYTIuGcLrY45aRLRrzX1x8X2ftizbP1qu0z6CCNZV2oGWbnF6ZDr7uWZFwkXD+NgFhr4z3rmNk4au5kGFVwoSFDbZdRQeYWq503D2frv02H4O7zEMdziTFvusYEWh47auzYU3i5y9npx28XgaW+2IYGyr0AO35+4zVwaiDKGmdlu1jGHv88iZCjmunYrauf/A+QdqKAqVPDpdHK6uv4eaEr/wBC+Nt0Zm7+ezz18MlTjksSeH9k5IIlpx9WtwYPkdetVFW05omd5u4biqaCbGY2hvTTAD1GcQARbrqZI3gXPaicV6kkCUzctZWKsDWZ2O8LybCjjHsjsXPowpemYvkVH7A69YB5GdK87Zk9LxYdrn88VceOIuF64qkg/urAwxq/IsmiCmB4nXXGwA1UkhomJaxpPzQCKIXO5bpTgE57NtXlo3y+WRI/tLk8+ay8+Hs8vDmsKVll6oe23Ib14+7LD9iRZc55Jgfaq4/MGmrnpNSUjhBLoyGDvZ312KxeyNIBRYEWkaEeu59QR529NKFTc/RIgdm7JRzIsq5p/8sDmP2HUoRzexKtbmLlIanEOVvfLVPUHZllUMOD3avHRYd2zzqIp10NE1Nm0SIRWdffizu5+QfFGPtj3b6l3INFLfceR6glkRLfczj+Xu+FAeJ0+OxmSOsDG2fdW08qBBhrt7943mbhM5CoyTJDmjtw/UElBCJ/n+aC+O63WtUOOWZZZRKOH1/q4MozVeFAg+zLAmJxhVQAd7Xe9OvN95rUBC4jrJpaDzukPjTEntRzUkDM6GZOJ4Z90QFwfRLxRx2wsIuTN189QWwJnuZ8W3x4VA3JPDoCPdNNkuOHlXDb8b56lRNGRvLPupTfhjrKDxdS3vSlScK0+dD8Jtq/OmgindmdXQZFxQzleHQg3vQcIkx9APbP1CHNbh5hbuo9knREFV8CF8aFOao6qO7ODFbDVmImSvamLjtq3WlIPsfShbudQNokiSoOSFFW6GYRzS5619XKdCMY7hCoXr4x741hbbFZ7IYPpOEpzoTDbJykR7rYQQS9xROzGNVrXMR0oS4Ea7mQk+R1HEnmwtzZGk1Bhz71RwkT5O01LkwX7hgrOyjeJlOiuwlO6LFT3kMpHBZ/vSSVIwJ4nBWj0kqHRWNCV3OPeUwVIwIuKue3NiBR4PXHwu1FG9kzz+8KeWXEh7Dbld7ggm03dHbqyGRB841usuZr6tBZG3wyowjJprTdLiVu1q7qxSZaFrddCOgyQlDyQ/6lD2IMuKL250vA0OR6+Kx/iqgijbTU6CGhIZRhU0pbDXn9erviDDsbvxyOXsYyfMtq5txTeX7eEeGVhnmF2PEeyAh8g60cUNryf4gSB9JkTO/nQqy6ETRo5Y58lTw2hZ4WQWs4zO/LmwD8QOruuUde3u5BONdDk1RmiYiq7e5KQWFUnIbjt6dBoGjnBnJMKF2GWqurKjk2elf+HsXZfBPsrllEkaQnrAllKsa0/nTudLQkw75oGxRC9OB3yC4Z7ZTkS/XmOahiIY9kiaUynrJOqpo15vdoHjoLGwt45S7fuBjyPYDVZKzLDazJ3seEjnsGsnXzTkcZaUGnp0bWfpdWJdVN2H7IOQEO0gXnZMQPR2e9IR90K6bOldh+jiaBXr9Q/W3NOHTGj3US5I0NQHPNQM/pJkNm0e9KHBQn/LhK6aajm+DNYs7O+XdXlwYXZxLleFpWVRIjHIlD1BVNJkP0dNg57QxXHOE6cGCH8u0ltnWAgWrJL1yJ246VEFPfOUF2VZx+yuVibi4/WmaXbEQUcuY9fjMg65narIxYuOeH5vlGOE2IYqEtq8Q/Kg16GTU3o8Zz4c7CrtGroDbcH+Uh3abo2PhxI6zm49IBdGRTn6vnTJg3e5x6Wr0FEi1RhL9yY/nDqNhecF6iI5dZEbd1oL9MgNkZhHve72aismqISdo3EgSa8wqTAYr8ydxlwBSm7knkP2fNM2sL0EUVnur8C9pSRFIeq2KDZxvLQjn7dg0EEGJqstPa0oE3H2TPROz/f7SKskzYDuuqbfEBddql3Fuvtrh+2opFPugYrx3qNK+jVStpRy57XyKh4Irhd88XCWxV5GFLSJwvyEKcGOJZuymRfuarZClUsDdWhq9cCTg8u4PH3nzEmg+kCM0OW4u3atNKrV3sgUT14H48zKHHujU5tPqIZX7o5c5GdzlG5DfsCcmQc1a9gXHV6mcYxIrrJKQmnH7W1u+x4platU03mE9uLqnAqx8npa0tc767ewfsJVZxhLJCgFS+772r0m4cXHWOvuirMomKqEqoeKUzga5nEYH4N1RYozPVtu6x63tN/aQW+jsnROmofZlMi8bwm9PvGZVLce6J56+nQ4PQ5Io/SJLi5M0cU63llObz9wsr73lxp1rZLUOX+HZlnT704pC+xO7a9Cjch7g4mvB9uoFFOYvGANRc8Mz8yI1ZISXnAmP1Q86PQQWjs4+X3Ml0vE1HO/QHHRGzqi2XU7M6LL5ohxO3rBaSzco2SeAzJgul1IHJR5qsRlRr0+YjiLbS5p1PrX5JK0+gHCZjrRbFlfQJsfFd5lzuyT8PC3JH2n6qisDHO4HHUMEiOx9vi6YLxG62WSxoZULrRdHJIB0a2wuIoduUOMiDrybNFYjxQVCU+nrzfp3HetDXuiIvoSCCRtsroTuO8VEdK5qztud1x79c/wCFrH4XoKdRGF9z4KiFP5OfEaQjjpc1p4uhCknMZfYdKaKHPwd9O4F/UyzK+wFdm3Kd2jJjXObrc1d5cQi4SArrp7AO6OjKBrsduveBS0fSlRt4vedw1WSPKgU4Rgo93MgdCG1ENoFybEQLXJBYgV2ws+uLnPLgUnU2GipRUXdZR6wrneOax7UEJ1TZjWYaPqM19W7XzKuLkWgq7S5ZP24AUq4sI5j2gmcqtHcbkr0KWW68Gbkpt9YaM7WkAgg3XKuA/IAvOBEZCmuh7CfQVPp3Yf+o7VRlelOrJL1GGkpItny1M7GkfW2+KteidUA7FLSL0JM+qaKCP3OF6nS0WFXnz1H0TcDf0kMVjYuR7cU/LcdZNRp6HnH64+fJ3QqlKc1coXj26SoHvwxKnLtQPJULaa4D43QyIsz8JBGJtzd/MwfkuRFt4cp5wMiyPVOKXEhpVI3rjocNmfFxE0NZnq3GIOrhlBs4k4sPSV9ucqBbUtsqbuY5krU7uA/sebVHmdJt9n+0EmKPbKBqSErQQjT1mLoUzo51deW1XYbILy7tzx86RfmQCJZFcaZwG/gk4gO4m4cTC4DnGPIlWR3Wk4ll4r9xaU5nXLWXcHTszL7sZ6uiYb4mlBgkT3PLVf2FuKWUYsnEff1boB1zB3d5AnnRpqQ39w9tl/3GTNySgjuh1Jnq7EUh6E9bAIoLNfwzFqqROJqRC1P8WKKEQczGnoiiI7cjmpJJES55sah9pcLVMsNlakX085T7tapBojTsm9cLV7KUOLi6M6E5kXF0wfbkFlwtZpmlcqMkSex7LZ1EAyPysy7pOxJYzbfjv4a50Dn6GRrecnLl9Ok4or3kzK674TDK6nwivcY6rlcE53qNUjdQZ6x0FhUBuOepadx630ZetBT0NLejMy+/ptotssOc2tiYPeFJIIhnaMyN3T2B4bCFwspIc1cnLHMKdg0ZallJ7Ir+ylt1MLM7Nz7ZTp8aY5jpt1tfdAUo86ogyPWfVtGEKikI2LdSM9eIa2+9RHapQy7wN/AqUwre5SUD8cOpe58pCe0NlwQEBOm3sE16LBN8ZJhxxH52/JSZ6GsId4Lu7RESXku4ZzyRbRU+PKm5gy66rMXEr7nEm7cK0PkOZ60cQyqXO42wh5sVosVWWzcu8pujMmc+Bc4YAZ+u6xF0R8QAjLfZjkmp6Z4TRvId7kc9LYjg4++1pV4YSXtjKVhDNJhrVUCvTkegbwl+N6b+762bSc473etxIi67eaXnDaOh2HrGF7AOO0o4mstAy3RQnE2XUe5SYDJuE5c36gSmiOwjnomxYfdzUC2syQO492Xz2ASyXMTl4TBU56j6JPxvksQ5EzMpjWbgUUvhaTjwhVcbFbLMANm0XbPvDQG+jaD4YWtJgXpZSPtntNJ/CmRhAYXVC5QylslEs3UA74+dI4tK/vZoNlsz5+cJCwtLyygIY24t3z/XrFCcLquGYdU2ELGUPnTKMdX4c64CaQgZ/99j618IkPnFCGcBk9XxQkwW9b46wwgT3QQwdR+OFu4NvF91c+dJJYuSpb3pM4I/XBPVzFXIrwD6sT6W0fVwrpZuqZaLK1pk5DGGTQwuBIfcx3Tr2P9lsYB5XGnBRWEZXHnsfwI5R5S47VuYlhpuxv84RDEyzKt9iI04fLFVwNO9v0xn6RR/OawcdwGccg3QWrgV86tY3sQoboseE7jE2OTKdc4Oaa8t3gxfl8OEzdQxLTVWDOumMdIf94yA7N2h+0UicO2boeOlwGMSChs5KiWymdHM6im+uK5f2EYA+m94z9RXUfASVdfD9m2gra0ZacYSXO1JZL0NflfloSnRofR5hpuHC9M7plQ850W5IwjYl7E8Tq9norFM4s+C0zUHjows0OahChdc/92TNd7bgcqtmfqKZkijHCi2kfYbG39qHPGNNV8oRxEh6rJsMpqG6xfvC67hhpM37cdUt9hFA/RLdX/8LfyUQzgiwc0619cEOvvLm61fjC/doSzinrROT66NCa3rpQmRy6i3GwJWJ/Ye+wJzjGFHZ3K7x0x35rg7yySDKml5ci9+v9pBI5jvYZuJ1Aby9d0dtt1+2O9+0OSdZ9PCZwfrY6wWecGZFHWTIqwkC1inTuj/RYB/3FTWP3RIqcpnOLdUTKszqA6F0oWseHY12t1LYRJlJHeVK+32pZmUJD7AK6wKKMt920I9HI4InQEhwNJtersEDtjeouckWYQr9FEPpBKdc0olqcXLMLzD5kjXwc7YsWCVB/Zh2yEQrEcc9nl3noFunnlWEzV09oYhVDD3HTZcLW3MteZKCwddTBbb4UGtP1UCxKXnWMkj1/M3g6zThTlUEz65xgOW9WVyn1B92xrBza3YPYDxNSIr26YMsFAT04BPP3BxMS5P3epQUy1Xu61Zv6nmJNSTu7BOqTvbGFhbi5E/qULVNqTiMjlFac35n7UVTtm0ufIN6YOzWG97EnOdcJNxKpxiEWgTOyOLIIRkchSCqFSsmWVKBeII/9tMbSbsX3JKWM8lbXQeer9/iIZiPtpI9+2+iUNMdjO8t+SElweepVh4DJ0zg701q3D+LAuokwhhNV38jtaXWPoMRFY2fkFrLdWvaopWzLjSSjE5ajhOJRstCTKZm+V2HbY6XhtpDOU4E3quEyHHYK6/p8Cg2LrqusT8twJIpwW496vpvK8eoTehvivst1MzUzLhxfyAQi7WSqXAQJMf84BVFg3ZH4DM95wCQdyG6pY/QXT3qA3lJu46FtEPh6ftDX+QSbyGzgKqveuNmVNBg2YWnH8WJxKJetjdcw0saahR+DC6Hyu0IB1SgXhwTNwtBViof+XrMs+69/vXx8eT5rvT9O/ddveM8ngf9nLxNvjwjfnpdf34wiL/z8yuvzf4Pjt48vXZABFG/PLH0xJt8eKP7yyAKGv3yj88ufH1n6pR+i8uvrc/c8fHuhG7zk+bOrl++s39/9nwfGpqm759HnjyqKKEyir4DTc+nHbwie+8CXPvaCb+9I78+ZAB3+Cf2EvvzxvwAitjNh1CYAAA== -->
