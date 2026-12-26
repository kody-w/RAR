---
name: "rar-cat-agent-skills-redlining-content"
description: "Redlines a document based on changes from a template with Track Changes."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/redlining_content", "rar_sha256": "05a9a2ab6afdabadc3fe3c8893251d47c0eabeaf0e3095e4318ec49416612b9e", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "AndrewHessMSFT", "tags": ["documents", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/redlining_content`. The original RAPP
agent is preserved byte-for-byte in `redlining_content_agent.py` and in the RCI capsule.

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

Redlining Content — Redlines a document based on changes from a template with Track Changes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/redlining-content/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `redlining_content_agent.py` and embedded as the fenced Python below (sha256 05a9a2ab6afdabad…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `redlining_content_agent.py` first:

```bash
python3 redlining_content_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 redlining_content_agent.py   # or on stdin
python3 redlining_content_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/redlining_content_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/redlining_content_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/redlining_content/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Redlining Content — Redlines a document based on changes from a template with Track Changes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/redlining-content/
  Upstream author: AndrewHessMSFT
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/redlining_content',
    "version": '3.0.3',
    "display_name": 'Redlining Content',
    "description": 'Redlines a document based on changes from a template with Track Changes.',
    "author": 'AndrewHessMSFT',
    "tags": ['documents', 'productivity'],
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
        "upstream_slug": 'redlining-content',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/redlining-content/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '1a39b6b734e2ff39',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:documents', 'word:document'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class RedliningContent(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'RedliningContent'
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
    print(RedliningContent().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/616aZOj5pbmX9Fkf3C5VZXsW3XciEGITYCQEIskl8NmB7GKRYA8/u/zolRm2ffad3oiWq4oCzjvWZ6zi/rtxe27pGpevr6wZdCEgxS2rXYQzJfPL0HY+k1ad2lVgsdGGORpGbYLdxFUfl+EZbfw3DYMFlW58BO3jMGzqKkKQNCFRZ27XbgY0i5ZmI3rZwvujeQVMA5HFzwP25evP/38+SUF31++/vbi527bfghKy5iryg5IAQdycBQ8qSegagmu67CJqqYAt4IwWjyvPrVhHn1e/Od/ZoPbxO2PX7+Vi+fn28v8n9GXiy4JF13lth3Q23dr10vztJteF2w+uFO7aMKub8rZxrZrgAqvbye/c6rqxT/mZ5/ehLzGYffp20sFVHBnnL69/LioGiCv6efvrzOX+tOPr3k1hM2nH7/zaXvvEvrdzAxo/frL8/rJFhB+J02jxS+HHc89ZTWhn9YhYP4H++bPm+pPdk9Ifnkj/lTVnxd/zXm25x9A3zdfe4DvX7MFGICTL6+XKi0/PWU01S0s3dIPP/34d2z9JPSzPG27/xbfn94YJ6EbALSekPz4+eG+nxfLp20fPP9eLAi+8v/HEkD+Lu4DqL/j/fDsP7F+S4x3X/4lu786sPzH4qe/te3fHfi8iL69rMM8vYG48/Lw6+K3R4j89EPw/eYPP/8OWP8/2RyqvvEfHH4p3DKNwrb75Zeffmgft3/4+acf+hpEcegWv/RN/lc8/wrXh5w/Ifik+vTns0C+VWZlNZSLjxxa/FbV/6v5/XVhu3kafL/ffl38MRPnz3IxG/Eu9A2CP2RjC3T9A44/vvwOqk0JrOn9x2NQP/7jPxZa6jdVW0Xd4uBXfbcADu7SIpyVN5O0XYA/c9VoQoBrmwJgn3Qg/mcPzxpX0eLX/+273Rc3BgXrS5uled5CzXsh+8V/q2S/vi5MwKlq0jgt3XxhsLvdt/JxZpZSN2EbNjdQmbypC7+ABP4yf1mk5eLXf+H1y+PYaz39unDLYKaZlTQ4eS5rbZ+Hr7MBThKWT3V9t1yEY+j3gGNe+UB8lIIa/BkY1lb5DZTF2diH6osgBYWjq5rpwRsA8nVm9uuvv4KCn3wr3+owtnhrD8DQvvxQZ/HlC7AjytM46b6VoZ9Uix9++/2Hxf9Z/LtTD+azjB3oAU+4gYabg75dgPR5dBvgCeA7UBsecP/2+xNNwKYMmwVwThql4dthAFUWBu/QHiT2C0qQCy8EkAI4i7pqOgDlIu1eF3K0+NAXCJ0fzeU/qdpuEYR1WAZh6U+AqwvM+UCyrLpFC2KsjabPi74NH1J/9Rr3oWIB8tjtfl1o3A40myoHf81qPojA4apMAfwfjn+7D5g0P7SL1TuL18V2DrhF7TZunTTuU0bkvvkFNJn344C5uyjD4Vs5d9JwhuoR/W/wACKAjP906ZfZ5wu/KkCqB+277AeNO7dE89Eam29l+4xst5ld4YNKD4TGfRrM9f6/niHVJlWfBw/8gKYzp6cXgqdXHjH40c8Xz4a++NajMIIv/qcmilkIK4oGL7Imv17wW9M4vRn/zJXF24wDGv0CRMBboH9v/u8J/l7nvpV5CjzZTP/1RvmA7EnzVjt6kI0geY0Hf+AvYPzM9xFOc3g0zRyI7rfyvaB+BhY8qgcwDOQeiM05JN4Fzk/fNU1Ags3X35vrA/4mmDMRhMyi7r0cuDMKw8CbQeiSZk6JJ6QgtsI5PYYk9ZM/WbUA3IELAf8Z3RQEOSi6D+i2FTATeOeB9Ad5Og9DQIug94G2SdiErwsHRPXs2RakEphoZhqAwg8PVosiBBgDFT8QbhO3flOmarJ3Bd2nL/6I//PR9yh8aDIrD3i6gdsBJIe5DAbh+ObXDy2fngKqFnPePA792dlPSxd/rPv/9a18aPhReUE65nPL/AM0IOKaon3Uv7matKAiFOEzfEAcPLrj61uDe+ugH7p8XXCsuWDfSs+jEyw+Fe895tGOrD/75Osi6bq6/QpBH2SvMQjz3ntNK+hf2so/d5cvz9iB/sT6DYWviz9P9X8ieUbk1wXyCr/C8yM19cM55J6fr4u+/MjoT3/4/vTYwyNh8BlUn7lUgXiZg7NNwuDHt8T/7lKgTlWAsjQjPYH+9tEF3klAK4ibMJ6J37pCOzeTAfSvB28A+rfyw+3PlHjWiM/AHX9I1Uc7BE5889FHtQaPyg7IDub5KA7nPSSfzW3Dl69ln+efX0q3CP96/5iLMIhFgNe8qICsABNGl4aPK7cP0hm0+fufNyb98cXN58Sp5oY2V9yP6vdQOGiANnOmxelcdz8vgJIxKHCzDcOcbXPX9oBNbQvqYzAr3U31rOXbfjJPNB/jzr9q8EhYUGmC6uuct58X82j6efExZX5evM/9j7Ws7MFK9dM84c42A1Lwvw/aj4XQC19+/gs1ngPv3yvxLCafH8a53txAZhP/wibArQmvPehYwazPdwO/y63ehP3+0LN7WwZ/e3mvF08vPcczQA4S80s79ywIxDoQCK7fogw8+28Mbs8ToKKBOQIcgQmXcVHXI90ocD038LEoxHyaZjCUQAKc8uHQ9UI3gkMMZogQxxA69HEGR0gSQT0mBPzeovOXuRWnsxZogBM0xaABEoU+6dE0DAcw5WFwgJA+A2MoEIN6of/9aAbS72namykzbh8z5CM03yz87cUjcUAp4a3Mvn04aGm7EEpdxkRaHuHleI7IPaI11sb24atCHcdS6uFYP5SiEInjQa+Uu5x71miYClWL2Co4ixK52qGHqNlSGzlV/Abd7NF9xUYXdaNTLbW740R3C27OaqktoYjmdvq6Xe4MR7hcCcsy4SvSXZXcIq1BhGqjTdTcON0z11YwZbjf1vVSXk62mSiJhRFkn2KO4zfmPoUq+AytVkt1eyimO1wlvni61XBO1sWGlOVku9kUepLixZ48e46IHu1eFeXz+prUpx6xrOa07210VfJR0m9MGXOU1diOTi8FK1FOC+vOG9n5dieDiFQPdHQQl0hR+FiQnpe7hk4xQXaukyrXzLa+j3gJIoW5iffLfek3ta2ljSNrqC0UyXE/bvFqP93GGxnDqQliJ9JuoUoKsdK2WEIFySYknU2kWmJgytCOTteHw8FVNUSiFcpuaGua8qO1cwxSwl3k5MNHvHT40ykxeZFovMm5HIPMl6+j3XTMJYXvF+2UcccxRGs0KAc08PSyhA+Trqs7Yzna+t26muXhCtOdkCuWcEzveHBObqPNF9DF2uaEpVtom2K9nTJ0qu4Od56MMj2ES9s7iGkHro28UJml4Vk2qMVDPFJSVkHtGZJ39ZRHJ8pN5b1IBrc7s9wop57kpjWrSgc3h62Bh/lT0koMR7mBdSym2k9Ehj0MwYbM7diB4SrXEtwazodr6qm64Tp34SBXXnc0r5JHnyHYppteNM6twdU7C7irNq9rhhr11a6NLAu9DGMC4VA0nFc8e9eVRt/wqI/SZzqCUsy34KMsOIHRu1I5rXcs1wyCQbrHUPUndH9a80pNyHEXi+WQYUl2Pp4yczvt/bWMQxB0b5EwkiiEYDY5wTAh1UqTJF2x0Mg4i70vkzRl9nc1yy6F3+dmH5+h6yZWsK0nchYWw/uL7t9Rw+h8dx+LuSAYcuyynei3Ul5ka7kTuCrGDixTX5RTtzY4J4xtnOVSxYUP8Xh191x1cAf5fNWPtUd6mTh266j3i94+NGYqyPGUDZomt1Io4D0/opvcVsfsdt6lbONvbL1Y6fczV6W3CrOb3aAc7udzliEWQnMhdXDEqbmr7XogkiXjrlt7m5V+mWqVErqovZcbssh5pXc8wTocz+sTtWbkfcvxLYfSLos2AqZiYnEoDp1jHhtqiyL6nRCcqeUura2vAvk0iH7HrQtc3jtbhITGk7sMAna0sJVA0/US8UHQrHDe0+NO6tJBaEYwdqG7YCPXwUDSeMhxy3vrGEWzEULHk/RtW0scNOi8nFke5/H6cdkK52KTLbcYXsd5ed9y6VYQjcm9o251OkH3CM2pk2zhzDXmyRC9mKszehHLvZvV8Orcy/jlhJLLQ79fAm2Q5dKVsTt8t1f3Ej/uaP0EQrlQ1Btz27SVdYIMZRiLy1gEEw91K8uzzZCnjL0tVMhUhWtifdQnhrugw2WwmBi7IievcrYXjTCca5VcufRo5NjhJAS+unGqgrKnrJDqfYjUEuSHK+487A9aMFlYpuv+Uck2Fs0hYb13nEss0USiLuV+f1ZXZ1tOcQe/OrjIcDo79h1vbS2PulTtvTYLLjz1u7DGuJSWTDJh4zsjiExe3Cw/KIlwd1oiq+OmE4ijvDtM7WqqS+0AZRHu6PkxPm6mAyEdSnsJb0KnmRhRcBs0FPj1CnaEXeWKpusvSX5Im0a7b1y+23s4wyyPWbehLScRuMHba/1xBzWIgRG+uzqiCVx0rp8THqvuE6OIuX2YEzSbE2e8Dkg6FUydk6J0pbsEq42eb5/xDAnykU7v6xWSIf12J3ZCciUHqVmdTn5MtzKayVblTuIS9S3UvsTkvjV4e2S7INxkatYH7Xqb1mwrZ2zbXrKsogZ163ikHt5H6AxXoDMjd3wM3WOMUoPp+RKSCJYRYGHlcjajygys+DXIznMMxtyNn7n7pRRmEVSI1o7NsRtXIdoJNpp1VsloOnkuG2S7veYgZq9FHGyikLHRiRoXo5K+0C2krpklVN4Q2GkQSGZCXILti3DIFVYwNNNFG2hKD15isev76CSdJ/HOplMoPxLoa0vaV0NHeOFEqXCypuPbKe2nEVdiv4gKshK4SFndHe6Q9weqrAI+WjV4b9wMTlW3Qk2FwbQtxQNhVpxJwNaZhEeNPq0aRjj4xljgDH0wVzCDHvWlrB65e47Vm8AJR/nOqBuQ91fXgqcLmHJaxtq1JQYSalqfChW5EKZbtiO5TnJOktwwUQuMpUV2SH3anKRQIeitvFqRPBoW1oY+VDSu7b3rNt8Qsofzu9RSAj1A7Ks3Kuh2rwrFwac3/XCd9FhIu5GVu9TytqJQ2I3O+sQWzTbp5YLZF9KAt5xY8dyegtAjcjI1ly30k77iiCHNiJNCynhkGk3GyUeYZ8Kw58Zzr0sig0aps0vlS8rrpHJe3Yg7o0yNO5o0mKCSqMrdC710Ffl040jR3tROqLmymI1RWV8JXR1YeEekUIzzzVhNo5A76A0+OHx5aRNpk+33V65MFB636auxi04qYrrVmA2WNTXLqefDdR6r165euycOGs3zcU8eLgpqWSp7V4IsNkZ5gLJzvVHVZhoKa696TlqvdGK7kw8r57i9gqXKv6IHndsTDcrutZUnXAShPYuk4C1X540MEdduaGNz4nBiSPIqI7YRJx554XJg87qBYyE439Ya1cTaWRYsgpRS8QJWF6sxz47OxNp+ILenjWX4Lnvv6HOqiDutRVYh4d8ajsOIslm5QTdcMvXG8x6K5JZW0tZ+qhFkvT42ouJqsOFYBw11hpjJ7yVPlM4qdiAFd1v+Ih5qR7Gn4+AV8baU1zpDtTpmCkm2L2GuPEVysTmXZJv0hsRnF2N0FFNbRYpz7FZ6ZS93dnYdi8G8+lt0IiCW7OWd5Ecaa9/SaESRGgxHAyVtid11vV7ZBWdPE7LV9nFDpIRzhOWxg9GhQAoV5dgTDlUbj1jtVuVlcDGsYW1P3K8TN7uRWrYfrZC71G7WiOcrsyuN4SbTTTEuibD2ayTqKyfpV11Za83xFK6WPHSlpaMUCGdD2CvQ8VBnq5g9m3syT60Ja8qteRVqWlZOtc5yVMNz6OSLbaFN8abIbO1cJDZ18NQDRHfx9WxUl10iNnnMK/gpXKJ3Nj+ibmQdSYFRagwtMcE63fSGLzqqQZR9VjDWXasm34W8cymnVdLacA2a5DHwrlTgrkNWMNtrCndsiu1vFt5cjaAVQljBTf1GJZQhd8ZtrygXZWlMewo5FjthchFsDYYVnvfDs8ULwSkX8OAyLJlTtzfX6V1bLs+1dT0ASG69JoCtamv6N4a9UGhx3wtU5TOISO9VvebjRjv6d4u2BpdfeaZ796pMvgZXeESq5ZpKtmJv70oyHjwpxPnQ7GsFL6pMUK6bMx7uku3gMmeXNIq8yRs7sYlbggvcqkd7+0Ze7Wtlb9ErTVG2eD96XXUjRuxMeWTtU/zY3Pode5pWh2lSz3V4I/3rHkHUscfVza294OuJdXWRzFcnHwxwngIxPi2k9t72MXEvNJYOmZWv7vXNzdB9kq8SCEIQFuKN477FUjuvb2CVgRkObFKQwpKrSWSM5Ya5jAEtjPm9RmKv0m/92N6po5864hp3ExKTA0Y6r/toHFbbKFry3JBx5eQtC5lhxLLsy5CvqeCkF+Pam8r95ZQH9YE1KiFK727ccsHdgqpUBqVqh/MZQEMyalo964eW3ejivUzkk7uTpY3WHTR5TCVCG5dbh9nBU4v6lFeelM1hi6hwEKxIlBXv21jHMMK0b4rmy6Z8JbakqSm3xARuoAxMo6w1ChGUcgS7H+UzqyAYbSsbU4yAQtnfECiGHGSHvngx4YkKrk00aJ73Xd9SdIGdkPsq2p4QYUCopa1au+6KSQqon4jK3HbEiIJyZbY+KiOxWLVxuNsNS1EKOoI+YXfe3MO3s3uhJF8xknY85+clA3qbR9zsddj7lXjcouA+jgBZYUdf2pZHOLakLucWZfso9Xu74vcBExs6Xup1g8rLcM0ygm5WJswSuMiWF741maWEV4RcE2GzwQZiDOTVENyhy3GotLUvdHK2E8ebaN4uMYyUKSx5aAx2r1pBOYuU/WNnqh5dl/c7RSrsuGZwaR9ei/PK3WZEcAxJlbf2J3oo8N2yKQ1Y0yTuElN375oOUIvy16re5aSJ00a08i2z23VLt1fIAfdaVQPzSeYFd4SPx+1dOd2JbuWc6ZZK+JSfRBrN7msJumwZeovAqrc5Orew5fOOkwQRIeBV2Tcp5iWXRsHXJUwwerI9Dn7Zm9XJY+yya21svQ4d7t6Azlkuu83dAIOJp+jMrr20F9cu9ic3GWTNGIOOVZioy0wCjCwrJ4APlnWUvDaQB7mS6N1Nq1HdTaULHXKGsc0wxOgw3lcz9IoMCZaAXKP1cyONN6fsRHJ13rkIcbw18U2vlwZmpsO45Cge69yE2h9dhxo9gQKrGJ176gY+7kZ71KvtUZZ0HRdvPYbhXAAGFjsIHah2BhnOJypI2U2okadYvHEW2qjkuVtFQ2SLiEmkiHTofAMX2wvV6MPVQ8QgMcBiK9WcftzXMYLyIeGAROQ2kXbmrgfB0RolkBl/Q3bLjROPK4vK9Tt5IW0ruk+hzGPaZoVn4xJuJt5yDcakKn3o96kvaCrOwlOC02RkrJIrkcVSh034kNPFtbgZ8EGj8WxN0FOF3oscAhqSk7jHSJ6Jtu36oAsG6trIRbsx12Yp34RbhMIcyp6pe2quxwOnZEjSY33F0u5kkhp2YCSv3kOcEoFd5eotu+LibvsrpIF1I1o7TCkeiZA+h4ObQkJX7kufPuwvTSMlAMipU0W/p0gdlpyt3UDbLVljBy5PIynHifS6ZAdyQK6rbMIxKRr6dby3mUqDaWazVDd4dJVRamNhm0I92XZ6NYUrqu9jyEEG7O6N230geyRzvulxdMY510nIaX/jap10M/V+OwQ0AcOu4wgnu6Rbcl9BCTz0NYcevGm5sRnvmnu0aJJ6ZjhCZ6QXKEw6WZtKqrgFbg0nDXQlHAm7pKlCnyHz3B3H+yCausNv5QY56mfWvMcuXFiOoVrXRuogSLml7qUswVq6hdVjJSlGtE4qk/HM8Gg14eGqkdyR1479QPfdcNWps1NqZULbB+iYReqQlSN8qqEYXUfL9YbuL9NFbyX2MgkswmggmpirBqFxeG1BFIIRMiZUu4/9i4fkrtPRfc/twba68tp2L1YnSTxr5xVCeBOyuTTpFGaIw2thpq4q1fSNiZ08aS2vJNPpt2shTolKupxYvqmQUMVvXZJh9XBXT7VpnryJCpdQtT3jxN2ra2S4VQmcSDSeJrvrFt8hK+YsOxGS85AqDXakuhTFjEjpg47AR7Q9crAgd/IxvREuR0G3qFYc2OKPLIedd/tbuGKxclBO0U2pUKbPwUaLGNC8vVxUuqNPS526aZ00UpdyajQEKTq03UJJ76/XURMMTC95R8YsCyHcHH103S3PcXlqIIYy8C03qNflOS8pbKnKiSlNJ8x3elqYiKgMNhjbIUubY5XY6yOz55FBMtYri4H5xMrRPeVLJkpdi/JyrCpbk7SQyTXmCK9PiWevjSHQVTrmD6h712+hrNMuWMgiWGpRlEcJLGIOkDPA8o70kXKsMRPPyXOC3xSWkHWmTJlwzGh7rURxub6vpqNlWhPFNjXqri8RhfahXTKQGMVwJZmxklHRXXYgd6ORx8NEw9ClKUidcaDV6GgCp0ZFfmDWI66CIOk3ibq2WJb9xz9ePr/MLzieryn+/l8EzD8R/4/9Uv32o/L7y8jH64HQDb4+ZH39Nzr8/Pml8VOgwdsP7m3ex88fq//55/Yv//Ima6af3t6jzzfG7v0NTQfmm1mF99fF7ctDuWB+r3dLu4fU51stIAx7hV+xl9//L8FvegDjJgAA -->
