---
name: "rar-cat-agent-skills-ai-first-process-redesign"
description: "Redesign your existing processes with AI-first thinking"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/ai_first_process_redesign", "rar_sha256": "f6803abe77da2f745ce2c346acc40250b9a6ea6fb09afcc62c3f89c20fe8d218", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "4.1.4", "author": "Tim Sparks", "tags": ["productivity", "process_improvement", "agentic_workflow"]}
---

AI-First Process Redesign — Redesign your existing processes with AI-first thinking

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/ai-first-process-redesign/
  Upstream author: Tim Sparks
  Upstream version: 2.1.1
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
      "description": "What to apply this capability to.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `ai_first_process_redesign_agent.py` and embedded as the fenced Python below (sha256 f6803abe77da2f74…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `ai_first_process_redesign_agent.py` first:

```bash
python3 ai_first_process_redesign_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 ai_first_process_redesign_agent.py   # or on stdin
python3 ai_first_process_redesign_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/ai_first_process_redesign_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/ai_first_process_redesign_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/ai_first_process_redesign/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
AI-First Process Redesign — Redesign your existing processes with AI-first thinking

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/ai-first-process-redesign/
  Upstream author: Tim Sparks
  Upstream version: 2.1.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/ai_first_process_redesign',
    "version": '4.1.4',
    "display_name": 'AI-First Process Redesign',
    "description": 'Redesign your existing processes with AI-first thinking',
    "author": 'Tim Sparks',
    "tags": ['productivity', 'process_improvement', 'agentic_workflow'],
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
        "upstream_slug": 'ai-first-process-redesign',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/ai-first-process-redesign/',
        "upstream_version": '2.1.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'dddd1163a16c0ce7',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class AiFirstProcessRedesign(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AiFirstProcessRedesign'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to apply this capability to.', 'type': 'string'}},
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
    print(AiFirstProcessRedesign().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/6162ZKjyLblr6jjpbIuWcEMIq8ds0YIEALEJIRQ1bE0ZhCjmKHs/Hu7IiIzq05X3b7d1ooHCXz72sv35Bsnfn/xhj6t25cvL+es3FiN1+bdy+eXMOqCNmv6rK7AkBmB6yypNks9tJtozro+q5JN09ZB1HVRt5myPt2w0i9x1nb9pk+zKgcCACeavbIpou7ly6///PySgd8vX35/CQqvA7de2Ex4TtDfcb5pAdMKD8z+8tIsgNvzuonauG5LcCuM4s3H1acuKuLPm//4j3zy2qT7+ctv1ebj89vL888cKsAl2vS11/VRuAm8xvOzIuuX1w1bTN7SbdqoH9qq23ibrm8B5df3mT+Q6mbzj+fYp3clr0nUf/rtpQYUvKdxfnv5eVO3QF87PH+/PlGaTz+/FvUUtZ9+/oHTDf49CvonGGD9+vXj+gMWCP4QzeLNV0vnuQ9dbRRkTQTA/7C+5+ed+gfch0m+vgt/qpvPm79Gfq7nH4Dvu4N9gPvXsMAGYObL673Oqk8fOtp6jCqvCqJPP/8dbJBGQV6A+Phv4f76DpxGXgis9WGSnz+/ue+fG+hjbd8x/15tAwLm/2YlQPybuu+G+jvsN8/+G3SRVSDqv/nyL+H+agL0j82vf7u2/2rC503828s+KrIRxJ1fRF82v7+FyK8/hT9u/vTPfwHo/yOMBXI4eEP4WnpVFkdd//Xrrz91b7d/+uevPw0NiOLIK78ObfFXmH9l1zc9f7Lgh9SnP88F+u0qr+qp2nzPoc3vdfM/2n+9bi5ekYU/7ndfNn/MxOcH2jwX8U3puwn+kI0d4PoHO/788i9QcyqwmiF4G36WHOmXt5qz+Sg6m++17bcBQ1Bi8/9Y655LZ0XR5EX2zO83/Olsuq+bM6g+QV31UdVv3gstKD4bkKnPed0fCtIGXD1L1Tfb/1YVmd967fKf75JxVkTfZN7XM7Sgopms+YbvAfO3b7hZ/7qReoDcthkg6/1WfXPyZ1DkQKR0T4sXdZCD6X39XeFz9BvT1OvS5/WPhAfeDOo23HhV+FsFBga/yIJNHEWh7wU5YAUgwm8WrOoq2tTxZkqzIP3TqjYAvV2e+BtAIuvB11S9Pk13qp+GTDZxW5c/xLNngQYswiEAbNOojV43Tur1G5CT3caPQJV9ygAr/PQGtSkjYGNA8buFu9Rr3snUbf6NoLdJImAvr/ijAz7G3keeu8UblSd7AOqFXg9MOQEfVGE0vzv2O80PVwGuJXDEu5P+7O2PpW7+GIz/+Vv1RtFLnjZ/i4aieObxH2yz6aO27J5mf2Zy3m3Suow+4gcEwlvKvr5n3Xtaf+fyZcOx5w37hm3lWVF0m09lFrR1V8f9W47Yf3bKl03a9033BYa/i70mINQH/zWr4cDrf3kj+kv3BgZ/fHnZex788pEfv7Qf6QP/ScW7Nb5sfvQYfxr+CMsvG+wVfUWfQ0oWRM+4+/h82QwVEMriDDjm0x9+f3jtzStR+HlTRWDoGTTPCO3SKHyrSWb0w62ASl2CavG09rLxl817o9PB30S+eknSRslT+OvbkrvXZgHBHL1jA8P/Vn13/UdeBCloWKLuM3DJH/L16banI9/9BPxbVXW/6cBQ1QPd4bNwJ9Hrs995LreLXr5UQ1F8fqm8Mvqv2iNgQSABYqN7dlPA9KAA9ln0dvW9GD4v/tzGvaUOyPmw/vLMoM+b58b1efN9D/q8+dYVPDlF1QAarl+f+99TJRAFX99lv/eIfvQCOrt+aZ6M35uoZ9n92A7/noTXNMAG/14G+/qp+t/QAFwbPYYMxNaT0I8V/lBcv2v71xvR/r1X/P3lW+Z+WOkp8k4CpMgvXVAPPYy+IkAhuH73NRj7n/9brHvZ17cg//oR5F/bH654zgRFBiMpMDWmtgju+RFNhx4W0wQZRFiAE5QXBASCkYjPeFTkUbGPMF4cBBQYjLdMgCFxtA0xdAvw3mPla1CXZfZkg4UEuaUZLETjKKD87RZBQoT2cSREqYBBcMz3QsyPgh9TwW4UfizxfUlP+zVt1EXt+DTg7y8fK/39xacIIHkgOol9/3AwdPFoh74vxyuzUlFNxotR8Kkdzcec1a8YXaVUlLknRnTVgdR3U8rbWTYfhYuaNwTIimiH5lIs8dDtGAxUTzyCGmOwPcuWmOubxaV3egeO7/hBU6Bc2cIOA88uRIztQvG1I9OlaepWgy11drIeZ5Zm9hqnBItiuplF2QS9l9SrT1zInCiyC9voNEIJbdeRjrPj4XN+hyMhUjpzplZbamLPPRQ1wFTPiGVmlqG4lCg/jPtZghB8fTQkP4sCdbMwpbp5VsnL5a0TZgHhibQLH6mhM6W8ncLEdh/SVLoNI+ropOJQhYzK3YLFuzXonbvzs5ns8ZzgEGx3EcbmrkexNKjba/aYw/gazLiaL3LlJqtnW54Q7vmDbJVVnMYXreHXvV+SKTae5t1UbK8HzDq4j/J4bRPtsl4dl1x1S+Yn6xHFg43tMGKEee1u0IteL7wCn7K0DEOi6dOj59aYMPA4ZfjXKO/4x5xvkZu5vVG7VFuOOsmvHjA1FGJMvLYyN5fwoRKv9+tqywhmgRQFj2pd3oHHJWkp7LBH5lDjYC4ty/iu6EJ6HbrldB8z5AF5Jg9DiCqPeEROfWFuFT7COWOYZh7Scw/lvYOylVQNvSZxwsCEUK+iTdFK1hjyHMDX/Xrt5huqIDp7fRRIO3WwdJ2SZT8dUGpR/Csw2UnQHsoxha6rsr9aDYlGKVTWvNKo5u3cMxjviSuvzbY4tNfH1V9iWPHJ61Zg6SQ7WIPEqvPual/XNU14aIbN2dPPGg5XMBQp9BiR4XhjIBMKrMvpBhHh4J5jGG5xsoYxcVzqVRasNuZKsyHjegcTp+k2ENyi0Ph+p0I0rNM0tcbxlSbhLYUSW3rEUXjrB0oqOpeWDS2pS66MJ9hhXrcuKYKwHQT3qAenWBD7wk/qfqKxq6xZkt7SnZuhp8k1Fhlk0kHd0Wskm2dBXh3RYiNp7Djl4iD7M8IfLw+WNlizrnWO5wSON0peSjj50faecraCKZZqn5nxZLvsQ01Ss70csnOXrchWYaJj1pniUiWhWQVqJ+3Srphl7cj0Nruze20ITIRb9ObYoeyxzi7Q4aRzWxy75OMDB+mzxmf1dsyvBpVtOykaqNzsrkR+luSH4/NO5t+SyE8gTnV2HMf6jjaeHust9avL8XTCW6Gu8z1jpUjlU3szOcyxm+J20lh8f1fVjGEp/qEctt4OvT2gcMvOOL4TtW0z9GGI7HYSH0dJfz1ZBHMh1smh9SnnwnjyMNWw7Yw5YWZFHw+R6B8UppcFbl70QJryO+fz+yvUCZdSQsl4nK2LMpYiz2sak1Vm2eXIPMVrHDK4IfEE85hs6oil54SgTtCxUlIh32sPJGw53iFa3MvIboseolKPGi6QRDlMhcDVrDDLLKHUB5wXHVlzHnfiuAOlSCOzCkkfxlHW5cCoLyyizYWua4x3aih+3+fQTox2mctksWmUSNYcSq8saxnU03C1bkKf7I9OOyGkt/gcdsFHf3feGnqIyiph+869OLaZUjkhY0iWZLl7zgZTqN14b5XrLD40rb8UNtYWYJP17zilWlB29SSJqskza7pVXAhbVY6xkUdwflDvdyrl6jWwy7B3RrTF9PGKxie3PE/HO9XLjJBv210oeQhf0XvV7JpjaRAGf7IF625eU7Tc52F5Po8oG+eCdn+Y6eWGmvTu4TI0z+mYxT6cQsx8glVqyj7vxPHoe57eS6gCOw+92j4MpGIuMl94EH/fFnuIDiwUllNbhu1HeUCy681BBETKXcJoQDsQQyhkzdo58QRxJ8T7GOVoOTe2DAurxY5aGieT99l5SsL0qGi9dYzQWjiK2DRqpmE6PO0eWsmIbqhVH3tinqhV9KR6qPXa5i4O2Ta2Za8Jn2mCIc1ddxADo8p9YJIwtOgEuvbhUubrbYhGgcVOUMITWoO65sWI75NXgmbYWnmGq1vPXUq3zUnTzyvDqabbNQ5o7DwpKcFTvSKebQ9hZE4n1JKadgPBHx9Yrao0qK2MjtnniLIES43n4DrCxSXSRZ/i7XzEJe5AtUkj1iLLpYYT38oHT92HMJUT+Zg4x1SwnLRz4kdT6I10cUcv5+otStllxrpMmvMqxE0HuSK0i6KeKVcKDAN0wYezD3a9OCVKepwvR0f2zbWr7spwQ4tHxzuH5lwoBxlsW/pwvOuzjdmJd9IPQT+16h2r9gl3IsomR01cSlDF6Yaplm/owWkbsTDpW/ZYBfZUXppSnHmbLtYSHc0sbPcSbwgIw12JSFeh/cQ6o4sqqZVPisyaiXLSBEhyo8A7EttSBVucst1j7JhHOwHUqUJsYVPsHPt4yasT2zmhceaD7OR4AmJTXesuorEnF1ZvVscsz+ZKmcyJcxIxS/eMlmKdUB65s+tu1+mm5a4jZuW6rym35+tLBtGX3sUWrNVmhI5rIrCKwFQDY0ebZ0KsHDi9VHSkpqu9R1r0oCO+sN6MUjEePWpFlzops11zup7Q23jtaSqkMyaeOvFCtGpnWteB7oXqXpN3yVxumi0nBEHthuPBynMF4+aW4eR6vgWOlQ3pMrBB5CHiJTbNB3EQ5lVz6uuVYGv3bN1yIzWVGy/xIb/1M7JVa4U3Ip9uzJq1MPok+0EAFwLFHYc9xnkL6JPY+XbiGXKNG9CsgCUdjgMuWTJCnil/P+2wobAbTmcxjlTZxACPTJV1f8icWWYQJ+CJvRAGwUGo+igY60Z299TiuwZO7xCpEvld7qn9UdUONnm+N6poDa7QBvZlusYOyh6m/eOu2bGK7PY+yywRhU9W0zrFpFHEUoxQd/O6U5xygxygzHI6t+O2qwkJIWOCHUD93esjilFdxiGu7shd4WWMhMON5K3G1ssTKDmHRhichUPFWMGWlHHTkqjxsdVYUrtU44nYw4+IO08iaL1sh775SITxpWvqkHwfO5VUdq21ho6mlLhkjBOfDdRFNU3LI8qkTogR5a060kqcyZUDrRUYJ8iPY06VuHpIBVS31BYF9p+T+nGN0h2/k1JeUPboMqtc4AYEdyVPqbOlHzu+QK1cr8h2KG/NgpqReoRI/ujpAdrTQaLVD6ukzNihfTWYmI4HBbly+8ja+2GLoxirVx5W7RC8WFLlJh0hL5D2jto1Z5iJXcSQrhZqH7Jm2NfkWjQzUon7nKWxScFmRFKmXnJHbrsigyjBoyW5qhjE8ylwqtabw73VIUFCpxSOHyKrLw9EH/R1SLcHLLyHMzajAVOEGHXoR9cZupEgnq3teHaDGR1UPuCtRIU9X1+xkLVlVuG2neuTo91Qa09fUI3Q7z4vnuDGqLmRGhOHfcjpPbGOp2aItwgh3yeMlQgC4feSCFpnY1uzixTvyjXB6tJ1CN9jK/Teoy50YoWzOzYEX1nZur2JJzIpq1Ld0vUNOs4a5Y8zPiR9R97aNRvUJZyiyQ51GeScoUGsx2mxG+L6boejdHQeimOj1DK+5TRi3B5GmOQ5tyCtITi1PsciU2xAFu/XFyaeZUOH9blRTqofrfLslkpvmW4vnyIa4w8mu+dUc36skI34S3WY+EjGTMG6DTp8Ix/HaNuPUZKRscyyi6kZNAwvENwPsFibNRQvrHXQlpn2uOowbnUR+FXMbQONamvSnBCalWIw4Ah0YQvlMcPj8jigiHevvCvlFLAWU/NM3A3Ou18lMhXdJIvgPbLDYasnsRBfpbNrj1dv0kWrYztM8ILSd8bqFl0bxEO3S33VDkVErSl2G4Nt2ISgeRtidlzQq49PBSRficq/c7io87R4pnTFyi4pdSNv68NtFMUSEpelFXuCdgMXyqRmPWQfYlytYl3Oh9w5kNfjxPqRnIUOF6QiLLQcUBkFtsYG8tJ5cN0ro6nglAtX2XwL410uJPrKFTY/MUl4I8PzTQwiXuf2KinW3inriNI57c9umOtC6MHVZXdhovy8A50+2kLqQ4XvEX719765DZfBIe7kEtakJzu3Cur6QlvurUy5Z/sh3VMhwtd28Cvo0gyHJixBi43WuDdLknGDl/S05U27nk9R5z80eE+CrhoPNA32s3oMsUzBytOpma4FfKKWINRTlO29s81cycBF1hCVUKJWDQrzWcm7YwiVoIS6dy/Ejj8JJlVLTmuqdzYDT1MrU8kpfjUy90wTBa+drxcH75U1OV/pitMjflef1hDR9PuxG4g2yR2mPaApM2QUNRxjRlP2+p0JsT4OGjq8MXUbg42yH8uoMqszeKpRmqXHsCp2L34Yj3DHbO1ZB7UWZVtSaBQfu/ART3UzcqoTQVdXE2a87s4QZKnKjcZ7WulRmMIL+2IO2XBRLGjH8dGZg2SDLU5sBBosSu+WbttsU3sPYsOeA7D/9kbS6kHr3+2j4dhw741DMFfCOBNjwLoiP8BrB/uXlFNCiCrO/MnDx+bCiQdIlONzAPmqZGyRgAo8bcrwzCdhu3fu2E7aEjZMBdkDUYYOepxd6EYre0U9PdjG92r/pFFzeYbQEBfGq0tptgazAr3ek3E2OTE/kfKEn3HEsAIyVcSKDO5acI+Sy4HgmKXBt9bZC7MHjApGVCmXEBev5HHrRWmW4F6O1so2kFwPudAz7HW3a7Fql7A43O4taBLhJqEa3ODQh3OwCTpboGCikPmRbudcbY1ZUxJYOLWqjUFSdJAJfRAxZXfFoepmF5f0cRdqTLN72GEW3MJXVAwl2tu5FTSqqi3oSoD600gf8BQ/HyyBke3ciZ3Ctasupw2CzrGpvHNl5S3aCQvbvNAJqULocWm5BTQaVGCUuX7zKRSfNJsyjjAajnv6jpqCpsPnY39hQCyeRU/o3TsC+hv2XCQ+IgqO6buP+3Wl4N0Im/hjZzHQVMdhypC7RcOao7ZHsWgZSdWyHt2iXJHdwJh07EPHuFwL/qYrVNtD/TG6zsp4r+cV33cYIgXUEb1lPNKs7W6Wt6lxCs/9Il+9ZGRqnKr7x7JmW0mzUJ+sJIwJxb6NWyXJ9S08mbTCHx7iDvh6Z4TRZdsvrkjUVXO6kPtDI04eh+i8naiPGV4TEyl80prdB+SOD4K97Y0qqBSbPvSDUmTOzr9XHM3ToF5WBXVOQ6ercG+fHCgtVKxR1Go6y7d71Aox6JCHTKRzJ5jCV3OYwbNsNy43eqq2gmEPc9ZJulpNSwEzRhxCjZRIWLLvlvQebDNy1Fl7waPTOtLRrBwvQuzUI63oW30fwoxkzza+nw9V5ZBnUJtC4zYex1G5DTE0+xfmTPb3q3WAfIvqDiazmtp0HdcsdSPictkfCOg+GcU2T/VdW+3iZkkqLJxEKJFTnjd0XGtgG5uuN3bHMyg/GznmHqLDfaEfzni/uoGjVmKwFyTogoh0qpiC6eOVANnrUTmGlRELVXQSjrAsKphHc6c4wCd0PHU7boWqU7j1GAw67sooUpZMs9bxRiRYPB+y4bYiIkF6qkVlXulMQq+tpleBp4CVGmB4bglS4KlgB9oSDOeuuCkVHumsZbXVfXou/djMKfAkBAq8TA4lD21jqRCQk6OuLMv+4+Xzy/N4/uOQ/W8Pd98PhF+b5Xm0+v/thPf9MPbbe7W38/XIC7+86fry3+Dyz88vbZABJu8H110xJB+Hvf9+bP3L376bec5buj4qv7698Zv7b+8dei95/qfGy/srtz4bs/65+m9ssvKNefk8Pf78foqcBV+fb9biop6e1D5e5ABGxCv6Srz8638BJFwKPGAiAAA= -->
