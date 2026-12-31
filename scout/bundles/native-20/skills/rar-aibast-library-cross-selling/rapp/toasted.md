---
name: "rar-aibast-library-cross-selling"
description: "Points to \"Cross Selling Opportunities Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Identify and prioritize expansion opportunities to drive revenue growth and strengthen customer relationships."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/cross_selling", "rar_sha256": "3fadb3d75b2db219d06fc4bf047072cb80d8cacb6d8e3c96c4bde19413eb0a0d", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["cross_sell", "upsell", "revenue", "product_affinity", "recommendations"]}
---

Cross Selling Opportunities Agent — Points to "Cross Selling Opportunities Agent" in "AIBAST Agents Library" and doesn't do it itself: Identify and prioritize expansion opportunities to drive revenue growth and strengthen customer relationships.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/cross_selling_opportunities_stack/cross_selling_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `cross_selling_agent.py` and embedded as the fenced Python below (sha256 3fadb3d75b2db219…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `cross_selling_agent.py` first:

```bash
python3 cross_selling_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 cross_selling_agent.py   # or on stdin
python3 cross_selling_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/cross_selling_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/cross_selling_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/cross_selling/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Cross Selling Opportunities Agent — Points to "Cross Selling Opportunities Agent" in "AIBAST Agents Library" and doesn't do it itself: Identify and prioritize expansion opportunities to drive revenue growth and strengthen customer relationships.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/cross_selling_opportunities_stack/cross_selling_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/cross_selling',
    "version": '3.0.1',
    "display_name": 'Cross Selling Opportunities Agent',
    "description": 'Points to "Cross Selling Opportunities Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Identify and prioritize expansion opportunities to drive revenue growth and strengthen customer relationships.',
    "author": 'AIBAST',
    "tags": ['cross_sell', 'upsell', 'revenue', 'product_affinity', 'recommendations'],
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
        "upstream_slug": 'cross-selling',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/cross_selling_opportunities_stack/cross_selling_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'b286385a062133cd',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/general_stacks/cross_selling_opportunities_stack/cross_selling_agent.py'},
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
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class CrossSelling(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CrossSelling'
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
    print(CrossSelling().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/916WbObyLbmX1Hvl3JdfIwYxOCOE9GAEDOSkEBA+YSDeR7EjCrqv9/U3tt2+XTV7SH6qdmOkMhcueb15Uqlf3/xxiFtupfPL4zEMpfry8eXMOqDLmuHrKnB8KnJ6qHfDM3mywvXNX2/uURlmdXJ5ti2TTeMdTZkUb9hkqgevrxsshoQvvF6G+s3auZ3XreCSa8ON2ET9fUvA/jcZAP410dl/HkjhYA0i9dXkrbLmg6wfUSbaGm9ugeqbJqfxAF9wi6bok0XTVE9Rpuka+YhfV3eD11UJ0Ma1Ztg7IemijpAVnpPi/o0a/tPwMpo8aq2jPqXz7/96+NLBr6/fP79JSi9Hgy9WfpuKCAuPfDx+aVdga9q8N5GXdx0FRgKo3jz/vbhacnHzX/8RzF7XdL/+vlLvXl/vrw8/4yx3gCtgO5eP0ThJvBaz8/KbFg/bZhy9tYeqDmMXd1vvKcRQPant5U/ODXt5p/PuQ9vQj4l0fDhy0sDVHg178vLr5umA/K68fn905NL++HXT2UzR92HX3/w6Uc/j4LhyQxo/enr+/s7W0D4gzSLN18vJ557l9VFQdZGgPmf7Hs+b6q/s3t3ydc34g9N+3Hz15yf9vwT6PuWdD7g+9dsgQ/AypdPOUjHD+8yugaE3quD6MOvf8c2SKOgKLN++D/g22dJ3Tb98OHXDbT57W0sjbwQOPDdS79+fI3ov8D82/R3MX+vSQty6P9WiXd7AYdvGnx359+Je43/v0kDyQwq53vE/zcl/BUP6J+b3/7WA//Vgo+b+MvLPipB5XaeX0afN7+/5tZvv4Q/Bn/51x+A9f+SzaUZu+CVw9fKq7M46oevX3/7pX8d/uVfv/0ytk8k8KqvY1f+Fc+/8v6rnJ+c+k714ee1QL5ZF3UzP4Hpvfg2vzftf+v++LSxvDILf4z3nzd/LuHnA22eRnwT+uaCP5VxD3T9kx9/ffkDQFQNrBmD1+lvCPVfYfHmy4huEXzz/yWAPwPECILBC8yV3294/Wo4nzZXAK5BUw9P69/2NYCtGwBEAHaz/k94uwFvTyT+liFf6vLNxP/+RhlnZfSN5s3rYwcA22CMV/4eSJLulW82fNpIA+DcdU+jvC/1t1T8CDAc5POr5WUTFGA5MPmbwOfsN01Tr0+f7z/wDBgbNF349MWXGkyMfpkFmziKQt8LCqAVYBF+i2/d1NGmiTdzmgXpT1ZtAPduffLfACVAoDYgXV9dd/1u5J+C+VyaN/6rQe33pHmOAmYlYBF9fIvOc6PqG7C+60H8ATsQwe4Z+B5sMp82egN8CNIr7prqhy7Zc3MDJoZjAFyRRh2o3Df3Rm3/TCQvDIEDu+hLDZIO1MGrxP5H9PrUa98Mbbpi8+GdCEBxBaD5TdiTXxUNXugN3mYGEazDaPn0VsxvaLF5j/Pm8+YvU3zzocoCUCRNPLzWn/mzKz9v0mFo+88wnGRDOvqfgqaCv6+AvcwHO/s/vFeW/3gXBftl48MVyBn4bQL+H39N927R134AQe7hJ9P+a/9Wq19/Kp43kn+jeOX2qV1/UvutCr4Z+9PUe3J+3iCftp+2zyk1C6Jn9r0/nzeadH06z4jeVHv2LIBhU4FCDLyyXDf+unnrFXv4GwnQI+mi5En8plIPdALJGb1myTNEX+rvSfGe50EK+quo//jMqh/198y1Z9K+ATqosbpuhk0PpuoByA6f20USPXu58ql4H718rsey/PhSe1X0P/dwrdeB8QFY/Wz0QCYCsH068/n2HXifLz/3v7fUG17Bqvm8AZvqx81zk/y4+b7ffdx8a11eu8p6BF3hb8/t9ykSkIKP77Tfm2s/egFN57C2Tz3fOr0nxL9vvX+vhNe2wPJ/B7OheYr+N26AXRfdxwzg1lOhHxb+ENy8SfvjVdHhraH9/eVbAb176UnypgRI0n/0QTMOMMgYIBC8v0UYzH1L6W+5/FNqvtOCAkZ3BCDGYi/0sZDc+Wjoowgdbok4wP14i5NbEg18ahtSgRf4REhFWEATYC6MEBpHsMjfetsQ8HvLia+g/KrsKZ/eojFJIV4Q4+E23lJYjKIeHuC7bUTuCIICeBlgfvinpQUAh3ej3ox4eqztoj7qpqfLfn95t+33F5/AAaWI9xLz9nAwZHkEpuZDakMdETKVAV3MtvbWx7X11GGY5EEn2lLHOzF08/vRuFvSRZC14jwzXekCQ8o9zdSkfMKOjJ1Yrj1db48upLx54PMEP8rxFDPx2YDUKYb7Lu6vByKudpp4wKUttluFJVMtd5ESC2Ixl+9lr62coi9vCrbG+zvNP5rqkcqG/Fi38JFGb+f2Ch/DhglhNoXkfmc7Lm5eRuvsbWedlladkIq5KrJVMoS5koocG3S8UahIN4ys4BHQmMkX85yOLrHU/Cm2D8pi84qx65dbdgiXo8Q5eiF1LgtpWEkLaHAY6TgT4FzXWjTKPGiyZ5IuKjW/ijt/35WzO2gVXdXXx44+Dpgk7Xmfv1mX7HF+bPnr1CqKBR1o585fgu50LW87YpIipspgpz5iVFht0YU+6v29kajTKuhJdjG8sYOoyRLgQ9EzJMp2QgRBAlJdwSp+nfNSOzusfepwGenH7HiwgkVA6j7wxt7da9mFYDRkfGR0pXfuloI4QW2Z1M5aprvFadZdo/uhLPprG/XCHhbn6ZqrS0lUsHqIYi+1Vzj1EWmNZhvfW2TSkJejRUqUrDuacfMaDNsdDoYnPC4Qm6MYG8H4DEmjtVZwRLgcf+Wha2RbqKo0FU5zB049alsVp1B+B49QCEec6rlFPc5tnfIPcVx9l6hu4h3bHotMNO5JdrgJKHZ221YzG34/7objPawbBJZIQsOdsKp5pQgrsc6wY3PCJuZxCv2IaWixLR7wjoIZCn6wd1h2j+qlKhaqgCJXK0yvWnI5MhtDnkgIISGZWtcq5rkqYugjtU+Ca09H9UURrtU2m3zzSLX7DoQNSs3IlIzrwmDQ4I5SP/cpPkRBOjrNg3VLuCgU6DHzZy2Sco/YHuyLfJC8a3HcFTfzvlhDcuy3ojGU/MPOuJi3iYM+tKYy71TmLD2iRcqmOdpv15WasHrZRZNdBbBYEcSonuAsOFfCTRjarcmwuybgI0Fh+ltjsGL2yFOZTHnKgotQ52bbT/CRPgiQ1XKMYzaXAixJ0hVSDOTAiQsndYtRrHrJKWF61gquXrg8OYSsPxXsZeuh53q+Ruht3Yn+tqf1mSGhdu32B0fatvuevzl3Ke81Sl0cueYbq5SFdeUo55aKzIWL29JI+9RSrssy3qbeKJQHKrODlbEzKOqtUiCINaIjXnAuVK/ITsYKS06dKGmuCqpdCVlPu+Z60qylja5zOFd0Q1Kn+IAsJfA4691vi6/gKsLspXuGN2d9SCXWXGc3sSTzdOZ5jylNUWGO8knp7mFXQ6Ve6IPujq2Q62sC0ne86Hfkoi+3KmOUPcebujQVEQqqnx8SHnq0NTdUYLeollvi89AOmHASWh1CfCvdV5o24kdhW+UsAgn2MjnK4rrS0CITf/GjS6h5O/KynFFN8f26bFynD4P7yujqBQ0sehziWlgiTQuPnAzPxoT1XtqK6QNG/exOHrs5YrnbfavBjJWihiunsMIdOzHgFvR+1EJozQ5nx8OKKnF9/3q2FhZby0bZ2/tjc+6Fgx614ti6xPl+MN2lPwjaDWy9uz160bMm5u+6lRBMQTRDfHaps6cabllnuIUrN1xsVaKecSxgy2taHdb5WJ56xJ0cGq3m0k7ISY2rvY4k7jp78PKoorKBclQJZeoAmeeW5Pm1y0LVeyQ1jUCnJYTp8szhmJccz3SVIGoL+Y6CLaBIHRTrcd488ik8qZ3ZwreemTOUQ7K7GGAdXsmZel0VfFeD2pcceaoD3rzpYmmSdbHfWoynwgxZJunMW0q8i6cyXtOMP5CHXKYNotMVBGJtDewx3sI9SOykKEqVyQ0+COI4enycxZoyYNhizPE9W1MhlXtY6s4GkdwrF6EwJmyqeR6Oh2uuceHAHXIltxzDrB3awaMzbxpkdBbPZxnxq77JrpnIRI9yZOWhLfA9KIjc2QHMvtua/VAQW7rE2DEvYZ4WOodD/P1MH0p+ughuT+O9QHl2It9TT9JvQ3Yqtojbngv7mNU3WSJzwruEE4QatW3BY7GPAEzuszTbVbh2Seq9fk1YnCbXFAXxJWt9l8p3WVAkR3C9nPHb9XJii1sQ2q1dNZkQEHqfPHqnd3ki9TI1rDuapmKQl46fLR0nqg9m8FOv4vkjzfm7aCBWJWyDEpJa1zWUZB9BazedODGctzoKlXyFzBAEmfUDg3cZtJdlCopONRUZFSn6rSIa58PR6+CkiiidJLaryxLO/oaNJ+ikjIuUZvItc9N0ru7Y2KB14w3BpbR06hw87jI/cwijcZhBKbyyJJWZ3+PtqN1YP6lSwWIVrnDz9rB3Z6HUGDazDSnZrqfVuBzruTrZiEZGF+/S8Pk+d08iGZ86VaKuB31Rza2xyHcXnyWjUzJyvxewfJEPmoF3g3OO0FkJrndXN/XgjFwsUpl1tl0NSXvsUA3db6+zf5Rvu7uwSKYP0MCafHBw3aNTVZUc3E2swzCLtpC6qnNLPrtChqXqI1Umgj3k2y0H7VFrXA5RozYF78TbTKHVJrek5Mo95KojIpChmeZKXW8BoLaa3iiNCAcBwIizQtQ8XU6kwcu0kMjwuaOOtnX1qE4wEvPhBlfJZ1L51OWVmXmlI4iT55JeVPu6chC9XUBK5RUPpV2SJ2aVJhpa3mn/cCFaJxUYLrspCuJrviT7zaqUM9jKc8GAHZjHJ5V6REP3mElsl8EJUqoLT7XNQLmp++Bzs1adm8kWiDXMB4RFGdXBem7LOJMj3CwEZfY7vOguWo2hkmXKfQL3x5yjSMnEpZhiPH7LB2zSlltoebBdpMgei5p70TrPzdrnAydaFoumR6NIzDNMnpvLvW62pHHtnH4IHvVoB+fjg2kl9ga6h0FgFJrI1VTKw+bCDMzK4m6bV/uA0TvvaKILVp9vck5wgl5WRNaUWCG3TJSvisurZok4FWLC7ZFzxaLQnWsnKlMmL7JgXehC8VWAJ8eddkR6f3u8JY2Y9pB5126FbR+Dppl2pReEvK1Y3Cxv+/bCXdhyPTRGZSEKkjcnS+XKox/u7csKlwSfXn2qRCjRvxwwp6MHuMLXc10kocLKRArdol2W4pasU6JHp0Lo7a0R7PCKOe6vSoJmlHWYWY+43nSYSMoSnCcCnOE6Kafdor8ZwyE93GBEjd2UcqWjdQ23gPcNz8JzyA7d9SIgJZPcidLcuzHntthuZJB0IiLmYoKDhk34AT5qdvhwD1GrZcJhH3GdqZwbWVNawRnHCCRuta+ZG2jKNbTWTaWoFbuafH0h9khE+7cD06HScjoTRQ/BMxPn50K6nO4H329xUtrpczcizryVziFyR9GADI4XZG/G9cM0L6pgcXAusFMmpCxrb6GzlJ6LtHfcEynosZALjRYGnLQk2F41l5PScKD3Rk8XtPMUB4d0bKU5HbRvnO/t24HYM7GonSI0DdIyQBJQb0Yc0nfITXQCs/EdSe162kbDzEEwDLRiVpA+Wqsvpro9ObxH+70DUZknSlvmVOiiQOccBhD20ebeza/crtSwZiuGXMrYsLUtYP5mKwFySa/0AAl8ZqLCxFb1EWabMSfSWcwXwggfWzRgkWg5IIHrCGNv9A8SujPKlaX0k+trtzBvFkTDcTE/QUTmcdr1mMCw/bgTfnVxKLzLj3vgt8MpXPcGly1DIhzzehX1fD7jdET2c3P14pV7wKyJu1EKwsLtJA7k5lFAijTunVOjSpqF+JFOOjIGVw126G7dumpoIKqld5F0DhLtczTcmX3CTmxju/F1OgpBsqytnNJn6t5PB6is/AyZlGifThrJtQzFGDY8hOCBblaxJO0OC6TA3aEIcpXoSy6qEmJzfQ7z2W1+wPdjHtYZQSG1bZ+MXg4mI7rlZ2oyoPrgrSI0xdCMxsJ5vYyaVDZ80yfBaYJPgh1OLhWgDMuG4NhUEZUEc5Rkkpnh6wWUujic8d6thqurY5dZZ1tOQg+U6NbeXgPHkWggPZxqiOAenVLcEwn/NsqOr88mb+zEUHTQC2KeoYe1W7doNaUthc37/NEjszpwXLQEj/l25AZFdwbNQUyBKLodLrt6v6yXwyMMb+vY50SYdgVh+FWh1GNgXIkTOBkqdoyArioKSXCKvV3C1kdlJryP0DVwuMsYDENJx/OcRSuujbdg4vk8PmJSOD08yyaO7nXmBj1E6X71sx2kEjsTNPbbrBK2oPtq3UVcZvd0362F5B7M7jip+KJyEERBh6DSfTm/hL0ne8eq73Vcy8pT3TOtOVP+bXaOkLAPUOAHut+p8plmBbWsjeMQEHIUlwEVxWpfRTBJJ1CVPQTsYLOwPRL6HXNq9z7PtacvoA9KTXM/sH3K7joRup6ZATUdW+hbjTZ3e2KKd2aPoFGCxbYzAvBBwzrQQN99N7ButkrdbMlZRGJm2VpH0bvEjEgJ+22XnxjdGHCdxOsKymMcLysXUpUI2T5Uf0cDAI/u5NSIHeMhIdLpnmhsVdfqCuRa4yvSgfpvMf64HO16TO0GCcZI4yh1n5shchSPQj4I7IGBoIHal9vIKk4HnOK5TJS7+4NFVr5+eIe4m6GK9SC8XawCJUWa8SmqVadqx/YBTXqFiGkIXVp4yMbaxKRbjnWHefS3D2PPdhCZVPGl53t9lR0pPRLGhWfh0rGQioxosuGT24kbh1soOejOusImqbD9Qjc2RjO2XSz+3l/5id+FJD6u5/nSEmKXJ8zjVp0AYJjofX6I94Tmrn7IXzxG648UkZPBHJ9hWWHL5ta5ikEvl8Fu80kDKcJLqgYPVmE7dFnuKdoeE20vXKNdEQ/3ObXQMbqlBNd3+bZLr3uYE0/NeDrGUspauy1Tj4YxSjYFPNTq8gzPWXYCJ7/aOao5bfr2/dSeBj2tI2TkWn8PEl0p5qqGEAsT7DmBLsQZnKxj52x67jRRLDrQ+9ofFHV04nJ1dqsM6Wb+7DZdTiTsi8qZ6WEXyC5KWWFZ0wnJVVI0lIKxbyQsVC2tnSb6jrs3pD5O7qpua08rfWwMifJxyYbEtht8d8mgE0M8kDtbrdJDjM/jvsAGuglQivblO2vsZgG7n2+YSat8Pw5XSa+WtZzn7Qj2FI5IEpnMbyoPY/n+wBqPm36jDqTboxJxJdzpGnjV5WGpl54u6uwgUiPoZBvMvEbGopBTUIwwW0F1p1tlSkhpGTNZKbrXHSbi4c1zHrFyv6X0lmyyXIB3W1ShYDhvwdmk6s8EflKehzL9vtdVfkXP+kRQp52NdfG2PnfEmGJhPuy4dbrNUnSYUQotd6cRnJ+C2469EwG5w0bXwu4VHBxmcYEU1+tAzODM3hE8CGB3qI3x0bC5zTSpUd/UxHCVxKPi23zKVCaFvJboHpqU4LByqMbocQVn0ltFxzfuAqv5XqXqCzobQpWabrps/Ut1yv0KinjZE4MoMZazdumHPcup+6gPtbMeVBmd9IRwreNESxprBF1jmFXY4fHomN7IyzChkw6SdhE4IVqdPKCTw0K5eN7my3rX8P7E0KZoTXl9HB9k6kHUA5r8B9movkXIwHQYoFh2qMT5mjin3aRO2DUslcmdGDIpGwxsy2S+EzR2W2zj0O7pSJK6+7ZQA3eqTwfxgUErJzdws6PuDz10u7C76vgpzHxkHTB1JXv4CtqGSIZ3vcqB04a47EkIkjhhdAZxC48IV0KBnE+E3Z0QpkasxcLrwSFEzuGI2oRzvS/RM2OcLONUyHR19BsqwsKzTlaQGa1VfCfY4Tzck6Y5ieD0ncuq7Nb2dBAj/WBAhuXChWarSD2g2PmOwzg0xJPkeQARuiEvIO+IAiQK+kB9bGN5WpqAzkicOtBD7CzgdAl6FtWCfQMc2dE8nU77dEyXNB5Bezfv10wbYfhsBX521tOqznD7IWFUHdJXYu1VRyWFopi6iztZOMXQENxkonBNGIb55z9fPr48r0TeLzb++t7n+dP2/7Nf2N9+DP92H/l6oxF54edXWZ//Rv6/Pr50QQakv10P9OWYfPuB/afLgX+8rv/Hj8uBfu2HqPr6eh+6DN9ucQYvef7nnD9ZC0jH9v3L+63xy6uaIdjov3pxnNXZsL5OPi8Gojp8uzF+avZ+2/X0zaftJ+Tlj/8EA+7vnfokAAA= -->
