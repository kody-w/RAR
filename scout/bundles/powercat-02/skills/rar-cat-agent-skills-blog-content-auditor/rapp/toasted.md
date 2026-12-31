---
name: "rar-cat-agent-skills-blog-content-auditor"
description: "Points to \"Blog Content Auditor\" in \"CAT Agent Skills\" and doesn't do it itself: Audit blog posts or a blog library for clarity, structure, evidence, audience fit, and improvement priority."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/blog_content_auditor", "rar_sha256": "437cef0da566fae66d8e388238a9d9ee94f284b60b4fec56d6ad388e3cd61cb4", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.1.4", "author": "Simon Owen", "tags": ["blog", "content", "audit", "writing", "seo", "productivity"]}
---

Blog Content Auditor — Points to "Blog Content Auditor" in "CAT Agent Skills" and doesn't do it itself: Audit blog posts or a blog library for clarity, structure, evidence, audience fit, and improvement priority.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/blog-content-auditor/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `blog_content_auditor_agent.py` and embedded as the fenced Python below (sha256 437cef0da566fae6…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `blog_content_auditor_agent.py` first:

```bash
python3 blog_content_auditor_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 blog_content_auditor_agent.py   # or on stdin
python3 blog_content_auditor_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/blog_content_auditor_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/blog_content_auditor_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/blog_content_auditor/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Blog Content Auditor — Points to "Blog Content Auditor" in "CAT Agent Skills" and doesn't do it itself: Audit blog posts or a blog library for clarity, structure, evidence, audience fit, and improvement priority.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/blog-content-auditor/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/blog_content_auditor',
    "version": '2.1.4',
    "display_name": 'Blog Content Auditor',
    "description": 'Points to "Blog Content Auditor" in "CAT Agent Skills" and doesn\'t do it itself: Audit blog posts or a blog library for clarity, structure, evidence, audience fit, and improvement priority.',
    "author": 'Simon Owen',
    "tags": ['blog', 'content', 'audit', 'writing', 'seo', 'productivity'],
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
        "upstream_slug": 'blog-content-auditor',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/blog-content-auditor/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '11303ca8769f1a1f',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:writing'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class BlogContentAuditor(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BlogContentAuditor'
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
    print(BlogContentAuditor().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/9V6abObSJfmX9HcL+VqXGZHyBNvRCMQq4QQi0CUKxzsIPYdVPH+90nde21XvV3V0z0xX1rXEQIy8znbc04elP79xRuHtO5ePr8YWVlXm/McVS8fX8KoD7qsGbK6AkNanVVDvxnqzZeXfVEnG7auhqgaNswYZkPdfXnZZBUYYxlzwyTPASPPiqIHz70q3IR11Fc/DeB7kw3gXx8V8ee3tRv/CdfUPYCvu433dl9kfud16yYGj4LC67Jh/bjph24MhrGLPm6iKQujKgBXHgB5Xm3ibPj4Kiwrm66eovKpRdNl9XPxJ2BRtHhlU0T9y+dff/v4AmYVL59/fwHoPXj0atW7Ue82gSWFVyVgrFmBh55OaaIOaFSCR2EUb97vPjyt+bj5t3/LZ69L+p8/f6k2758vL88/faw2QxoB73n9EIWbwGs8Pyueam2YYvbWftNFwK6qB+YDI7Mq+fS28gdS3Wz+8Rz78CbkUxINH7681EAF7xmiLy8/P7335aUbn9efnijNh58/FfUcdR9+/oHTj/49CoYnGND609f3+3dYMPHH1CzefDW0A/suq4uCrIkA+B/se37eVH+He3fJ17fJH+rm4+avkZ/2/APo+0YzH+D+NSzwAVj58ukOCPjhXcYzupUHYv7h57+DDdIoyIusH/4buH2WVE8efvh5A21+fXuWRl4IHPjupZ8/vkb0NzD+NvxdzN9r0gAO/b8q8W4vQPimwXd3/p241/j/i7Qiq6L+R8T/ixL+CgP6x+bXv/XAf7bg4yb+8sJFRTYBwvpF9Hnz+yu3fv0p/PHwp9/+CaD/rzBGPXbBK8LX0quyOOqHr19//al/ffzTb7/+NDaA/pFXfh274q8w/8r7r3L+5NT3WR/+vBbIt6q8qudq8z35Nr/Xzf/q/vlpc/WKLPzxvP+8+WMKPz/Q5mnEN6FvLvhDGoN6+dsf/Pjzyz9Boare6t5z+L1O/Wv13XwZMQQlNv/jq/TT/4wg6AeBMQ/c5qCa+u3TxgS1M3i35G2zAnNfhQ5p1v+hnG7A3bPQfiPAl+pdw//9NjPOiujbnO9qhhud0V/xPcCB7hU3Gz5tpAEgd10G6Od9qb4xDSi/AXTtn2Ev6iAHy4G7vwl8jn7TNPX69Hn/o1wBSgV1Fz7N/1KBgdEvsmATR1Hoe0EOtAIQ4bdYVnUVbep4M6dZkP7Jqg1AB04H+BugRPaMyFy9us78buQfQvlceq/9V4Oa7wR5PgVgBYCI3gLSP/ehvgbrux5EH8BFwNAVjPVgD/m0UWvgwyrZxF1d/tAle+5dwMRwDIAr0qgDifnm3qjpnzTywhA4sIu+VIBwgOavEvsf0etTr3kztO7yzYe3+IJCW4LC+ybrCVdGgxd6g7eZQQCrMFo+vaXqWy34TsTPm3+l9uZDmQVd3dfx8JpY1p+d+HmTDkPTf4bh79M+JdmQjv6nrIYDb/jFe4L90r+Cwe9fT/L/8h7nX7y33IL/hP5mxufNj5bqT8PvDPq8QT6hn5Dn0DELXvPj/fN5M1ZgUhZnwKsf/nD9zo5XH0Thx81rkJ4heJKpT6PwtYbp0Zuzn90GUKUuQXUJvKJYN/66eevrevjblK9eknRR8pz89dXa/lOzAt5Fb9jA/V+q7/F+p3CQgs4o6j8+CfMjtV7zeniy6DUqgVdV9bDpwVA1ANnhs9An0bMXK57m9tHL52osio8vlVdGf9eDNV4HRgfgsWe7BqgGiuWQRa9338rK8/rPDev59cIrPm3stH4yPXxl47v7XlUOO6DPk74J2L6i7uMGqJkM6asVc+o907/a+MCqvh/LKHyqPazNU8+3Hu1ZnL9X7v+ogf2EAJkW1p83YFf+uHnush833zfMj5tvvc9rc1qNoK389bl/P20GU8HX97nf+3E/evntL9R437v/Xon3DH3LdM+vx+HVxL+wCaB1UTtmoDA+9flh4A+59Zuwf77qObw1xL+/fEvR9yg9p7zpADLzlz4AImHAdSAQ3L/xDIz9+39IsWdufX3Pra/edxY8F4FSgZEUWEXg2yCKkdAjKSr2IooK6QinaQynvV24i6IdEWM04VOIT8RRQFIh5YVgPMKDkEIDnwB4bxQFgsoyeyqyQ7B4S6NeEBMhEiM0HmOYRwQEiURbIIUGBApwPwx/LM1BDr5b92bN03VNF/VRNz19B9j5ZuTvLz5FgJki0UvM24eFoavnO5q/pCL0KHaLblIXk71fzKEtm6jH6GJqS9O0jQNBizeHE2vhnjHJIecGhj+EV/lBZ9ODhZsTPIpXQjYqaS0N17zTQZkEWoR3BA1BKysSSRyDTI9ppwFD8qpoiTU6RePMoeALyi1z5ml76UjpqtBNIR1WG6MWA78X9DFYKr6/JcZUteu6C5u5hklzYHfxHMSZGnS91R+PplJwOuWQhcKHBydvb6kp3Oq6mjN3K2SwdW1HgRgYOdW8c7HrmpspX223PGjxjach5L6XA0y66+wUlIe9JkWshJ2q9KFOSGbUXSdDclhIZoP2j8O4PU3LnWz6YPvwOS+kRxn1pqPbAFNjcwmVpaq8RSjXOskfniBjRqOeYSGuVXY5863brzARXU77AiuJ866jeFSAjo0LFQcKfRylO5LfhT6UzR2d4x7MT72rl9w1jyHoOHkOeSBJNBGowxUtsxtGJx3q6CLTTrmH2nFgZ727ZZJ7oOHo+YFAot5WJAnx/Z3OODrur7Ea7suKJ/rEdOTAppPsrsnWEc/4CsIPltFBJ9h2Gr0x6/kEUYoCkawZK0HYQsutMgYdPdYK+jhdBeGmbUmB14X9TO22Yn9Ad/RypS8JCAI0IOjhll3yR1j5tG3pIUocFMaxXOk6moFZjfAWHxFAs71t++sdOtxOkb/Hi8wVIt80AzI/BZRw1BmzcbOziUiZzvMjOpzrcFq2sOnM0WzA6ihdJYI+Xvg1vMS4p2H6rqaN3IpKZoUdGBKdLFLxRFiJqkKrY4bxzRnW7jsOkvK7keA5d43wpdWmGKYhBSHkPJJOuHdI11k7R1ZzOEnW5RbBem93pYNeciU8pG3y4EXOiGv6vhy3kaQLKCsoTY3P+MUya6lPjpyeGldUqPOEjddjjLBWpRKMd8GwCzVdJd/KjqZl1RpEaHs6iuJqu6WBXsO6xBnphpMJw01AtcRBOtwklhpIFnHli+KutmUhjytdP5Lp1GYJKfgJKk6GXoWeNeY3Zmw021xWW8jtDJrNjhRca+wlgU3EVUrrvbOyxCgps06nUCPwe7Wfg20e4gaOOoyWU1wfn1weCRSMvUohsmOEkad7gu11pXWYJkFGIWQYGDKgdG2U0RKV7KYi1J3Y58J+XC0HlzTjGMp3zsWgBuEusZHsoNJ4kPK1tg/p5eBacLn69/3qErpM+zNGi/lqcff0UYM82JKnmz/ll3ZBxja/zg7BHEhM0C+M38lXYVuMDyaZ67C8SKzMe5y+vxvDtDPPyKMnPVezjfY4H9Ctai2oN1wwD5Ww3C9OzYVk9IPF7iz0kXUHwWAkMls4f/Wo3ngm6/3SWoUD6fduwhq/m0EzX1hcA9+YtuZNnaZIfbme1ZvpS/TjYPvG3t+R/TVUaIqQSzndkncYFUdN5XmRwUaOfliGfjtQSFaKmgUd5v1shc6VdWTV1gk2pR7XkSdOXHpFe4nk87MYstreQ/ddiCnkYfUv1s2lriy55/zuQtWSjeFy3irkgNKNkvaIWNyGcGSOcD4PhZxeslB3F3i8WSo0HwsWydjEw/N08dM1uUL5keR4g1u846mir0CShTOPdnEJBcXyrLUOs23LSHM/q+pWQw9+ao5curNPhD8qNujip/291DqcjK35VOR9SAyGl9LrtRyvgzuaNK4tO3mCFY+10+1xMaKokbYGXdD9MXlM1QWV0/Oe51z0Qa2aV3DoKDELd9Ep1YB6uIwXMry5cIqfSnbY6XxbRUhOT7ugmSY2z+spSO76rSFW7XzQttPWrkDVU5iCJa9BbnaPNaUTDdfbhOPD3YO6Z3LJ6oi352xNO8YoU/E6QREDXJgHQ6/vCcxDM3+Q3flh9o/Vm7FyD89tzqiPIhXolCWPkZJS2wdn9oFoCArgvVQUfO8a1FFhCLlCzvlJyALO8c+HNZ2S3Y5qTg3viFDHPuxmu6vQjEhHzu/lk7rEtuSi6rxsixrUd7rDmV4oSxUouZwcfjUabmm2Ipw05x3NT1vMVxmW6X2PVFj/otprLZTyls8eSoTeSaP3SsotMFMW6oWg4SjWZUmDEUqH4Umse5GCglntV1kqIUYEvZJmCjv1+hg4xGELpneKg6zlR0+gTzJ8xfZGtjq9Jwnt5aG4ntCcmD2Si5BArcQS1dptfz1rxWUYUt7N6ba9sMRusnB4sXtjNSQFzel4h8YnJMOkBAJExig3y5IhKL04Ox7uuo7MgYCL/er43JlRQEtQmlfuqqju4ClNYZ63yIF32KF/IA9imRAViQrPSoNe9ElrKI+3IG8vJGeizXkExh20LuLmC2u468ooN6MLGCyQpPQUGlSEGM45JwSKKww7w2lmLSW+B5Xy6B7nJvRq0njIUatCN97jL21q3+oDKPuyKyzCPCODNCMFb9M+ak8NZ+CLl+iNBEN43Gn3M4LUAldad+UAFbXexP0Ok1u2h70JrYYxWgX/PK/0WFrLfOR3dbowYi91zEQRmUGKfprzt4RzveSw9AuWyVwaLA/RQI5tPdyluo6zk+OuwQS2azLc9lg8q+eCyMOGyWRAr7RqzFObwmPPs1Ln9PWpLw2tKEIPqpN5Si6FMpT3I01ZfWXo8S0NmXTlzsZkF+vqBfQl7k/u4VK7BrPtHo7nCSeqWa97jNzthahcBV6Mg7C/rbdt0wZcgJs85EhB5qHTgRnsSoXY+9Gwezs1cTk61T2mZPtHEoYlavGurMBkPyQ9c43YnND0Muw5QPA6SMdBMux8NC5XVLSE46KQ8nSeb4wkijtRk52haAPhYp9vccAW1ikGhShXK03xqWV70RurHLvjdi653m0Ru+SRrBbUojNtzNLTgyUHMbO91mpA522TFrzkG4s7qPw8zkmRF4Wl7q9yKth2hlxb5FFiO+ah0mfAAjbyyZRcw8TZ7m4I30hpuJiHVC3VVhnz/GIRjREz09lgzeSIKs3ez4frqb+KtkC5tzgZnFxL8YExxkDFjufdzUghr4Kjw4CWPW8Th/yIx0h2cG+CfjMdi1kiZL00RcnJO9HJs6NOmGkWRUJHHesTvWcvhjrp6LKXL6St5OkptR/74UaqTvKIj1MEik2J7hRUwHao6ZwYKaZvj8CT+5na753a7qvC8vSmZI8GYfeMJPtXu1I8rd+m5lE80YLEJCficWnzWjaVExOyh9tgzftV8ge+CbvHUj7kQBgPuwNVX0ExTNPu7EuZRrvOzqgIvJxAsztBrASaWGcfu5jYWozsQ3UuO4XYmtk86ozOuUqbVYgxuGJLkN5xZNQqDcnW4/ftGNR4YXX+fNo1qCaq2pQRq8dKaHi5BnKjrmntKkFL4jwnE95Wki4UxPrToT3lGG1mlvAgRL+3T7510DTPL4S8akNj6+9dqX44+M25yOSu6RFmusHiTZ+ke2H1llWIzul65E9Cui8RDMEomVXqdkhuPDsGuKCuVDJ6LWnU1+ERt+wxp7oSE2qlMDoBaw+zNoXkZNmLdTH8vcMSHb2bAyW54Z2uuGHuXkep3IZjeG1hN3Yp3Keprbm9eRNNcXcHLF7uEn/kpGGfQqELtRxn0Yo/XUponRLmtK+7Ygj4Zo44td9qy3G2VXdf4qHLGP3liGrpInMzrgsX6CS7Fw7qvD3oXtvEhQ+tYvrTdWkoXqlTWGGo/SrsdEge7ksYMEuz5mju1udpXJozHgaJbXOEB1H4bdiJLjfGz0pV7HaEnEqiQPlQkTjBHSFRU9SwHa4o5umGneRZxlrHtdKDF9nEEM3daZLXGxJ5nJ0+oD12CaP0IcernySDxJl64RF3yLpn+8WEY5buLRh6HPw7Wmr6eidIDD8v1ywJMx/ZUvzSX8LMuwD/rVgVWRKpl3vjESKZW8SRI4M+pUhlnBAbaKWsSR817EpBoFuuOxE79tVAZ/NULmDPYU3OHjm09oaHrqxXddFG6DFlWltUPEmjleMczZ66qjpk3+Og0+Fib7YFDBqE2206kR1xFxg3Y+Utrcm+v1vR6orH3CGZVbltQrvX2OHSqRBjPy4i3nFiSNyoIkbN897bKqGOJ48zvhLMjaYpiiUp5N51M1fjTYCDXRbfGpjAuUcesS10EdR8hzJqoEeafl6RQHdK7HRzzqQlRdDATEMz7TDzPmkmS5flyav308W9x4qfhac+5ORx6lzTQbdw2p1w6BG7Z13RatFo9TNIR1ghoXsEP9IOaoqj8RjYgMxkEvTcjHHdVkNftVCF6JjjFqs5UMnBJzHXHKCtQcQ34GDmjJGx05WP4CoS1aNgHYFjhZuvSCTL3w+xKN5pXQnrPc0/XHQbC83NweNmPuaPjjzcTPWuH3W6KrCAkxqT3DLK9aQJRCCwcTr6GLoo4n27jxUxaR90TknuvdHNLd2Id5yCBC3eQYjIjmGxyIiGy9DVpbRjn54e1+YOnih9PTJJLd44l4UftkaXiezm9dyrrudSyyyoyZSGlYuwqrjgx9HP5GqPcWl78YqQolH3cs21Wrt09OGc1XNnm4QWJ3OUtT3Nouo2wafs7FMnmGvtbTW7Dj6J2+2awajbOCKVgExGM5WqCn5n7e+pytuj6aqaFQ42KR5NsH2sZ6eaQElGAyw6sfTxDt7NZE0fw/BGnAyFoQcR5ruEbmvjtBDq9lA68VWBh+ixCuZ24ER0O2mgUMSPshO73kf2k1Z4dDnODs/5OOYhIn7e0iC83gHeKweS0Iyhg4szNQ5mpUHUpdaOgmAb6zG9Uo3PC8fRDpqyYuApQjF25vgUjzohw8AbbrR0QxFhEnQ+qrC+Lf112Jck67TRuEMcV6tlKzwiy5mwULdC7wiSoyplYSyL39LeHc8+158kCDNhwsqLYEWOcl3cVrrB7uhcrU7g2seDYGIWqaKaq+vw1BC1eZpzsTRF35jkQm/uWxO/XMs4Qm/KLSb25LBfSJrOQFNYXQ4qJHbc4kNti1U6wlE0YTFUmNWYC+dQe3Ui1z8O58APgBTcxAL5nIYi7eC9s6O2lHOXd+t9Om8zTVH37X5rU8kDwnIe1/CVVEPySnkWV614tDtv29g8Gl6iytbRxRAnxCqs6oRKippGWPhGO+Cmhk18uRtKX7HcHS6NxtAv18mj8NU8Kx7GhFGVFopG0Pf7ya5HTzJP0Q5DTua4RVPTf6DdueX9u+hH6d6fTLJnVxI91YgvKhfuHhGB3EvUfMpHNejNSddOyJ5XLzt3doZS3zlIicIUYttWSBWlEZXug9NyRSbPpZE6TZ3Tfhk5NlR7wLEQ7p5AW4Xelgm8B+eCy8O+8zBal7iOqBY9ooNlLXA+ed3+AYsm6/LhLUGr8cqAdyDfYkU7MhumxDs4CuMo2tXoAYKJVsUpM7oEd7I31AQOq1MXGghue7NN7jtKDdgQozD6hmtNXEDSSsbXMEWaEIPl+qE9mFMEheNuoc5Wuug55icXt81dRGsXca/dDVHpzuv6yGjpbJA+IUrYzhXULj4ek1yjH/N5ezzsW2Gvl44Ath2bHtgbRfRVo15TTmyY2WMR/BAkp3bBV+aCeCh5gG5SecYDn2Gq0L4/Yn43nsrlLLimqFCifYIDXtApeHkIoBj4Q3ThdodzU99TrClph0qinj5rFMxNxUSs1aBPEDSOO6404P0WlgNzOBvHC080QJsxRnHo0p1y5u6BjeJIqY9VKmd6b2rx3KpTJ7uhPOboYRfKLK6Y7vah07utfaq3LHS/L11AomUI9ScngzFycs64Hji7NghxMZJxej6yNCi/e3FLn047YXRJlVGTqsPhbBli8RT6UFciu9sxFRH4QlGmHckJA+SSqkqU2IWSCKVok2km8PDo13OAh7fzVoCu0ToGrSePF7W918SZ56ELK/u8XzmVIEbqYR+F4LWCELoQ9/19h1KLGsHxTC9xcAdV8kJ70fZUiiN+vi4UnsPEHHnzjja4EeuGC7Vf4jY6tGBfK5Ctr894BYGGZp47vJvB+2Wji462bXiomSUdWY30diSRGFpjtibXwLptd4fi0IEaMvkEzcOMO59PQTOeGYZ5+fjyPPF5P7f5q9/s337i/9Ssz1/M/7/9cP/2G/u3A9XXA5PICz+/yvr8n6vx28eXLsiAEm+nEH0xJu8/3//rGcQvf3W+91yy9kNUvklYhm9nV4OXPP9L0asTnmc2b8vA1etC8D132fA8WgEAUf3yqn/4PM+fsuFVq/fDQKAM9gn9BGz8P/E4pSaTJQAA -->
