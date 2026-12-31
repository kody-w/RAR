---
name: "rar-aibast-library-license-renewal-expansion"
description: "Points to \"License Renewal and Expansion Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Streamline subscription renewal management and expansion planning, turning risk into growth opportunities while increasing win probability."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/license_renewal_expansion", "rar_sha256": "45a9dbbcac28d2cc6b4d552d3ddad04e44af565e53a1a7e17da72c42dfb85262", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["license", "renewal", "expansion", "churn", "revenue", "saas"]}
---

License Renewal and Expansion Agent — Points to "License Renewal and Expansion Agent" in "AIBAST Agents Library" and doesn't do it itself: Streamline subscription renewal management and expansion planning, turning risk into growth opportunities while increasing win probability.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/software_dp_stacks/license_renewal_expansion_stack/license_renewal_expansion_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `license_renewal_expansion_agent.py` and embedded as the fenced Python below (sha256 45a9dbbcac28d2cc…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `license_renewal_expansion_agent.py` first:

```bash
python3 license_renewal_expansion_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 license_renewal_expansion_agent.py   # or on stdin
python3 license_renewal_expansion_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/license_renewal_expansion_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/license_renewal_expansion_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/license_renewal_expansion/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
License Renewal and Expansion Agent — Points to "License Renewal and Expansion Agent" in "AIBAST Agents Library" and doesn't do it itself: Streamline subscription renewal management and expansion planning, turning risk into growth opportunities while increasing win probability.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/software_dp_stacks/license_renewal_expansion_stack/license_renewal_expansion_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/license_renewal_expansion',
    "version": '3.0.1',
    "display_name": 'License Renewal and Expansion Agent',
    "description": 'Points to "License Renewal and Expansion Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Streamline subscription renewal management and expansion planning, turning risk into growth opportunities while increasing win probability.',
    "author": 'AIBAST',
    "tags": ['license', 'renewal', 'expansion', 'churn', 'revenue', 'saas'],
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
        "upstream_slug": 'license-renewal-expansion',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/software_dp_stacks/license_renewal_expansion_stack/license_renewal_expansion_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '2106a9c4fa651503',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/software_dp_stacks/license_renewal_expansion_stack/license_renewal_expansion_agent.py'},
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
_SPEC = {'archetype': 'convert', 'checks': ['Record counts reconcile between input and output.', 'Every unmapped field is listed with its disposition.', 'A round-trip on the sample is lossless, or the loss is documented and intended.', 'The conversion is rerunnable and produces identical output.'], 'confidence': 1.0, 'deliverable': 'Converted output plus a mapping table, an unmapped-field list, and a reconciliation showing nothing was lost silently.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The input to convert — path, URL or payload.', 'target_format': 'Optional. The desired output format.'}, 'refined_by': 'rules', 'signals': ['word:into'], 'steps': ['Characterise the input completely before writing any mapping: schema, encoding, size, and every optional field actually present.', 'Define the target contract with the same rigour, including what the consumer requires versus merely accepts.', 'Map field by field, and write down the fields with no counterpart — silent drops are how conversions lose data.', 'Decide the policy for the unmappable: fail, default, or carry through as an extension. Never drop by accident.', 'Convert a representative sample first and diff it against the input on the fields that matter.', 'Run the whole set, then reconcile counts and checksums between input and output.'], 'subject_label': 'input to convert', 'verb': 'Convert'}


class LicenseRenewalExpansion(BasicAgent):
    """Convert agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'LicenseRenewalExpansion'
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
    print(LicenseRenewalExpansion().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+V6WZOjyJrlX1HHS2U1WQliJ8eu2SAkJDaBhECIymtp7Pu+U1b/vV0RkZlV3VW3e8bmbYgwC8Ddz7cf/zCP316coY+r9uXzCyvsWP328vHFDzqvTeo+qUrwWquSsu82fbX58iInXlB2weYalMHk5Bun9DeHuXbKDszdsFFQ9l9eNkkJpr6hvb3rNnLitk67gMHnEr8KuvKnHvzdJD347YI8/LzR+zZwijwpg003uN9V2LTvwgqndKKgAHivIMF3uXXulGVSRh83/dA+bzZt0mVADaBz1FZTH2+quq7afiiTPgm6zRQneQDGPSCwe86fgMp1W7mOm+RJv3wCTghmp6jzoHv5/Os/P74k4P7l828vXu504NU3R7z74bsLwDqgSwQm1Avw6vO5Dtqwagvwyg/CzfvTh6fFHzf//u/Z5LRR9/PnL+Xm/fry8vy5DuWmjwPgdafrA3/jOfU33TZsPjlLB9zytLbbOJuub4ERn95W/kCq6s0/nmMf3oR8ioL+w5eXCqjgPP365eXnTdUCee3wvP/0RKk//Pwpr6ag/fDzDxwQjDTw+icY0PrT1/fnd1gw8cfUJNx81bUD9y6rDbykDgD4H+x7Xm+qv8O9u+Tr2+QPVf1x89fIT3v+AfR9S08X4P41LPABWPnyKQWJ++FdRluNQemUXvDh57+D9eLAy/Kk6/8PcLskKuuq6z/8vIE2v769iwPHBw5899LPH18j+k8w/jb8Xczfa/LM5/9bJd7tBQjfNPjuzr8T9xr//yTtWYXdj4j/DyX8FQb0j82vf+uBf7Xg4yb88rIP8mQECevmwefNb6+59etP/o+XP/3zdwD938Lo1dB6rwhfAYskYdD1X7/++lP3+vqnf/7601B3r+zzdWjzv8L8K++/yvmTU99nffjzWiDfKLOymsrN9+Lb/FbV/9b+/mljOnni/3jffd78sYSfF7R5GvFN6JsL/lDGHdD1D378+eV3wFYlsGbwXod/kNW/Yu3NlwFFtvjm/0eyf0aQPR6vhyN7O+w3h/Pt+vi0uQH29aqyf9XgdYsEczeAqQAvJ90fCHkDnp5U/S2FvpT5m/3/621m+Cr+bc5bWIYWMPqVvb7iO8AF7Stu0n/aCD1Abtun3s6X8luufgQkDxL+1f688jKwHFj7TeBz9JumsdPFz+cfhAc86lWt//TilxIMDG6eeJswCHzX8TKgFYDwv4W/rEA8qvDpMy/+k1UbgN4uT/wNUAJEcQPy+dV1t+9G/iHSz6Vp5b4aVH/PqedbAJYDiODja1y7507WVWB924HkAHABMHQBYx3YhT5tzhXwIYhZ2FbFD12S5+4HTPQHD7giDlpQ2m/uDerumWWO7wMHtsGXEmQkKJRXid2P6HWxU78ZWrXZ5gPwHpD65OoCcPebsCdeEfSO7/TOZnomkB/Mn96q/Y1ONu9x3nze/GX+bz4UiddWXRX2rwVq/NmVnzdx39fdZxiOkj4e3E9eVcDfV8BO4oKt/xfnFfKXd1Gwm1cuXICcgd8G4P/91/OeEICTg69+/bXrQaA7OH8r56/vFfb1e0m9TfgX46/Yn+rlT0a81cQ30/809J6qnzfbT8gn5Dn0SiXAY+/X540i3J6uvAZv8Xm2OACwKgCleU6eLxt32byRQgd/mwL0iNogek5+U6kDOoFUDV5z5hmwL+X3FHnPei8G7VjQfXzm2I9qfGbeM4Xf+B9UXFlW/aYDQ2UPZPvP3SUKnl3gu1NePpdDnn98KZ0i+JfdX+20YEoPHPDsFkGKApp+stDz6TtlPx/+3GPfY6d/Fohffd6A7fjjK8t93HzfKT9uvjU9r61pOYB+8tfnxv0UCaaCP9/nfm/g3eAFdK79Uj9VfusRn5vD+6b9X5V4Ml5S1sOrJu8l8Y0YaqcHvGJc5WfLWDtLXjn+U5X/gt6DRiDovz47OucvZKivN07+xq9gLHlyYTX0T7Fvi/4CFuC2QTM85z7t/uHIH/ZVb0b9/uqP/q3j/u3lWwG/B+M55U0PUCS/dB6QC4McBQLB81tOgbFvJfWtlv62MN7XATJBCRIsxAmH8V3XczyU9lHPI13cJwjUx3zf8RE8wHEnJEgiIDBn61DBlvIdCvVw1A9dmkBJFOC9ZeRXQAVF8tSFQdCQoreOF+I+EiI0FqKog3s4gQQUQZI04G4Pc33/x9IMENW7gW8GPb1Xt0EXtOPTfb+9vNv524tL4mDmCe8E9u3iYMh0XUtz59aC1hyarzfy4nLl5TZWS+0wo7D2UhNnJWLEqjKj/LSQO/GRCTtx5097vSUzAr6emDikc2btS15CjuIt8deMyoJ1G3F+Bw9lHZaa6nWweMIZCoYSF06gcW304Xr1pHCh8yOUPObH1T3oEB86B0vqs3IqkEwXMd3lG/gsPwIyUXf2dcqgkRmz4mYlDjVdGMgKp8yNvcTaOo54qN3bzi/SzkRi9VovomrrSRJyYtY14fZaZISbTFxhzBVpLWl+FQqTKOyLP68WtepK1k4Prj9K1OJeDlOE4+VjGfZtARWuxAHOmffhNSseVDcr4Wlc7WG9yalNlB0KIElaNxAIotVVW5fQrXWFxhHBQM1DNriPxM/qmz7OJbm/dLfYLewO084MO/GIQ3UMCqetdKYtPWWkOs9z9JoOuuesyFbDsgLH8HgbSx1+7FIMm4n1AlfwWe2E9cIVCrI9YpnKGMh1knpi15slxlft0ZgEAdvvmdVmwnK7VcggTKqUYk03EW2HHBEkjSTzKFsXKT9QRx02oGk+pYyYTVeNdjlYNcYDbGCMTRXXxld2peXrWqlxZezn/khb4mE0IJ7mj0QhtanCU117qfYsGUJziiY6BOEm2OiIXII6BD2EnNGQzIhVVZ1QLSYc2LFKLq1X0IV2hrHx4Vntoei7MtbCiAjpZo/JiqlqZlv3xnIc/B0vVCIyEKboKFchqbcOOqC+hVOwKJPCQ4QKGJEyL6CqZOm7EHYOUAZb8O5KqelxgEsYOllJcMbidKsHA/gCvXTSEZd4o1q7MpxlGIZ0Zs6Nh3F+RCWFX+pTO56g4N56cGoMFxQ/M3Z0qugy4nYYZ6q4OOIO7zAFnriWXlApp+2qpDFEX7zl4lmz+ZozpsMd7TlPNwBJ2TKvZEls35Br4Gj1jlRSDw3jkMQuJ/3QrPLZJDLjSuyOq+PqE7Tj0wuiRf65XmufKyzjuuYBRk+qBicJNMgyTYUWqBO5JcgA3lolpPS6qHrbhWaxuUrBLu1cMjxS1sDFK5WrvUgp0TQqNZNXt9blwE4VW0yOxFKwPfIsS5q2fBAfFifRte8gzq1g2UYwJxa/yAweR0PacUdLYm9xPVwXRg4Dgr3LOrWmrkpYgiixl30u+Fn0OAU83h0MPqlNHc+Vg09Mfna4icSlyBrLPg5RhrUaK+mMTWQCcb8yhk7qJLf0jFUfx+cnElTqKyGaZXGdr/KDF3oFFesjVSGTFNgtS/jCLqpKTO4UvBpGY4jUOG9rn+/HndrtMuvi8BGPdPzBYY+yyWWXeEsIsXeIm/ODvUkFZimUdV4PdsHUXD3GSuqwqEwUmhQ2x8Uhjnjr1bl0UjkFmjpTZeY7xw/s8XapV3UohDyI5yB1r7dqK+ltKMwiRl23d1X12bVhCUp3lJMZ2fN5H1ulrPJbtYe5m5u2TcopV3WeocP9IdtKGlHtyZuis7rc0LPCRJXEwkGoqrQ3OUfam+E4DZRjz92hVblZWxI6XZYhd015P/S7u9yYFW8LDDbMGNvJ7NF29t3hvs2b3nH3fgoghn6MzvYjvUxIM2M7Ne31Wyve7eyomZ0RDtecaFv2eFUeRXuUZ8lLJl/IxroPBVtgA/l6zbcJbuJSgJ/6E6btdsM2ty9e4cCT3zzwZg1malYJ04oobZ/7e397qNfEgabcYKiZPmWPoyT7YS6I2kXlG3BF+dGFeH4PYR5tL0jH3I90zvtpmivMOtxsPEh7ZI5zdT7v+gwjuuIQKdGEoEAse5u6wCEvyERlN75jme1SGBFqeER9a2F+J6AdzQ2Q7bM8rkNtTreMoV0vV7U396LKtNooC2HBDwKp8DXplpgUlh5/ws3d7XHR9iEiYLyJu9MID44+cZJyYDUCg/Y0x4LW4j7CYrN3vVO5my6Xm1rw7nKQu16U7m2i3CVi8YULyal4cjfucy6D3n6fZGO8r53ooTmeygsTZPcQH6/m+agQKLOtdHerrj108I/tQ4fw/YU55eTpSpITgyMnwrEicdpZzTmNS43EUds2GktM8LuogLbgWq6Vpg7xCezxlj2B3ZQL9aC+AG9q7fli4Nl40SaGWmLUPzRkqR4P58zCMisw0Bpjvd39MgnrsoUgWTR5n2O3xgMHLT7OSlv2/DBOMzHK29n0MH6iYI/uYCS9wo9QIeork3hctEWwu0/1SoZl8EGJENEmOTe8GjM8cnHnndHqfIg1jIIoLVxSmh9NWMZGbIQGNAiHnUrpVxywyK4aIc6mMAW6k5ZwUx+u2q9wfD+EenKJ+6jr1u5o9o2jwc0ps5Ixe2gHQnGdVRDdoyK6sCFw+HK/d80+Grv71Y4U9Thl0vqw66Op33ZnerpKOAiPoAu8esZLeI+f/TuSL9L9ehW7cr+qOxK+yUJzHQp4EapZVzxjL5bizbuqWcMjZdpOZFcglGJfiuZ019VDbsYmeaNIcO+aS55zI2ibHsp8nsUDvdqk2ej8Mnm3nUU+xht3U/dN25R77TAd2SmyOyctTIQ89RrrxXwvuYNowrqg3JcIi7xmoe9WJRczG58gjUN1+iC2Bgfdbd4Mb0RslnHR5GYSZQLDWpljFMeDXql65o38rNkuhOy48Frta2QPnWRyfAR8KU7SsRugS43trsc2GeLESYnTNfVryqlKSpR4zMH9Fgd5Za7rDLJXZBPlpLaMK7Bk8+iO0elxFwTE7SwhLoeARGP7cAYb53yaMzP1LB6lx9HqvCMMscWjP2PEkQ6wuyrNDzu7lvukuyfS3PANPixdy23jBe2FvYYlp+NCtxy/+hJqNJz7iE02XvbkXCjy0nX7KIanfVc0aWEch2yLoZ7iOzje6dNB9z1l8Yrh5B95HdKP9BrjbG4/mnIpJTG/HXAPS/A9m67UeYT2epMlKM3vHruWk3MBM3E87WeiyqJsyTKGNdDhShD0ThnOuN3XuIhSxA5z3bO8vwuHazArlevqoS6delYu5UdUNz6nU4goH7RpN8t1MjRLUdyP1aPLhHCNEIcko2V3ESRcbWpNEcnF5F1E1A++oGKR0dSAHQ5ZNLooGuRqvqt2ze5iYCcb7zJ+qKrWsQ06sc1LXE9MQRjFlBXe3bm5TToA3tbLQE+3tHWwFvTMadaMxa0UL3IZy7v2MQvOBNpGRL/meKvlh6zv11sZRukAy4jkpdXJ8WrnwFBVKRxk36isA3w6M9dRDxYX2+7CnNG3nDwlV1EY8SIt8PSIjCzaH4fckU+GI6Z+1A+cLLXqPaiLAm+Px+JIIjNK4McwxlROMIkFWmlYW7e7ttMO5+Da6cTITLPErqHI2ybKZd0uvRkeRzWp297X2VgfQ9FwFbtcfCeTlPMptNybHWf7Zh04ms8609rviodCHgTqpq1YSo1ya7J3hXK9kezHs7s76cguDrK1jC78wrveoD3Y++MRSMhd1LGyiJ0gQn2Ei7OLtOsDChnsIUBYQotOA6qQQgS+DKqHNK48yiF585ht2tpX1L2ndy6Cr1SeCSqfpec+3QssxhIX3J403vbEB6d2/T0/idDtiDMPVICq2xQla1ou3AXBTDUVF+x+JAWGPs2Xg2Iepp0fejf+XJD7PS5ePJ9akmS5AE7yh0ELKC46dyTuyFORbPHRlYv2HE4TrOcJUDDgtwarjh6PZKkx9+aBMmOkcgbVYdPYmSU+YcvrdFJh+3xEVPnOEeZNo7xUF50iFAV2QY+5VPdWafJdM1wbWMRN1Xdz5MKsZIdcBbo0DQlprqQHvgwJtbhJxNbeu7Q92Gpc+DEeoL49edzsY1SgB34RN8erijY0BT/sgod0FLbkoPTz5oxdinNPbIn11LD6EXH8u7i1RilirpPuFw42XCfQ7fOHfYDZocjsXUipBTRfPCr06qXkFNy2zFoZVHo6XI3KoOeHfnRPVwmF4RsLelUVXUNVadL744Su5RXfU1U4DVgMdV4sQwwdQyR/RCP6flFnyWza/u56M/jkQNdJ21/RI0wMlsX1faDucDIdiPGePtoaHxLLl+BbcqzLsAv31JajWgNJh6hgKEYP9Ea/ErSTROOpO/vLAcqvmTXiom/Ake+mlDpnVsxOE9pFErPy9E7kUzrGtCPcZys6IW6GymbpFpSyP9zzw2ltcd/fkSh+bFKbTfZoqRLlzUNnKpaPgMacvdJSFHRhVbo/QzTLaMvuxOmyoVNQz/i+D93NbE4mYoInr6ZQ5LxcGrLRnGsznjU50LEDRTEq1MxRx8Fa0ZEk6ZxTOSelBXFOhaMhleRfNWdmqL1IVyCL1GpXCEKJTTTrj9j57p98BtHPLEFrA12gwSXdE1i/cklw6VaHunCDdWtGGo5t3uWHiJiI8nH3zhgbWMG+J5G0baeUQXI8OCWxf2acR58qhnq9WpmH3EpHa70TRvZkzOg2hA6rhluHErXi0bzOGNWClJ0NacZq2TZ1S+dbAq/v0iUoBLQ9kWg9LlBUi6Vs2vpJPMVGt1a5ifhGekBUeGjhEzUe+VHP215SEXFftLaHTtMhB/2sI5JhHB/8fLK9jAoq9Qj5xc0NIQTYc1hO0clx1p4iOox36Vu/xFpyiilFzfddrM+JlkYLbDSAdSq5vdsBNid3fsVwhSMMEroeD9sHoiOQQArqPTXXqpvul6W7rXPFz4cWL7q6wv163V/P5R5sFAF/42URNLM+fV/tmYEpbYDgx8kLjPxow+eS8MuqC1Y83ZmFUl+4Zolwron93VoI2pmAD8hOvvcqH6eiPlrKEMIxh4byFA/bYTZXb4dQ2uVy1ikjHrFSlsjOTSKVDNgYNQfswcFsRh9lrN2fdjzfk+cTnhVQqZAVtFWsUzGSCH2AVJsw86KjxhsSne+VW4rGYa6ZFHbuDmMZmD+gfFr251NjlidiuONEMAbzTK9yHHDpnWRV9h5oB5rlpCvMULgmVYdUCPYELuSHs2m5Daopx9JyDlo7QUXvwJbN3JF5OjKKA9HIgBc8yENx9pEQCjVVao5iGKwDf6j3wRmFXIu9NR4Rkjfe3M2A5c5LYqSVWBkPiO/z+6nHMajTd9pDdLauRcyTzF/77SCr+36H2BY2ny3czak7dnGdUVKxglnpTj04ekLiCPgOv8wkNIa3pjrKselJGolKbK7sk4laG61fd8yezqrjPXH6rD5horQNCpVe2lK4lMoKbY9XEHJZKmd69NnqqBTQWsGtGXNtj41VLKm9uyJVvO5h7rRvC1ighStvEIYKSQMGOut7YRY0GeA784Q0J/cxnBfcCPOm842+H7KAH/Y15cbu8VhORQoBSpAgso31m8is+qiWiSxtTypLDeRc4r4oQ4+gTjyqGWeSHUrBZ5ijZqAl8DjrgB7h1o8qxcgdi221C3OTz4moK0Q6nMjpTs2QM9ZmYSkdIaMYdefLNqw9vKIu3ra6n9B5JXLaH7Zxa/hiOQ9HJvZOYJul7nbPEEYNPvPsTDl7DTPGqCXVplRUtpr6crqL/f5w39Hx5G4bzxHhkhWapswVjsHbYAv6YKq8EbR5xZq7IzpmqXTQpaIiynZEr9DdBXTYviuVoBgxRLHzPjpZlHRDKpoomTKncwWe7/IFYnzQL6UwZKhJ56aGb9iVsU00c0dkO+W+wy6Pq00M2d6GxhthMiS2FZbyhmD1bqQDoyBP+0txmlF8qH1qlb0jdzucQ/22kJhSUWcsHIRtRI/NcCeRmAgP+VDa2W1/6kUeUStSN+7iDd5PEVJeGEdwK3+bTBx83g0tvUoSqqHTYsl+RZCYzC69OzseaFxvYNtGHg4jrcLitwmWmyLc0ktw2FoHRU342OCjQIjZepsOBdvWIJY3IkorKl06lvURR9vTBgrrroTbueK1FdmZkNjL9hYDezzzOA9bgtWQB1kk6KkpwvnhgPacbeH7w2IGjTOZLWgVTcKqPNSll7DLZxUhhJ4dc21ZzBRK4AFtUBneVryrjJWlCY1bT1xRrGuzLVvRMkTr2TbFbqx1W6ZGVXwE7uKgtExaZbst+ntvYBGDiqMlYd4oDxMm5jOWmLASP6z0gZMCHLbWbr0pNLUu0+hOyMyEpeJRUOOG9+oIDfLe0h0MVVj+0sNijXGuzVVp1OgNB+9THwmw62JYPq7x3GCHy3BZHbG5nKW0wjU9CwX7dKbOU0vF0agm0kgOxuppFur2Q2RSIQ714Sg4TimrW3UmsOJWQYRPlGkThPt4R/f7ste0U9RtCZxLw/NJNG/mbe23aFo36p7ukgMhY3tae+z6y+l0ImuYvrBXTRecc9ZZO5RQYflKB1ARp5TozAZHLQh7wwOYY2B84FH7BmLJ/uMfLx9fnodf70dY//1p3/NI4f/ZycbbIcS3M+nXw6vA8T+/yvr8P9Dlnx9fWi8Bmrwd13T5EH075PjTYc0v71i/vGP98sfDmm7p+qD4+npWPvffzvR6J3r+k9f3o77nWdPr2td/Avux2ouH9vXIB+xS4DP3iec43VOz9/NOoBD2Cfm0ffn9PwBqUl6HVScAAA== -->
