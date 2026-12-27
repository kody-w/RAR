---
name: "rar-cat-agent-skills-phi-deidentifier"
description: "Redact the 18 HIPAA Safe Harbor identifiers from clinical text (or produce a Limited Data Set) with consistent pseudonym tokens and an audit manifest of what was removed."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/phi_deidentifier", "rar_sha256": "ef5b3fe4eec01a06d52c029ceeccf96da077ce0534f163599d00f0fb79dd75df", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.1", "author": "Rafael Lopez Alcaraz", "tags": ["healthcare", "hls", "phi", "privacy", "redaction", "hipaa", "compliance", "scripts"]}
---

PHI De-identifier — Redact the 18 HIPAA Safe Harbor identifiers from clinical text (or produce a Limited Data Set) with consistent pseudonym tokens and an audit manifest of what was removed.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/phi-deidentifier/
  Upstream author: Rafael Lopez Alcaraz
  Upstream version: 1.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `phi_deidentifier_agent.py` and embedded as the fenced Python below (sha256 ef5b3fe4eec01a06…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `phi_deidentifier_agent.py` first:

```bash
python3 phi_deidentifier_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 phi_deidentifier_agent.py   # or on stdin
python3 phi_deidentifier_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/phi_deidentifier_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/phi_deidentifier_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/phi_deidentifier/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
PHI De-identifier — Redact the 18 HIPAA Safe Harbor identifiers from clinical text (or produce a Limited Data Set) with consistent pseudonym tokens and an audit manifest of what was removed.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/phi-deidentifier/
  Upstream author: Rafael Lopez Alcaraz
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/phi_deidentifier',
    "version": '3.1.1',
    "display_name": 'PHI De-identifier',
    "description": 'Redact the 18 HIPAA Safe Harbor identifiers from clinical text (or produce a Limited Data Set) with consistent pseudonym tokens and an audit manifest of what was removed.',
    "author": 'Rafael Lopez Alcaraz',
    "tags": ['healthcare', 'hls', 'phi', 'privacy', 'redaction', 'hipaa', 'compliance', 'scripts'],
    "category": 'devtools',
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
        "upstream_slug": 'phi-deidentifier',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/phi-deidentifier/',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '1e5026a48518e594',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:compliance', 'word:audit'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class PhiDeidentifier(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PhiDeidentifier'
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
    print(PhiDeidentifier().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/9V62ZLbRrPmq3D6xvKBLOybTvwRA4AgFoIgCYAAQcuhwL7vK+nwu59id0uy/2PPEjE3Q4WaBCrxVeaXS2Wx+PuLN41p0798fjG82IvKjda00WPDlYHXe4+Xjy9hNAR91o5ZUz+FotALxs2YRhuU2cjKieM2phdHG9nr/abfZGFUj1mcRf2wifum2gRlVmeBV27GaB03H4BI2zfhFEQbb6NlVTZG4Wbrjd7GjMafN0s2ppugqYdsGAHQph2iKWzqe7UZmyKqh41Xh+D/xpvCbNxUXp3F0TBumnizpN64Wbxh00dVM0fhJ6B6tHpVW0bDy+dff/v4koHPL59/fwlKbwC3Xk5pto1+6AvkS69OwEB7B4zU4LqN+rjpK3ArjOLN+9WHISrjj5v/+I9i8fpk+Pnzl3rz/vry8vxnTPUrP2PjDU/rAq/1/KzMxvsnQOvi3Z86jlP/tGYzjH1WJ5/envyB1LSbfz3HPrxN8imJxg9fXoBneu/piC8vP28Ak19e+un5+dMTpf3w86eyWaL+w88/cIbJzyPgLwAGtP709f36HRYI/hDN4s1X8yQK73P1UZC1EQD/k33P15vq73DvlHx9E/7QtB83f4/8tOdfQN+3YPIB7t/DAg7Aky+f8iarP7zP0QN31l4dRB9+/ifYII2CogQx83+E++sbcBp5IWDrnZKfP76677cN9G7bd8x/nrYFAfN/YwkQ/zbdd6L+CfvVs/8GDVIpGr778m/h/u4B6F+bX//Rtv/VAx838ZeXbVRmM4g7v4w+b35/DZFffwp/3Pzptz8A9P8WxmymPnhF+Potbb9+/fWn4fX2T7/9+tPUgiiOvOrr1Jd/h/l3vL7O8xcG36U+/PVZMP+lLupmqTffc2jze9P+j/6PTxvbK7Pwx/3h8+bPmfh8QZunEd8mfaPgT9k4AF3/xOPPL3+AYlMDa6bgdfhZa2Rls41++VFtNl8mDEGJzf8/9fTJMidJhihxlrjdiLpluJ82FlAc4L+Cv60koM5tQFEAJmXDn2rfBlw9rfzm5i91mfm919//800yzsrom8wbdVMPTDE44xXfA57uX3Gz8dNGGQFy32cgyLwv9Te1PwIKQFAOT+eWTVCAx8fm+4TP0W+apt6QPq9/1BZgZtD0Ty7CLzUYmPwyCzZxFIW+FxRAKwARfnNa3dTRG0dZkP7Fqg1A7+9P/A1QIhvB21K/Uqc3wMw6eXPid/Hsye+7A8NNGvXRp43zZB6k/7DxI1DQnzKAhZ9eoTZVBDgGKn5neEi99k2Zpi++KegB1DmLlj/z/z6URPUzbMFsr5o8lQeYXghC5ku9ABfUYbS++fW7lu+eeoYC8MObj/7q7HdLN38O+//8Ur9q6CVPyl+DoSyfFeNP1IAo7qu3KARxXQybtKmi9/ABcfBaHD695fdbAfmuy+eNwFkb7hXbLLKyHDYfqizom6GJx9dsvPzVJ5836Ti2w2cY/i72KQHpMfmfsgYOvPGXV0V/GV7B4Pe3Ns1+Cf/UJcB/QX4j4fPm71qnvwi+h+XnDfoJ/YQ8h7QsiJ5x9/76vJlqIPScI9x8+NPnd7e9uiUKP27qCAw9g+YZoUMaha/lz4h++BUo1VSgMD3pvm/8++atfxvgbyJfvSTpo+Qp/PXV5uFTewfBHL1hA+a/1N99/54XQQp6o2j4CHzyp3x9+u3pyTdHAQfXdTNuBjBUj2Du8LlGJNGzFSuf5g7Ry+d6KsuPL7VXRX/bgrWAOhCPgK5nqwYyAxTZMYter4AZYCDznp//2pUeXz945VvcDiPQy+tfs/89D7zkGbigQoAVtgaV49knATu8t04NdHfeVI5PPcd7+1TsrS17FvLvVf6/z/qaqGCOsPn8zNePm+eK/HHzfXH9uPnW7rw2o/UEOslfnwv7004gCt6+y35vtP3o5be/UeN9nf8HJbJnrXhWlzdzf4SN9+an1htBvbsYGlCpCabqmTQgx4Y7WBWqvzEbTNhH3ZSBCvxU+QcHP1Rr3vT549WU8a1N/v3lWyl5d95T5E1NkLO/DEEzjTCIfzAhuH6LPTD2P/9b8oGs+xr+NTCeD4Bah5EUeCKKSR+PIyKKAgT1ECoksQDB2ABcBzFLhR5C00GEkDgRoxROsmyIIDES+zQbhjQZxgDvLWS/Bk0F1kwAiYUEydAsFqJxFFA+wyBIiNA+joQoFbAIjvleiPlR8OPRAuTku2Vvljxpa/toiPr5ydvvL+8G/v7iUwSQlIlB4d5eAgzZHn3V8rWX2QcVuQLMJJW9Tfr0FB/1deinazh6WDf7t70zRPalzA8in+1dQuRO3FFxUyu8F6dCiA8Fi1ugbTC4YO+gBdURQ+b46nbbUFF1AtzUjCoTKwvDac6uwbWFtKQJcS/LptIcRuPS12bGW1Ap3aXJ3uVHowVlC13Lqb4RakQdLeOYXXqSnrPacZjqmO5gq8EhLg9815yoBVHKWCLqXeujxsFGTCMzTWsItzvjkCIGfNSHqg8c8Xyvw+1lDZtGde5pkE/b6RilkL4qdaQJRrM60zbiKzGpRFoyECu6InRAaREbZUcWkarQP66n+OoTYUpZuynL79jV2idsdNMcDwYZ7JPsES2Kat3VUtWL2YNre7e3FESEIc1sj0pBOmx8mE/OkhH3SAvvlsegg0NdFZeq1u5G3qOiuCzmzfMhB8uvRMdm+wjxhpw4rnZ4Cy5aXzuc5xqWJKm5fy9nOxSDfbca/WjDObLtT64oOCsPNRggeg3P7ClGhmK4qPGDTXu2befR05xj4Zawsd/Tp2TCJEi8RzdIY9tpv16qXWMxpnKFkDGiSvFmDSPuiFVHJ43RO5dUH1oPF+JTNqrZcHEU12f2qx8zHC1dO9qKgbP4+zaHyXkfVtq+gRZOeIj7OrIL8bBKomskzCxtNel2qY9E268iwR2h8OaVNnegMZPyuXNbrLtSQrBDg42SWK32ZapxEA2QDIvl2kPewe2NXRPHnUikcPcwmAfLi+OpCRZLhBKYwZgzf5ATeD88GLsL6QNSwbOEz8Sg7YKpcUUGhlGDCa83KMqaibx0ak8ZN6XIsYUUV3WclL0utUZ2V5Nkb4jBrQiMouV01p9DcUccM1Tbm4R9sF3/uDukYtjp9j3aZXu8a+6PUAv4q441u0PlrnN6um81J5OyG5XapuOc+0S4ZZ4wjFwtWLjXEDK3Hmf4cScGDGQHHM38bZ5rEmeC6Cwumun45yHxQmn3GIuxFl3xUAZabQsoLGhomVdjzu/9xFONeX/D3QELx8N5K2R5kxsuv+zPq6lrrkmY2bpYNyaBPXeRlqHkW0tZbPYhmHyz5uWSXzgfsfWTgV/6k24Kh3jQh/He2d7lTO4qR6J57hRoaKDmjbmnrlnrrpOkcTwFmUN5bCQMuckUe6N4wfTloJR8V3IgPasOen2VQu96zecr6h5QJ3Rozbj1N1vg50ynFbIanX1TYKziajKsJAmHDhLCdBzaow8VryqrSkvHKuSsR/1bG9Ddcd7Z0qUUFqE7P9JD4YqW5orFVqYGmhxAqk6EG1jwVnnQZkixQS1sH6pjCVRs7ZKHkTT8aYDM6Gz6I+5z912vZzQI0DNud/dHHmsG1zPb1lR21VKud5vtDcfP0Kigg6AztbUSVinLFfJ083fO4RDT/pjGWLHzTl639bjbY7xEWJE7jb44NHvAxdRGlZLIsAQ24UwXxeDeM8gKF+d6L02nBYqJgPRls9gfYnZWh+biYpngKIuHM+WV5tbdzr6mx+aipJ4adnjCSLt7M5tTavmewQci5w36XcXWIlRoyj6jPO43GNU20rSqVXcmJ5Rp1bQv5NEfWWavV60e761JkI2CMnsmpR95eaGa9OLo615AlrCh7673yHROohZnZ92mXaaUkAqdheHoa4akAI1cTOOpYk1raZvRXXhvcB6H5CyU4qaeVbltbJh/HKCeoiUsMlU8Q/qMizSHIy+Pio/vDCMnXiJO8q7G60YYjPR6xyrtgIaCcR5XayEKt091Taa5KV5Tdk8dwtiyB37NdgZUBubcCEEr1lUtmPFcKhJYP2VZ8KaBPuS1qaIOZtxMK8TjKS0VY5ste0eB4W2YlTALRzrUyZdme9bKkDLr+eSdTP44yIWY7eN+cYLL0dYXa8XIgKMZRIHFyMWzJs4eKZzuel5W1xtjLEnaJuvFxLEHP55nakcupiBzc67cD1sps1XtdDoy6xI0apNXROJMvXi3786xKVTS2ReHLEsEvD/u7vlcDBzZB6R6ldnazK83HD/lO7Kdtv6kHrZL4Cg2sVtTOm3UK8Ikp2Qwq+rQVgI5XdC72QqkySY4fOgPETfJkcAnyYLmrqyeTapMMCRls4hz504ubpBinHxWTOiyTjw2qB45zPrw3FsWScJdTpO0B7GLEnS7faVwNbPfaaZOOwfZU6Vp5/FuvJd07UJlxq67wlvocp/ujbNTHvb5mg+5cZHELc2ZhHNS8a1YQwcBbPoVFztzHclN04wYBwHvzIAUiWJAsHwkr+LMZr0WnhVxvi+c3lYukahWtq+IfKshcno6+dZyDUjkUQ7C6E9Nibq4XYN9QmneG9YmBBe/+3R4O6A3NPBB+UBIgfCO+KPV3CtBGlZaCVVvhqEbI0qYElKyiMUDTbiFluaAQxlR7qwb5Z5r9lA+GoifmvFybXKYvxC10FtDRq0H4hFLzb57qMdIh8/HxzE1stFQNFZyvRtof2x/L5QkDxVkq+RxmFMGowtOIXoZz8o6NciDyVXNovMZJWTF6nUpS8t52Bbb/AINoFBB3v0WSZJNYN2Rv0CjdFQ4Jm0R0aozpbmHmHQ2Mk4vO86SHnLmZI62gPA2b3aSawLfHq4ldBuvNiH68rDGi360iSy8CZl2rjtdu25x+Ywu98C1OQtFt7aYl6ZQ00Zg3HjdcQ/R0ciq8IErwRZt9spqc94iC+udtRejcrRMgK77Qa2OlHGOmgNKewm3CufhXFQVsz0jK1v33bTvjlRPo2pvOeUuNGJurwb82UaYYcL5ISPJQLIDz7yeTHvRr8WOr3Rc9jXNNzmEs/jUnFfNVA78hJqlKdICt0+UVg7lrSBl9/ZiymjD46tbHC8licFKwyWx69WCuOxsW6zulMmtXb5zOPTgT9cjnRZgoUTX7XKyFN/Y2X6Q3hiyPO0Qoy1uxYDFqboeO3SpV31RomHS25tJT1aueY+qGg5lXLVbpa6uO69y0A6+dPUeR/DFt6JEve7wXdeecAkV4eqyU5Urz6qZo/gPyW/iW2aqljTORSFJvTCsOVg3x8hIjsZIkTWlZEsKa07B4w8hL4i6v0ECq6ueBCHbWGLKHp+gG1AedAwaPiJ3SXUg7aKSGqYm6ABd7xGo0a2s5m1XjARl0yo8VRlaCloyIqXORrOKnmHV9bmMF3sWN9BSIWKJ7/hw4nOBxWVNWmT8sHQUlPbowGJ6Nzx856zE0sExpbnKw/Eq87kfLqBo+DeNNXZ5nHmNEs7kIb/uru1tW0+90DNSsS9FCE3SYGI1yh1ZESoTRXQeRH3gpgNJd0QOy2LeFJVN2I0jU6uoU7nNyE2D792VS4TLpaUk6z6iiWAkdrMufFIQ+fnCHxMeXetOpCw/iyphuV0WxtQNdU0W9RK0y97coVcr0ZM9eli0i48QScDVUqdVzJmeMCfLzBCyDW4r3G8o3B/YIbOLpOo0h6wu9/rK4tsTiTXePLhkUGj3rOh2V/Nw6VAyosPWtfTj1pNmhCmn7SEVllTnjzEE3es8pOcDcTjVjifx7ulCZjnpj4fs0HWJ1K/GcL1RZH++EaW6EuVqM1vqsET7vTNfRtqcF6uPqPOq3sp6NVRHLLfMSXUaSp40C7+7XMEGaNJaR4YyuMLvC7609fnOzY84UgbkNPWptGezpD2IuG45hIjubkgaoiyTBh3VMXLtwRh1jlkJIvtBuGPewx26xrjuLPvykI2JU7Cpwr1dosRRO18c9hKYPn99uIjjEsedr9LoiM5V23toZbETegR7iAGAejoUhyo66x4U8yuI0mC5e4Jg5w6GqvEN3u+vditZw1Lx9yPHsTuKd6Y9NvI0jC2H+ABLbtcfJpbgPL29WjHVVh6zFsaqdyd25Mo1mO9wn7mcZ7MaqHCCXaMuG5WGt2MmaLyS+8jJb4wny1NM3PK+Ar0NdtkGe6lgIFo4kutpaxylR5kssxe25omniS1zDCePvJ6HQDt58REuYjzybvRz7TbqsJCElONnW6S9gZcSg9HcNCLOZKP6Hns+MnF84c280Q/SkTcg0HDclHvArCfOMBRanS/ish2qGHLyIEoe5CLCx215PxxLwUN1JAwFCnMlbFT3W6dnxh4vhWNzKy4BHiqVfV2mx9liCRpUXp6BC45fmkfKIjscL+3zKTCWU80C5fh8i2C7SY2gI9a2+HafDAK8Q/3HCeppMtif5+oAUWSnphoK7bEiksvuRIZ218UUCuNbVRgE4JNUHDh0V2xXGhKVOz3Wp1zC3IySSroPQle4JgVGNI8B9lAW1hhkn4IqehE0DD47CuFjNnWqIOdaCa4yCXPWYjF/Pa3mdY8ISkSBDbVrjhc1WuV1IWV5kW6ChGSJQvH1lpmN7f5IqUTdkdGwr0vhzjbtIZeX/pByu5Goy3yxDcWTYM+JNDdIKH6gYrN31YeSqRF6GOAygKI4XldJ8Sdhda5qlF095PHwKhSEbZcYaK4vBFM6OtgAhYS+Cz24snk7iFpz94ChfZ7pnjZtLToMwP5nwW+Om8Gzgj3KrlUTXwoe9QNs0HQ0OXnqXhV35MhNGn6KIpmw2gaDTIgN78v9mijBxcPrswQZjMQGgLvrOYBqY4fK5bLr4Vt9o1fj4A3sOLJLIqs8ScvG3EeTjGUIhmE2S/lAxMH6APRqenJzHxnlJTYV+4f6IQyckNHNQZWPzQz2vIlxPjV+3LCMh140iWDEPLuqTZfruD04F4xBlxxPOe8I4y0tLwkTeyruPKBeruZ5R9fUcCTAluM0PtAFiegqCZF2Wo7Y9OAV64Kvx5xDXT++7CXsLqHJZAcrVhOneNrzXpjZ7IKxWqGdkElqisM8lLm4Q1yhRznaUekc6rQz3iWE0VC3Po9RLjilNxz1k1YnNFVtwQrgJKnmcmGK15eIVmX0VOyXmwlW1X0RXy6dTbo06gdeKgj3Gu3tEasPTQufUDrZnpcCnwyZdgbFCHt/VILE3xOCSlwWOEktSssf6ipJFWj8tSSdLzNH366X8VhXorEubYzSuzWn0ZxqdfpxuoUtDhppYsgvelmyLqrOuhytN1iXpyWtCH4+crcbtDfORcoq1YpvcfzsnW4pLYlk0J2Y8xmUJFaAL9aO3kmoX9rMbZ/AEZbT0zAvW5dhuVKDe+uYYeekTGvjOstkt5bR9UBesctYHQeqvkKl3NUjpzktEV7zSemJLd9vnQ60dnmgP0Qi0rkrNqyWRpRE0CcQ0bvDLo4rr8xsR+oOUu6SZs34uBbq8QExkHHsdxlMrWuVtK0v9zzP9B2Xz+hV0Va4a4ph3C/9iVSR1IDlKd3bViX4d0gtWb+r6PoUzDu0vF2UgT01lrkdOiasYLyrTekKX5FBHuXd4UrMrFqhsX8WbwfSPSNZbHNkwZ+OfG+6xk0czW6IrjDTQQoZXSnA3jFlIJ40+8bVBTfW/IIq6cww6rNDpgVF4I85BHmJ6iS9J06qfrJR+T5PNblHLGix5Dq1MxOLFbHVzVqSM6MVUm/K+uYCoVLMNn7f62DrnjHK0UT9VVYw9ua0faz1SXFi8OXIiDO1mkhj9XkjjVrkgCYguFjI1BB8jqXujvfkTDlLlkvcQKkChaJxC3HOezjmQM+CTluyCdMKV5eHph+N7bI9zK51RpyBCcgWRSjiiiiQkU+uc6ZRmXGkBBqSw4nC8riHFzvmqXj1aPrR+TxtnqA9k3hC4RQ+6AnGXQAXJxStdjt+t3AjZiEWnlx0khGqE51e/Ag3Mdb0GrqznHGtoSt8iwT6xKTiCjZtd+2AoViJDSydQIzMx1v2EUInb/ZoriXo7EbrKR1XrortYehw4bee/hjCPVqAHq5wrUzXa3O/nI4CbByTx3gktsfVTM78RYsf3m2pJo5SiH05JcNeBHtYT42wte0oNbyj3v1grLg4kzFnjyKrSDsDYWYziZUb2O2MS0+nyXxst9f5IftGn7NwicO3LTKwah7NUhxgJj6V14rptFVGRjHq8WAEaWQ/9kGCn+6sODVVWyL81RqQmocx/QL1M8xE0NZMwiPXWRl7WlAIMVVk2o1kC/N+38kDdkqI3t4nuxm3yKNBMyfSuF2Z811fOO7l48vzVOL9DOjfv+t/Oxb41N6f37T/P/vC/+27+W+nva/nMJEXfn6d6/M/q/Dbx5c+yIACb6cWA3DC+1f+/35m8cu/nxQ+xV/PV76+njqv47ezr9FLnr9IekkjrxzTwOsjIJqWw/NUKM2ef/ts9oKn/f3rrwOy1x8jpVnrec8jo6dDslcrwAxvR3tPPd+PGIF6+Cf0E/ryx38Ba7Nw1NslAAA= -->
