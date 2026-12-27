---
name: "rar-cat-agent-skills-semantic-pdf-image-extractor"
description: "Extract meaningful photos, diagrams, charts, maps, screenshots, and other visual evidence from PDFs with context, provenance, quality checks, and duplicate detection."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/semantic_pdf_image_extractor", "rar_sha256": "1ac123c0eabe36f330224b9de62efd443d4301683b66c0abf5fb62db01cdaea5", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Bas", "tags": ["pdf", "images", "document_processing", "computer_vision", "knowledge_retrieval"]}
---

Semantic PDF Image Extractor — Extract meaningful photos, diagrams, charts, maps, screenshots, and other visual evidence from PDFs with context, provenance, quality checks, and duplicate detection.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/semantic-pdf-image-extractor/
  Upstream author: Bas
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
      "description": "The input to convert \u2014 path, URL or payload.",
      "type": "string"
    },
    "target_format": {
      "description": "Optional. The desired output format.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `semantic_pdf_image_extractor_agent.py` and embedded as the fenced Python below (sha256 1ac123c0eabe36f3…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `semantic_pdf_image_extractor_agent.py` first:

```bash
python3 semantic_pdf_image_extractor_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 semantic_pdf_image_extractor_agent.py   # or on stdin
python3 semantic_pdf_image_extractor_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/semantic_pdf_image_extractor_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/semantic_pdf_image_extractor_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/semantic_pdf_image_extractor/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Semantic PDF Image Extractor — Extract meaningful photos, diagrams, charts, maps, screenshots, and other visual evidence from PDFs with context, provenance, quality checks, and duplicate detection.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/semantic-pdf-image-extractor/
  Upstream author: Bas
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/semantic_pdf_image_extractor',
    "version": '3.0.1',
    "display_name": 'Semantic PDF Image Extractor',
    "description": 'Extract meaningful photos, diagrams, charts, maps, screenshots, and other visual evidence from PDFs with context, provenance, quality checks, and duplicate detection.',
    "author": 'Bas',
    "tags": ['pdf', 'images', 'document_processing', 'computer_vision', 'knowledge_retrieval'],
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
        "upstream_slug": 'semantic-pdf-image-extractor',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/semantic-pdf-image-extractor/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'ba1c21beaaeb8412',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio'],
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
_SPEC = {'archetype': 'convert', 'checks': ['Record counts reconcile between input and output.', 'Every unmapped field is listed with its disposition.', 'A round-trip on the sample is lossless, or the loss is documented and intended.', 'The conversion is rerunnable and produces identical output.'], 'confidence': 1.0, 'deliverable': 'Converted output plus a mapping table, an unmapped-field list, and a reconciliation showing nothing was lost silently.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The input to convert — path, URL or payload.', 'target_format': 'Optional. The desired output format.'}, 'refined_by': 'rules', 'signals': ['word:extract'], 'steps': ['Characterise the input completely before writing any mapping: schema, encoding, size, and every optional field actually present.', 'Define the target contract with the same rigour, including what the consumer requires versus merely accepts.', 'Map field by field, and write down the fields with no counterpart — silent drops are how conversions lose data.', 'Decide the policy for the unmappable: fail, default, or carry through as an extension. Never drop by accident.', 'Convert a representative sample first and diff it against the input on the fields that matter.', 'Run the whole set, then reconcile counts and checksums between input and output.'], 'subject_label': 'input to convert', 'verb': 'Convert'}


class SemanticPdfImageExtractor(BasicAgent):
    """Convert agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SemanticPdfImageExtractor'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The input to convert — path, URL or payload.', 'type': 'string'}, 'target_format': {'description': 'Optional. The desired output format.', 'type': 'string'}},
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
    print(SemanticPdfImageExtractor().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/9V6Z4/jxrrmX9H2F48vx8Oc5sLAkgqkxCCSohjkORgw5yBmyvB/31J3z3h8j8+5d4H9smqgxVD1vPmplyz9/uKNQ9p0L59feK9/+fgSRn3QZe2QNTW4tl+GzguGTRV5dVYn8Vhu2rQZmv7jJsy8pPMqcBSkXjeA78prwX8wPYrqHowCJ14dbpohjbrNlPWjV26iKQujOog2cddUG2136DdzNqSboKmHaBk+btqumaLaA0M+bu5gRjasQEAUFO9o4diWWeAN0SaMhih46vkJqB0tXtWWUf/y+bd/fHzJwPHL599fgtLrwaWXS1R59ZAFWhgfKy+J3s0CZn98Kb06AUPaFbihBudt1MVNV4FLYRRv3s8+9FEZf9z8x38Us9cl/c+fv9Sb98+Xl+efMdYbYOdmaLx+iMJN4LWenz21/7Thytlb+00XDWNX9xtv0w8dcOant5l/IjXt5tfnvQ9vQj4l0fDhy0sDVPCeZn55+XnTdEBeNz6PPz1R2g8/fyqbOeo+/PwnTj/6OfDMEwxo/enr+/k7LBj459As3ny9aPvtu6wuCrI2AuA/2Pf8vKn+Dvfukq9vgz807cfN3yM/7fkV6PuWUj7A/XtY4AMw8+VT3mT1h3cZ37Pgw8//CvY1K8qsH/5HuL+9AaeRFwJvvbvk54+v4fvHBnq37TvmvxbbgoT5v7EEDP8m7ruj/hX2a2T/C3SZ1VH/PZZ/C/d3E6BfN7/9S9v+3YSPm/jLyy4qswnknV9Gnze/v6bIbz+Ff1786R9/AOj/FubSjF3wivAVFGAWR/3w9etvP/Wvl3/6x28/jS3I4sirvo5d+XeYf+fXVzl/8eD7qA9/nQvkX+uibuZ6872GNr837f/q/vi0sQCzhH9e7z9vfqzE5wfaPI34JvTNBT9UYw90/cGPP7/8AWinBtaMr5z0I+s8aW7zyjub78Sz+TJiCEps/v8g2KezOUEw9gJn7nebvWoa7qeNCfjuFbYeNm+ryBMLcANgwqz/gQI34OxJjt+i/aUuM7/zuvU/30bGWRl9G/PmwbEDHGpwxiu+BwLeveJmw6fNcQDIXZeBXPO+1N/SCui+AbnZP2NcNkEBpg/Nd4HPu980Tb0+fZ7/6QeQP0HThU/rv9TgxugDB2ziKAp9LyiAVgAi/BawuqmjTRNv5jQL0r9YtQHo3frE3wAlsgF8zW+uU0GEQHDfQvJ9ePZcEoAW4RgAbUEIo08bO/WGDWCBfuNHgNefY4AXfnqFAjkCfAxU/O7hPvXaN2Warvim4KulwBXDjwF4v5dE9TN9gbhXVZ7aA1Av9AbgyhnEoA6j5S2w39V8DxXQtQKBeAvSX6P9burmx/T/zy/1q4og6YHPX7OhLJ/M8YNvNkPUVf1r0oGaLvpN2lTRe/6ARHgliU9vdf5GJN91+bzZcuaGe8W+FFlZ9psPVRZ0Td/Ew2tVXv8alM+bdBja/jMMfx/2KQFlMfqfsgYG2f7Lq6K/9K9g8Lev9wL+pQ3jX7JnAf8SfStg+C9S3hzyeQN6qL9cf0/Jzxv0E/IJed6Ss+C1PN8/nzfjM1hZnIGgfPjh+D1irxGJwo+bOgK3ngnzzM4+jcJXBjSiP0MKdGgqwE1PT68bf928NXI9/G3IVy9Juih5Dv76am7/qV1BIkdv2MDpX+rvYX+vCUA9dRI9Waf5oVafIXsG8S1GILZ13QybHtyqByA7fC4TSfTsy8qnuX308rkey/LjS+1V0X/Tj7UeID3APF3/7OBAfQDGHbLo9ew7+z5P/tqpvlYOKPmw+fwsIMBzYKX8uPm+6AE+fW9DXtvFegQd3m/PBfcpEgwFX9/Hfm+D/egFdJPD2j6Vfuvanjz/vv7+sxLPwsnqdnzV5FsZvkey9QbAO1dDfjZxrbeWjRc+Vfkn9AGs6dHw9dljeX8j4/x64JVvZQruZU+ubMbhKfZt0t/AAtwuuo/PsU+7/3Tkn/Y1b0b98eqP4a0H/v3lGz+8ByN/WxHAcFCIv/QBkAuD3AYCwflbVoF7//ufK+o94l9BKX19LaWv0Q9Bf04GbIaRFJiNegGK4QESeX6EUzGOIxhG+GwYUVgUhwSBhwSOoBSD+xQVIJ4fk7FPYaGPoEHoRR4J8N4S82vQVFX2VAgLCZKhWSxE4yigfIZBkBChfRwJUSpgERzzvRDzo+DPqQWovHcr36x6urDtoj7qpqcPf395N/b3F58iwEiR6I/c22cLQ5ZHu7S/yiL7oOImENnjJTOlMKN0XaagEAsHmvG4/jG6jH1bFEO4HobCC103G+1lvan4iReroyYI0UmK7hUJZbf+FvFKkm0xZShY3EJja6FKHZ+WHQxpU8zsw6A+YXGGSKJK3RsxtXw/MIQF6RIfK8VVGK0DNxqnouuHFVSqj5hk4Yt9yJ20BwIf1B4h7Irfw2YjQozM2ES+q6pbhjxKfjiXo7U3NONwkMbT1SiOznUVTI5CcPM+LPtFlG77Vj6wQyDZe6m8FYdlh2jLISJRrohoxSASPDQzriw1/koLDomfHWgqYDm/wMLOvJ8Qf/GzlJnwgtgiGH87DG2uRTGHqYGTqQwLMfgKWeZxHLKTVBqHk11wZo8GZBeYcGpfo4ytBUema0h3t/4gN4raiyjdueU4cC2sBrehUtTTaek0iYQW2+3iTLb34yP1ZieJ09Dul2ZClf6ISwfFrBU/uoBK7PPEsqXO7rDzTraVJdOXYQ+6htsS5gLeQ2GcdpLLRMwtYh0lDzsQN2FZ77J6GeHZv1+hQ1co2cOImSBJzkR6kyaC2rGeda7PZko/UivWjl0MnGT59I5N06QNMlxpt/RJX6I9Ex0om9+7DTfjRJidYVIk8pO5dXZ020uG8iBDMoiX03LA40IvJBYpWvswLTy050wIvo6YJ1ErtN8teZuvbsz0pvtYPc9xlLSwjhlj7j2Xprf71c0eB+eODVEVT6eJ6aZBnK+P8XwMJaLnHvtzaMTaWRJM2OTEY8MqQQ0pMEtMI0uXDLUlpoeKQsfQtrZMd5kbeBLwCY1hvXmcjG3sVI+jjZnucM0Vq7j5zhg+0gO7BgfC5U6KBpt6ql/0RRB0qbpI5hxeyHG4lCXw5JCX+kXqxBOyIIPH6FFe+M2JswN1sW71QN0NQT5a2noU/Aag7S08T9vrrT4IdyExJF06GC5l6rJ2hqeqIkYcJxc20gZh0nBsZhyYv825vNN56WRzeDsXvs9NoL/Wb7U02GYHGfohut39YxkuZH+9jWQTOc4tq49GqqeFfeOIvVGsc3RxH2phZUXtZGJ5MsguEQSkUVtWv3G8jx9k7xhVqXzd18QOrHMlJWAludwaA2ZH/7hFtqzCNC1Kg6CPvRMt1wtYKOCt0BuIlfCrdT2WJ5VK2POwYGymJGcT0v2TnnrHCmary+pDe2dUdapJKaW+yCbz0O86lJwW6uDCVx5U1Iy5dzwL92zea4ixRU7FLHuGtUy2L1iVeq0fAuqp7BzsDgKWI/NU9H2XrkF+1/ftrmqW4ugjbOJUhVa2Ijo2JI7sRDHY1w+opFAM1fdydhkwHmXYU44aCcPvejgfr15cIcoxuVv0vIi2tJrCesaoK0UGRxHU2Jomg7Afz5d4uBxlJu765JHm6y1QLpjEIJgQVbVhmrsdBFGEL7RZZ9C2Tqd5NhYJzrGyKpzLCpjSyfZp6A0+voQqRCunKYllWBYzQYVYdD3UDVyOxyJfC3XpzoIcQgU5uTuikTrm9NgmjKTTqoUE5kMuzdy4rBGdmddULDS3RhJJ5W6Xskd5wenPZeyoamqre6UMOtay8mNPh3YUNnvN31fjIThIWN+KQaqQj+l+kFJ22RGqc3GF8ohefJjvoGPzeFj3/r5Hg465gmXHN3J85q9hK0mipmhWFZwZODWhB2WcCRtvEKY7rwqOLVXAa7N3qkEauxCy2ifSPjgXcZaTqKHWsDbXOKV0Z1tOHCkjRpHau3kg/XjXeIku5/dbtuxdhN0O0owfRZuC5luSRsmMX9yFkxX+OO+pRKFiszkVNd67bQIfZktXF19wIdvM6TZo8YpHO3spyUCOcMRZLK+wXIhtH7MPB5D1gGxhMqr2dvKv9eF2nvdF1s97X4pruA2uaq3N11nfpkQ8pTWRPqqB5qOTthsGpwhcO3swaZyKWnS7dcRdD2vZNWBSfnChOKRnJNni/ohKEnMx771yGhdl5T1qyCXnFFB5kofHUV8oaatGe8KWBOYxy/faLBIGJreON9yZHlKdqqRUqCzmc0q6i6PHey4Sknoy1z20nTvPXSu325OxczoXKai/ANoVnsbZCr+EXaPvd4E46OY+7TGRU+mEUEAMJkU7dcJtxFq6WYy7bDN1TRBT6V282p5gbCJXKJi1/m5IVcM1iXSQs1DwjrInQeMh5m+xhD6uzGNr860vOkxvOVRCFJVq83ZBPaTaa0SbE8tuPl9JRzvUJqunVkZf93bnFaIJ6OAeO6gWMwW974vHtrtpYhw+OlVVFlfDVml7DrO8iBQpcjOmnw2HWUPbFAtT80NbkfGtW5ulHGY7q9hZbnsX0HhFV/Iw4GPlNWzqCjfLc9MgEm3yyg4y4Y1d7e418MBMIqKSFMGj7BoPnY+nxglv28xHDiaenTTxuqB8mcYJKx2iXlfukNn3RdROtXRW+vV2hyp/28AG1eZWltqh0vjCOScSNEgAA6HZckeatYSx9KhvVZ2PqokgY8vg1qa65TXmcO21qpo1Dwp/aLNAyjGH7YSH55/WhJrOgLxP5RwYCye2KmikQv9+sMXRXQVVV9ZJv6SY28/WxbhxUG2deNvbCkehQCOHxNjQmVJ8lFEY+NPJ+ofOH6JsRLxoyEcu3Z4qTL9zedcIhKU063XyZF0Qtl6/OopnZZjxKBLQnO7lq7sai+vw86peZGWQL852yZx12R8ezTVXa/7hGjlytS7zXDZWhDhHk8HwLjyVyY3hHw4j63qkq6r5yLVstXoe7zgiMoZbTS1ceqwpQwBV0fNZmN0eW0/3LQUTfb8SC7lT0dPe6xcqW2Nu4Too4Scvl/pj06OXE5FZfH+RjK6T7ue0742qOe+3pq2GA7LjQcCUdOxDWi7sluzl895VDKi839nMreYiiR4YNrSqZbjctbWvvWyQTMGnhBudz+TC3wY3uXGofLGNwd7iJ0Hjp/EekVk0UGwrgfWYF/By9K5maq7Mdpw7v5GMI3y/oUfvwZuu5WFWt9YmLw9zu9LFpXbi2RWbGtNbb8YT+2btkItybpUD1D0mmaVM3FTJRlQGZ4Ayuml1o5OONJlja5hhupWaJIHeaJlPwiN0G3Vp4SQ0ErHUy1u+1CoHUW3fxy/bsSHszpJmtKbp+c5GSYZn0rZSe/Qwopnj8hNvL5HrWJwsNz2TMuF51+DyXi+LVivsIRXG/WkrxVCMXcPGTOcrHagHOnXvox4ddc081klihfC8q1PUmz3BlzxKVIkx5MQFSps+SQh8pjMFO1XX2bXVC6Fx7cU/IHk+xjzHRHuPLraHtItENM6YRztTc4azbm5Xcnlm6WrFmSUXs5NstVuYqOrLMEBHvm6Ncnvgb9tadi6AuhSk4UW/VVK3ZQ63tdAZa4tXO+8q+UfHPF8q/gytOTeczUSaOdihPadQRcm4yGde4rZtOU6ZDa3hJcm9nePId8ZtxspM8louDMIP0J2wNlPZe90j8BMuux9aVhnGY0Lfsi1jSDz/0OZtGpZI1nFG6uyt5FDsfJ3sJPUg81v7DCscXh96LDe85gqabddCNPLQ3C6NJgece9VtjPTl+52h8p0TWqGloH5yb+8E3ezt3kcitXWist/poJXbl2u+Xg/4gQEPNiebsjEHDw+n5epH92vLoFRtWrbqXUgUc+CAeoj+I2ItdoweGq1dbpNbDSGMkjuR5LJwQaJmojSQgl5nXdh7AmsGxWeJmMj20oVhlCicevewelUNVjjqK+i/DvW1PGd9UF5RNVUi+2xUrmqeImdE6C1zHygM350JtU2hViFrV1sXeEf3IoWv7e44H7UBmtXkLGTaCFQxWRr3qrqODcE7EZF6Qo4lIhBmeD+hRF5T9JY+D9lYBzAUIscBljwohAz6MLHT1vaiK36MM/Vc7nAFBkvATq+nDj1U4Wnh6cqJqUO71ZBI9iEruNYuJ0UqeF7hZibQz57oMjF60jVaWVrtrMrYoiyhKPekdY28UxxNqAimgIW54I+xF5u1ajPNwranjE2QtodFWECc+THIo1gkE72WXJ9mIaHBBOxc8Ti3T7ozkPma114cDmm4GshaygpeLMg5vZ9tg0XnxVVGdzrg6APxeadDzKHBNBmJG0oKbRjNWUyY9wu66t78OOpG7CdEHEOtwNBnmixPibR0QyDkvL0zfWE479TOefSTTECq14eWXO/WSb1htALqbZzvE3NctcQhvMdAExf40DGmtaRxtsvBk+lyOJ/Tg0wzJhI8OjRj2kAPdpxw8mp6VheDNa01tMypuBWUXhnaApoXvT/cuoxTJ4EZbLFP95DcXayzHwXumQvuKOPCJ9pPDRmnXLjuwSLl6MbOFVH9gqbdPk2nQ6c2vnbzt+LCV8qw2+U6qZ3KXEcw8bZbHHsiUR08KXXFcsThvoFdpFNCBLMr2mLC1baJjETChPQl+yZC/VCe17y7MkwOiEbcSszYOFuxCKY80GxK7eruwY+ooM/pY8owleEMn1599viwQmhnCldyIvobjFtLwQQi30w3N5g5jowf0SCKJsS6pj2iswU5gqqgvBNG0m5/HkCzJTTUcG7UYOIZieGyHZzcaYwSvQYz91miHRdIPN8LfD/cdvIiFtXVRc8saLpFU/KHbR0decLAAixTcoNVKZTy5ahtaV0LeCi0VEzIDguMQbF4nUYXwuOdd1/ZRyiAR+FVvmojTiDLkYr8vXiZbn7m0TF8Y4loqRHSQUUc1+YACPQbI2hp0D6F+qqTN+Ph2PeRDoJcavNFylt7HJhduzCKoyMqhWvk/cZQpDbpXKHi9iUkywNGjsEVcu+8tbfvbqXvDLvR0am3huW+b2QJxkoHv7uPDCcY58wpu8yJb5d4qtKtHLqsmu8Vaoq340HRiP0VykhmDYy0bUhkKg41ZM4LeP6Sbw07v5Y1VLvjFECyekcQpcIw1gSP5pzSRY2vnqmlMqE7PUrjUrBYcYa5Az1nybRctkJRp2dsJBTI21aionmEqJYGXW2jtYATrWJd7XjH6uA+BVmjPYZmpAe532PKlK45jradLlbFBfQxHT5guAuqqFJGWjrjgq06Hbw7LOZY7Lt9r7XL41AybIqm9XXX1qebkKYgdWBJvtxalLgwkTHHgTF4F3kE5GhYttQqdncjtybrO2IsT6JqkrtI9xUCubF1cmq9upO2MGhQFcrTrKju9AOO3G3rQNwqRoH0RmuReSy3VW4u4+0W+lSmEkqN7tyE5aAJRzgFPCPc4PJeXfiYdeQZItirYeYwcvctPQQku1Spbx/Zg1jqe9IVWL6yCpuSGpSKNcaH54AqJHt6jOnKJuSlK9xhG8S+n0GlNp1OjAu4gY3l3UrhTAAruaeskbiYMhuZzLS9xKKR1ePODXGd3CsxYpumKBi3kTeqe9qBptsyfGYHezw2yVLTE7DEF0NEn9bD6KSDi0srfTIfGpNcljRnJjVpzqME2a1iBlcTLLLIkiPp8cR7TqXoguHCpH6iJLJs3d6KY5HtOUFHTji/YueF9hPyhiY2QcxnHEIcboexp2TsbBMe+ERkD+eyER/i9bZcYv5+1zptZ57Hu5jaMKMyaOiFKjpkrC7Ch1gP+Uu3P5F36AIIdRWpfOKyJHe5M30UQO6dBALizV1IigI8IFPTUOwePcaAo2g1bsVdiEN671IeyWQPeQjbkNbOhIImMVv1+A4ihpbRbqfUyU6wmvhO7hLUEY4lx3iYCgvjd2SkiTtBcrVi0ZG5O29xc/HvjAnJXrcv9hygFMbugtOQKFkk3f1my59Z3KAZ0AN1DYqLVndcxP160cqAj5ALkroWeyOjcg/pq3hDxdTAszQAK1UPVWckc0QVUumHy3E925pRLMThOZvDss6I+w5JKCxSVLq36LugQ3wk2Dvk3lRkOvK+OSBCSuJqwHQxDUXQ1jSgmrNuM3QjPNg7KZTtYQEC5yYyiaC340/X82E3BXpXUYVJkzA7Xq4dawLR3K+/vnx8ee7dvO/A/Lv38W+v8T+16/Nt+P+zl/Jv78+/7bm+br5EXvj5Vdbn/5k6//j40gXZU5nXHYe+HJP3V/T/db/hl3+3dfecuvZDVH193xT/tjs1eMnzB0QvYM7L80dEYNbrT6KaYKwA9vNXKUHU988NlY8vQVO14xB1X6fsucUHrjx/a1BGIdC9i4YuiyavfKr8vgcINMU/IZ/Qlz/+D5Zp3NB0JQAA -->
