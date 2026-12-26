---
name: "rar-cat-agent-skills-bc-posting-setup-troubleshooter"
description: "Trace Business Central posting errors to configuration evidence and produce a correction proposal with sandbox retest steps."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/bc_posting_setup_troubleshooter", "rar_sha256": "537bb3a34eec2b96527abac47e254eb5d15ccf4cde7f7d6f8c7af2f0cd48aa2e", "source_kind": "rar-agent", "source_commit": "ee40fb51f0347d0d813ad3d4deb80eaacb3a7509", "version": "2.1.0", "author": "Fernando Artigas", "tags": ["business_central", "finance", "posting_groups", "troubleshooting"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/bc_posting_setup_troubleshooter`. The original RAPP
agent is preserved byte-for-byte in `bc_posting_setup_troubleshooter_agent.py` and in the RCI capsule.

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

BC Posting Setup Troubleshooter — Trace Business Central posting errors to configuration evidence and produce a correction proposal with sandbox retest steps.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a diagnose capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#bc-posting-setup-troubleshooter
  Upstream author: Fernando Artigas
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
    "environment": {
      "description": "Optional. Where it happens, and where it does not.",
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
      "description": "The symptom \u2014 what was observed, not what you think caused it.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `bc_posting_setup_troubleshooter_agent.py` and embedded as the fenced Python below (sha256 537bb3a34eec2b96…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `bc_posting_setup_troubleshooter_agent.py` first:

```bash
python3 bc_posting_setup_troubleshooter_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 bc_posting_setup_troubleshooter_agent.py   # or on stdin
python3 bc_posting_setup_troubleshooter_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/bc_posting_setup_troubleshooter_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/bc_posting_setup_troubleshooter_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/bc_posting_setup_troubleshooter/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
BC Posting Setup Troubleshooter — Trace Business Central posting errors to configuration evidence and produce a correction proposal with sandbox retest steps.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a diagnose capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#bc-posting-setup-troubleshooter
  Upstream author: Fernando Artigas
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/bc_posting_setup_troubleshooter',
    "version": '2.1.0',
    "display_name": 'BC Posting Setup Troubleshooter',
    "description": 'Trace Business Central posting errors to configuration evidence and produce a correction proposal with sandbox retest steps.',
    "author": 'Fernando Artigas',
    "tags": ['business_central', 'finance', 'posting_groups', 'troubleshooting'],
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
        "upstream_slug": 'bc-posting-setup-troubleshooter',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#bc-posting-setup-troubleshooter',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '09c8192a1d75eb5e',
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
_SPEC = {'archetype': 'diagnose', 'checks': ['The symptom is recorded separately from any theory about it.', 'A reliable reproduction exists.', 'Causation was demonstrated by toggling it, not inferred from correlation.', 'A regression check now covers the failure.'], 'confidence': 0.667, 'deliverable': 'A diagnosis: observed symptom, reproduction, the boundary that isolated it, demonstrated cause, fix, and the check that pins it.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'environment': 'Optional. Where it happens, and where it does not.', 'subject': 'The symptom — what was observed, not what you think caused it.'}, 'refined_by': 'rules', 'signals': ['tag:troubleshooting'], 'steps': ['Separate the symptom from the theory. Write down only what was observed, with timestamps.', 'Establish a reliable reproduction. An intermittent bug you cannot trigger is not yet being debugged, it is being guessed at.', 'Find the boundary: the nearest case that works and the nearest that fails. The cause lives between them.', 'Bisect that gap, changing one variable at a time.', 'Confirm the cause by making the failure appear and disappear on demand.', 'Fix the cause, then add the check that would have caught it — otherwise it returns under a different symptom.'], 'subject_label': 'symptom to diagnose', 'verb': 'Diagnose'}


class BcPostingSetupTroubleshooter(BasicAgent):
    """Diagnose agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BcPostingSetupTroubleshooter'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'environment': {'description': 'Optional. Where it happens, and where it does not.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The symptom — what was observed, not what you think caused it.', 'type': 'string'}},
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
    print(BcPostingSetupTroubleshooter().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/8V6abPaWLblX6FvfUjnw7bmAVdURAskBJoQmgClK5yaBzShWWTnf+8jwHa6KutVvYiOaHwjjMQ+++xxrX0Qv705XRuX9dunt21QF07hlwumbpPIad7ev/lB49VJ1SZlAQSM2vGCxbprkiJomsUmKNrayRZV2bRJES2Cui7rZtGWC68swiTqamdeuAj6xA8KsBIoX1R16XfzeyBU14H3kAA3gRKgakjaeNEAObccF3XQBk27aNqgaj4CY4LRyassaN4+/fL3928JeP/26bc3L3MacOtt7alPO/Sg7SqjLjsXyMZl2QY1WJw5RQSkqgk4W4DrKqjDss7BLT8IF6+rd02Qhe8X//Vf18Gpo+bnT5+Lxev1+W3+p3XFoo0D4KMDzPIXnlM5bpIl7fRxwWSDMzWz1V1dNMDBpq2BOR+fK79rKqvF3+bP3j03+RgF7bvPbyUw4RGuz28/L8oa7Fd38/uPs5bq3c8fs3II6nc/f9fTdG4K4jcrA1Z//PK6fqkFgt9Fk3DxRVe5zWsvEPakCoDyP/g3v56mv9S9QvLlKfyurN4v/lzz7M/fgL3PWnGB3j9XC2IAVr59TMukePfaoy77ANScF7z7+V+p9eLAu2ZJ0/5Hen95Ko4DxwfReoXk5/eP9P19sXz59k3nv962AgXzP/EEiH/d7lug/pXuR2b/QXU299S3XP6puj9bsPzb4pd/6dt/t+D9Ivz8xgZZ0oO6A53yafHbo0R++cn/fvOnv/8OVP9bNXrZ1d5Dw5fcKZIQdO2XL7/81Dxu//T3X37qKlDFgZN/6ersz3T+WVwf+/wQwZfUux/Xgv3N4lqUQ7H41kOL38rqf9W/f1xYTpb43+83nxZ/7MT5tVzMTnzd9BmCP3RjA2z9Qxx/fvsdIE8BvOkeyDUDz1/+spATry6bMmwXuld27QIkuE3yYDbeiJNmAf5m1KgDENcmAYF9yYH6T18QWIaLX/+357QfnAjA6ofmmmRZA7nelxe6fmlmWPvS/oBrv35cGEBvWSdRUgD41BhV/Vw8NMx7VnXQBHUPcMqd2uADaOcP85tFUix+/TeavzyUfKymXx+onTxhT9vsZ8hruiz4ODt3ioPi5YrnAKAfA68D+rPSA8aECdD2HjjdlFkPIHMOxMOthZ/MwF/W00M3CNanWdmvv/7qOk38uXhiNLZ4Uk8DAYFv5iw+fABehVkSxe3nIvDicvHTb7//tPg/i/9u1UP5vIcKuOKVCmChoB+UBWitLgdiIEsgrwA3Hqn47fdXbIGaIqgXIHFJmATPxaA0r4H/NdD6jvmAEuTCDUCAQXDzqqwffJi0Hxf7cPHNXrDp/NFMDTEI/cIPqqCYmXECWh3gzrdIFiWgPVB/TTi9X3RN8Nj1V7d2HibmoMed9teFvFEBEZXZzLj1i5jA4rJIQPi/lcHzPlBS/9Qs1l9VfFwoczEuKqd2qrh2XnuEzjMvgIC+LgfKnUURDJ+LmXGDOVSPzniGBwiByHivlH6Ycw6IPQcw4Ddf937IODNdGg/arD8XzavqnXpOhQdYAGwadYk/c8FfXyUFSrHL/Ef8gKWzplcW/FdWHjW43ixexL94MP/iR+pffO5QGMEX/z9nl9lMhuc1jmcMjl1wiqFdnuEDm7VzmJ8zGBgjFqCGnq3yfbT4Ch9fUfRzkSWgFurpr0/JR9BfMk9k6moQI43RHvpBxkEYZr2PgpwLrK7nUnY+F1/h+j3w6YFNwCHQvaC651B83fD9w+OnpTFo0fn6O3U/Elj7c4RA0S0qEHxQEGEQ+K7jXYFV9dxUrzSA6gzmBhvixIt/8GoxZ2Sa9S+AEQloEwDpj9ApJXAT5Cisy/y7eDKPWq+M+Is4qIOPixPoi7k2GtCMYF6aZUAUfnqoWuQBiDEw8VuEm9ipnsaU9fWrgQ4oZScqyib4YwZeH36v5Icts/lAq+M7LYjlMAOrH4zPzH6z85UrYGw+995j0Y/pfvm6+COv/PVz8bDxG5aDls5mSv5DcBagvPPmUZkzIjUAVfLgVUCgEh7s+/FJoE+G/mbLp8WGMRbME74eTLN4l3/lsAfdmT9m5dMibtuq+QRB38Q+RqDeO/djUkL/RFt/cb0Pr8768GCXDz+yyw87PIPxafGPx48fhF7F+WkBf0Q+wvNHUuI9GvP1+rToim/w8O4P71+pe6Qm8N8DKJtxD5TOXKdNHPiPGUMLvucWGFTmoP3nkE+AOr9RylcRwCtRHUSz8JNimpmZBkCGD90g+p+Lb/l/dQeA7CKa+bAp/9C1D24F2Xwm6xv0g4+KFuztz4NYFMyHn2x2twnePhVdlr1/K5w8+PeHnhndQYGC2M0npRmpAhDb4HEVFH1Sl8WM5/Pljye9w+ONk80tFcykNjd+BegKODDbPHy965cASIDNs4ntVM02PY8986D0bYr65w0enQogxi8/zQ37fjFPvO8X34bX94uvx4nHya/owEntl3lwnr0CouC/b7Lfzqlu8Pb3PzHjNUf/sxFznzZTXoF0fy2TYbZrmDHIfY5O72fvnrensptTV1xBngCfzpn7E7fBhnVw6wAf+rPJ32Pw3bTyac/vD1fa5zH0t7evSPJK1WswBOKgZT80MyNCoPTBhuD6WXbgs//xyPhaD7APzCxAAYFRros5GB4EHuquSAKlHIDbOBWgBB64hI8Qnhfinh9QIeWTIe1RToiGsOfjtOOgAdD3LN4vM+0ns01BgMOhSyAhjOGUD/s0gjk+5uN+4NJw4Dge2I8i4NX3pVfQnS9Hn47NUfw2vc4Befn725tL4kByhzd75vnaQEvLgXDKnYTd8gxDmgbRsehvj20ECedOu7uNHwQ0xJwLN/LcPW4weqa5zvWeMdeWaLzUYLCjhicGERWTFVrG5Xa9Cfm4pbksYXlGcEWqq6tlqFpWS5BCD1HZHYqMHU330lWPS7S1rP1STF07qTQ5o6UVvF9qTuVZsi1e9Q5GeWvphbGEnXRdgKcr3a8aM9exzCEZc7VMfVxIyWZk8Tr1Equxo45yTyJ5uZZytb3KsUPmTGJTeb4yLUfh8XZfxQpAqehSXY6txRMFp3rJll/KyOYauLJVxmfPSPYZWLt1+TMCHULkUC3PrQjxrNEpjY2GSUz3/Zhsq0bPxZB1fLpbK3bZ2xa9hIJ054vC1eTHbTGVJSySGwHTMxash26sLhy2vT0tV3hfnhhyugfFEtu0Oo4ShmSivrFXWTpNgbciqyIFLFJcSBdZK3T7Q5uJKk6JNFH2o9zs8fuGZ5T7CcvTvCP2F9tKyoGgdtu64I/3/bWP7krY4lCxu9nXJZTm2jhWkIqKLdqVw+ngTREMnTe3myRv8bMw5aeE2rjSJjdPKpvKq+W+4bClEzetWJJXhAtWhHdOr1ssv+lSsDNWcXHLcYk7Ide964qneih6vNeHWNsm/A7alXVIxz5n3yg9TPzD+iDleN9LBiqJZYdvNiwjFYGdcd7IcXs79tSlSJ0qs+iGioy3NuNOR5vMLMbBYOvmsscqmrYWj2JeCbf5/jqaeFuc62JHu5DgUha9vdzzZKcvO0Yej2ezuGNJKkPYMOqkauxcKD1D6yt3ZBWS3mrhITmIerqJlu1lKKG+LvrlRkuFtV35ZnW5onR8XMrG/oj1Gcvb8kWXOMvuWqmGm3gz0OFNa7zbaN65WI6VbRXC/OUgmxqvDpy8j5zIL/aoCeol88v2KBJspqYRH0FK30Ogtdv+biyXSxDTJb0sUgi/eBCS3KI1scmi9bnEmxXcDvhxH1+lyiPLU4hrzdYl6sug5/guMd1bHqK1UrEGxwxlSe7hYZtyoL53KWhvYX2pBAOPMOc48gVTrIf43l9EneHXY4Qn+V3fIBtxG8f5jdgE0Il0r+ui3WKumvGVLclM0l4FMPCwKuNpbaCdNldLQi34HkRKugnvFaJxTXy6JTiO1iG8pxs9sEX1eOR6uoVbUDKrK7qm6eYu2auUuRxg83S4Q9zlJstTy6mZKO3PencSmwxVGNfdUftoz7QNP6xu4E+5C3Ceu1mOOPq+taYityzltpJdQaw2O56JrVKE4zSyJ3h/8Evj3LgVUtzuCE2T62vWbTSCMvwbFJY6Owi7cE2prhXtrNResw2k69rmsOG143ETnBqCXR/8c9aNE6jhcWhoFknErTjk48aC6vXJTtywKOgjoVPE9b7m0/pCyHatWLLn4oAAVp68GYLsyI4lNZCr63ToZcKXL4zfXvjmcNncI/xOW7i95pZeclYMUjrBd4NbcjyYscIoCfc4hi3zPU2DCRG/TqOWrOCeFW8qb0OyeTAt7bq1CaPcrhm0RMURV9caZg3C3RDaazw0vRJIarjRrm5x43cWt9br1trWfHe/ZTfLAZBVCuM1362O3WrKmWPFd5mNMVsckwHsa2sCZW8Srt2pNZ5p9uVwtRX51OBpvm6abWwe3OySKGHiXhmKzSf4aKw18XTohqCSLzYop5YsvFs/+H1qj6dzuT4DUXw62+r5FjhjWzTpqszqiLOTtpqywtChCRoVXCQsjxA4FAPnXy3WJjfcLZ06hZMET6plPOzLS30/rXe7qaXqeodgimhUV2y00xTjOk5pPUouMhsBuGcmEHLRG/GiOZwlaiZztqQlpdDu6nSoBpM+iTUcV4GD2B6/mTYl4+3KIORgTT6eFUTgJJhm1FC/dE45HEaNpqPNKkmPUQuV7FETEwfjE3CYgQe/2dHJVfajoNu6Oiddffh2ODhHA0ljihk1PkPYVtGFK3VtfG1vRI21N0OG2NKTt0bYYO2Gd6NC6kClBNBpU3AIeemur/jiwoa7iG72tSV1KcIyp21V8eH67CuyfVa26aVCJqPi9LQpwibT0zt1LU1HD0n6GhxpccPL7WnCGFJCWZAz6s5OvTk2MLJruYOShfF5NeJt2NvHHr+tlqXtQOaWikLtFFvALGmwbqjiouZxD+unZkusz33r7rYnW9uTQx2lpDkF5E1FOMKS3bJhfXN999bR4JnEqeexPXY7imuoSlit1d26XpkGU5MzpDL6yXG1selTtxvbrGu4aIfYmbQ7jOujmrO+PJ5OZukuLwEnpRs7rQuX27qFbUgkOAgcSc4Vs+vRwzAzrjMeRTF7qsstI6E1u1eSS4OqBXIL7tvT4WTuvQDfRQOf37HIvI5W2Gr1Za8e0Ts8xFjLpPcSXXclYp7LFGLcMt+URh1aTk4b7cbehEIeDsPFcqkDcqkbc2NUFn/TsksmUtHmZgTVxpdwWXCXsL05ardNB5+hnUR2Ar/dGLW8Y2Iz13SzRZY0qwoRMsV9vWpPHV7ldzEGQOrb9+SspniqcwdG9NeMgCLiXfJik3EiKw5LIDRe0jqZBrEkvMyy8fESHfRt5Z2pFRGsTwQu7+itjzhigZpVUrRUquPZyh+UwQvMLbNfiUdEO9tmmi+HM3fyNIuXuxTgd7R0IxYco9Y2vy0NncF5MbxNvF6TImyJ3CUP0OO+dGQnDN0dIMyLkcSqOZaWTgm5wjqauSSFAZ6mSs6YCiXXo4CkSS7YeeXA5/W5Pi01S3B2vXDKfN2i13AZ3lCE1yR/sgS+RYasjY/EMmHqymdM0dxuG6mjBYOEzkeMHzDhPqjpuopRjrPRIb2lYRlwwpU52+J2L1QDwVyIzQpaamYwtsxlgLOqaUZCCwOkuGSNY5+I/VHGS3gE8/kNBzgmHC3dKRyrzfp17jCHFjPPl8NaiKoTXaTbPYyQhcxhym1NDXaDDETeHeioJbedaSbwqgpxEdteJbNQasvs2dUEV26OMciaNbRyGO21VvegyvOTIUbuMTtwsb/WCIeREECxN4I42QjaxBN6Dgfd3Uc7Zdow3d1d73e3USaU+zaFrgxLY3brt/e70pHxfUqHzcjktk9x+fXYc5NWbwlWcf0zJ2K2fDpv+I3QqAdJH0mhdqVR9EEblbHkapyyvbl8StPZFSO9npjgKd9Tblvn0r0I8TsLr5vaxDKGOyNCq7WkKVHF7UzYFUZJVwCmnEJfjeqIQNgmAaPMWW/knaBs0LbD27vhX4qysl32FE6rVbXVNP8k96QlwrdrhNSsGB+bOHKw9Lar1ZqIk6Umc029jJaiiyQVooebCSHcc+AwfdGlWZ2bKy+BBdE0lCWgQFf1CVGpFOkMlzGO3ttqo9QtJDpVep4Maz3oniyWV2jA8LQRjXJJY91KvaTxmRO0dE/rFyKw8P3VPUT9dlJP/LC3WVlWmGal0Mw1ofvU2O+3kTLegiA8nqO9CuHcjtvjG4WMQtsWNJ2zjps4Z73x6m/8c7EyVEcWyab1Canx3EJyVI8qTaZdRaaaWk02KGdQ6VOnVgeJce+NLCz1rqYCT2mqosGOhx0idAc2tszDyiFc98bz/foKubXRQmeKu/VoAhWYnbfIjb43Id8d8NXIXlC3cbBDuSNU6wI71WXyeXg6aAhzvyms7p1UU/MC6nJSRwkOpVvtkJdmYqxBIbCpoqWrNWY0VgZ8tXHZwE/W4Ex9xnGPD0cxQbEC8Q5BfCT36k07pLSNn9tTf1iNcbAKLkvi6AwKEvrkJTgv9+gosdryMGTHstOUZlQ1Anc7rG/Zy600VSIknTt9dZOA9Ildga6Oq1XKD2umBv5STo7wR2spsTd12CKjcUiHKC4zqNSWwrEkMbXlheS0XhMD6jUCy65Xa0JIO6MUop2wh+gVjysm2mPy3b5eGn9bd1hEU+z2JrQZozlLDCHuWi/KZmJcOlwRXVmEUlUZBSxFYhguVisjOhwFtB7D9QpBLJhDEme7CktaxvkCMy4nXKfglXPKafma7JGlcMNyfwXOp/5m6POGJAlHSWsEcCrs7jJnh/pZBxp+XGKpzWiSRq3leL1ddWy8onncuTdYn3N5VJEogt3kzGcI3s9FmVLRNgwnSElKNwMn52TVw0py4FdFkCJ9RiBRXjJriERdNaoLvHNjZ21K3sUMQVRux9Uk5dGoGhI8nG5aSq+PAjnWDB1qS/FAiun5RgY0f030wee8lUzQtx1Tr89HIcNhpZx8esP3Da1XlDawNrzyT4N51ricvikBJBE0FELXieVULLrUEhxvRVpGaTRuVlkildzJvitiU+9sRG6kTTpQgyveRkgm+Rveapl0pmjrzASwdmXPo0NotRF3UzNusUBrMdXUWQ6Tq1TN4a1doFEg60dj794dX5ZDRSbVATsf2ybznRU5TCd675kXrDjulnsG68cYSX0Nw32VMnI3ErEY78o+hi9bm6IUNjtSeSSjCOzs2XpzQYNOxKbB0HcmlaBbLef53D+wnH+uzU1/hhwuOFrMYAZkTipS4R0O3JE30yUXygR6cJJdSgcbTWOvKHL0AXwqDUoiYGiIGWdNH2JpN5Zo0TrkylYdhJD7PuoPJapjRjLcYahoa0sVmfpU+Kl9gbpQLRxHaAqn6SDoxrjCzr8R4JADqzZFr5V+Rx860HN3BHYnQ5d9RoGHKmEcWjg6hVu6Kyg49NYWSdcRcj413lDy4x2qD9jkIox212ye2pk0IzeHBk6x/b0njb01TFcx21v7ZVOZNTpgNxRHdIbLwt6spUq1NQMKpDvDj/E+Zd0k24HyMFPKVY+XWEYsXDwex2oVbWIEgxJjY7LKTi2N63EoyN6y/YTGA1zjiqlanZszh0Pg4E/qvEEZFxsD0y+cxqafZ/7lLkEIQm3PAIIoZ+syLDQlqTrqG/6axTza4fLSYQ1KVh18J2Ua1Ov+dIXKkMCHYNTaE2GFvF6qWFsuqVoC5aiqR0GDSPheGkkjXGzYopak29jn7H6wVpkEhsZDhYTViqyo4wZMgzsLpxJxyQzOgNziZsQxyRsOu/S4XdWyOS2FYCfiaiei0trCiLy6ZFZ8S9clejAziF9NmHG+K2DWc53x0i+bRja3qmQilz2WpOUkQQJOQB3pCJIEDh33pe6DIX8kL4YVu4JCqFy9XI16u2SFlXJQ681UjhoeHtHrznaJsSdGizzeQ7Kz4hWOl0nPQxWN3nCSM4RCBVEyyNtuHwnEoDjsQdpnnWml6BJCzgMzYh3cQDx5cBE2E7s4goVx1XbSzeoEi/fXbs5TJR6eedwqlLY20POwlKqgTtQM188EKR+Xg8uFm5pPUSQHlFccmh2TTlsGWSnnY7W6yf39qGKBbW2LHX70shtmHzQLgsiY6yd4mCABbhtOq0qDv3iAmCoDR4m+iDenCuPLjWeyXC1dhmMyDE5hcGyRDq0vHdJydeLYvbh1o2W4u1Tt6NH8IHEXovBIioTQw7k72DA5uX6NMmFZwcqevpDpQQRToaUhLu5oGDLQwnkwgh25ElhkldNHDOPCwVrrFL8n9qieLt2JIm8hhVjcABhRh10oSvyRBudeUg/Urkb8oMKm+CQgzgbrmv4esrs7diCKcqkyXuC7+aFBOiTuaZlNLjvE7XbZRGFDes23wT4kStahoZ263lGotzw42+hoylBP5Z0a1qWW9MpVgAK0b0VjyOCC3lkX4bJnbkpPKDxunBmfo7dH7HjidSpIUVzOlLOm9qdaPybBAc8AIm/aMq8YcK4sYtI0iPW+6q3OCj3RIsC0BEEXyVG8fXjvIGobZGkpuhhxl+L7qR1qGtO0wGT1SSN7f1qyMQzGrHHdQbcN15VZZcHsmY2wYsQwBV7WvTpclqwe+d2+NmqCjaXV7WrEnkTdjSUapOVg9ZNnxWtNwkSHCBqc3oXMVrX0y+QqEcO8vX+bn8W8nqj8p7+LmL+8/n/2Hfrz6+6vD1QfTzoCx//02OvTf2zR39+/1V4C7Hk+JmiyLnp9qf6PDwk+/Jvnc/Pq6flLg/mx79h+fezUOtH887s39/Uc/Yv3fI7+iOHTeODJy9oI6KzmXxH+Ufn8jAQY+nqeB+xD5wd6b7//X5IQwCyIKAAA -->
