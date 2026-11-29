---
name: "rar-aibast-library-ask-hr"
description: "Provide self-service HR inquiry handling that transforms the process from a manual ticket-based system to intelligent, automated resolutions."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/ask_hr", "rar_sha256": "50cbf58c92cfb74156df9cac3ea91281173ea2d0c1ed7084b9d6d86e8bb04403", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["hr", "human_resources", "benefits", "time_off", "employee_self_service"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/ask_hr`. The original RAPP
agent is preserved byte-for-byte in `ask_hr_agent.py` and in the RCI capsule.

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

Ask HR Agent — Provide self-service HR inquiry handling that transforms the process from a manual ticket-based system to intelligent, automated resolutions.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/human_resources_stacks/ask_hr_stack/ask_hr_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `ask_hr_agent.py` and embedded as the fenced Python below (sha256 50cbf58c92cfb741…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `ask_hr_agent.py` first:

```bash
python3 ask_hr_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 ask_hr_agent.py   # or on stdin
python3 ask_hr_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/ask_hr_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/ask_hr_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/ask_hr/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Ask HR Agent — Provide self-service HR inquiry handling that transforms the process from a manual ticket-based system to intelligent, automated resolutions.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/human_resources_stacks/ask_hr_stack/ask_hr_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/ask_hr',
    "version": '3.0.0',
    "display_name": 'Ask HR Agent',
    "description": 'Provide self-service HR inquiry handling that transforms the process from a manual ticket-based system to intelligent, automated resolutions.',
    "author": 'AIBAST',
    "tags": ['hr', 'human_resources', 'benefits', 'time_off', 'employee_self_service'],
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
        "upstream_slug": 'ask-hr',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/human_resources_stacks/ask_hr_stack/ask_hr_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '5f08675231ffd5af',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/human_resources_stacks/ask_hr_stack/ask_hr_agent.py'},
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class AskHr(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AskHr'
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
    print(AskHr().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/816WbOj1pbmX1GderBdZCaISShv3IgCBIhRDBoQzhtpZpCYxIxc/u+1kZQnbbdd3R3RD618SIa11/rWvDb7/Prmdm1S1m+f32iRoa3924e3IGz8Oq3atCzAY70u+zQIF02YRR+bsO5TP1xszUVa3Lq0nhaJWwRZWsSLNnHbRVu7RROVdd6A+3BR1aUfNs0iqst84S5yt+jcbNGm/jVsP3puEwaLZmraMF+0JeDYhlmWxmHRflgAWGXutoCgDpsy62Y0zSeALhzdvMrC5u3zz//68JaC67fPv775mds0sxLNdVsDqswtYnBbTUC5AtxXYT2jAo+CMFq87n6cdfqw+I//uA5uHTc/ff5SLF6/L2/zP7MrHmq0pdvMUHy3cr00S9vp04LOBndqALq2q4sGKNe0NTDDp+fK75zKavHP+d2PTyGf4rD98ctbCSC4s05f3n5alDWQV3fz9aeZS/XjT5+ycgjrH3/6zqfpvEvotzMzgPrT19f9iy0g/E6aRouvls6xL1l16KdVCJj/Tr/594T+Yvcyydcn8Y9l9WHx15xnff4J8D6jxAN8/5otsAFY+fbpUqbFjy8ZIJTCwi388Mef/o6tn4T+NUub9v+I789PxknoBsBaL5P89OHhvn8toJdu7zz/XmwFAub/RhNA/k3cu6H+jvfDs39iDTImbN59+Zfs/moB9M/Fz3+r2/+04MMi+vK2CbO0B3HnZeHnxa+PEPn5h+D7wx/+9Rtg/b9lY5Vd7T84fAUJnUZh0379+vMPzePxD//6+YeuAlEcuvnXrs7+iudf2fUh5w8WfFH9+Me1QP6huBblUCzec2jxa1n9W/3bp8XRzdLg+/Pm8+L3mTj/oMWsxDehTxP8LhsbgPV3dvzp7TdQYgqgTec/XoP68e//vlBTvy6bMmoXll927QI4uE3zcAa/T9JmkT6LXx0CuzYpMOyLDsT/7OEZcRktfvlPNwUlsP2YpV7t1hPsNtevSf3Lp8UeLC7rNE4LUCxNWte/FO5cFWfGFSiHoAiDYuRNbfgR5OzH+QIUz8UvTwZfH7SfqumXBSjN84sZjMmKc/lquiz8NAM9JWHxguW7xSIcQ78DbLLSBzKjFBTYD8/K24PyNyvVXNMsWwQpKBBtCer+zBso/nlm9ssvvwBNki/Fs95ii2cDaWBA8A5n8fEjAB+BAp+0X4rQT8rFD7/+9sPivxb/06oH81mGDgr8y6wAoWTttAVIky4HZMDiwEegBjzM+utvLxMCNkVYL4AT0igNn4tBmF3D4Js9rS39ESXIhRcCOwIb5lVZt3MvS9tPCzFavOMFQudXc5lPyqZdBGEVFkFY+NOj7X0p3i1ZlO2iAbHURNOHRdeED6m/AAc/IOYgX932l4XK6qCplNnc9upXkwGLyyIF5n/39vM5YFL/0CyYbyw+LbQ5sBaVW7tVUrsvGZH79AtoJt+WA+buogiHL8XcJsPZVI8of5oHEAHL+C+Xfpx9vvDLHKR00HyT/aB5dOH9owXWX4rmFcFuPbvCBxUdCI27NJjr+j9eIdUkZZcFD/sBpDOnlxeCl1ceMQia9TxJ0A+4XzoUWeKL/6/GjQdIQTA5gd5zmwWn7c3z03h+CVYD1M/pCQwEC4DimSjfh4RvheBbPfxSvFL9H0/Kh8lfNM8a09UAgUmbD/7A38B4M99HOM7hVddzILtfim+FFyBfPKoM8AjIXRDbs2rfBM5vvyFNQILO99+b8MN9dTBnMgi5RdV5GQiHKAwDz/WvAFU9p9TLLyA2wzm9hiT1kz9otQDcH45pFgBECpIEFOeH6bQSqAlc9XDHO3k6D00ARdD5AG0S1uGnxWl2JoiMBqQimHxmGmCFHx6sFnkIbAwgvlu4SdzqCaasr98Auq9gzX7vgNe772H8gDKjB0zdwG2BKYe5eAbh+HTsO8yXqwDWfE68x6I/evul6uL3DeIfX4oHxPd6DfI5m3vr72yzAHkEAnYuoHM5akBJycNX/IBAeLTRT89O+Gy171g+L55D+jNlmoXyev5j/q0jPZrX4Y+e+bxI2rZqPsNwnLZJ530CWQ6/r4BfXeiBuHlvRl5WevCsOfx8Af/nX9MlHQjFr3PSzEibr00LYqd59bLnHfynvvQHiE+TflPsD69ecf15sfyEfELmVwooBnPgvn6fF6q4nw1lht89/MrkuZBmE2iS713lGwnAEddhPBM/ITVzcxpAP3yUVeCDL8V7FLxSBFTtIp5bYlP+LnUf7RW44an7e/UHr4oWyA7muSoO501LNgNvwrfPRZdlH94KNw9/t1mZKzmIR6DuvJUBqQHGkTYNH3fvo8l888ed2SNpQLYH5ec5dz4s5jHyw+J9Ivyw+DajP/ZNRQe2Pz/P0+gsEpCC/95p37d9XvgGtlXtVM0An1uaeQh6Dad/D8Ktqmz6XwpgW86i/8QNsKvDuZqHwQzou4bfBZdPab89gLbPnduvb99y9mWl1ywFyEEkfmzmxgODUAECwf3TteDdX09ZLyJQSUD/B1QE4nsRQflr1I+8Fb4kyCBa+66Phe56iVLL5QpcoQHiL8NghVC4tw7IgCJDyvMQHEcwwO8ZBV/nFprOgleui6yiCMN9Yk25BBliVIS4FBmhVOhRK58kI9Jd+8vvS6+gDr20eaKfTfU+8M1av5T69c0jcUC5xRuRfv5YGDq6MLq6jLUN2Qg1ZnC2OaTtvhuy6YBe+nXjOR6jbnLKGtoBkY9LuvJTU9s7W/WuMe4QBPyWlHSUjaqAwlXZkVOPDQnmKCFnd8z8zlPzSL/s1pCDHKJ0i8GwgK24ZVRklUff+uqEhrmBTWV6tG42vaJSLdXOU3Pfmc5SabQLSIsjJfpkbx3lVC2Wq25leXrI1yWzxwgVTkRbvnN6Ci1l2UBzhnRORGFwKH+/ho4pVlaQshcPwW6XnikxvhAO+1NSdWveYnMtO5/OxvouHmwoER07HXhXPWJXJJbKlZUGiUDZkY1g/k2+QxTXQrWiZpiTulCP4djmmisXz+a9TZ0NTu+jWlYod2K1CzBRVg7eNdxbKTthiLpvKtk9QvzaJzPLr/37ckcQvbij0T3sFB3GtivZ8ZP0FpG3uLxf04vMoVnRV3oZ5CI86sokDDEJaUYkYZ66rntGbURlzwvDesi7StMC1BrSFhOHkdyOxVWgYRGBHMG1nWW0D7CGDEMzTgnDsJbLSg/2kCCMiNFCwuisfMdVemS1cTy7We7Ss7Y647ouW7vLLtA7KPGnM3xi+F5MQV9MUkoaIRnJGU9rrGGPKGMI45vD0RNrjUo4nDt3+r2DavTc3C4rmlYQIz/y7nnnsKo4bBgibM4oomji2tyzqSQyfHof7uqNBXbfOwhdBU6q7Np1U1r4cDZPYpEh5JrC+xHGbz3P3qMLN4naZmUYBSetT4Eu6C63dwMDl4qKcmBCHVL2vGU6r7HtIyT75fVC4ega5gkQRUtV2rKb/dLM/OgWpJalHdbXXbXmiQZXnYNz6nHWIhGhzMmpt08+Gx92JWX6qJxRE0JvLLwv19YGSzKKUeMxxM8qwYTWXnarsjoxumxrLbHlac40iso5ieeaHcINdSOhDiuIJdyv2gxS2haCejhJplT1CeIqJXetvp7a67rJ5BUsohcxu90yCa+qpekIcpu1DIZD28txzBDQiPjM4zqNMHlLYVaOdDkpZuCKLGoeKuXA7q6HDXjfxszdOLVD4src7WxSjFw7R+UQ9PIdwWIGJgXYJa7L/DA6xtJ38T3OD9Oga1PuVudaNtUs46kJpRWLdWBH3BOQUfOGevKWBc5JirbZ7Eq2Va3eNtx95LSXCKONHcmFFwlJD/YpzDZbBONSjey5dWduKtc3rarPd2MOnDeeOUpk2ivCtydlJ7G3QKrztdMeLnSwVDbDgF6Qocdy6S7tqo11Zc7Z9YwIO0SxzS0xXG73I7UimUvWsztntV/fVlHJ0gdJWJuxMriNcFPjsxwUpGdyBb4WOPNsBZy0Q3faSnPFvUce9ewehzSjKwKHiO6KOJOYuNE3yLgvhtX6zsCXHo4U89j4hNbX0mWvV2t09Lc3XTwzweQtk12+vfl+rAVDe7jfCcdEMRcxC1vwuFLASt2ITR9hKwukQ9jQMHY88Ezp7vL2hKI3iNpzlLHkYc5b0TkWieG5MmGUyvs6w/VxTjstirzypvZJqOgRO/LlEVEQl07s0+lGVI2mC4et7XkR7U7EtmVWdh9Zt1jKzdq1nMFKtc1kb69WHdRyfuQ2wwgqoqNIUxyFMaJzVazxZXPTRl+hjrW/QS7rQTU8kzkeFfcs1ip+CAckXxXIybPscNP39aSxOpW5aexARuHWRbqXeKFD7Mwx8rJ1LpWy0wsYUoY2kc3Rj3p6t7vubsQlOAt7FBIcuhxXnJHox5q9WT2ebgivdU5KpJzSOyZ5lZ6FU2y3PrTFds646vYccgoDcj+15FbOTzDNrYy2BO6QG04BvTKMbr3jXCXSou87QmztrHV61mFkTilkD4zp0ZVic7XMRTs5cxGUbO2dEfFllN5HKOPpa+NAaMBtU8nkl5VJ1P6wpOybjBPXUT7YbXloGIGs6y7ZdDnLN3eVO9uDgji8XPhjdgtk7srWphsfcyKXj3ejzuxwIO9rq0p2UR9Y1yLBgg7mFPOGcr0XT7q5DhO0DAY91Bj/lOHJCVmWm9P5tFlftdPxKGXTueWne9t5aM2R/bra7OKaUtUddmxFTlbGrhxEzYqz7SaLXXpdTwl6umVQP7klj6cHNjaS9ljSEuVzxYC3PaM5RnlbKZnJN9drcKGPqqQap9W0CnUdRUFp2oK9rgi1hJdBBHsdhn162NtHGarjBqEvSrCnjGmPX5qB2ax2/WWDH7TNgHk7hD3Dtofhd3sNr7tiW6xGv3YkvSTsqHGow1njrLg/K0VfMFRL3IzRNbFgk8M9HKwzNtMZbmcoh/VZyLfWjbNtrj3IPbeqPB4tOE9Qzz4I6QIz2al0ycmKspzdTN5hbbDWJigP+wKmVnS6PEB5QpN57WodVJkHpifd04qTrwen4IUJ0nMKB6MYb/FKUp+m841fqtRZwZd8EIyX1qnxMo8lctWlNOPhEg5RhHLzeol2JH9qir3QiBOy3vmS18Bcwqa7O59lAhg9vPsQLiMv5ZrNsoEIjvXLiClVZlRHvGVbqW5LzODD0nP4Wl6RsQkKGw1fk6w8HDGc3VWJzK3tgMitY98aDnM+FLu16EvNve64+mqxsAXEHSFTPPBKLPj7sKS3CSwgF8rlWlGk6C2YOafp0t9tBlQwQUmGZp+zHIdDnDZK8Rpl19i9A96tcmyfJFk4ShTJ79cIh2c0wdMp0mD1cb81axZHaJkdmdpzUkJSnNMNPYHZapsyvHjKxqgvlndudUmGaDg2BttDTJZ5aKgpNxsjmICZJCOkL2i1oU7LTCTbZrnmrk1gXOxG2stXkqNXk68yLqdeXTO5Le8hrjC3kMzEJjmCGaBS6eQ0SdQZUsKIl4zsVKc+jfOyt2Tzwun2SpbVpUWb3r5DaJF2XVpDk8alJPI+VVbF71tW5W/CINw13796htYNxyTDkf1NRxKWYXNs8uSTuJVY1xBKyspNeS3xJ6m1ddJJUwO0oRO3HUf4XPiWmR36w6jutpxz9ypVEDh8S4LtbTpFSsLVZlEXjH9QYUtegeBNCTztVop7SLP4DPYH3DHzrdYl062FVPsCM5ZqB0/SxSKqCR9cxNjUbNSi0BJyuaUgl4NfTtQOzorOKUPJqPKMr0+itywZG6/E07GrXZEsbvCRGehDZdsbnbwcMytP+rrnWouHQ0feXD1TNIh+bWIovmeNS+JjgSIJfCcWh61VX2TBOF1Ljvfs8Op5eE4GEHlYBXfJ3VEsm5E3IhtvCBjNeewguJhwFhnCLQ63Kc4F2bASMgPeT8/qVJ1xppk8VXNqi62CPCsxbIjD7UVH28oaMOJKZ9V6Cv2dKKLytequ9qoQEj/qUNaiTnf/tHdLast1uHNvDNQ7KCYEa0xUHXNHgpVdeWJdG6lWUM+xMlfHuIwcj1R98LeGbpQJiW/x8Z7v8xviXxL1MvUpGM8Q0Q6U3t64sUrlAU04AFDMb5Wwxdile8turKOjJLLSl8Ld80APIdaoUx/Im7rajvWl06khBfeoclpHPeuRpUHdHZkClZG2ZH2rnLvWS+FqYxRSp1VOT+Shcd9lkMPtMNDbT+4esY4EM27VtMP0AT/Jtbmk1LsDBpPtFbr5SdmEV4Naaz2rHSlFO55Qpq45Tx2pHX3UUkiI/bZUtPFwXuXqeXNHFUryM6EqjAnerZGsbUUlpI73pdkFKHuuKj5NaAgzWNSY+G084sqFCUk/OiiBtuQtODZzgfaDoFDtyjplEjGgfiNtNsyaIaR4R4lavJVEOF0LuHZAWwxgvZ67paQxd28Ig2TCVFo1cl++eNk6pErzvhHSIscqerpBDNxkd38He9bgwQQ9HMXrWTLgu1fWdSPfrrl6idRtskn0EI1vhNLJB8IT5AFtIhxNl2iwvpNge2hgeUOShKtd6iWpoIi3zdwteswiKSJHCLuYrHMRRDzOD3Ha3ZlhhFigEeoV981eNFrPhZcC2/Aeynj+yTv1vRMWCeUtz2ht7zbZxqw939I9CBNqmKkVhtnH3vrenPa03Y9n7IawYghNIEHMYsxWXLRlUig9Bel0yrJkY6i4l93OgYExekLZyjFhIfe0KYdcKNaT6LPUJIHZ7eKgGwYdmlC/J3LRFqpabBDeMY/+Id9iZbaCb/Z9xLudPtwZZEvEg8y6J2PXpWjSXTo6IRPpyq58Rh4tf6/s7qW6gwS266O9nN6gwiRicw1zxH27VO0xOHsXKMYi7JwSnQiti1AT0jo3B/sebtSaVHekGEPxGQ9OHQWTqrfF/brcofuQ8Cjc0c5XQVRXdb3RGYSDYGF70pbbKKHwVnA6ug63bNmvl9AdzXdbPa5lxllWJaLDh+u6bDdmmxlQDmYzrJUxUdX25SrJd8BKjF3DDRupciwm60NJ3V1oOHOHDSHoeHZc5yV/EcMNQYiZoO3tKLnInQyi5bgaaY2FMFZNz0i0P7UR2PzfXB+7jIeoOB79rEzUaNUX41Je5fQRSbuLivqIhUGcvEGboS1WtYWdnVpul23Y9v3gQ5RIdyuqJi8CBrkWESRiVud1tma0HVNdWrfr6+39iO7WYJ+iCptj4I7jPWZrHbriuNQfTAbm466iNtLeOKHbk2uuckcnbfE4TFc5E48i1FSHGh2wG4ovLZrLov5QK7XumBas86t4YwxXLDkXK7eRzOBW7Ck/rgWKlfDDAPJyTyqXuzMKQn4prNCc+BM1RrRc1Uhw3es7iYMi9aaVqyjKpDZsxmuHoLt2CIclTR7tY23n6gSjtx7vVreLbhsKzpz6HaPpPCeTDR61qxun75ordNkgnYmSB30NXalEB3u+vXNFL96tH60DVgzL3hmz0YfV/oyYeo7dy31Hio2xzIoRvnHOCSsYWyO27r4Xbtmq2BMZZqVtHNkVTlgpRMfkfXlj8km8byOj28RDsC59hFo7N1HCo5pDV4qKCb2HO8fUtYWbIOyvsIUNNuaNfBiJCrp2eiGNiJJx84qY4prhIQK5crhBRu1lKtzKOdhJ7g13gouhYr+RrVbjtjU03SeMoPeT01eWkRGOu9K5Mds6BnHtwU5rcu4RY/f7e4MlPK9GZN/y2RIudNbhiHOMxNHRWF0TRWW8k5NQyLEiNH1lD3aELA9Y5AnSCjQFMTzmqMQM/Q7LD720MXmzMFwyOVHSNls2/FpDJBO1B0hxwjrVM8qyCVI1qGHF2cfuXm7TO1smZnFSYtORY5fMvfKAYkJ0N/Vl6Bz5YosbfnbDnJ3ZToNWn6iTLcmRA8fr00lWEI65qN0udhEwmzf35WjqFnkxBN3V4gNfhuJIO9olyehLWdpTuioFmNBznJbAPEfp49nbaJ2S5KcRbNkodI1dA7BXuYPmWdj7OomMPSHsiITfRAdvxJHNMjWPkH2N1p3OHKmdnfRdbwT7cz84q6GYjmVzbvCu0s3rqqAYGA6Sql53A9NNYRJRrNnpsT/AoWm2YKw4Im6q18ZpjRWjPd4gCNkdbt1+2G6LE3GpNa89e/CGxnNmfVolhN8t+zPd7xpI8YlGd6g7sxttGLulokcIU+SF92uY9hrCQ6i2HqQ17jOBBLP8YTqxNOhR0N7suOWwNXXmAKiSvIPLdbdx9kdkv1rekKtYXDopmiCjdqWbocmXCo8yDjIsMGF6mY2xWRiwVg+jLHqx2S216qHRrs4km68hf8L9Ze3LsIYc7IxDmmtYY34fU4FMFGDT3JNlotwk9xjQywHXCAr0t0i/rSZqUwzuYZPdeTLqRooJ2kN+UhLbdyNIG4kd6Y6owIMgxJcTXo+4BtM5xUdlcdRomn778DYfGrw+/f/pSGT+Bvz/7FP086vxt1O+xzf/0A0+P2R9/rPgf314q/0UiH1+OW+yLv72CfoP380/goUfH9/NnyeoXx/nimP77UijdeP5T7LeHiR/OhQCT7ywCKO0nS/nP5X4WkbRfCaRV1k5heHX+bT36+u0d4b0OvoBSLD57Oftt/8G5kws86gmAAA= -->
