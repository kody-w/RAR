---
name: "rar-cat-agent-skills-blog-post-structure-pass"
description: "Points to \"Blog Post Structure Pass\" in \"CAT Agent Skills\" and doesn't do it itself: Restructure draft or existing blog posts into a stronger narrative without inventing new claims."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/blog_post_structure_pass", "rar_sha256": "d373b058e852439e4ad6c6b61082576cdd258f81d8ee9406dbbd3d6d34b38876", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.1.4", "author": "Simon Owen", "tags": ["blog", "writing", "authoring", "content", "structure", "productivity"]}
---

Blog Post Structure Pass — Points to "Blog Post Structure Pass" in "CAT Agent Skills" and doesn't do it itself: Restructure draft or existing blog posts into a stronger narrative without inventing new claims.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/blog-post-structure-pass/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `blog_post_structure_pass_agent.py` and embedded as the fenced Python below (sha256 d373b058e852439e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `blog_post_structure_pass_agent.py` first:

```bash
python3 blog_post_structure_pass_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 blog_post_structure_pass_agent.py   # or on stdin
python3 blog_post_structure_pass_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/blog_post_structure_pass_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/blog_post_structure_pass_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/blog_post_structure_pass/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Blog Post Structure Pass — Points to "Blog Post Structure Pass" in "CAT Agent Skills" and doesn't do it itself: Restructure draft or existing blog posts into a stronger narrative without inventing new claims.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/blog-post-structure-pass/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/blog_post_structure_pass',
    "version": '2.1.4',
    "display_name": 'Blog Post Structure Pass',
    "description": 'Points to "Blog Post Structure Pass" in "CAT Agent Skills" and doesn\'t do it itself: Restructure draft or existing blog posts into a stronger narrative without inventing new claims.',
    "author": 'Simon Owen',
    "tags": ['blog', 'writing', 'authoring', 'content', 'structure', 'productivity'],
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
        "upstream_slug": 'blog-post-structure-pass',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/blog-post-structure-pass/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '1c1ad747aa4f5658',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.714, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:writing', 'word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class BlogPostStructurePass(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BlogPostStructurePass'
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
    print(BlogPostStructurePass().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/9V6WZOjyJbmX1HHS2W1shIQiCXbrtkgiUVsYkeisiyNfRH7JqDs/vd2RURmVt2u6p4Zm5dRhIWA437W7xw/jsfvL944pHX38vnFyMq62lweUfXy8SWM+qDLmiGrK0BS66wa+s1Qb768HIo62ah1P2yMoRuDYeyijer1/ZeXTVYB+pE2N3QSVYB+z4ri+dyrwk1YR3310wC+N9kAfvuoiD9v9Kj/ziTsvHjY1N0mmrN+yKpk4z9FNUBUD1gD4d4GjK6rJOo2ldd13pBN0eaRAf1HwLKagNDntCp6bILCy8r+E7Akmr2yKaL+5fOvv318ycD1y+ffXwC9B49erXka892WpylgVuFVCSA3C2D+9EcTdXHdleBRGMWb97sPTyM+bv793+8Pr0v6nz9/qTbvny8vzx99rDZDGgHHef0QhZvAazw/K7Jh+bShi4e39JsuAlKr/s02oP2nt5k/ONXN5h9P2oc3IZ+SaPjw5aUGKnjP6Hx5+fnpsy8v3fi8/vTk0nz4+VNRP6Luw88/+PSjn0fB8GQGtP709f3+nS0Y+GNoFm++GipzfJfVRUHWRID5H+x7ft5Uf2f37pKvb4M/1M3HzV9zftrzD6DvG8J8wPev2QIfgJkvn3KAvQ/vMroaxNirgujDz3/HNkij4F4AAP0f8O2zpHrC7MPPm+3m17dnaeSFwIHvXvr542tEfwP0N/J3MX+vSQMw9H+rxLu9gMM3Db678+/Evcb/X6QVWRX1PyL+vynhr3hs/7H59W898N9N+LiJv7ycogKkauf5RfR58/srtn79Kfzx8Kff/glY/49sjHrsglcOX0uvymJQPL5+/fWn/vXxT7/9+tPYAPhHXvl17Iq/4vlX3n+V8yenvo/68Oe5QL5V3av6UW2+J9/m97r5t+6fnza2V2Thj+f9580fU/j52W6eRnwT+uaCP6QxKJO//cGPP7/8E9Sq6q04PsnvpeqvCu/my7iDEWzz/22Rfvqe5jid4WiTOW0YxdRvnzYmqJtBXQ1PJd/WKFA2N6DGgIqa9X8opRtw9yyy34L/pSoyv/O65T/eRsZZEX0b892QcKPT+it/D8S/e+WbDZ825wFw7roMQM/7Un1D2UdgFYBq/wx5UQd3MB1Y+k3gk/pN09Tr0+f9j1IF4BTUXfj075cKEEa/yIJNHEWh7wV3oBVgEX6LYVVX0aaON480C9I/WbUB3LvlyX8DlACh2QAkvrrO/G7kH8L3nJrX/qtBzXdgPJ8CZgVgEX18jXj/XIP6Gszv+md4vlQRMHQBtB6sH582Sg18CMIVd3X5Q5fsuW4BE8MxAK5Iow4k5Zt7o6Z/QscLQ+DALvoCcADc+yax/xG9PvWaN0Pr7r758BZfUGRLUHTfZD3ZldHghd7gbR4ggFUYzZ/e0vStDmzew7z5vPlXOG8+lFnQ1X0dD69JZf3ZiZ836TA0/WcI+j7sUwIQOvqfshoKvOEX78nsl/6VGfT+9QT6L0+g//IdRb80IKegP0l4M+Xz5kc39SfyO4o+b+BPyCf4SZKyIHrC5P3zeTOCHOmyOAOe/fCH63eEvPohCj9uXgP1DMMTUH0aha81TI/eHP7sNoAqdQnyL/CKYtn4y+atpeuhb0O+eknSRclz8NdXi/tPzQKwF73xBiH4Un2P+TuMgxR0RlH/8QmaH+n1hNITk2+lGKRQVdXDpgekagCyw2ehT6JnO1Y8ze2jl8/VWBQfXyqvjP6bNqzxOjBgAE57Nm0AcaBeDln0eueNYfb03PP6z+3q5fXCKz5tnLR+Aj58BeW7B1+1Djug0hPFCShjUfdxAzRNhvTVkEfqPatAtfGBYX0/llH41HxYmqeqb23asz5/L97/VQPnyQIkXFh/3oCF+ePmudB+3HxfMz9uvrU/ry1qNYLO8tfnEv60GQwFX9/Hfu/G/ejlt79Q4335/nsl3hP1LeE9/1mHnyb+hU2AWxe1Ywbq41OfHwb+kFu/Cfvnq57DW0/8+8u3TH2P0nPImw4gQX/pAyASAnAHAsH9G9QA7X/9l0x7ptjXZ4p9/Z5iX5s3JDwngqqx2+PPHhwlUB/ekxG532EoFWFeiAe4jyMwudsTeBCGuz0Zk0hIRhGFwXjo+yEa4iGK+ShJEjjg94bUr0FdltlTGQrexQSJeEGMhXAMk2i823lYgO3hiNjjOAlAFKB+GP6Yegep+G7hm0VP9zVd1Efd9PQfQOibob+/+DgGRvJYf6bfPkdoa3vEVfIXiadWPLrd+K1mHnMNLdfMQY9Bd1kQBSe8EXEFs3g00q136busi/OJXpNj6UiNuDf4JeVLIyKaimQK7Z7Hrs0K8+g8DE41YUqOG/iBbIWJ2A4ElHVrAqlmb+r6HLW4iNvcnJ0pd64Tc1ugHjuxQsPckt52RHS5njpKBLNRzshOedEC79yaSwEJ+XQ4oVgIGW4k9c4WX61zEXsYzzZdYTM2bOiZYZj3WyaV7qmpJs93FQdvtbS4tJchwxDHaNLj3vDoUYy2kVgU1UU62vfVGU/RqWTpUiY4G/NHaWuGszNgJDtDmSI3OyGlY6nD3W1rsk2WL7cTUc3uJLMytwrkNlrzUBR6m9OF+3LuYdHjhJ0xKBfoGPShIVyQ0c84lIg0+YCwI6KG096+cqtY6FQVLOgKnTX4fi8zSpkpskc4SKBuhn85dDJFkfHYX0R+XbujAtNNp8jzsGdiO7wHYjtrPuLOsy/OVX88SPUdsgh1hWMOj6uKdJdRZNT99mGTCFk4+nWZF84RmmOxY3Wvu8qNyUrX8VpFT1/7kAzZTrEMa32nt4R/xPa4Bol90UIzWRihfTkHR1nqgebYab93Go1LF4qU1LGQIIK+zkdptFoeNW9mJhhrOMfT7M4seq21WgjnsolY9pGrFIpORF74VtuTO/sSnPc3cndCVauVyd1Y2qYcsTBntY9yIQqnuM+MIVZ241IWEZsVWU01kVaoT2qtPmNRJsl4EqvcaWsSJ5Jnakru+O0F2l5UmfSnm4nMh7IXFqzFSUaf6wyCIHsaD3uzy47SxKmdesYZGwe6Gve9bi8Pa53vca89NIbRXS2loZPVOlqcXRV7yzScg2NiZlIo09S5KcJ8xF505UYp13PewEWBNZItNoPxqFP+ds7ahVlULadak7c6y7wZUt7FLF9Tl2la9xAUX5stFcZZGMdTDkF3ctswpdtoeicyCdSNSnKiCZ3NkFMZpFYV0mgsyoTEK3076nAhh4JJ7CnUcnEHEaMzrVaVdNjvTydEkCRBnRi71Ebr5hxTfjmnWO7Kpyqw+QO/lXEmcJhqzQvF3oVSbASPy6PebvdrdRDLm2fFDleeCWk4KrFk6yJ/axFrEKRUsWTimJz2kmeJdxzRo1F4wGupJpxBCVRZa6Nm3CPEKC8zFfutA2/zA0HIdrUYk0byx4RZ6lxGbyvsj7lJu6B75aqTYFwufJT45DT1SHKBQCfjK0P9yHf0Pq+lY3Paccdc4aW4TO1EU5nsDB/PCNcyIyt5RAkWzX2prBc4lVFYaTluMtti1INm1ENx1zZHXaKzc81md786OGcDo0HRq0gcPusnajs7mp+u9brz29ttguNxcDtNbCIkEBsaO7RYqAl67Aq8ea/YNvQ4Ks0Pl3OG9meIQG+tH1JIol/OArQ3oUc1xocLnyXSCdIKJrutGmm2nGFEwzprVszPLOuqgUZ6FX06+6yF8DWqFJ09J/LVPA/3BC7oNIGcejLFPOd5p3HqMx6KV5s1djshKLQ4HIZCsOQRo1qFGDVdQ+hT07upVZqGrpHsWeW2yaXI4Oz08HbwQ7npQYHEors9eJ0e2HkJX8/1FatcRoBceWRZ3wDFN9MunYyF8ySUVEW2w2NAZ2w7cSA/m5yB1fixX2OEDfOdaAqoCHVHLdZIF598aRcQ0pZzcxykZmCL02mnZvdg1XRngLu9cD1UQT/7ZhRlMXMR6X5PKdyhm9CMOWNbpOhMFus5i3ZplcWwNj76Y9/B1eTCBnsYtozcHP3LVffms6BRbgUJVYhsO56sbwLnNHC9ve9EaXcUUy2VtYOiKAgBj2JlVjdXX71E9QO4hxjntttOU7Za6MOdb3mB9eT51glp1yL8bj10DwjbCw8n2J/14az1e/h4L8b+ThL8YUmq5NItrDfXpT0aXS4cRThvTvKZt3bEqQAgnRV6O/qXbJghHx4Rb9m7VDDdiBohgEFb/pCy4UqdD/PtOLqyuJICMwyZCNpc0xaiu6fn2qnC4DPkQgZL88NSH7RInkaEPQbc43aTkfo0Pm5sFT7IGpVzdjihdp7BGnVyIRFX7tcVN8nbtOuuENTG+5UelxrOQo3OtNaaRdhtJ6HOWsx6sCVZBwKZFBrXLbK29VgmdgEyWJ6w6WvVDrolJjS1MOoJcVNsujNyQpDVUluYloC/DWhoYnbA8y7K7obj+elMpmlzLe19xWlMwFmWuxMvR2SZ9ttzdlBSTCZDnRejBYD68pCRAc9MW7LNU2+7IjvoINq0duWUYYVXMmEkumKN8nzl03m0Fd8gObHtZc2iribRHbcpI6I3hDvDycWhafOIxKtTJSlW7iLcEsmGGQNpURAGb0lGJSWD6S1ROfods+QI0uZjJ99xDC0Tj76kFgiYLoU2Nh+VhcXSfaTl3cVbmcUfYoMvpgymweIJ5SPp+JeEJSyZlxvOElhBQxwIC+gVvtIHWyUn3wjLfuc2xW66ZnVjYtaZSPKMvibzxU0R3QrJraScxUZmRN0JOqHQ4fT4EHmPEtvmYNb1Fuy4ruwuGq7Ffh8S2S56UBcby0L3WDYJteb3NmHs2bqMx4ZBnJ0dOVdWXNbb0Fra7YrJd9tdDXYORUcHC0CvjecbcTAPfifuCOUSiarDXTLBuTR0xLNqEee12BBXVTsj5O72qHGC8dqOVb3yxqirz9z2xwaRJI/S7qsXVMjiKksrxIK0ll2JWAbnHncPFCSOeK4qZdjau4OfGNVhkeHhAcOCfrpTQ30y7ulqOk3N7ZdIYGplX/IHXca253QrDX5XnuuiiiIB2q4NSyS39mZgnLfLrP3eEBytxYOMD50BUQpPzo9bzUqqBZk7XzwjC350nYY7SMxVVYzytp8NHu5vvukGNXl22ca3Bc3hbkYBNqTscVAOw2rIKM0zQ9OoKMFLzKMENeFR+5yeS7l55n05vxuscIP7+Xin6G1b2KhmtGx8Qs9d7/bt0E/YYx81xOWsMjFOF8HZB9uVZbbvRotzBRSfY8TpWecs451q7jLGzrg50K+W/IgYWGs9nrlvhzaz6lwROXolEWafTOWsQKzCxrR+Fs67Bif1e5207GJ1WpqJNA7d6Ni5rZ2wXsTZ21GzWESIVlrTkhjQufVdO4HBGhU0u668W7gGLxMinZnsiNvuXN67m2QfU0JlOFm0FnqHz/TQIwdESPzay1mx1EddimuFn6ItC9uqiDxOmNnuz8oRu/B90z+EnCoJ5LzLZ2M7UAU1xxfpgc8CcYEoBywLbHecUVHbxWne6/slm5tB73b6MqhliySnELN1z04Tr7nixxvy2EGneDyaDaql50UtH+3lBrP2sY3Duj/qlVPLD3oXciNuMmqe1P4sJakwwNjj1G9tlGDrEjnmj4A/OILH3eFxuzjLsVHAdhE2nMAjBhYU9RUNrqvcMGCLcDwrOWvqK+ivDulloMrktrRG14oH22ZViwhgRGHlMu+qLA29yxiIY551yx64STm2AmjG7VFZ5TW9CciA9DZszpjc5mBFN0Z9aLCDwzvaEIQehTo9v0PQ1o3jsp6oe7PyvRpmOIJuLw8LPlTwwkNUjLaxq132xnwmUBfTWowJDt5OBX3BnkMxyr+oAFF2f9XtQuFmvatT1KiD01Wk0/qxLolKcqQCrYoOtlGSvSv3kK8vsnfQ6O3AI+ZdJB+yQTw8ElM6M2MnbZccqJCIookbjkNvLktoTqm0VdYSw0w4umjEgNoerSt8B5lzKw97KbwEjo6NfbhNJ9Oo2swNw9bE7RoD+Y+faHK7CLmeyqJX5xgDpVtcdc4UE7kFrd0CpWOOUzTHtKhbeJ1VeQwqCLR3lWYvsYQvYPKJ3fXswFRAMD/dkphVkjUkivlC7t0ll517KSGnpV0oFDfcUbKZUYu9bO3HhK68MaRw6Iper5OlnaE8O6X8Jad2COtIeHBVLbjLCss+RJk8sXfVCmM/6Fe2Z+KrqvdpMOmXXa6Rkw5VrNc2kKNCoP3r54bPjYNrHEVC5iWCmBsUdXex2SePsKmTgZ5UPNV96vG4SgaPWWxH9Qq1qodb5QxBFfUgJUpiH3BKPLvUwSAJHZkJnfTxkU8whIAG/8SOxYKLokhWXBYRqdOeJ8fNXPEidMSNV6Q8aGEpih7WBeFhU2ThWDuS04706hS6e5PKFUZ3DqnV7qd2b6DF4ZoSl924dr4VWOTRt6ycqKUJp2IcGrO9Q7ZCCPe8lVzObRlw2MqEDk50LBYIDRvauBPc17BNPSrc3ZB4JPupPyM86JtENUWwI8RIgV/tUillD5KssEyQZkgm5/m8bXIZzrwDl5gRnI5X0OLgwZGS8THm5FOAGtZV2N/yw9wGZKQd76aJ9Px8L7CpJIcgemApZi+JLPbqdS/glkFtxT1JjiZIXDQeZrKu2GCmVuoRI3hoxqd6N/eaW51hdewxlW5rSKP3y2l1pscuYcOq1uCL3Yb7xqDlLG6pyn3IA4rsxNRPlMpFT2xrekWIZ8zeRDK1pQ8myV3G5kEYV4xGk8c2TH1MqANUmKI7jMJ7iLUGKE521WRPYlWw2OFA+GxJnM603ShlVjAQfGj6kLVHU1FkmxicvSSZZWYvW7/qD3xDBctJbjEpr9ygmUBWOFnIHVh6ux3IU7FEyP1SwBRzzHiha7srGs/QoQnn/IhjKj+OJJ5A7bx9cBRlr8ixU2JLedSERDuUBK07SMejPpsMPm1FDjavEqg8UdljwnZPHhLT7e4lM+116jYcHzkiIa60YtfdZM40JrSzj4aHeWkuokbCl6Vye7CZvsTFYIbKlTaDvENiJxVPA3MX2nFYvLZnbg+FWUIkVCyvVrWkRBqWDegFI1ZPne75wu5Z7TJkhc8udCQi2Umm5uI6aOnBzbeIE4Y5FzkQv1DwAVRgHwIpOziMOCAH0HDWODypRsbLKnkOopEg00fKoGal4QLE++qDmKR6V5krLWK4peFh5gEn1LvOjg3f900A0+Bg7lADVBUlV1RQHQKHglFcMwVozXv2pAsFdyZOzy3vvnwgGVGy+76dgnbWWp0giDzoALE7HQSjDEauJ6LzuKzkTOU6M0UJ2ETuek9z6w5kHILhg3QJo/UOkEB67XWKCLBVLxiCHlV3XliWjFKkqCxzuDfDJc0DXpg8XnOHPW75wfFEJIoaZMOUzlfBDb3SdZV8AEmWxiNTslRKa2rZOwJUMVwrVqVsDJi0RemywioT7C7zc79FvEetuso+TVcWXu4mS7bwPYgHghck9EajML6l+05MmGCCGaYhRPViQ5YDG4lCtkTEo9cxE2Ww5WgGGyPIXOjUo9ObeM2fEwF/KPjpJJ2LMfOvKAZx00Q/UBLXQ4g6+xRbnMd5gYWUDEcft8f9yVURQQg0gtRHPiKGa9h2AzIxV34/DvgobK9b6VrAbkqkOykefQ2nrFbDHqQ3nBnVzo4Qv94S+ko1J8RybF2ft9az+9zl985qTtt9XxRbk+eue7UYkkxRjvXhMMNXo1Rzv0wjRvD4IEr0WZONfjgdjtIp6kNZk9TStR+95wvr9OA0WEDZDL7MhJ/sb0ji3PdrtChZHMQmXCau06OEd9IkXA4lnc8rS8YGlaYsPpxy/jKuROptqW7foBgDX3cVNkP1CTrWonNLKzEHm9FSHqCOJwRHZw4cSYdcIPt8f1Xmx7GM0NwgoKuBr6bfeMLWM9ixh+aK6wiihteslcqLehmW6uqi+GONJPXmrAFBsXO8O8xQEGIVVB4CJ6/J/Xny12qGNFne5px2WglZjbE4B36pdBMfBxZbqZ3jBdfqyj0eOg0FeEWZvhDeacZELXN/jN18wCLVbxuOQmORpgy1CA8jZsC6ZfP5Aolgh3If11rN8onLMOLc7uL9iV1OPdWP+MnKp5GnDlje3Ah312wVIdhBnCrlChlKYMcgqkodnYSZCO1dH9PYToqWq4VaWzRU6q3XPTD/nEQ2kUPq7TDofMWATfN20bArnPF5KBVwDBZ8ltlyMZzMlDFobeBA/eVO8TEMwUcYJlsLo2n6Hy8fX54HQu/HOn/3Pv/tCOBTszzfpv8/e6n/9v7927nr64FK5IWfX2V9/p9V+e3jSxdkQJG3k4q+GJP31/v/ek7xy98dBT6nLf0QlV9fz4Pn4dsx1+Alz39AenUIGPTosuchOLh6P9l+vX4/Q34y+cb15dWi8PlPAFM2vOr4foIIVNt9Qj5hL//8T290DIvDJQAA -->
