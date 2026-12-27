---
name: "rar-cat-agent-skills-conference-session-abstract-pack"
description: "Create CFP-ready talk titles, abstracts, takeaways, speaker notes, and submission copy from a topic."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/conference_session_abstract_pack", "rar_sha256": "57398500a806fa78be1bf84b8ad0bb2210eb968ac44ef66c4a0eb841256d7526", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Simon Owen", "tags": ["writing", "conference", "abstract", "speaking", "content", "productivity"]}
---

Conference Session Abstract Pack — Create CFP-ready talk titles, abstracts, takeaways, speaker notes, and submission copy from a topic.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/conference-session-abstract-pack/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `conference_session_abstract_pack_agent.py` and embedded as the fenced Python below (sha256 57398500a806fa78…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `conference_session_abstract_pack_agent.py` first:

```bash
python3 conference_session_abstract_pack_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 conference_session_abstract_pack_agent.py   # or on stdin
python3 conference_session_abstract_pack_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/conference_session_abstract_pack_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/conference_session_abstract_pack_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/conference_session_abstract_pack/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Conference Session Abstract Pack — Create CFP-ready talk titles, abstracts, takeaways, speaker notes, and submission copy from a topic.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/conference-session-abstract-pack/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/conference_session_abstract_pack',
    "version": '2.1.3',
    "display_name": 'Conference Session Abstract Pack',
    "description": 'Create CFP-ready talk titles, abstracts, takeaways, speaker notes, and submission copy from a topic.',
    "author": 'Simon Owen',
    "tags": ['writing', 'conference', 'abstract', 'speaking', 'content', 'productivity'],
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
        "upstream_slug": 'conference-session-abstract-pack',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/conference-session-abstract-pack/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'af1f6bbe55f99d05',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:writing'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class ConferenceSessionAbstractPack(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ConferenceSessionAbstractPack'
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
    print(ConferenceSessionAbstractPack().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/716WZOjyJbmX9HES2U1Wcm+KNuu2QACgQAJhMRWVZbGvu8ghMrqv7crInKp7rpz75iNDfEgwI+f/Xx+HI8/Xvx5ytrh5fOLmddtszktcfPy8SWKx3DIuylvGzDED7E/xRte1H8Bd9G6mfyq3Ez5VMXjx40fjNPghxO4nfwy9hd/BbdjF4OHYdO00ytRE23GOajzcQQ8N2HbrZtkaOuNv5naLg8/AaHx3a87wPLl86+/f3zJwf3L5z9ewsofx6cSbZPEQ9yEsRm/MmHf5ep+WILZld+kgKxbgT1PE7p4SNqhBq+iONm8P30Y4yr5uPmP/ygXf0jHnz//1mzer99enn/nudlMWQyU8scpjjah3/lBXuXT+mnDVk/TNkM8zUMzAs2B/LxJP73N/M6p7Tb/eI59eBPyKY2nD7+9tEAF/+nQ315+3rQDkDfMz/tPTy7dh58/Ve0SDx9+/s4H+KuIw+nJDGj96cv78ztbQPidNE82X0xd4N9lDXGYdzFg/oN9z+tN9Xd27y758kb8oe0+bv6e89OefwB935IiAHz/ni3wAZj58qlo8+bDu4yhvcWND4L24ed/xjbM4rCs8nH6t/j++sY4A3kIvPXukp8/vobv9w30bts3nv9cbAcS5v/GEkD+Vdw3R/0z3q+R/W+sq7yJx2+x/Ft2fzcB+sfm139q2/9pwsdN8tvLLq7yG8i7oIo/b/54TZFff4q+v/zp9z8B63/JxmznIXzl8KX2mzyJx+nLl19/Gl9f//T7rz/NHcji2K+/zEP1dzz/zq+vcv7iwXeqD3+dC+Rfm7Jpl2bzrYY2f7Td/xr+/LSx/CqPvr8fP29+rMTnBW2eRnwV+uaCH6pxBLr+4MefX/4E0NMAa+bwdfgvyLN5h57NV+zZPMFn89uMISix+f8Bk093sfv9WdizF2G3EY6Xs/tpcwGIFbbNFDfT5g3QAWBtQHUDLMvHH0BsA56e8PY1Xr81VR4M/rD+5xtlklfxV5o3H8wDQMEze37l74OQDa988+nTRp4A52HIQbb4vzVfEwMYsQHZ9ap/1YYlmD613wQ+R79qmvlj9nz+DhIgA8J2iJ5u+K0BA3NQ5eEmieMoePp5yp5+/erupm3iTZtsliwPs79YtQHch/XJfwOUyCfwszSvrju2wMwmffPpN/L8CepAi2gOgbYZiPWnjZ350wbU8bgJYoDMTxrghZ9eWW3qGPgYqPjNw2Pmd2/KtMO3fPDfY/Gj/9+H0rh55h+Q9qrJU3nA04/8CXhyASFoovj+FtdvWr5HCqhagzi8xeivwX63dPNj/v7nb82rhn76dPlrMlTVs/R/cM1miod6fE0+UJTluMnaOn5PH5AHr1X+6a1Q35Dgmy6fNzx72bCvvM0yr6px86HOw6Ed22R6LavrX2PyeZNNUzd+huFvZJ/SfMrm4FPewqE//fKq6C/jKzP4/Sf8VoG/jG8V+MvXcvqlA5kB/0XSm1M+b753NH8Zfk/OzxvkE/oJeQ6pefha3e/X583cAKI8yUF8Pvxw/x681+DE0cdNE4OhZ+o883TM4ugVzc7x9+gCVdoa4MzT6esmWDdvbdUIfyX54qfpEKdP4i+vlo+fQMkvWfzGG/j/t+ZbBrxXR5iBVueJFmP7Q9U+o/eM51u4QJgbgCmbEQw1E5AdPSE/jZ99VvU0d4xfPjdzVX18afw6/jf6q84fACHIlPHZlYFqAQg65fHrkz9H+XPm8/6vrePp9cavngXVbp7lOwItv3ryVftoAKo9KzAFa1o8fNwAjdMpezVoeVYhMAUU4Qa0gXMdR08LprV7qvzWfz0R+xuc/08NXgsZIFDUfn7W88fNc+n9uPm2in7cfO1rXnvQZgYt46/PFfxpMyAFP99ov3XGQfzy+9+o8b6g/3Ml3kHmDej9oJ2nVxP/xibAbYj7OQfw+9Tnu4Hf5bZvwv581XN6a3b/ePmKI+9RepK86QAK9pcxBCJhkPZAIHh+Szkw9r//R+V9L7kv7yX35WvJfeneMuLJAAAfRlKAA0njW4ZEEJ9BqMSnmSBGg4QhAsaPkCDAMBSJgy3F+CFBxAlFhYQPXjAECmZHNIlRgN9b5n4J27rOn0phEUEy9BaL0CQOqYBhECRC6ABHIpQKtwiOBX6EBXH4fWoJSvPd0jfLnm7shniMh9vTjyBT3wz+4yWgCEApEaPMvl08DFk+7dLBenC2DypuyWQ1KiEbY0L1ZP1ARXhH0XLNYY60o21zodhMyc0V3YtC2RGgRqNdkD/uQlNw+jgnsdJQClWTtCaPgn/PsbMYRHNzhR8FhpsVJN9geBrgdNC7e+K0bb4D8e45wqq3uRx5S5smUCWZ4s0SB+3suf0YbctYcqBLl00Nb+SXW9ORvuR6fKXz5Joe4C3lEBnu45Js5ujaGVht0kdLuCDns+mbF8HN1d7juzTyA/JuEaubV6f6WuUEZudVxnd2cArN7U4zcHt0O2l+CLGM4lciPXgX2Trda+j2GGi9pNUZTfL7Iz+OA+bld+h26xih0+xa0VUSO5c6Xpt1rcPY3d4mTY1dL3J/zHeH6nxoLUS7jJXvW5CwdanyoqFz0MckeZP3fHB2E08f8kOOYCQ/q+NFG5mGFPdaWV/15pSwwBXwitpIvaQUM7Hwjhi84ZIonnu2672WDfXxJlpTRJmLOYjnx5mU7k27Z2m5hMrLEfgaPqmnx4MmTt5FKh4PHeuLUh1xc5qEbjddLkq9y9QKP1R8ju/crlFD9VYiVxES1KMGa1tvVLrrqdAoUkBuNRLNlZ2ok3oj8gNWUz1hEFfXdtvQiwUoFimb09yWXXDiku/gRWTO9TAdsiNCiPKcrHBkSWHo53SDyIg2Eo/wxjfLCPOsChNnK7D6kTlZu1CmPQbiJf3aHxl7rviuP/LUTrbcIAjWiwEi+RCdHhvjObkdbkx2a2/ZgLuMQZ3vxLmWTSqFE0aOGmh/0NYCf8gXGoYbh8HxZKbySVGoUQxtclzlUMBoEYdh6ojvs8pcr7OU0afw1FA8b/TVnLqk0LL3bCXg/b0Ux2oLK2yxeg6kyAepyYx9Wl2Gxr87pq6VvDg0McJ2gm3fMSmN4+R5ZQ8naaTtllG2NMPo0i5ZriHlcA/WZ1TbOMiRdU/3vWKXD+g6Ww+Rv+C74zJctDbszZliDoJvU+FpUOviIrBLu1DqdRGPgthO0qk8nIX2VgoxZNiiOuyPbK0bZ+QGFjSX1XNxENU5Px14GeNOkbVu1cAMFx1ACEQ+atJSxnqxW9srxlSQOsrpV+N0t/rOFxzs4Bv7pjt517V1sXNvHVgCbxJENo+uVLZYzub4HX9Q4urQ8qjCyL3qV6ldI7naomJ3zbbHB3tzJaL05LNtD4KZO14zeim0ajbHrlxgnm7H/uGtx3tf1mXARqp3w9BH3FKCxfV3wSotcx/KJSmMnRo2nkxfm8QqBg997KxLKBj02ijkA08IoTUNkkdcfHg87IIT2fEEXc4KnaKjG7cVR3mPwiyLItoP0iEaO5GHlxPEllbAB4LoQKPo1WoOn3SiWyrnscdyXZh3jVWPzfW+JCkcqbjhitdtn1rO+ZGhnBg+ODR+KI1Yiz3p82hFPzTLumk6hM9bC2vogW2E2UmNW3qPCAZHwjD1aR0/nrssvQyYTnjRg7pwZFGtad+zg65YbCtr6P581nWIYv0MUaSAj7jU3nUpmkYZW6GNcgyt69GoagqZe4mbStlTmhtdBIrpOuYtGjqV9UxhKwfpsjenB2/qpQFNOZWbgh8u8eFqA3b8NmLxkMOzKohCq6hJRx4cYqIKKRlrnOfDfp/eB4xDHzUbJtiQdLjSMFKAULZVkrxBtOTJUDEJw9GL3m6LMr8sY3+3Y3Y6U82gYtFOhdWVx+yp24sU7t/FBB06FudqaD7jcylTXHXk7OJeXpAhUkR90PYPM+UNvWtHP5YDUjq3hH3ZafNQI0vii0hglDVKCVB1EM6eOAj55NzBun1otig1NEzrDvtTh1STGVRSIByXOq1l1seHOUHwWF+O20LQgnIgAqi1iUEXCEHaYnNOFfuj6MJcleXq7jq71EFrfBZdgllZyIFTysvUAmAubXo+pXVE7/hA9uWdGhpqrAtrtVrhWT47pSWfaRbZ02nIoLuYG1T0QqJOrJPnChv8m6oX1WO/3d/sXewYzMjSqjQaxx17Rbtun3B7ctI851jlbheg+fawcrdQVxtfF8OcQ8Px4LiFkkyGUXI9JuyOBUtpe84DRPL0kO+Bu0VdAhXWxFG3ATRbcz8MWx+GUBwh8rFhFEGxzN5ZDgZY+qYma1J27tmAC1IrwI5TXtWuudcHvIQqJA37fGvcrHBPKYXN6WRKM5PC+o3uEjMUn4R97mhpQe4PO6RGHgf8Dl1sXDyRkqylCH7JKNy+R2zFGm1i2dertx60xz0dG7YeRlmjQ/06ngtpru+PgkeXIzlSpmPfUJVfRJs35nm2UK1DkSbQLS3sRG0dtRQ78I9wLrCO1pzM84xcmZsBJLqvX08NxzzucjNoLE+aWD44i8GYtH48iZDsxmFCElROXmNTgoQ77ygcv0xo7Z1rCDkPaG1GbvBwweJp9Ge7HSusBw2BPY2Wquwrko8Rsl0vXn/fyvGe2xl85NLQCSe9S2iydeORTYulcnfaU02xwxR3mluPggdrmuwHpp7QhXa6Y2iSoS+EBnfnNcPIJ3ntVlyODvtWQGxZWGntTBTYYo15htz4vruXiHHseOSmdkyISxMGSRCRXRnHLKEVla8QRPiJO/QY98jLvOy5XW/u+52rlCOMmUy+lkp7nxb3unb7hyOABm0RSzc+o/IOtG/8IMTXCkXs2XMvkVea2X2HynJ9qlHfSwlY4HgqrTwPljvPxfvdGDyKittvofbAdvIjG11OOx80N7ROZBkQLtHbAGcgXwoHg+PS9BSXXhZwl75HToayL4+KqWqVGJ2j3QiYu9BZPaQAmDjBZsyjTNHXcBHGhTrKh9BMfPYxMd69lyJtW/GgMG4Dz2NkM3DemXeFknWBZ6dOaSGeNNbIHCh7jwWKYl+p89kyo4fr2SlZsTLYzbUK711YZtxaZWd1jTZRGhkCgERPJRSPsGbywXWOdoeCuLex7S+0EFyvR1VOu8C8QpwblxqdOi0aKrjs90GoxOOxVE7wwl1LsH/NZu2AmjYZKNjqe0tccMTD4QeXny0k8uVub3OlLWy3rBZMR0SxyBwuDJRoCbAfIDJZk24tfpO0QeF3nLRuJYeXKxZ1Q3OXC6rlCmSgq1Sgoas35O1+mhmzcyZje40KjQtuvIxjDSGd8jNKHYedqRzl62N3qa4Hmz3YU9+Yhq9Pchap4h0n7pzhL9XdkaOikUVYi0TQSGbhHac462JZNJGcr/OQ8DG/tQ8JYRnLljzW51M9FlCHIdrDQofpBtny/RQ4h8jDpP7KHgCa5genwntxJsaay/fr1bT0frJXzKohdD+yqnM4i50vcn2rYSJuBcFy2rYi0kTyQ8QW+9iNqWXtq/COdFjfaLGKn/tZmrhePgZM3h7W/n5UWVqsJujup6W531tMWsQTUpIm5ASeeuD2e4hKKE7CpmjOTNohafNA5JEHRJvXS/i4jtfFF1j64j+CNmf7aLiCmoQOVEm1aBuSJX40RosojHBXO4h27BzrMI7uGTtaEsBlk7Vph6unuA9jnDo23XXyRLyfH1FEdDkaJ1bZJxFKo/UQoarTRIl6ax8nCPUDTB0ch4kXcuSNrjzdKTi5QlhW5VFxh4cLcRcXheLRkUdP3Hq5nSnMStbGGOS+GHxfyx/OdQdVhmzP10dcM/61I1MHHtiCtcRkfcQH254RZtizGugMOOjaYRdjx6SMLbE8RYhFUBwHFjciPBrIEmxGcntfrBF3WNAxkoJdHMukMy9zI7AFpT6YBiqvM+kgj7w+UXsap8RKU+D6UNW4lV6HCyZFBXJxiO3Ny8w8PKOny3J49FtGupWQ6NYHQ5CanY8tqaZJiF5mSq/QCMMzdQg1jVnf7ZEOcbp0e9S4iiqNzuOWVnZe1kshHU4dXimn0SuvI7aV68CBA6ys6RwnadBHEq2guq1s0xG8hYduuJGgCVBJwpAvj0mOMaO8s3RJ+vueQfjxPoQB4o4DVZAHX4LcicTRBaF1a7gmtxaTFCTpVpvqErTYontZ0ijm3uy0jBO38y7bwVQZPEb6Vl/rtPNndPG1s2nug9D27OTmx051D0SDHhqFA0iCTvVRim5RYcElWt2EbuHhkVZrWFAZG8WmJJduY35ABQ/KTndNprUENT0s9RfZTV0QvJUYE7YR9eh4ORR+xMBhYLKhFIouGSk7bgDN8qGikKO7RoxSj1Not/SdYUmAVTac22fBTPqtByviCkHwTpbZ28whUmtpj+1+DfvhFomgfVg413QlzaIlIiwFHm8pVe+z5dbjAtX2eoPvidFLICjMJENdaJeeRGuG5rurhmeGOhHxJKpaAYd2LnkXdIyN82krZ0t/U4/He0fEMuGo2HyJCZpBvMkvT2Cxp6edw5b7E1Prto5KScZQ0ymYdfcGmoEimOBmCmP/mD0UKEA7gvKHwYyR/YTNa4t2dXZChuzqZdXQnI27hJIoO6DMKZNK0dAJaS7Xwiaz+k6k7DomqYrWYVGPWUk0+FmRwxrqo5tvZV2NOrMQMrJqBlcUHeF95m8pr3fK7dBQBHTqISrmlC0kcZKMRBeIHOhIifqBLDTEvE44rI9hcy7go6b53QCwgd4WV8mhYVq/7VgNuqkxAjGpz5PRLpPF297SjMslVS7WuDWwGhgTFkpX3JWis+f5utuft3pzZo89qq9yukdwpJJC97oo9EXXhhN8WHKwDzH6MrOK/ZqaLM7HA5xbrWZYuneZoRaqUIkBazXvYWzKmATsW9sjWAK2t92ydx0cQHAtMGbsGiMU6cS4oNp6LhqdxGQLvoiO007lRT8dBMjR+qkkbzo1Yrrtr3oyXNAVW1DOB5vywam1B9i6R/eIjKQYSp2FhRiiWpirkXdHN5joXtD3Y5kVOwT09v4VgFzDZCfCuV+0BrkEl9ly6hF0EbSvzusDvh/BPvbkxHam+wYy8fb+JkJEhAX7KxnipdNFiNvjfaRTzkkBxkVxk1WKTjBFo51a3ZcvJ2/HI9puJvTsEjxQfsybbJ0vdDqZjL29ZaR18Fy/Jb3jZVIT8ZZMQrXdpjcDLGb2AS6WHXq8rBXnMAG0cIcb7pY4aYn3aOtX1Tnmg9tuVyuXNdIcvricQT87juMUGXF8UWFr1Xrenh8Hzbtg15MXQPTRrkL6PlhEHM3Qoc0K+GCjtpRAoXYoLTRXzTN53Z1scTIOYOWY6vV4GjrYh7cSVLK1RDfnIK63JLfqdnc4HUksXiv0QDS9qpVodIJpSjoM8PY+Sp7DERi2dQRYIZDbirgVyH49maPjdq6U/KTp/GByO9TNb+eVtsjbWiV+jvWqIi/LVrHmOS7Uu+Xb2XaETBPePXYSk5onwtjvO43kUNRZm2MR5Hlcij5YjVOPc3WTyXJuVXeQctYNO9ZWtfOQKDkRrLczmnCvurQ0zWpV2lxQNAJd05HFXCj4gO8H+0JPnLHbiqepk3b61bv7MUdl2gA2iCeokTIfhgMy8xHqMgQWddQh5VlHtd0Gd4sZqxCudTSmZ4U/piw9pq5zY8ugICTtiJdhAOEmHXbHa4K2gU084AOMJLtIwq7mmUEfpFg7FG3Stp0s3sDDvhjMEvoITHgJmWW4X/BjSie5K2MKDE3X8y45bqlb7Xl3GJ5y2SCXZquMW3JJeOtUIQ0jWu7Bldn+CJPTnrgEbCQwooEb171Jxw1GHKujc77dToNp5PGxLHWF5Ke2Aq18TxUYrByYtIzxXueLWeQZqiwiRjtO4nwKmKDJ7+zZo8yagTSIisQUVnQRvUqdiIxjGODyDbe1itmN8iR1lnF8SBFfF0EbSfmsbEnnhm/BmtAUW4XrH8U24AqoLfE95aig8wVePi9wUjAQb/Zaf4jIIDiixA252ZgmjEWJsSz7j5ePL88Dlvdjkn/1Xfztk/qnbn1+lf5/9nH87Tv212PS1wOK2I8+v8r6/O+r9PvHlyHMgUJvJwBjNafvn8v/+/f/X/7Vkdtz+jpOcf3l9Tj3Pn09Tpr89PkfPC/LkE/Pk4yPP7gMPHxl8pz/PPv+RvI8En55tTJ6Hl3e8ulV3/fTuudxwCf0E/7y538BPTecrLMkAAA= -->
