---
name: "rar-cat-agent-skills-content-quality-auditor"
description: "Points to \"Content Quality Auditor\" in \"CAT Agent Skills\" and doesn't do it itself: Score documents, pages, posts, or artefact libraries against a configurable quality rubric and recommend fixes."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/content_quality_auditor", "rar_sha256": "fc0d707f2268729a12a7b1a7d0832130e8507c4ce1021021a45d88e29a11d757", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.1.4", "author": "Simon Owen", "tags": ["content", "quality", "audit", "documents", "productivity", "governance"]}
---

Content Quality Auditor — Points to "Content Quality Auditor" in "CAT Agent Skills" and doesn't do it itself: Score documents, pages, posts, or artefact libraries against a configurable quality rubric and recommend fixes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/content-quality-auditor/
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
    "criteria": {
      "description": "Optional. The standard to review against, if narrower than the default.",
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
      "description": "What is being reviewed \u2014 a file path, URL, document or system.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `content_quality_auditor_agent.py` and embedded as the fenced Python below (sha256 fc0d707f2268729a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `content_quality_auditor_agent.py` first:

```bash
python3 content_quality_auditor_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 content_quality_auditor_agent.py   # or on stdin
python3 content_quality_auditor_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/content_quality_auditor_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/content_quality_auditor_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/content_quality_auditor/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Content Quality Auditor — Points to "Content Quality Auditor" in "CAT Agent Skills" and doesn't do it itself: Score documents, pages, posts, or artefact libraries against a configurable quality rubric and recommend fixes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/content-quality-auditor/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/content_quality_auditor',
    "version": '2.1.4',
    "display_name": 'Content Quality Auditor',
    "description": 'Points to "Content Quality Auditor" in "CAT Agent Skills" and doesn\'t do it itself: Score documents, pages, posts, or artefact libraries against a configurable quality rubric and recommend fixes.',
    "author": 'Simon Owen',
    "tags": ['content', 'quality', 'audit', 'documents', 'productivity', 'governance'],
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
        "upstream_slug": 'content-quality-auditor',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/content-quality-auditor/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '68d65123dcb635e0',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.636, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:audit', 'tag:governance', 'tag:quality', 'word:against'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class ContentQualityAuditor(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ContentQualityAuditor'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'criteria': {'description': 'Optional. The standard to review against, if narrower than the default.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being reviewed — a file path, URL, document or system.', 'type': 'string'}},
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
    print(ContentQualityAuditor().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/916WZOjyJbmX1HHS2U1Wcm+KNuu2YAQmwAhBAhRWZbGvoodBCq7/71dEZGZVberumfG5mkImQlw97Of7xwP1+8v/jRmTf/y+eWc35p6c7zH9cvHlygewj5vx7ypwZDR5PU4bMZm8+Vl19RjXI+b0+RX+bhu2CnKx6b/8rLJ6+cwa23Y9DnhXOZVNYD3fh1toiYe6p9G8L3JR/AZ4ir5vDmHTR+Dd+F0AyuGj5vWT+PnVzM8n5p+4/djnPjhuKnyoPf7PB42furn9TBu/E3Y1EmeTr0fVPGme5enn4I+D1+Z9nHY3ADlaJPkSzx8AnrFi39rq3h4+fzrbx9fcnD/8vn3l7DyB/Dqm27vqr1rBlZVfp2C4XYFpnpap437pOlv4FUUJ5v3pw9PnT5u/v3fy7vfp8PPn7/Um/fry8vzz5zqzZjFwIz+MMbRJvRbP8ifnD5t2OrurwOQeJz6Gui4GcY+r9NPbyt/UGrazT+eYx/emHxK4/HDl5cGiOA/ffXl5een1b689NPz/tOTSvvh509Vc4/7Dz//oDNMQREDswJiQOpPX9+f38mCiT+m5snm69nY7955AaPmbQyI/0G/5/Um+ju5d5N8fZv8oWk/bv6a8lOffwB53+ItAHT/miywAVj58qkAkfjhnUffzHHt12H84ee/IxtmcVhW+TD+H9Ad8rR+BuCHnzfQ5te3d1nsR8CA71b6+eOrR38D42/D39n8vSQtiKH/WyHe9QUUvknw3Zx/x+7V///CrcprkD7fPf6/yeGvaED/2Pz6txb47xZ83CRfXvi4yuf4NWs/b35/ja1ff4p+vPzpt38C0v8jmXMz9eErha83v86TeBi/fv31p+H19U+//frT1ILwj/3b16mv/ormX1n/lc+fjPo+68Of1wL+dl3Wzb3efE++ze9N+2/9Pz9tHAAf0Y/3w+fNH1P4eUGbpxLfmL6Z4A9pDFDztz/Y8eeXfwKsApjXT+Hr8A+o+lcY3nyZMAQlNv+fIPbTEawomnuRtfb8Zq9b5vXTxgIgGr4r9Va+nmQA4AB4zYc/4OoGPD0R91skfKnfhFr/421mkgMx3ue8WXfqATCbrPlKH0gd96908/HTRh4B5f5NoS/1t5D7CLQCcTs8/V81YQmWA6N/Y/jxTedXSTN/yJ7PP3DrVd0+emr+pQYDU1ABOyRxHAV+WAKpAInom0frpo43TbK5Z3mY/UmrDaDer0/6GyAE8NQGhOWr6azvSv7Bm8+lRRO8KtR+D5PnW0CsAiTij6++GJ4FaWjA+h74LgfkYqDoCsYGUEw+bfQG2LBON0nf3H7Ikj+LGFAxmkJgiizuQYa+mTduh2ck+VEEDNjHX2oQcyDeXzkOP7w3ZH77pmjTl5sPfTzn8R0g7g0g8BuvJ7lbPPqRP/qbO3BgHcXLp7ecfQOF99hbN583/xrdmw+3POyboUnG1wyz/2zEz5tsHNvhMwx/n/YpzcdsCj7lDRz64y/+k9gvwysx+P3r3cW/vEf0L/5bhsF/YvAWqSCFvvdZfxp+D6LPG+QT+gl5Dql5GD+j5P36vJlqMClPcmDYD3+4fw+QVzPE0cfNq5+eXnjG05DF0SuemfGbvZ+dBxCluQGkCf2qWjfBunlr9gb425Svfpr2cfqc/PVV4eFTu4LQi99oAw98qb+7/D2Kwwx0SU8sGJo/ZNczkp4h+QbLIIPquhk3AxiqR8A7eoJ+Gj9bs+qp7hC/fK6nqvr4Uvu3+L9pyVq/BxNGYLRnAwcCDmDnmMevT0AZMJD7z/s/N7LH1xu/esOQYQTS+f1rxr7F2Teo+vispTXI9mffBLTx3zo30O35UzU+pR3X9ineW5v2xOfv4P1fuV4yf3zyiJrPAOxqgJag0H7cfK+ZHzff2p/XFrWeQGf567OEP/UEU8HX97nfe/MgfvntL8R4L99/IwTwShA/k/ZN3R/B4795q/VHgFG2qX78jvFPTB9WkL63v1AbMOzjbsoBaj5F/mGDH6I1b/L881WV8a1t/v3lW/6+O+855U1MkLa/DGEzjTDIAsAQPL9FIBj7X/8l/94T7+t74n31v8fHcx2AEoykwMIkRCIaoRMMoxga2/oo5tMB6tMRwuAYiiMxQyJ0SIQximDPj0+QEcPEz5loRJM0oPcWv1+f5Sl/yrJFsIRmUD9MiAhJAB1A3CdCgkRimqQoBiB3iAdR9GNpCRL0XcE3hZ7Wa/t4iPv5ab7fX971/P0loAgwUyIGmX27djDkBDCuBqsiQTXCLBmM8d7+wI1zkru6VE9bh5rN0YWiK7V603hYMVU8KXzoXNNUQThT3dttIp/iUGZWF4+0O8vtFavE/dPUOcdW5eTr1rCQgoLgutnDexzeriS8HBjSeDDkvvH13nHObt5fsGtnW0rCuVMmrefOFSzx3O7HEc2qqaaJ8xYtyzzSWveBB8KxnMkhYtV4NnFGqYhxOdA9f8odJsjDy2127MU1FVFRlOOCaM5+lUyJIbDVH5eryR8iRLcELE+r4CCsR+JIkJREIIA8MShiIfiETojX8+5qDZ5kZsTcxiR2GSl4v310+kBhUR4zM95seeSmRIJRDcfJ5Sjmfhm2DARB+INyeqUVcvUo6JdWKDkrXi6i1ykJpZ6Vo1J6ZzhmYO3CdtQjluKV97fIcKbcJqRu5hSQu0tZlsjZ6xLGxnqXaNDsMBH+IAA5XccPEampb/vrNbP2ItkHq1m4URnK3eL0I/rIkUehXcuduyhYiyV1A0X21piJrAzDQ2Jt8z7KQNZcxTknt4dbnOUjyVW9PGuqlJ1uR3h/PgeQzmJudfYsf1ViClPg9TTClmJZ0Nm4VH4fnEqzv1xzfcgCfA2hfBQyan9Rr09bFj2T7uujsy3GUc7Y2luYyWiaNqcbVdbYIVI617RY62Tm4j1B+rHTzTg4FId9WHIBR9Wdc+EsyxLJ8rjDpIOztzwvNyxM7kxBmNDo2EVzNsMtnIn3x6xTsiNThLYIYnRKYF9mvO20XSskvikXOIEZ6WRymlQUxS6BsKUyar4v8gCGoDOcq/rRVpg8JbT8nmpG+ogrKbSbeG8mQ3niFOmh7ew9MLQvGzN6rTryRuT8oQh3SKcvVrsnJb6CT9JwSUm+lUQ/vxSn/OTHFxFpGquC2d16H8M+cWx/ss01JsKCbD3RfKytbZrMrt1eoCrwQp4l4NgPGDpJaolkINIhQCxJDMwoxwvKPNjMYxtN3zkV6Ml8/Xz01s4p73MlaRVdjoVyCNJIb7ZUp28fpz3LdM2BxVJRlA5EJ65AvcvtXMSyPVWhP3gyPyO7JhVq7oqf2bNu7Tlx3/I8pjvIno5itNZ07GDMU1hNzq63zoZwtuy1lyaOmuwlTVvnzDiKiN4f64F1y8UzOyvwdvtINafejtmwupm0YhZMxsvjdNP0WoprW5e2B97APNUtq5gjfJ5TqtPJm+4c9Qgvl/3DEOFU85CjAPKQwexU0Le3QUApxbneMOju3N07K7SG4J1OQa/YHF/kwDRpk4gn7agIIm9yt7UvSFon6yhHHyNTaK48mbYV+UEY2feLWrW50oqoK1+46/5csYPTR9duYd10d7wi8Hh57E94rTlNsx4t7LI4BS9BE8D2bcM5BdamaCpcR0vqFzm5n6+oxyflpLf7NU4NPNHzbpRqd2FQzWCnJGO2d5LGjoJ2EWDypmiDfZ2jw506FMvtctg5FNREioKvxtU2cH8kZiEND1RYngYtS2nPbNShYfl5keQ6EE2kAIbnbUGZCrXLU5+mbucWueHuWt5E7BSjFY7vm2wta0PD/PV0Xk6U0EjudOLsYnvjlsOK3KPr43D1SRs4Dr3s1k4QmmERx0WnWId7eH5HYGU62Fo6Xrx7UXCLjhqkHWT0zCvKxWok+Iy1tyi56z18qTBjDBFrckY7baDU49HwGI+k7TJ8bOAZvLRJR13Iy8FxaP+ITlUiH4iBrhB9JmNhz6toAw05sCqEIrMlpLaYBfDaHKBdfI3Z4NGjYSwIkXfxpIH2pQmeHO0+jWdVY48Kv3o4nHQKCKpT97CPpU5Z8YyfzrmwO7pXrqOkeuEI6yQw27OZwxLLw6hW6w4hyQ3sCHvbJ3MGYnUt41N8coUpSA/zSphuvYvuoL3F0vOD6AQnfPCEp4WGsrNlZmq8pjO1OkTrTtkFTNFKSSPdp/0jVxr1ofLHOD9WwgL7WoteTPhBoImvNigtBhIjcamU7CLkePd2lafLDwbUqTE/gMY3EJR4cPstotf0Q4M8GKQk3WI1a7IaiCduF4ur5xojcEV9PxyojBSSlTlhcHQ8qpyKMiOcV/SWhCf1cRQ6CDbueNf2y5y2mlzUbJvKVXgz6K6g/fY8CCPnJTa1h3JTaVU/IazV7fTYhnXHc/wdqZ5omw9lUxvQNepO8T0XuTuEWCS7j1nfmW0AUftEGaiyDvPyYoOqgDD0MMeeWh1ZQ3a5yxrk53IKDSzeN13GkBnxmGSymqZ8OJlTjGpzF1PTtl367mJyQZKeM03EcZHWFy5s2GlRQAKcBQrdoqOFXXtzXTMeG41LeaDuCRtJ2yu/Y0muVK8HNcsxllevVkwqZbsoEZIHetWIRFGZST7fOT8/yRVUND0C56N2LnBVq8grDLM9SwmXA75nW8wzJzvYxxZ/RgrxbKPTMk/Ldq/zp6zjtLKC+Rt86Y8Zqp6OapgJNvDgmY+yB9HU1/JunNLzNqwg/+xNouhgWHfkbGgUjzILmW3IW3UuN6ABEU0zZ/XqxobiQ/Ll8iaobFdUq+08LMlcQ3hPTOpAe7N6ZxGD7OCUsvulXO+Cg3MPSVJd0XQPJ4g4lJZDex7phfZDMjJcMbksSR+OI/GaLSANaQ8l1Mqd6lm7x5LkBx8/HjPWuNyk4mBzDRurkoqaLEmLabeYx2LK0DOmotXUPM5773g/c5Fdo+JOC2O6J9dj5+xwV+PNRdEjW74op4njqBlS+Cw+zrpoHQhgHJFjw63issTxlIhXPIyGB+gE+IY7iYI+7nG1GDr0kstj2jUZkYCOtCOpFWlFX0BlHROhoGL4k7TrdQi5RUSecxebs4WxvB985V4AkDePMXESuRy7KZjb97mRxrcT15vbVN2f99eTdqWXxD/3kqfqNRHOBuiGXJstzVMjt8Nktp7FT/JD9XdiN2hocmt5uRFdxRcvwNpOV195zbKOi37Ra225m+XUdyq9Hw5rOKth2ewKSYg1zD30u4vpx6ihpfVD7Lztmbn0q38xRby/BU2unrnr6J/2yY1zD4t0qRmB8c+METWSfjSj/e3UQacF2R3UQO9XZ2gytjk7t0AP1JrZX4iiiyCrNPcGKLbqFqNvfMlSWSupbI1XEZTMysOpFZlsIvoUCCd6VpZTNHD4FXZVSTvNtGaLDyjtqWm88ESIdmIZJeLtobtYeTIm0wBXf/XGe93X6cJ05D6RovoR8/naL2q4v+JMbkLreLJLQu3uHXwad4hpjNemoncV5Lj0XsYa4mgLKmY+Fsne6dTDdOnyJFxcS9NxJ+Hvkchrtyx7HHTqpnEiV+Nc1HvGwVPLvSIP5nBBED0td1Eqh3lWjUq1Bpbia118UcTmRp0s6eFx4xklHZVN6MP+aBSmJrsCe+xsjDrnHYKDdnGpVPkQXnih1a7SWMZYpt2D3shEpXPW490Im7mk8iu0FNVdnn1pbdBIRk+NWvUDtss4hNAbCkPkhWLWvbQ7IHt0S0UHHoOYRCPk7VFjjruTl5j5rnD9vSkKV4sVQdPdYtFRXK+TfU6OzsmdUTMd+i5z8K0KsUco7dAJVGdXIVFQBWf5Xh+WKonmnRDl1a5Sr1uSch7z7nYic4I8efY1QDKVeeB+4MikIFcVWzmOuPNv0tzshrVNdZEN8Vg4yIeepGmVQbCYhgURWvv5/Agp3NA6ynQEC70IUgBEwIYbvoLUshJpts7Z6fmPD5G/dlv9Hsr3DFdd4rR1THSRazqaIrgvvNGBsIChaIv2fDKk+MKdI3LJ4r0TiGPbJVBBOe7UCBru3TS+DFmXUrXdEtLbcEcFY3aFfLDDydxK45adFkTToCJWiMtFU+fB3gvozMihOcf7YmJDAO8X9b4LatSv49b0he0VGl1SuV5uHhPQ0pQQVYHfxv6OgYp0EEs4ptcjuRi8eRSXKjvNftSeDY6mHowY0T7pnq6hDSNotWPvRwbB1z5UUQHFwuCy58ot2Cd16j7gXGI4i3xa1MRtlCo+OCvwqRG1tCRpwuRJPUbhgnzc95ou7fnytr0H3HFnwiTo/KmHVLJgE3vE2cUvldauIxxR6yvbx2jZcNG8UnNsa2R2q84PHck8J+BmKvYmyRhP98Qg4dCWtXsM50bz6IdD14RXbErwleUgWqXavZE0IxKOhTOIkRGjk/LALxGD61ci5mbdQ9E7QhtObydzg0gyMiOkuk0StEBHcXe4ClFx3Hnn3YHWJJ4m9AXFvSnhtfRujq1GK0Hl7Kh59iSuU0iP53pajpZoG8GQtqt6hkT3mKTTfp+NjHVzT/Z8QcaQs8OjgfMLY1hFX7jCINTm4XDYFbd8oFmqk5MAm7B0us1ZF27DQ/WYhUOSN2VnPqK8UVFKOoUX2BKNiwmKRHpdG+5MGuKNgkZH510KO4wPh3YHC8vtytIoZVWxlrp3wA0Q/cgCkLH0+TGer+QewffHsDmak0aO9dZ93FdzJajOZmBZLBIOlbfzQmEBqftXJW3qJFKZ0RuEEBbasE/ljM54LmANwQ7TnGy0oiAMNS0AmAMomIv9YG0hKdyRGgW53c6c/NaJx0XLa6Me2Na+M8G6XnNWi9JHpkrCfLz60nC1/J6QF7njEhRqkhULNFdl5HvEMU2tJGUkebDbYbo6jMcHn2XRaYvxwo5mQSmP/QXeI2yvjQchy1sr3R7lccCJrW6MN95korUGG096jRrCL4+tCGLgYutBsE2TEtrVJ/sa9QqzT+5Xw7QuMUsj2yWAF1YfJQNZqjvJCA4jenA94FKrGv4VnvWOo+7ihONu3EhiNSyB5+LtWM/HIB5X8VIPoXEg43gV4gJ9eMS9v7fHUKaPbrRbSJwWcpY/LDAnEcahEQo55hdSqfa6NbuG1KRrEjRXaOZJopeQ3DgMSbwUJ5HZOgqNR+l0mLbb846uI4ik+NiGnELekmrlecv06AO87QaCi3nQRnEXnxLcnWxNpZ0B/L8I0XU00pXiZKG497UTMJdjZnfDcbSGRnxY6rCX4mxq/cPE3Uje7eJxa7u+LPNOFED3x33pHgB6bucAlywROWP9oF9SJWC16chgBU5qTBabNt9f28sSZnReXeeHFHrOw5ZP8RXSndq1l7oyFmLesldRu4ENC3xFs10/0smWt3nfTT19d5Og/dG1Qug6yKaOkIhMXAO0WGJiRAOrJTMhDA/XKF7CgFwYqHNOkBeo8zGUQhBmfjUQx0jsDNLCh0uyfcAHpYTIpaqLRaiwHPg4ptIHjJUCrhkrqQXkCbp23CrAJRYvUIXk97I5Qe7usp0l1/Pg63T3cqmPzNLy9UMU8bdEmODxFog2ucVl6DwOizNfKANsog4+xm7jOqt8g9gVhXZpjr5safEWQTQro5HMCh5oMwHHFPsgzjh6eFTDriNRrUEC6WDzRUyEyiDfVg1sjsPBnS1DQzhdv249OcnOfZwJYt3Nt4psUfvi+pVv10PJnAg6x8+VquCeThr7B7RdzuOjnr0ztA4dO1bzPqskD5TKGef66uDB2cW6Q3SEmGZhMNvA8UZ+IZabaVxk/SpVJ40kLgubo6WNnZSRgozevbsJggzrViDK2Y3u3Hpz74S/B9UFb9EDHrZa7Zfi1FhhLbXLJHgP34dhUcnJBN3qaMvfGeUCRdg5JLYVko2zOaXDuRTE+DpxQtlxPRX2RSIPO5fsgn7WmpwvmOYSorRuHC6t75L0VQGIpGnzqqsBx/q+YN4kyRwPNqRPAUmcqiZaKLYW2OeWXdvLgyYuyMJmDKG656XxoChj1112IYw6ww5B6BrisH9ICR3cYeiWNtuIIAurbytkbjimkEJkzPDeIEad3Xp7L6luEhzwd9CfOfBoQjhhYwUsJ4yz5RBBHuT6VpCHIwkbc5dF8WGnpmww1E0Ns01QEIIGCkGDUXOFUjXmecdbgmVZUKhMzSyMjs+erxaw65YXb+51dQwCmN8S4g6q6YoOj0KcQiJ0hsFuR8gIY/IV7LCFIpvnKemMRApeENGoNFamA9tSeaLt5gTOi1b3MUbbn3T82OKiT/JNmoIN5O7UWMe+7SvVkm59z90JdFUh9yEEpn7mRjsyeKSp173J+31IQcSVfoDOfKFUEuI6PJnHFKWgFYPguaLBxt1qZ4DjJH57ZOSDBiKeGajeWbAvGf4UG9ypd5GDrhFJJXC4AeFnKukaIlnvstv6REJLrHrlSFN0E7zPpJUqzbhFhoSDSLC9N2FkvsgPfleZHeNvo7hhJPg+ldbOcFCrZFn2H/94+fjyPDh5P6z6m+OItwOMT+36PAz4f3Ym8XZ88O0s+fXEKPajz6+8Pv+Pkvz28aUPcyDH2zHLUE3p++HEvx6y/PI3p5vPVa/nQl9fJyzjt5O70U+fv6/6Zg0w730luHtd+zzD+vYLgpdXJaLnDxvmtykpUKl/0wkI+X4sCmTDPqGfiJd//ic7TAYFsiYAAA== -->
