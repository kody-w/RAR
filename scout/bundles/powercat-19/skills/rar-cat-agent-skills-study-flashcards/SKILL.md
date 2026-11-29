---
name: "rar-cat-agent-skills-study-flashcards"
description: "Turn your notes, slides, PDFs, or pasted text into source-grounded flashcards and a practice quiz \u2014 delivered as a self-contained interactive HTML study app with spaced repetition."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/study_flashcards", "rar_sha256": "6329ae44d614efea3b477907f5c686598a60a6dffd2d6fe9205f20f1ca774204", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.0", "author": "Bobby Chang", "tags": ["learning", "productivity", "documents", "html"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/study_flashcards`. The original RAPP
agent is preserved byte-for-byte in `study_flashcards_agent.py` and in the RCI capsule.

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

Study Flashcards — Turn your notes, slides, PDFs, or pasted text into source-grounded flashcards and a practice quiz — delivered as a self-contained interactive HTML study app with spaced repetition.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#study-flashcards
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
    "audience": {
      "description": "Optional. Who reads it \u2014 this drives register, length and what can be assumed.",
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
      "description": "What to produce, and about what.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `study_flashcards_agent.py` and embedded as the fenced Python below (sha256 6329ae44d614efea…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `study_flashcards_agent.py` first:

```bash
python3 study_flashcards_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 study_flashcards_agent.py   # or on stdin
python3 study_flashcards_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/study_flashcards_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/study_flashcards_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/study_flashcards/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Study Flashcards — Turn your notes, slides, PDFs, or pasted text into source-grounded flashcards and a practice quiz — delivered as a self-contained interactive HTML study app with spaced repetition.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#study-flashcards
  Upstream author: Bobby Chang
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/study_flashcards',
    "version": '3.0.0',
    "display_name": 'Study Flashcards',
    "description": 'Turn your notes, slides, PDFs, or pasted text into source-grounded flashcards and a practice quiz — delivered as a self-contained interactive HTML study app with spaced repetition.',
    "author": 'Bobby Chang',
    "tags": ['learning', 'productivity', 'documents', 'html'],
    "category": 'productivity',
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
        "upstream_slug": 'study-flashcards',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#study-flashcards',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '73896e16283e8d32',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.667, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:documents'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class StudyFlashcards(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'StudyFlashcards'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'audience': {'description': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to produce, and about what.', 'type': 'string'}},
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
    print(StudyFlashcards().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/9V6a9Oi2LLmX2He/aGrD1XFTUBrx44YBQFFRAFB7Oro5rK4yP0u9vR/n4Vab3Xv033OTMR8GauiCiVXrswnM5/MJf725nRtVNRvX95WheuOCBc5efj28c0HjVfHZRsXObxndHWOjEVXI3nRguYj0qSxP/1/4AX4b1EjpdO0wEdacGuROG8LpIHSHvgU1kWX+/BOkDpN5Dm13yBO7iMOUtaO18YeQKouviNfOxInZogP0rgHNZR3oBzSgDT45BV568Q5/AwqBo9VPUAkQ9khTdv5I+KUJTLEbYQ0peNBsRqUoI0n0z9DT8DNycoUNG9ffvr541sMr9++/PbmQXPgR2/6pEF4tw3KpxMAX97KEeKSw/clqIOizuBHPgiQ17sPk2Ufkf/4j2Rw6rD58cvXHHm9vr5Nf7QuR9oIIG3xBMZzSseN07gdPyPLdHDGBprZQlgfbrZ1nIefnyu/aypK5F/TvQ/PTT6HoP3w9a2AJjiTc1/ffpyQ//pWd9P150lL+eHHz2kxgPrDj9/1NJ17BV47KYNWf/7l9f6lFgp+F40D5Bf9sOZee9XAi0sAlf/Bv+n1NP2l7gXJL0/hD0X5EflrzZM//4L2PnPLhXr/Wi3EAK58+3wt4vzDa4+66EHu5B748OPfqfUi4CVp3LT/R3p/eiqOgONDtF6Q/PjxEb6fEfTl27vOv9+2hAnzf+MJFP+23TtQf6f7Edl/U53CUmjeY/mX6v5qAfov5Ke/9e2/WvARCb6+8c+6dNwUfEF+e6TITz/43z/84effoer/Vo3+IIVJwy+Zk8cBaNpffvnphydX/PDzTz90Jcxi4GS/dHX6Vzr/CtfHPn9C8CX14c9r4f6nPMmLIUfeawj5rSj/R/37Z8R0IKN9/7z5gvyxEqcXikxOfNv0CcEfqrGBtv4Bxx/ffodkk0NvOu9xG/LHP/6BKLFXF00RtIjuFV2LwAC3cQYm440obhD4d2KNGkBcmxgC+5KD+T9FeLK4CJBf/6fntJ+cEOTtpyaJ07TBHkz4y3eS/fUzYkBFRR2Hce6kiLY8HL7mjyXTJmUNGlD3kJjcsQWfYP1+mi4gwyK//ruqXx6rPpfjrw/mjp/EpnGbidSaLgWfJ/OtCOQvYz0nR8ANeB1UmBYe3D2I06lbwE2LFHJ3O7n6MBzxY0gbbVGPD90Qji+Tsl9//dWF23/NnyxMIc9m1GBQ4N0c5NMn6EaQxmHUfs2BFxXID7/9/gPyv5D/atVD+bTHATaAF9jQwq2u7hFYPF0GxWAcYOQgMzzA/u33F5hQTQ5qBIYmDmLwXAyTLwH+N2R1afmJpBnEBRBRiGZWFnULqR2J28/IJkDe7Z16FLw1kX9UNC3seyWAbTL3RqjVge68IwkbLtLADGuC8SPSNeCx669u7TxMzGAVO+2viMIdYKspUvjPZOZDCC4u8hjC/x735+dQSf1Dg6y+qfiM7Kd0gy28dsqodl57BM4zLrDFfFsOlTtIDoav+dRGwQTVI/ef8EAhiIz3CumnKeaIV2Sw0P3m294PGWdqiMajMdZf8+aV1049hcKDPA83DbvYn9j+n6+UaqKiS/0HftDSSdMrCv4rKo8cfDRz5Hs3/zZV/H87vkxOLUVRW4tLY80j672h2U+wJ61TUJ7jGxwrEJhxz8L6Pmp8o5NvrPo1T2OYOfX4z6fkI0QvmSdTdZPt2lJDvlldP/Q+0ndKx7qeEt/5mn+j74/QzQdXwQjCWk8mEIv3Dae73yyNIIAfH8B9a+WPcNf+BChMUaTs3BSmTwCA7zpeAq2qpxJ8QQtzGUzlOESxF/3JKwRqhykD9SPQiBgWFaT4B3T7AroJqy+oi+y7eDyNXtAKv5vQjmC4PiMWrKIpkxpYunB+mmQgCj88VCEZgBhDE98RbiKnfBpT1Mk3A51XLP6I/+vW96x/WDIZD3U6vtNCJIeJdX1we8b13cpXpKCp2VSnj0V/DvbLU+SPXeafX/OHhe9ED8s/nRr0H6CBWV5nzzSe2KuBDJSBV/qAV+J/frbTZ79+t+ULwi0NZPmkukffQT5k3zrao/md/hyTL0jUtmXzBcPexT6HMNU793NcYP+pif3jURCfvtfan1Q+vf+C/OGg8qf7rzT8ghCf8c/4dGsH63PKs9frC9Ll77Tx4Q/XrzA9wgD8j5DiJj6ESTJlZBMB/zFdaOB7HKEtRQa5b4J3hD30vdV8E4H9JqxBOAk/W08zdawBNsmHboj01/w91q868CaXHvRU/KE+Hz0XRu4ZmPeWAG/lLdzbnwgnBNNJJ53cbcDbl7xL049vuZOBvzzhTEQP8w/CNZ2EYCXAGaaNweOd0/nxhNl0/eczoPq4cNKpWIqpaU6s3n7D7mGvX0NjpuoK44nbPyLQxhAS2+TCMFXYNBm40KWmgX3Wn2xux3Iy8nkCmmam94HqP1vwKFLILn7xZarVj8g0/H5E3ufYj8i3k8Xj3Jd38ND20zRDTz5DUfjfu+z7EdcFbz//hRmvkfrvjXgRyMdnO3CnJjW5+Bc+QW01gF0CUutkz3cHv+9bPDf7/WFn+zxu/vb2jSNeUXoNgFAcFuOnZuqLGEx1uCF8/0wyeO+/Hw1fCyCJwVEFrmAocuGA2cxniBlsrw7lzlh2gbMB7TFzhl7MHQZ3GD8IfNJnArAgcTog8YDwHJadkfgM6nvm5i9Tt48nI1jHZwExc53Ac6DC2YJyfZpw3MXCharZGe4Bl/Ld+felCSy+l2dPTybY3qfUR2Y+HfztzWVmUFKaNZvl88VhqOkwJHu9RWf0zgDbyxcbJzOrHc7pTt22+Y5MOHK83/LKKKTl2j/p6m5vn0ZvPDpMBxv4bZ3XqwPeoZ5o0gLpz9ZLbYvbzi29N+NFQYMxB3NlceLni7kXzLkDkC6oF3MbdUdo2kEvyEaTalVYcz1j+RtvYVrNTUjj8tZ5yeAfbk62aWb6SffmrWqcXWl7SmeWuhYoLA8PN7UjSNFKhTrXV3Ci7syldtAEYVtuFS3edGUiZ+qi7HPhfN/G8om56OTuenFkay2nl4a+8bh8W/nOLU6Aq5izq7sub5vjmNlVy+9RcG/ZtXPOCVMa3JIQSAe4MblQqGTG4eRKEw4ltgeHTabMz3Mc5sChLNt0PcpXOxwvJ90RfH595sq9iolYs9e3qlC5+B3MqYRfaprbXmOGn7NXO5Wb8J5dHLpPNEfXDU3NLuhNt69BTFnr7B46dykMotqM7hpwAlvLYkHV6mzfy7xTN9fItOSrVasqv7MUOj5ufUFyerdD95RSl/RCauo45udBYwb7+0pLW6Hr1mRo6xF52dpzET3NvAvYYA25MitjeVc7jd+VrWR05Uo03d3iHm2raiavLTrZuK4sbkbjgpultw/jYXfMwyB2MJxvaL3w/XZ/2vBblSoZVLgrlg8IPhRY0TFnFpbeZ0eNn+1x7OKldTrabCzW0nWY03Qa1SmOs4eLUVQRRxtry3Xr03DdzC/6Wa5ME2CzBTj2s6axsewqyfjREShmpW4kZn7vleC42N0ZXjlohwLDDtKcogJ1tOrYBAThaViARVrPLQinJ/mLYGZyMugaZrC0cqoHQtT1e1ivQwsCB4wB3I7Sharr9XC98hp63G2lcLfwxhs/qxSDugRDT8WmzoHt0mY3ScAfK0tDBcssQrRfK6fo1B+d63wRUAEVXska57h43a/DK0fz/HofOrHcbeL7/sDNZyOKBYdgHNEDtSPQTUqgiwCDyySVv3BbNeKGVW0UnZ9EowvWYbpLvdsxWQzE/ESKZsdVVEIkbUzLEjgAilPX1CriN42ebrxGD6vUsHaaW20JPBKq80lptgo4xSuwnIXLfpDzvc+diq0xiBas+Oqg6c18v+P9NCZPgcnVRrLftHdJW6e9MfTCkHr61dKTUy2as8EPD9HoHMv0smqufqFHdK+C4zFhbtRWK7NV2keErrus3BxoPFdvRJuRmT0aQ71kYrwa58eLyjU6le7YjTPuLblJOufIqAdyuzquKHvfb6uBrvZ3Gc8ylw4JR78Hiz5brIaS5xfwKLCWS15dj6fQwusmqTfsKQ3Ma30h7rxpeOt0N2YVfaeCZD3TQ5rDbcq4U9aVF/hGRQ1NZkOisUEsgkV7FN2bmgnrS9tUxIjLqyButsmxxMabmR27PEIxYe416MXQ9M1IeU54Txhyx4ELRkGkQpIl6pW7ZHXJXQ7sohidlIx27QCCOCZHgizyXKRha5r5/qgQGh7NRf4ujatrutkAyL8n62InzPzaiSsPNHfUdvY1E9vydcwTmT8qt8Y0jHufW6W3Gq2xPmnMwNjs0iCUSlW80umcsNwSdXuiDdc1R2K57fdDId/ybGHVVJctD4weKoc0qVfzhKI5qublcrxxnhK1G87CwVpW/WGdiW5L3CzS9b04C2ISJjw6ut5G4oqCF3NbMjNlM8daoJYUVynXbtYpukoNUXYRrnikEMGhWFyT2B9aeZYuGpnKZavpt6hKcS5m2tZtiV9TZ2Mme6HfebYaNSkXlzgdijcl5Hj3wqHtLjhpjmXNCg3N9oa7PWhDTEraQqPL3Et6t5ev+SLQQ9m6aOsab5ZSKRtz0ibqCKh8Hd9MtJBO1v6oLjlY6qtg6Up1F+BMpBzV/rpW3JplXDThPGK39GJpPrsLtKicZAJd+rHAi7V3w40UhaQwo6rydr/H4jJ3l+3FE7P81oVZ4/I8rknc3h2XzirJzc6prlt1Y3MtVxc7QDrXjNvw476pWhmtkgE7UF1qGJfmrp7nNr5XSwnNIsyOznzgHN1sWasGr2Bcd3DsuHJ3J0LPSzU59LO90c/K7s7MUlSzwHVRlYZ/0MNI5U0YVQ9dcV5b8fw+GD0dP/vr/SbaEczlcMD6eAt6Yzubo6BS0Hg7Q/1h21SrKvGWaSKnstOKTn1npF4VTiur31SEbNOctF/GQwBS/NpUYHGMTFOcyflZUU+oN8xWcw/CQdPbKqi23o5TLTs56G7QZMGKybROJXRRv0RRk19HqQQXV+Jc7nLkMPW2HA7Z8q7cxMwuHNFWSze2tmYbUes1my6MLQMn8KiyWlMeN8rK0R3CY8n7wZAsJxAZVW7VYyfx13WlkwKqHkzbXpZVkx8saQGN7g4KytN8srOlOnZSbyeu9fnd2PsxhxVrHYglQ3OpFsTunMu1jRD2+vYYVAkxXrVd09KF0Nzr0+Z6suK75imnwhL33EUKt8AAreyLSXbqMWddLhWC95l9gNq703FNlg59TsiwqJW0FMXkRLj+8n7E3LTtMzhkOJZfpxQl24zAofhmVqw65RgH/kkTgr6faXf1uIqbY+TgtnfLNM2RruYpES4beQgdI2W8fEeTAM3BrM+bnZGCrWTZhU4tyKuBr30L33sK7FvHtc8tKbFKZevMrsBKDg9mdmhj3bNsFcz4K3sKxyuni33kstKGOKasQyb2bahWjRZpMiUqiZK5jrssSClFy5Av9UUlOA6VqWG9i3L1wHSmsBW2nJfelxtmu42vcUUq14A7n5hB37J30039pb1Zr+43frfzOJ/PolE74RGtH+liezoJHn1YKee2l+/2up4tV+t97+5xyVTTAlPmPM/StKBU3daWcW5gaEM0FedCV/xqdI1TFmf84VbUmnvZLrNimcuk35emtKPWJ0P2I/0mjEOSpmpzMpN8SUqXYrcLxp1BVnqYDuZ9KV/W8tyErV+k2qXbHbcbhj35fWZI20gqjK4jtbVFHeiN7cfBdiOmuX3KC3m77iF3asd65nSCn+9DcWEHdDQuTvNZONfuw7DPO57dSFYnHLFDZUs6j5oVBH/emvfWKSLBvgulEixZgeWlFQD2vnSk+3x9kq4sKde3ER/Dq61d+2N+E+McL9SLmRGEUMGRUL4vVhGogE0emWy8OxYz1DltykGi+v16o3KGmrJt7uw1U8KWvOnJ1XFZaNFCALpk5BauCqAwKZQVhGWzPAt2SKJOeGpu4LQhYsHYsoW+Zu72jArgZKhzXUbjWyJMZ1GXr8gTaq9L9cY5nXQsLqaF3jwv4q/zrjHAvUhOCXqUBVccIbmfciOneUVUyCyS+wsMLKiuZrSfhaifnqy0SPZYSK3PfrXo7V13PXE+kc3PgjF466rajbN9aTQmB5iNdKk7QVj5G6Wcx7OtU/X7rc2gaYvenCGVBdKcJ7AmlYLcAFDqFre679uhwnUVHq5agSEzgwzP7bonGz0O1YyOy4H28M2BS23DLWJ54tczzGOtHd2wNBwWFNt2NCpOwtlyJLfFJrCqmNSVeBn4UchASvJq52LdTyfSTSSnzAmaqEzWbFvnVvrs9Ryzpjuwh24my/DkqPoLzSFvfV2Lu9MpVHzckpKFkVhCVupKDvzDggyW/olXBjj+S2BkpdokscoaGrlk2mQYKThGHyqNX10ibV+BXRHnwqFneu+MV3Kq5XO9aNvb4rwa7JPT80zBF9L83C5nDbkUiLshSsLVWnUhi7LWWDbZZd0qEo5yRse7jDqKc5i30R4s1GGDFXJ/oxYbwY/7fW4qXsiSM43fx1aXqoHaciycZa8STgkouXSJOW6omRXuijMWaqPUFwuib1fb2FytLgPZNhveWC14enOsInRxWPbb/FDSeNqYdUfJKE3KsEGW48wU+wXL8edbJzqU15VwClS9S3BqRjXhtzWGL8ptNWsrFF8tgCzGBMNRXX8IcixozXlrtxqcdnkO+OneGoVOcuaqFZW8mJyTzIhcXsgDzyJ2NXYXenHeZb3bZE60aMU5TV4Xqo6dd2jjgQ29pClfVuCharPJ+2GxajG8Bn7uz8c1LuwIsuFvsRwPtRvf5duCdcc5yYMqNwE9KPndasBNYSE1u/186fczQeUPLIB1e1tha9Gvz7Oozjexr22DwGgMTmX5uSYGxapZzTbiKuSbbucO25txMYzRJnNMdvblUeU6H3c7YhVewrJYzxbOan7ZotudaXW7oxc4K4/hkjrAjU10U4ndoR8L7wAZRQ2bFbrZaeDmjauTuxuZ7I5byxI7bq/b45k9e+dwGGwZ8EWLVjseZW29ihM0KNgrfcHom77HFz3t3AyL3/mkH28cmr+gYEitLVnWC7vdqGOfXL0ZrjCaFBGZ7bAU0TcR059bLyUuC7IwLHzjeXYAIsXDvbNdiqDpw0NvUDCIiwCdo07KY0E6X5RX4zzf08EdNLlk1K29syKiMdGzuFco09oDmV+rbTxyYsHu1WIP+CUpgOWFx64tw+GnzqQbfbNUamm2XVzyDV1vLurWx0HMbvuqPVPl0N4dNuf2YL0q9hgY1MMVNN2sLuFYXEs4BrqOYRJLZxRL6rCDbS3qMyWDcxE4+8RP2W5e9a5r02rMoml4IrTeQW854xdqS2GwLzPHnpm3rG7e6GLnUuZmqGehsRZwm8uJrWHWN9ZXWXZV7Uvpuq261mGw497Nj3c/wLEakkw49FacqLTNkbCza4vMPDDnjTmMcEDbmJtbU5wKdaAqdEbox3UaUKe6rqmLpmOHlA355ZBQnS2xTrOF5zwq6ZuwVhZzeXYasHBlMLv8frmJYnbN9YNOBHXAU0VXOr50lK736IiVo1xb/SUndNe9Hi7boDYuIzkQK8d0zfqcKSPW1d1MmLXsBQ3PgwTmM+LunY5xubfdtq7WB7FJouse7zXKsToMZPNIndXDTmFxwzU685w1Fd+wzq4b79i4vxpr1RTrY96e9WNU787x4oSzbS17nTvu8IxRTJdSfSa967Efns/FjNZjNFgy93ulkeN6yI63jg+xli88fL646JvtLKgli92dcrG94xczds5iJVpGiOnU7UyyN8ELNjt47s/FOKCLlZOV9LisUQFz9KRmKN1Ew3jWoK0zFIftnoqiu9DelGxXauVmhrkksKwu3B7KagEuornaBZdEwktWPhy4INmb5fkwN635ocP89cm+Y8nVqet8rmbKIDs3qey9apXvlmShKE1M3i5ifqZQP0BbytjqBHYsWhAR9GrcZ+WW5BckGFtia+fVTkmIxXpHER1lYbVIe8JRvI5YxZ5L3W1RvcZZ5aDdWbKlQpxt4vi6b6hlMZobauaqmu56NNZymCnA7usFETw21kFIi5QcUq1LX7ykW+ToirjYRX88ispIM3yt12l/X1LCerGrlKXrF+TqaHWz63qVWwfyCKeD1rs1ln5uMM8Nl4kvBqMNj3kqSavi1hWy3Vy57FF6genOXSYyzD26q4PGl/J+cTP54HQevGrP3IY5TH5xfu77S7Dn5lTGMHeo8c73c3PFUYJSHoN0N9xTFi37K31eH9fusMIvw20iXIqFs5x7UFnK71JBbwgtsJK2rg9z/1ahKG5nnn+cazRNdCeGzaiT6I4uG5NujjUWERhdYBN4FFyVM1EwB1XfkegC63GDD0qaCUDgouloc94FsmhJ3M7dsscxqV5JLG3aSbiER99DRcKRx+Y3eVxlzDIcdbZkPXGRsQVJ5Wax0Q7SqPOpd7NwHY9cc6+zAbFGj9zOJc7pkeIE0HJ+j4oyGVP8HvOp4RIqzWLLg0AMvG7EQSpls2o/xIzFHfZUaLGsowMNXVuLoSosOu6i87FN1OvtTAceizEo2i+3M0wPnWYWHBsbq7b8rUtH5nIXqYXtLRboyphtZMGqV3fyhhr1HVsCQ84Jltwfl8u3j2/To5PXA5C//T3D9O3z/7MvwZ/fV397tPl48AAc/8tjry9/b8LPH99qL4YGPL/Jb9IufH0N/u/f43/694djk/j4/A3A9Ij11n578NM64fRrt7cUOHUeP37O93xa0cZ93E5u+4X3/KEDvI7aLJ3MeD0+g7tT0/Ozt9//N4XwCWMcKAAA -->
