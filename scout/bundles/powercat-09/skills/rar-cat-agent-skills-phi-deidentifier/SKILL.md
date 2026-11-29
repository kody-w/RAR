---
name: "rar-cat-agent-skills-phi-deidentifier"
description: "Redact the 18 HIPAA Safe Harbor identifiers from clinical text (or produce a Limited Data Set) with consistent pseudonym tokens and an audit manifest of what was removed."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/phi_deidentifier", "rar_sha256": "77b48fe098a6dec2baf3dcc034e398f412505f61d6996ffd77a77d54ce38e7c7", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.1.0", "author": "Rafael Lopez Alcaraz", "tags": ["healthcare", "hls", "phi", "privacy", "redaction", "hipaa", "compliance", "scripts"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/phi_deidentifier`. The original RAPP
agent is preserved byte-for-byte in `phi_deidentifier_agent.py` and in the RCI capsule.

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#phi-deidentifier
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `phi_deidentifier_agent.py` and embedded as the fenced Python below (sha256 77b48fe098a6dec2…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `phi_deidentifier_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#phi-deidentifier
  Upstream author: Rafael Lopez Alcaraz
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/phi_deidentifier',
    "version": '3.1.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#phi-deidentifier',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '3f01dadc878ece3e',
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

<!-- rci-capsule:v1:H4sIAAAAAAAC/9V6aZej1rLlX6HzfnD5UVWAAAH11l2rEWLSgBAgkHB52QyHQWKeBHL7v/dBmZVl32u/171Wf2llZpUk4sSJ2BGxI47Qby9e3yVl8/LlxfAiD2TIrqzAA+GzwGu8x8vHlxC0QZNWXVoWsxAIvaBDugQgBIsoqs7ziOlFAFG8xi8bJA1B0aVRCpoWiZoyR4IsLdLAy5AOjB3yAYpUTRn2AUA8ZJfmaQdCZO11HmKC7kfknnYJEpRFm7YdVIRULejDsphypCtvoGgRrwjhH+L1YdohuVekEWg7pIyQe+J1yN1rkQbk5QDCz9B0MHp5lYH25ctPP398SeHzly+/vQSZ18K3XvQkXYPv9kL5zCtieKGaICIFfF2BJiqbHL4Vggh5e/WhBVn0EfmP/7jdvSZuf/zytUDeHl9f5h+jL574dKXXzt4FXuX5aZZ202cI692bZhu7vpm9QdquSYv48+vK75rKCvnnfO3D6yafY9B9+PoCI9N4cyC+vvyIQCS/vjT9/PzzrKX68OPnrLyD5sOP3/W0vX8FMF5QGbT68y9vr9/UQsHvommE/GLqovC2VwOCtAJQ+R/8mx+vpr+pe4Pkl1fhD2X1EflrzbM//4T2viaTD/X+tVqIAVz58vlapsWHtz0aGM7CKwLw4ce/UxskILhlMGf+j/T+9Ko4AV4I0XqD5MePz/D9jKBvvr3r/PttK5gw/zeeQPFv270D9Xe6n5H9F9WwlED7Hsu/VPdXC9B/Ij/9rW//1YKPSPT1ZQ2ydIB552fgC/LbM0V++iH8/uYPP/8OVf+3asyyb4Knhl++le0vv/z0Q/t8+4eff/qhr2AWAy//pW+yv9L5V7g+9/kTgm9SH/68Fu5/Km5FeS+Q9xpCfiur/9H8/hmxvSwNv7/ffkH+WInzA0VmJ75t+grBH6qxhbb+AccfX36HZFNAb/rgeRnyxz/+gezToCnbMuoQMyj7DoEB7tIczMZbSdoi8HdmjQZAXNsUAvsmB/N/jvBsMaS5X/9n4HWfvBiy1qf2lmZZi1VJ+kv4ByL79TNiQUVlk8ZpAYnX4HX9a/FcMm9SNaAFDWRIxJ868AnW76f5CZIWyK//quqX56rP1fTrk3jTV2IzBHUmtbbPwOfZfCcBxZuxAeRmMIKghwqzcqb9KIUE/BG61ZbZAElxdvVpOBKmkDa6spmeuiEcX2Zlv/76q++1ydfilYVJ5LX7tBgUeDcH+fQJuhFlaZx0XwsQJCXyw2+//4D8L+S/WvVUPu+hwwbwBja0cGMeNAQWT59DMRgHGDnIDE+wf/v9DUyopgANAkMz4/K6GCbfDYTfkDUV/tOCXiI+gIhCNPOqbDpI7UjafUbUCHm3F246X5rJPylh7wpBBQqIeDBBrR505x3JouyQFmZYG00fkb4Fz11/9RvvaWIOq9jrfkX2gg5bTQkbbDmb+RSCi8tn132P++v7UEnzQ4usvqn4jGhzuiEV7PVV0nhve0Tea1xgi/m2HCr3kALcvxZzGwUzVM/cf4UHCkFkgreQfppjDrt4Dgs9bL/t/ZTx5oZoPRtj87Vo3/Laa+ZQBJDn4aZxn4Yz2//nW0q1Sdln4RM/aOms6S0K4VtUnjmoKyqyBp++py7ytV/gBIX8/zOwzG7wsmyIMm+Ja0TULOPyCi/U/1T+OqrBQQKBOfZaSt+Hi28E8o1HvxZZCnOlmf7zVfIZlDeZV27qG+iKwRtP/TAjIGiz3mfCzgnYNHOqe1+Lb2Z/hBA82QnGDFY3zP456b5tOF/9ZmkCS3h+/b15PwPczFjMJYNUvZ/BhIkACH0vuEGrmrno3oIGsxe8YpQGyZ+8QqB2mCRQPwKNSGEZQVJ/QqeV0E1Yb88gvounM75vAQyRBDTgM+LMyMPcaWGxwolploEo/PBUheQAYgxNfEe4Tbzq1ZiyuX0z0Jt5OgX3P+L/dul7nj8tmY2HOr0QpszX4j7zbAjG17i+W/kWqTkV5sp8LvpzsN88Rf7YV/7za/G08J3aYdZmc0v+AzQwi5v8NQtnvmoh5+TgLX1gHjy77+fXBvraod9t+YIIvIXwr+T27DTIh/xbD3u2u9OfY/IFSbquar9g2LvY5xiWR+9/Tkvs39rWP2Cz+fTHZvMnla/ef0H+6lDyJ8G3fPyCEJ+Jz/h8aZcGYE64t8cXpC/eGePDH56/xesZDxB+hOw2UyHMljk12wSEz8HCAN8DCo0qc0h7M84TbJ/vXeabCGw1cQPiWfi167Rzs7rD/vjUDSH/WrwH/a0gIIsX8dwi2/IPhfpstzCErxF67wbwUtHBvcN5+orBfMjJZndb8PKl6LPs40vh5eAvDzczx8NEhHDNhyBYEnB86VLwfAXdgBdSb37+5/Pe4fnEy14Ttu2gXV7zLPu3AvDiZy/5OM+uBaSM+QQyN7JX0ofnJq/PutnObqpmw14PPPOI9D4//fuuzwqFe4Tll7lQPyLzrPsReR9bPyLfDhLPY17RwzPaT/PIPPsJReF/77LvR1gfvPz8F2a8TdB/Y0Q6k8RMK6/ufk8b7zVOlddBojsZO2hSGTxHiLltttOzvf6723DDBtQ97JPhbPJ3DL6bVr7a8/vTle71APrbyzcOeQve20gIxWGxfmrnTonB/IcbwtevuQev/ffD4tsCSHJweIErGMan2AjgHOstQxAsfC8iwyDASQqQHBtRxILG6WhJhEuOW0ZRyDAew4Q0FQCSBUzAQH2vKfvL3P/T2QjGCxlAUFBT4AGPpDjSD2nC8znOZxiOofAA+GTos9+X3mBNvnn26skM2/vcOiPw5uBvL/6SgpIK1ar860PAUNvDFsx1bM7oGWfHDOuVSvLyMNGCjbYGw2Xx6PHbnhHxPeAOccDbhKEu29TM4Y/Y1cvlTr+ZUStiJkPf3VNqSI1PbISHSQkTMKeD7O7RSAkZ6nFfRKlCYpiMMeIICro3EzzcHrbLbDsSmdeGW1XU65OvepzttKOYpfV4dgAVnsucUYmDWEvWUNTolnPdqUSlcydcI0orqPyehVlWGdvlfgS6SdbppSnjVMRv+WUp71J3XV37i++GDtVektuhlquUsQ2zSwT6fJEDkxNYzzEOrSNdjbQLZFbYu9J+k6vXEmX7CuVwp1ty0hortf1yEaYu2it3cn3Ld6Gt3Fo0P62W7MNh7yjAGDdFM2/yjEv6SCy7Nlz+RLZ2AntVxEnVqRCnoAJDrxe7oxW4utK7qw4sF5twdzuE1oXcs6NumoK32Wc6tvONhjXAmCkXzXFRkar69rBVCOsqaHu+uq73Y0d7BKyRg2RfamJRc6O3IYq9sNpRJXZiDjv80tegKChjAltxoNG7jeL4Ge2kRjH3EKwss4s7aa2j1NX2mHLydmlrV50rDvurhFXbM8hMGcdUzq62dY9vRI+AwPiqw7H5o2yMi7+S0sUWJOiGxlTdnbLIYzxTPcogis4+dT6NLqHgAu+AGN9RXbwp1ftaPSjZ4k6X2OZmkLK24LOYfoy75liVVRdMiuEL2TZX25aQq0a01SlfeH1xOjxwH8NptgGy7jajUOnnRKKqR73mmFEb9VY/nqbrfYwjGsPihaCu0iAi9znMCWsIC1HHmEVIyglMA5s53M4F1Q2PltYt1snOQjFeLWO32mfoYb2T3VVrbKzGTgXbOAn8dK/idpfuJUrpC40peWW3MBLDPNdJutu504YVYf9uB+vYG1CZ7DBXj6/H3laTwpJ1duMEF080CWs4qXW6uEu4eNz7ni3x8nJyRkeJWaUiCC4adHLJ6aSvobuuQ9kBS1bT8cYvU/qSsZpVXspor8XUWq2KXXViSrlgDLkdAunmbx7m2jDXywfgCtlPagi6fcp4vznysBrlY/UQ7fTm6OlavxXXUOIP67y0eT9Ps/Zimrp8c1pxKgXgXeulg+b0qrQMn752dg1hNa9K2U5HBairpop2hhimlW2ymSZq/MONC3eyTx0RL9CkJO1aj2XzoXJ5uQt5U+Ha02ZoF3esMT0ULEHD5zVZk6Oz7dZCc1wvjGGz29smbd+csV7TR84Vt7zclbjSOfC3dw839hG0cmmKOUosrm5ndcDo2EoV4sqJz6a8X92ux9j1+T65kNYNI7qKJuj1VTAYOvfdBxaVYmwGtIB75O4OWvl4kC4aW6T2Q2jOHaPKljaWpyAernJaOIuTRXuUAmJ7a8T7SexRp+8mcWL1Ah+srJg2p8NRlgncXW/95lKOY4FFXKsCvK+MtX1k4p1W3HcHa1NRxMavpQdrSmcxt1Ml4rk1usPvx9VWxwLlEF59yhOwdMNer8MQbo9lN0xYbiawzBW6NWJiqA7Wgu+3Zl0I4aXU0pvM2INE7XfJEYyckC/uV4GtMEk9Z1Z3VZerSarHWogLuyPWJy1szrtTrARN5Vjrdat7V4ypRTCaW9QuAn51dY63Da34hQTKMZF9mOi2VMVLI8NHAuMdNezi1ruawU48NqzFxdIlWMipJmw301hOAuEWwmGviOQJy4xe6VldFPaYoQNBt440aube0LS+S6sF2Jm9uiK0yzqzDhcJ2zV8yNW8SQUOPN/E21GWop13aR82vpNWpKSvUyPtRbyNWoHGZAVvypHgNOeuyKqtLO1xi8Yb52YCj99sUPQU+48BD4JNvXy00yFUC9t3pWyjkSG6hDwtCju+ulwxVltszxjJUeSyDq14H/c2WW0By5XcRZzu4Gi0FTqspPFIn+jVQfGz+3p4HF10yyY9d8T22RWddk56sFLrniTJzloJZVZ2xdpbRcTOim9ivwpl43aRO7k2FiAI3WtMHy1D0Ua+C8Hmtrv14cgbw95WXcj6kg6CXaaEG2ozOvRk9sMDZHn/GPpI3Fk+kMnT8aLEy/bYTLt0TayPXlLRYphcbG3v+gfJCqrm1lnSFDIrfRE5Lo6a5P6KShTZ0ri4KT0im9Bp7JyIL5taudnYZly7IX6k0lVV2OwIxutW13WsCwxQWfTxhNprSXUNnT8tBdF37pGCr6xwu+DvQG18ZxzF9Gz29QOrbSM3UMdY1EEtVPCgeCn5MuZOrbPOFRWjLo9EzVQuG1cqvwo3oT8FwnAjwmmTqe4mk70J1fsldnY8yjrqYca71mZcHc/52tiPjnOCR9ILWPvXhRs1mS+Kfk5bu2XWV5Hb+tvsdgzIhdivU3nRk27dFLSiMacql0fRbgqYnoORxsV6K+4WOLc8No1BXh/7VbxXlULmE1iRTtbwqn7MH/dHEqXmrpDStWaElb4RsBXLHzIxvmRc5ho1ph39rBBOtI/eo1xzEnHb286W9/FlUqjL3pT8SRw2w4mQc1bBB8wTE1Ul1uzyoN/d4RSvOgv3Hqu7aBs3PNsli/WBNC+HRRkkGGXVj63d0dTFPTfejZKsJX6h4nWf345HFKhpapDshZNVfuFQK9Hfw7c2l0FYyvZm4wj7VpVvIzjTCy48x0YLHhIm4PQ53RC37aoTQIl3tu516/N6YyenlW7fDiejt8ut3kmjdBMJN75StLx1znqQ3HUnTq7SadXEPqPsiPNK5i51ueuCks9PTCWtlukDTmF6dhUTL5EyjYLN+sqIhO11p1A6j/WY591226aAJ1uNsxRxyfbKfgHtiWTiZJmFbtn31emWaZlG7r1tEx15XD2uRrMzdtudatS4KZkiU0PGIlYiHJp42VxUmrkmSgN/XMR9ltFLVlXFNKLMm3DCJZvYB9PW48f0unJ4WvN7X2O8drWzuYm4K0fVt0Xb36dugBEH+25WYghPhNE1EqfmJBgiySfLiVpk2a6nlX3X8J53n2zUu+1T4AZ27fpOw5l10ERWtOq0JTxnnwOnvl2D08lC3ePplgRKl28uybB30WSRq2W29xaoebx47ZaQDxXYEvSWJ2WyyaMy3QkK23lHJdq7jpWCLqZ2OA4LiNE5VpucAVDuTR1OcBodAPlQ1cynjGNxGy752nnQ0UY5qItbkPZ5bSjX6twW6MPbLU9iL2DmkSRQNoe5lyWtoIrmQIZSfrom7EWkpAUlSzsyCFqfj24T2jRLeXAeRLmoR62teCj0qNQt6nWLLAhkrSPhSCl1t4EQHQ3deHGywG6TFth9FhzAst0Od+9eixbjCJLD4EM1kaS/lPnYcKM0uAvUo+mrVGcD85Ca7jlxkkvUCDG51c53kDZBdRUFfmOYRenqW8xmN/LKuSq8LEiptjqKS145y6C0Kq3fLC+7VWaxo0iIhbzmM2Mq+Eo92+GBX/DN6cFHxmClq7sQeGXvj+uecb3txiVHW+T3u01xRtvHYto4pnChOj93rS0XFcFOL7ykRsdrNh2HrWeWdqiOZnPOGIhAsscprfQUa3IoOAzsBBEXCWzJbEFHGuwjvqOhW16kmCXzrZ71+aROdc17gySPYdHknU4mp0JJz9L5/iiHFVVWHmeS3UZfg66p1mKWO5EkZhfzpN/ZzLuWgOr0aBMLFnF2hGzPPCpRMPr+KNunBaYKmMZR6ePIeL14aRZb4Xa3gkfox9bJLkyZPJ8naWrqBp7BG8zzV9jNZ/L+vtv5zT6d6kQKbM229qFM8VePasLS4RNtmXKGTxjjppUi7WrAfkXZbTE4pANbZ9g4rr5gTktr0U9uw5UkzeGFQxANzSryAOjHGg72G0fzsVPCFSwc453APTyEi6JS/Bo/l5JHhR6uDJjPjyzDXtK6nRgyXpWLLNSwOnebh2wo4qIcF7hwliZsh/abeFWd8e4y8Bsnsh/E0pbK88QsieiW0Z5WjGUAaCzuD3A+7C33qN1Lz3owrcoUIquJlH9w1gJXLTKVVYZYv28WRJOFq9W95qqeQQ0spKui20W+JoeL42Ur8jJ3srr6Lnor5d6lEpNc82PR1QTPjBx3lLaHGL9fKEmhpQMXXzePh8iuJPHa5tzR4g+Ti0GzxuVaL3iLpQ5n9b48bZoTaRD4rnFj38NvpeYN02IAJ3WZ5IbxCPHUtSMe80y/VwJyuOhXNj5uRTnQsVVH0DauEOJepzFedO8qy2mrc3oemr7e2uNErYUh2ZzZB9OgqL+++XSs972XUh4HUrtWRsK79v7Z8wp0iOhxul9XTbsqjYbfGxuRA3qy3h8Y71ESQ67mcYUuCCXfZ9RGarcss190EZgwbV0y1Zgde3YQpevBoW/gQfRZx6V5uo6bMo2K2H6wdjd2x1rs92C7EIuTUNwMlpWNkZWK46rawjExdu8POPeiSS+A7RI914LL7drB3FolzW7XvLVqzI1E4dJpkhPLyYrU0XeHo3UobjUptMtNqiRGg9EXvcDQyQwTeVcOtjQ5pYT2+2DRdKGUbS8quFgnXafd+HICCrDCk6Nz+TE7S/WpCzE9bai1mTJHCn2QmzAINNJeqD2TagO9TI1LTt/2G5aMmR1wrEVsmq4AdqdNqmH3YoXKy+Wqu2GDE7D7nJoUUQ6JxWqIwSqKZMXRCCVKcKMz6GDlsGSFOuzJlxrdv0TtfjXFTjjiPkM2FVpqUt8RZwBPtpjNpQu11Y6XBdhTIK0lcCUeLnVv7nzZb9fX46MWFzWk7dOalvWlGuXdSRhzfUWxt6mWq0d3TyRb6zV2z1GxnAwhehlbVVfyPnoEZD3SpT8mHNtc65VIk1SgBbqCErXS8VV7hcfWebTr7sfyrp1lkiqSsEw7SsnODV1CkKjkBG4XOwIhZgrCmtiNS0nYNRrUaYj8kjYPRBotomaNh8vycDP3eU0RXAzNc0LOoWQLpOjRW29DXFXNRby7hO6o9GaIWZU8yGJiV0IlE9nhBnKZc0i5OR7jmlsSbuhi263OPIAqkvvNirqNKNFM4slzMEspt/f+WAfSfkep+JRQLB0Zq6Smbymj7sbN3UENwj+X9EoEgWexwDj5KBzd64fLTbLlhxePAQyPrys7dDpweawwOBpPLrMXvT4+3+McBOkp2KqRs2k1nONE+bq4gDFBz+o1UhXeNtDjwB7g2Gx0MmFHuVPqStKgzHXHluheP2oGVlOPMmy3m4tB2M2IebDJZ9fDmSMU79rINYFl12VFmkKWRkpG0WmN8vflnahXt4kilWg8rOOjzZV7HOU2h92Gimp1wWxO5KZvLrad1pZULw7HEnOIO/nwR+0Uqv6Sc4dDGrmU4DnJ8nEchCwuGVZJZcyv092ucdrterJC6hKMfmtlNzrJ2+vVxTy6AvRENlzgyvYKsiIliiUDjwTyEKANnmQoEeprJiEM6aDD2HX2AtcU6+CJ2uWKH4HNW9fYx2XVMfxL2ZwrFvOGeEVWQxzSbYnpCcBTWr5eboqwZA6us7zhBiH1R+/QKyilmA2lWQAI9Xp6RES4wiuFXpodzrTiODJ2GXeFKe0ssRqT8ubDeaouPVTWOzvHtgd6aXlDW17Xa7xy2HGpDbJdeeclQ212rLbXh9UOzU6cIC/Lad2kZFZbylnCObVG9xdONYWjk9GpuLotDsJFAHEcePJu5eM1lotrdSv5MQqUS9WNAbu8W2KA8us1Kd42SoMpey90tZ6geR2/LPOs3XMGI42UUqsPnW1LZnlnN2c4/HMOmNDl4g7wNZMO1Dau7ERkM39jkDrNcecmSU5GwCvBrRMxylaCiK9itAwVMqT64ZRXB68km8DmsgE9x4BDd+M+ZJbs9cFVQcUVGiihn/fogcFh4OoMZB9vo0NZRY+LR9CLA0h1MtfuAX7dM5LZhYLS0JJYNpYr9sN6HQ/4utWYa7p6sJDIjwZPBssicJv4kApCxZQbIdkv+zw/dXvg9akPOnhCENlw3KHnh+QbmrmCg7++xstiEo211wRLlLowj/IoMdiY330q8pkQW1icvz5eyOZRFFLRMcmZHuSUjSWIQ8+SzWmvZ8epoDZ39s5t601/CWMbZ0LoWXc961sSxfIoxiGJx15LDdZJizgxDf3qArbRuFz2V6YrqMN2PJaGz079uQD6SjeAu9zCkZjn+X++fHyZ70i83f/5229yzJ+y/z/7sP/1c/lvt3if92CAF3557vXl7034+eNLE6TQgNc7Fm3Wx28f9//r/YpP/3qTcBafXr/9MN9qHrtv9706L56/5/eSAC/rksBrABRNsna+I5Sk879NOnjB7H/z/EpA+vyKX5JWnjffLirzKkufXsAdXm/rzXa+3V6E5pHz/cWX3/83rdXiPjEpAAA= -->
