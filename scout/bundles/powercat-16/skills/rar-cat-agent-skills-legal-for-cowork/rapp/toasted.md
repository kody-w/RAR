---
name: "rar-cat-agent-skills-legal-for-cowork"
description: "Understand, organize, review, and prepare legal documents."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/legal_for_cowork", "rar_sha256": "55fe8728e3e7d0cd344b024adcda31de89a431642dceb65e1e6c47267f5f36e6", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.11", "author": "Microsoft", "tags": ["legal", "contracts", "document_review"]}
---

Legal — Understand, organize, review, and prepare legal documents.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/legal-for-cowork/
  Upstream author: Microsoft
  Upstream version: 1.0.10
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `legal_for_cowork_agent.py` and embedded as the fenced Python below (sha256 55fe8728e3e7d0cd…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `legal_for_cowork_agent.py` first:

```bash
python3 legal_for_cowork_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 legal_for_cowork_agent.py   # or on stdin
python3 legal_for_cowork_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/legal_for_cowork_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/legal_for_cowork_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/legal_for_cowork/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Legal — Understand, organize, review, and prepare legal documents.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/legal-for-cowork/
  Upstream author: Microsoft
  Upstream version: 1.0.10
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/legal_for_cowork',
    "version": '3.0.11',
    "display_name": 'Legal',
    "description": 'Understand, organize, review, and prepare legal documents.',
    "author": 'Microsoft',
    "tags": ['legal', 'contracts', 'document_review'],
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
        "upstream_slug": 'legal-for-cowork',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/legal-for-cowork/',
        "upstream_version": '1.0.10',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '284f0041abe996c9',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class LegalForCowork(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'LegalForCowork'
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
    print(LegalForCowork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/616WZOjxrbuX9GtF7cP7WYe1Cd2xAWBADEKCYRwOzqY50FMQjj830+qqrrb3se+U1zqQUCu/Na8ciVZv7/405i1/cvnFy0P+3Zok/Hl40sUD2Gfd2PeNmDEbqK4H0a/iT5u2j71m3yNP276eM7j+8cNeL3p+rjz+3hTxalfbaI2nOq4GYdPACpe/Lqr4uHl86+/fXzJwf3L599fwsofwKsX9Tlh3/a79t72JSCv/CYF77sHkKoBz13cJ21fg1dRnGzenz4McZV83PzHf5R3v0+Hnz9/aTbv15eX5581NZsxizdj6w9jHG1Cv/ODvMrHx6cNW939xwDEH6e+GTb+Zhj7vEk/vc38gdR2m389xz68MfmUxuOHLy8tEMF/2uXLy8/AGIBfPz3vPz1Rug8/f6rae9x/+PkHzjAFRRyOTzAg9aev78/vsIDwB2mebL6eTGH3zquPw7yLAfif9Hteb6K/w72b5Osb8Ye2+7j5e+SnPv8C8r75NgC4fw8LbABmvnwq2rz58M6jb+e48Zsw/vDzP8GGWRyWVT6M/0e4v74BZ7EPQuvDu0l+/vjqvt820Ltu3zH/mW0HAub/RhNA/o3dd0P9E/arZ/8NusqbePjuy7+F+7sJ0L82v/6jbv+rCR83yZcXPq7yGcRdUMWfN7+/hsivP0U/Xv702x8A+n8Lc2qnPnxF+FqDJE7iYfz69defhtfXP/32609TB6I49uuvU1/9Hebf2fWVz18s+E714a9zAX+7KZv23my+59Dm97b7H/0fnzaOX+XRj/fD582fM/F5QZunEt+YvpngT9k4AFn/ZMefX/4AtaYB2kzh6/C3UrP5MmEISmz+30vaU1NWFC1BZM8CvxH0s3X9tDmDYhO2zQhINm8VFdSaDUhMUIby4U/1ZwOenpXpm6m/NFUe9H7/+M83yiSv4m80b+JPPShgFmu94vvA2v0rbj5+2sgjQO77HDja/9J88ymQfwMCY3gauGrDEkwf2+8Mn6PfJM38IXs+/8hvYIKw7aOnBb40YGAKqjzcJHEcBX5YAqkARPTNiE3bxJs22dyzPMz+otUGoPePJ/4GCJGP4OfevJpOb4GaTbpJ+rb+QZ4/6zGQIppCIG0W9/GnzSXzxw1IwWETxKCoPmmAFX56hdrUMbAxEPG7hYfM796EAevINwH9d4/+2f7vQ2ncPEMHcHuV5Ck8wPQjfwSWvAMXgABZ3vz6Xcp3TwHQGvjhzUd/dfa7pps/h95/fmleJfTTp8lfg6Gqnln7J9Nsxrivh9e4A/lUDpusreP38AFx8Jqgn95y7C2Jv8vyebNjzxv2FftU5lU1bD7U31by14yw/+qTz5tsHLvhMwx/J/uU5mM2BZ/yFg798ZdXQX8ZXsHg95/XLPgFCPRL+LpSw39BfjPC5833FuIvo++x+HmDfkI+ochzTM3D+Blt79fnzdQAqjzJgT8+/On+3VmvzohBqjYxGHqGyjMuhyyOXguPFf/wJhClrUFJeBr5sQkem7dGZoC/kXz107QH2gDir6+aDp+6Bwjh+A0b2PtL893j79kQZqAriYePwBN/ytKnt57+e3MPcGvTtONmAEPNCHhHz+qcxs8eqHqqO8Qvn5upqj6+NH4d/13vA+oNGAGhMDxbJJAOoLqNefz6BLQAA7n/vP9rd2a83vjVW7C+1jS/f0359+D302e0grIAlrYGlItngwLU8N9aJNBW+VM1PsUcH91Trrd+6FlBv5fX/871NTsBj6j9/EzSj5vnUvhx831V+7j51me8NoHNBFq4X58r6lNPQAp+vtN+bziD+OW3vxHjfYH9ByHyZ4F4lpQ3dX9Ejf/mps4fQZGzLfXj9yr+bNyGB+gM679RGzDs49uUg7L7FPmHDX6I1r7J88erKuNbf/r7y7f68e68J8mbmCBRfxnCdhphkAGAIXh+Cz0w9j//W8a9ptpXAPo1/BYYzwmgwGEkBWaQZBIzNMbEeExHSBjhBBEgGOFHYeTjaBQzW5/AUYrAojAOKDJGYyokaIyiEzLBqZgCeG8RC/DrOn8KgUUEydBbLEKTOKQChkGQCKEDHIlQKtwiOBb4ERbE4Y+pJUjJd83eNHmaDSyZQ9zPT7v9/vKu4O8vAUUASokYZPbt2sGQ48O4WiydBDUIs3DwltNuEuueJ2fR18Bg5n70jVvhYye0Eas9d105OcgvO5Zd77tcFBw3vqbM1aPLeSK8lGXl09ij3enWhRjqCQV/RrYaPM8kxXWQnMDrNoDTRi1pc0UuWbuMjiNDyhh4eWdpFbM3KCE5+F3oaJ5SnjD8IjpU1NxHuj1wAkX6STNhStSd7+NWVmKYTwjr8BiXHdEXYe4MXjrRV0yhrmWrdftSy3yqZnOPrvOt7fi6SIxyl+kgzdKgux5HRyQbwQwf+z3j3xyNweTC2k1MLXDmwdvJmDaDtWPujA5yIwUW+fOkDz6W5Bkz4gS5Qy5ctDe70YgTlhoYd9AfW4jBFcop5A7NVaPinM4p2fOEAj0mFW5HuSRqq1K38JKwA6ejNWNsaxGlu2vFjEcP1QoGfgj64XBoh9WGlwBEdd5fhBud3RbzCIt0z+cZbFP3gmeV633Vgvgy+iDIM+eijFE/h5c88lY2PUGyiRprvhXVm1dCcC5ay72HkmGfjPpecrWqHrTekIcarYMsYPRhwYn8eIZXTa9IW7GxIccnK4eZTDVPPe8nZWwgjeOexHw8rYJV1eoWsjzbATU6TRda1Y+JtoVl03tUiU/7J/koxkniBoRrLx4qITv2EqeISozpoZXvvGxIDnYnW/hQWrioY2yVkuui9seu7c7hQ7KCXaXU8jCgYtcLjvyoMX9qbGNFApgGfh+0ZHXz/cmYeXU5N7YEY5laJ9e47CqpqtkZh2E+lNOavxe3ew3PIj4T82zfj5CQ+7pypCbP7+H0dsepyu/Vy15SpQPhWm2F6QeZvBWhLT3ElJE6fbsNZxOvtyYe9Mw5CLbbBOalspUfj1EDQW+PaT1Ke36sKpcjRa2L1CZiV1iwLSf2MU3oJq6tRLYrotvqQUjGaopi5LrMYhwrqhZ1be+YbJGQrBmnnY7YrGfY/EBZ9pFVb+oFWjSZIY70/aSdzO3NcLuACkqx0PlkCqvJOfXn3JCZR7lo0wJW2KDSop11OQ2OKkbI3WcP/sNNu6sbY+yt6H0d9wuCK4eH6d2lqM0tONjvAlofTAipp0Ubq9pcUjrz9vq+C63t/t6nj/7OQrYuDDels28P9Ypz2zYcdkZpYIzPYz2Hqa7R7ByFdTwzzhAsQHCzLArlceeVgZ1K7XpWLpm1DLuTVYDljrmIc+MeDU4kZNAI61g/QgkoToXHSO12vLB6rJf7eKUPh706Sc7Mo0I70ELoyZURUMvVW2bQkDoQhx6EXXE9E90B7q2Ll5/jhmbs7kSTpcjtiuJKal6vO1oYEPR2jDFNV0z/xqlsfETK00XAstXO9+qR5gMYWZk5U6+J0RRB6++g/MBAR2XGp0q2LzwJY35+5vdyv54ZTQTRkJH5/pHfvGNvKme2ZQ3UX2KTIwR1lI5pNLSIABFcFWEKKazXh1Em1U3202t1D2hW4d1EvDuyiPmQXd6ZnMeGEiJl6UIFl4eA5nB5bUo5UbzwXjriqW/2N/jElrPESt7KO6E1svdL/mil/X1eLuPd9LWYK6KrLFFt4+oHrzk1g4CsIYRa014njAYJiNaDs95+nM1co2dqiRe9r/PoPiqdoEWzo5L+Wno4wcB7e+eeTseeby+3Kt7PqkeEZ0drWC8/HbLC21tX6GacRpdX+TiCxPyR9oWxymRjVIGLmeTlpDWV5QuOyg1FVkkwThM4dYuO7cpODj6qCoP3rmIyyzEDNSuEeJVJVXtlWylojjtzPZ4ZiyyuRgapmvSwL4NguftmEYwdC51FBBtuR4dQWy4O3TS7qCDULsesrm5pMF+XgnOMc8Z6yBEVTiRC1OF4OqxSZskPhD3sFzY8LRzkREe+CVBY1Eloq99OAR1hNHMcjf56jtusDfkbVnTHcjZtlePFueJaXbbtbTVcPfNR5xba+h7OaGDNTVclzqL2cDjy/eS3GcdrQ+tisW6v1724Bf6dvYsSqHUpCURDbdUYvvQowfiTG95AkYZXF4mjmBA0J0dPUqkNe0eHr3Mqq10DjaWM5z6BIGZbnnwH5SC/sr0yQbPmtlOym9udRJtzx/0QXNJ6ebiQGlfXbmilrSErF/Qw1ePV0nZz7tyS3D5d/OCMMT3ozQ5mZaRC6GZe1fPashyN6V7pi3i5pAinm/z6iMIjko4DG12gtkITnGtGYqhOjzZF7yeozyYkxrxdfibxjrS7fL8gUducamTOMqrhRUm9Y+z9bh69AlJzGht3IGwFfDp5Snhyt3K+XhV+kjvbJeYwPRDlLklKStmaRH8W2yRfD7V7h69OQBvotR9sNmkdQbaqa6XQ6e509rtdGBEmGUDtQ8gKm3daDpJUajqI+925GiQ2s2vrZI9OGG7xQ4o9UqgnsnjoXIEYcIkv6ke3KM3KLBkrKbqR2gzt7wN3SDNMPyr32b7ylipCVorIlyyS1LLuVVEVuNN1Vhk6mvtUxs1DDqfF0C829Ngrl3W2fZeQyikzuCJNY66ZlD1RyZ21pa8qenJbrl1PyKODdqkUrVmq+qnNUzaHcT7tspiVqPRg78ucUz0+72Ic0w3jyhP11ROmfH/hM0zRB4ohBpIVqZRAC5kRfYVps9OBYCkWR2XhJD6Q0KRET3l0uKUpmRHXPWvRstgbwbTTuAtUcjpbWwqjq0TuCaqM+ofjrSorddfeCCt15Sq2a6EZT3w0HJPbueujmVJsmUdEj8g1zrGtszCUd9kn8d390Hs5GRINzPk9s706IY5d+dte50+reCqP+6H11G3ZnanTKWCtuAuVSRBZKNttm2XkZXeAc63ICH9CTnOMKl7J3Ik+vGOjSzUIeYFqjPMChleuNTUvhh5l9hE6XN1y9UVPf6w8dFwitkD3xC1GdaZMz4CUftwd+u4IVk2264wc+UWCLqMszrVGHThTgshSP4XmtpyYjOQvydl+CG4urGUyBl0LnS54oYD6GwyYj7kmIXfk3g5qFhlPEBPF2xIn7/c9k1VpSPcQMeIl2bmIUwt4JCwnPmPqPTfcJT/tmSGyHuuwbM8Hqp5bCvfNRM4a/erujLUzQ1XU+jOHbhsMYIaqMAujfMTgx0GMFdoiJMO57B2y0hRLgLZsup3mnqDGbQBdHmZ6CbYPwewNrzAJi+Ynbp3OAnOjVG60qRrZTYTBWTMITY8RynYt2qbyplK4pZ1VNDnrHJljsugs5yzNTcrPaibWu7snILUpNjV+dITOON33nUL00l1MKhBZi1tzJsG7zg4O5ZHCVUvXzcPUXzO/M6nm3MSYpZ6kdV9MUGXXncub2vl6mR04RdFOVPNzZMvJUamduNo2qnuuux1bLEHL4Pt99/BK7ii400FtoAXh5qrwZo7vyCq7X3Y3I7wRFGQX7f12uy2D44N9wrkOBXXW6rWy9xLCXAOFap1oe5oYTBqM1jAuuseUFyckbYbfRb1xobNhXCWzUU8RMjnrvKtZ4kGQx6t96pFMZVY8Dg7sibqfdhNyU3pOW/dokoWofcUKNnPHnRM9HFck+3mgtBu8K5Kji3mWq2PCxZnbftfdbsd+DvhidWi6391KcyLwTI0VvdHDAh2UVQul3RxsKSx3G2c7+tkBwi9NiY1YVSVjBZvTuvcDlGyusR5Hyz0Hq4uCoZfGpqkKsyfDGZJp94gFWRMGYC/B763AwFMmUGAmITDSQRbkcDXyIUfOCZKuxmVXGF5zlvWdeCkS2O2Ohkyzg5SjEXtLmV4/Iwp9Gfl5beEODZDeLI7EsiYSk4TsNhSp0uOuUMCb3UHlOUi/o1dqUrjRgiuC4OvtvHD+jTgbEwxF55sdPGIoIueGXq1gW9UYy6qSLtKXoqpbG1L3aXgVadMrjuIxRX3zHpxq2Y74HL5DvBtpKR0OB57nthx5KELxfi5K8+EVDNjhh6nUFCUd8uLtKFanLR4c4yjbjcHlxIJGSaW25HEtRa9Stfm0r5xhD3ddTUTkA0ohfuXu7ZFMZ3jvnl336DoHNliho/ZIlXCrc25Oz8V0U9zl0e7mOfNcZgX5jdC8FiypOU1+TvjbJEdv0oL6xRi4vt9AU0Iu2L3g+pBrrJ7VrIOwjc2M1wzaX1t0ruU67SAMlWqtkmXgf4bWsDGJH7DOt3S3VMeJmYV9YWBkGa/bqXK2eX3i032bNSuhkJByIS6pswNbJonenW8x/ZChmJcjlfVsOTgpbNGKofnYClpLt00a9xV1H6NGVZG8fGjJbnjw7AXPvYvJO0LRUrrnEWOG8a24dltlTBsjlx3aplbIUVGSgerymk2Eq+SkWu5gN4sDB5/yZS+I5nC4gTyb7oNi8jM33HqJWVu/z1HRnpJ5cUKut7Cjl0BBepkMkVZWwd2SIh5uLVkDe7xag4KjUye1Rd0PnJbNeiss3LZaU5iPoh32cNEe7/lDzGaL1ccRG5D8PRiXBc0ibqUSwbXrvpVx6D5UZne5ohYdNA+SnXx2DQIL7NyHQxFRVJ+osW7O55m+OuL16nsoolloPB6VbbJtLZKzeY6LsDvi4HoyxDKrAU2ECLlQuv+QUibeHSy+RFHyRj5qSaT3MWGBXeUIe8KqN8S9d9GtDjan+hXaSSTq4jZ1ODegjhDReSJbKdKlG32ThnuIjCNjBOZ+z/CMEg3naQxHRh5NJIa1JVhUtqfXmSpaqUZaLCu1eagKYY9cdw3KrheU7CG4Z/FbSlgt5fVFqMGhmXk43SQdTxMy2WkVmadg+8JGGd7YF7peljOZt3vb8rvc49H9LUsu03LBxfaUhj2D3iByFcMLLIF049LrKYCVYltcBHlCVszWjnoVcyUiXxPi2EX6Sg73jF+ttePlk6mYWdHR7aU5r5xMULZJbXMC5akW68/XRxCAvQCDX40q9IsB6XvRM2nLHZykzuihdQZWxYt97ea5sFeSnT5Hx4VB6ga5xmhu4LsMpkq4OsCnRAwfsaWPF9KJxUdr4GML0aoJsxivHcmIoQS6W8+gxHmMS2eYN3jnao0tqKKtvI87BO4iouuvPErFotPCqWJoi5+SbaYtNK4e74YEioMO2vvTQ4klhTSnHaouAUaKoL+ssluRlZiBjIy4xZCzixvC1vT95TpDBmvaqKlc91d5BjWkXLc4cVuzKFKqyopFb+bNUuGpaJDOFVIe4xlIrboXl4GaSs4H1e8lKUN5/+jVMy7GjdLhWQ8aaExFirxWmQarV6op2lyrw4H1LfOWhg+2athtr7VDeukcx6RxxoEFLjnovOTi5yK+M53DGGKm6aNORqeIVNq1PYRHPLkUDwrflfRY+MCg0nJWt7HFzPkpkay8gaTrgBwGyvGu10pUtMca7viDzbsIulVKjFghP8PoVWkHAla4coxp67GfLtXo47sHfVhXkynyx3K85KnmVQuiXiqTT2pokg++a4cpSYKtRzryiyjz3BBqdykScxIZfHauMwZnOYXS3QxS1KunQ6H2wMHO7c6tzeIgW643GzGIRmPYb0WjbPFGsA9bK+Hy1uyl3QpNrbTE0K6nfZdep4mh6yC+n+F8kC9ttz+IkJPwigujoLjsQ4u1Ela1mu1uofdrHLJdxzDU7GGUjSqrs9/6O3wa4DvMSyvOkU0bm0wYR0FtDOiEZiNjrvmVRpNJqh50sJjEWkkMtizXeKXBPjqdk2bP3qEMuPc4kobQyJRAnIMASa78yjY4SyjEGRJug1AKLGqgjNiHhz7V8li5BS2/y27kKJ7c6Xa7zLl7HS5aI4RbVIZcRAoy1eKsY2KqTCedxNNqzLFiML7KT2dUYh6g7SDhZAT7SpZRTf+KN0uFn9uR9ixiVtqtbIx9sY3JitkXh4Sld6sFOTYfLvSxb7GblMHqbo4degtHCdvdxYpFowXqr1f4dtCp5rQwAl3wqC413ryETs4dcxwf7dlkYg5m3Yudp72iH1n25ePL86v/+xHLv39Lf/vs/ql7PL9k/3/7oP727fvbEerrOUfsR59feX3+ZxF++/jShzkQ4O1UYKim9P2T+r+fCfzy78dvT/LX84uvr0e5y/jtaGn00+d/2rwp/jxjAcO9H47D84zl/fTj69tByZP/+9EcYIs/z+bQlz/+CzkGVIERJAAA -->
