---
name: "rar-aibast-library-sales-qualification"
description: "Automate lead scoring and qualification to accelerate pipeline generation, improve conversion rates, and drive proactive sales."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/sales_qualification", "rar_sha256": "fdcf810419a92390362b7b78faa890c89266864c03cc01ec0b984f77cbeab8ed", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "lead_qualification", "bant", "icp_scoring", "lead_routing"]}
---

Sales Qualification Agent — Automate lead scoring and qualification to accelerate pipeline generation, improve conversion rates, and drive proactive sales.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/sales_qualification_stack/sales_qualification_agent.py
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
      "description": "The process to automate.",
      "type": "string"
    },
    "trigger": {
      "description": "Optional. What starts it \u2014 schedule, event or manual.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `sales_qualification_agent.py` and embedded as the fenced Python below (sha256 fdcf810419a92390…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `sales_qualification_agent.py` first:

```bash
python3 sales_qualification_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 sales_qualification_agent.py   # or on stdin
python3 sales_qualification_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/sales_qualification_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/sales_qualification_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/sales_qualification/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Sales Qualification Agent — Automate lead scoring and qualification to accelerate pipeline generation, improve conversion rates, and drive proactive sales.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/sales_qualification_stack/sales_qualification_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/sales_qualification',
    "version": '3.0.0',
    "display_name": 'Sales Qualification Agent',
    "description": 'Automate lead scoring and qualification to accelerate pipeline generation, improve conversion rates, and drive proactive sales.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'lead_qualification', 'bant', 'icp_scoring', 'lead_routing'],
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
        "upstream_slug": 'sales-qualification',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/sales_qualification_stack/sales_qualification_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'f6457349bd0737da',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/sales_qualification_stack/sales_qualification_agent.py'},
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['word:automate', 'word:pipeline'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class SalesQualification(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SalesQualification'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The process to automate.', 'type': 'string'}, 'trigger': {'description': 'Optional. What starts it — schedule, event or manual.', 'type': 'string'}},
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
    print(SalesQualification().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/8V6WZPbxpbmX+HUi+2GLOybOm7EgARIgMS+A9YNBfZ9IRZuDv/3SVaVJKuvfbsnYiIGeigk8uTJs37nJFO/v0TrUg7Ty6cXTtpylv3y4SXN5mSqxqUa+ufndRm6aMk2bRalmzkZpqovNlGfbs5r1FZ5lURPys0ybKIkydpsehKP1Zi1VZ9tiqx/fgEUHzZVN07DJdskQ3/Jpvm56kk8f3hll04VmAMUUbI83+aozeaPQJ7sFnUjeH/59Ns/P7wAJu3Lp99fkjaawacX60lm/FkUsKSN+gLMjXeg23M8ZlM+TB34lGb55n3085y1+YfNf/xHc42mYv7l0+d+8/58fnn+M1egVpkB1aJ5ydJNEo1RXLXVcv+44dprdJ83U7asUz9vos28PA3z8W3ld07DuPnHc+7nt00+Ftny8+eXYXw3yueXXzbDBPab1uf7xyeX8edfPrbDNZt+/uU7n3mN6yxZnsyA1B+/vI/f2QLC76RVvvli6cLufa8pS4AzAPM/6fd83kR/Z/duki9vxD8P44fNX3N+6vMPIO9bkMSA71+zBTYAK18+1kPV//y+x9P5fdQn2c+//B3bpMySpq3m5X/E97c3xiWITGCtd5P88uHVff/cQO+6feP599uOIGD+bzQB5F+3+2aov+P96tn/wvqZGvM3X/4lu79aAP1j89vf6vbvFnzY5J9feJCRIO+iuM0+bX5/DZHffkq/f/zpn38A1v8tG2tYp+SVw5cu6qs8m5cvX377aX79/NM/f/tpHUEUZ1H3ZZ3av+L5V3Z93ecHC75T/fzjWrC/0zf9cO0333Jo8/sw/q/pj48bF4BA+v37/Gnz50x8PtDmqcTXTd9M8KdsnIGsf7LjLy9/ALzpgTZr8jr9FW42P+DNhgMgt2w+rxiCEpv/z3j5NCF3OJjCgbMFfiOothl83NjlK5flKecb4AMQ24CMB/hWzX8Ctg0YPSHvqw8/920VT9F0/883yrxqs680b3ZZJ4CMJme+8o+ACtMr32r5uJEWwHmaKmCw6HP/NViA9Juv6rRD0oDlwBZfN3zOfpW0jObyOf4OHCAqgEHTp/6fezCxxm2VbPIsS+MoaYBU09Po757oB2DPId9cyyopf9BqA7hP9yf/DRCiWsCfa/9qOnUAagJ/5dPQfSevnkAPpEjXBEhbZlP2ceOV0bIBuT1v4gyg9ZMGWOGnV1abLgM2BiJ+s/BcRuObMMPUfBUwevriLVj+5IH3yfdAAPu9yvIUH3CN0mgBtrwCJ/Rpdnvz7Dc5330FhO2AJ9689KO733Xd/Dmq//Nz/ypj9BrGr+HQtk9A+JNxNks2dfNr3IEwbeZNOXTZewCBSHjN/Y9v6fuGD99k+bR5ayzesmTeyO/ff+6qZBrmIV9eM8750TWfNuWyjPMnGC6qpVzjj8nQwd9WwFEVg5L866vE86/vW8FxO8TwU3P4bQL+339Dh8VfXrPly7yAsJnht8EP+fk29Zczr9w+jvcfxH4z81dlf5h6D/ZPG/Qj8hF5TslVkj2j+f35tFEk+2k8M/vu9ffQqJ7OuG/i++atKZvhryRAjmLKiifxm0gzkAkEO5gGOz798rn/FhnveZOUoDF6Asg8/Cmfn159+vnNjcD9fT8smxlM9QvYO30WiCJ7tmLtU/A5e/nUr2374aWPuuzvWrAxmsAsCJv52a2B5AEgu1TZ6+gb4D4HP7abr2kF8CAdPj2z68PmWRw/bL7VuQ+br53Ha2vYr6Cp++1ZY59bAlLw5xvtt142zl5A57jcx6e0b43aE9rfS+6/CvFMKiBxks3zK06/Z+lzx39hAl6KIpv+lYn2+hK171AB4mkCNq6+FYoZyJmubfZhA/wFEg/kEoBIYMW/2AbsM2XntQJY+1T3u/2+qzW86fLHqxmWt27395evkPHugyfJm3QgEX4FxWldYBCVYEMwfosiMPc1bb7my18kwfsKAGsYSYEleZrkDIoQKBuxGM4iOIXFdEwzeRQxLJIwLEZRDEUkCJ4kCJolSMwyRE7TSZxFMQO0At54jb4vING76ikFHUUInec4kZAsE5FUhjM5EjFUjjFZzNAJReVUxCbo96UNwMR31d5UedptnLI5my5Pw/3+8q7h7y8xRQBKkZgl7u3ZwZAbEb5cm70MPagsuPKshLdigU1kc2Jvc9B3bNpa6FK6I41eRzGYcU4KKrviDuWtmVvKGVKDvdl4qTdnlt5WHFeMxxm9e9B9DM+mITx0G099HE71RNVvexhmupypTpfHHVlKBC41LD+beGQeJlVVdvndiweLceM23R2RaU6X4cKfYUEL1od9MsnLA0k6BtfWdBzMHCEVeBDww23fL2kbHY0x2SNRRjpGAwmoJdtKeRh7owtprGOriBZtx5mZW7PEdtY68zFww2J/E5Goqli5y0Ji3nq2mtKqtIs8zLnNYf5g2fyWdm2S+0STI/XD1GjF0NE73BFRc0viKKgPOQPtVLWPb8zsyzaUxEdbo4Wg9czVjoxSezh3b7npcHWeHwKWjskF0sltIa+pLMEY4eHnFHWcsD5nVicTwxVp2q67Tz28P55VaMeYVqxtJ4XdMRkc9cseCtHy0HJjbY11fOegMx0QiTsJcZrWNcbXeiDxWlNCI5b6JJo+1L5nSgcqdvv0NLSaC8Wd1T20UW+Th5Wao9xBI3NzdD6oYG3R60tm1q4239RDrqwukYr+equD8d7R9CH2RQyRFlI60fHpIF97mphOgaJgN5nXDXgfw4VOnFADok/nkOOH9UKzkAwFM1VTXCGeXLJx24JwpGvNKWJL3VhndEPxslMvnH1Vo/1jQE7RycGVko0dNyIr3cVOsC5UUuNoN4dkE+IyXpju0vRl8wg7KT0SOymuhHW49DVPJtSVLR+xXp9kuH9AtcSVBxQzCMZklyvRPq5jTlAkDEszMZ3p3DqNwihI3TEN+2651qUpmortGjWBFqXWtdfGDM4Wsx8aQdUV7qjMd/TEx7CoXRhuYpX50N06eUeMO1MJJE+Ve7bKCQ+E9ozgLgbBmg/DbHW5sdMFd2EmVJZreSVPp7k41u25TyU8lPeQd5MPlhNeDCW/7b0zIwfO3C/3g966YZZGRnFw5cNilVxPKH4lBNE5lA+SJB621PHYdsnRSQrTGbHLdfcwfNYNDMux6FnQWFHGFja9c6NWXpaGWxmyqHZKqEQaU+snqJIlHGzYNM1FSJ2HPNsmLZ1sfVDd4+HQMRR0Oxi+Rh7VSRIXxbr4BmXnUXbT8XL0QXkL7C1WnbkldeU9Imq1tVqBeC8qIRoP5m6ytduZpwM2FKRCWBr0UHuiapahJqB4Nntni9bgAokl6pLvoRtymreHRk1ArrsDiZnK6QitBYNldd8bSrswFqef8smfWN7IbxI9yOEjmk2KiYSTWtOeFdSaHhaCt3dX21GUjr8/hkrFq7O+x4tM3hqTJ2BSBNPBSZY4F0dJvpaYlO3L3mcgLApv5wDNsHvTwXE81Zx6yRJpt0uoeOerujfQ0QGiTkqJq1Gas64q5SzaIUl9F/FtnPNZcsgvLoF25UhbAB1on70VKl34U2HmxS5mqXa25ALqGZnJ8D3EioNVogydHoym1DFpOfMyc0auIn2WXL5cWgtX1XIM7oVP1yFRZ74kUsqBfxBQw9t37y4dB4DOFkM07GO6OBFV32e5cD3qlnLS4eTBpWudCMQb3S10Ox9dSgb+HEWyJDjKNL1VPxeLFwYUvH3IuE66cUnnRVh58TzilY1ED/3u1ShzN1AAQvgZnRorGZdjVfaaBc8wCdxMIQnI6NJsLiyujHFBJXgAbR/6Vq37xsktFYPGxCCayTQVh66D1ceR4rqmnj/SlOPXbn92x5T2FnORqMUP4xa70KcxGFFO5Vt2WiCfali3msdmzCV9VLH7bOHn/mpK2zG3GYiTmQuT6A1Zb5mJ42FU8PkQEYMBznZkfrT6a6QznMSdgtAQ2djO9UyroKDj+LGlg/10LEiEXk8GbBY3X3sM/BHiqCoMB7JzD6BEdObBvT/Myu8HZR1KWNLuM0Hanl1C+Xp3Jp3XHinUpqeJsXZoLbEiinHpUTlsGavyIr9U8yveL9YZBwVnulOjuvLHMHUu1UFYeoMVPTFlYzhM5cugRwtR18gtvDGnnRKp2fWE7AgOYwd1CcKkv+96bm4EAAasVxijOfLYyZm0mFoeju4WdjSasXUUk6toVLvDHmJWfHqw9OW8kCg+nXtooa3VvwU9dsqwSko13A4lMZh01hYMagiGo7s0OGIeNBEdonTQTgRc5flF0+UHDD9sVrwDB/Y0q4wqdOtvZoEY5x1brRmUincACfx+Oa6RqMMaRTJnsdvtyuZ6EVxztl1eNccIcdd9vMsgu7kMApZbBwEuzsvNvjpHNWIQxwncnUKJ3q41Z4SbbyG07U3Yjcb6kUsqaSuDfzkLPjdR/WW97cJJPxIE5N4e8HLYY93hKLbL+W67wUCIvlKrN99R0ALtLrOM7GOBHhLOg4SiZMlTBF9cQ3LSk1dPVXWwRlg8HLCH6nqSsSRoFJezvT8gbFXHCJH6nBb3oHhcIBHxCkEx5uzhes10KyNbwEf7mHq50OndaX+gOm3eVStkhlh8cu2dD81nm6W8YzAk7WoqOVldI3kXnGUgZtqqjhUqtTJ5CdcQiRpxWT8EFswOllDUzl43Jkjzbdti9NaCB/LAV6zDHUcQIsdbP0VDuKSKP10O6Yy0ftzX42zlWmnA/VY7GfHIny+pP8lnL28OhVDtpF0ppxVRyAlWn9TT0y7bajuqPkqmM64SQixWt/waYSjRJQ4SIyg0YTuZGrbGSriSusV31IFwZ5Cg2dVvsiI49we7qFo0YpSCR7J5a7oARhsQXyN7DUyXvY2OLO4y9aDuHu1ljmZW3OLXpAEF7XrxDrsT4zXnNcHLlXRLUCTSaO87tXUpwuNwSfiWz+8GMolCWRw1js93IWrMoulLEZ46HJcRDzU9Wo+iVwhqVxgd6ipSbdmtDQ01seh7LXa6UVbvwrXYRpS0I+zhLjbEmT7bJVOIreXEDjj3mIRz7ROWM+ygcg3Xw478ZciPqKU4imesEzdczb2I3HbdXZv6UA/6/Vqt9UN0Zhp+mHRZtRdHqfWI3nYxsrL2fjuC1NWzMqCUUw1dj0c9I3sjs/jVrmNqbGAseCxbfU8TQZpRfHoxnPjI4fWMFku9v5TJVFj63tuh/Ql4ixTJ+QydtZPsYXqXpkcSlv2AMH1mWqsgZR+yhTxwWL4jFs8RM0Gct0rhKoSwlhy3JUoka7WzsOrWwWtc2mktL+8rdOm52JAC+xYuuX7i12Lbs3k7V9c0d/1Hhkb1ghbSoPquH6pS6rXUSTAsL1q2qkm7t+1KHhB1i/SGti9TaV/eVHrPm5pnWaoSBEvC7QdMtFjy2meigCa8IHiPo5QTlu3zLueoRo8aFo2iXqeJCSw1oN6fO8x1bH0b4cxEM9sjIc55h6BFUs29b9SelHXmdgvHe7EuEUTl5LOkhKdhcYuwU5drRUwCjMHejd36wakV1KAAb0K+Xs8IOkA3h9n2vdkFBeIt655cj/rlMNZQofOiA8/yTqYrI7zJDMxRB6pkbwr5uBh3NFovpwS+m62aMqExkKg4xqSdJahE89t5FsNiVGq+S0Ok50ws3DqSgtm1rWV42Ye0uL9XBTgAZMNhRxxDnbZwVGQLGjvz2lboRSbYdje16bDHvDLuAb13VqMMMmXs76Y8mvvbGVtT4R5iZ9eNuyudZ3jTHFoWakwZv1iPXkE72yIRLySCUSPbrHedu44zgXxcj1mKBSWRnx9G1jsTcAbi+CPDqdqxw9OMnSaSvfe8ncf9/IDuCEtjx8nP2cy5b3fdvtcmNGdI4n40QVEQw0bh54wLk+p0vk15xui+ckew9hzByqLsUqbPmn3Qu4d9BTNxOVLHbmTCoTpflhrSkOwi0NWwJZeBn2/g4HGvbRGZqUaHzPEIRTwXeFlZXWebJSy9vA7x/oqT3dIZjGjsg0Afu4PoGTQt+lutxMliueUqRjpmnYw5AvtihBBsS+Nmnqf8jFlR4jzaoMQD3kcMUudqxKOFqaTPZpMa+z1+C2GDVMzthPKwJGunldtq3aMupSDUJfF4ogtsFzk1JO9i+zGZCO0Fa91eFVDOT7iMpKxJYrvDuQ65k7j2KPlwLycl1axgJdRTrIDu1h/ZhXCJGj35NWEY0qBcsgO8vaAoigjgtNCSkMEXDG2JS3OCIptso/h6doIdtK9zWcrACWreusG8vyN24vP+hfVqA9KmIJlCuGvzKYbAQVlCTLnyx5abF26vdnz5YASEphdcr7wuqOi1JWJlG7e5HLgmFtcRBLdkvDdx8Lp16ewsO6lKn2iRzk8TvVcMbgsTWHApzj6xxGW4ReQkQPL5KI8eY5284abbMtFyAmrQAs9dy9VreVAXRno63hG0vwwnPhU5Br1ebf7qrVGzXwAWe+UkgNMFird1hfaeXgFQDyhoZ1HFcKEuoLbfkot+mWde0PEiP3KtKJEVcjqf9fxAOYLAMUcAaoOZJvyR4xZaqx60cxBZ7Lp3QzqFhEwW8avdKyYqMUcvp9AxvkyzaeFCnj0u4mRuHxKht3OBn8iap84aNwbMbvKQnFAguVXcm+iHlySFIhUjHFlJ6MbAIE6nLsKK9bonIqI+QVfKQZMtxmgo0TKtvB10MSCEYXs3PDgiVU5Xb2ok+0efDNSRb1Lct+Y7Hzvaeay0uB65GCW0q3ztBm13itt6PK3YNbjvOKIWmQGhHwA+G61EWMGqxXGariO9dXR5dulBEA0dnFQlSBURfMLbee26fhFgVyRZBy+pk8jDOZMdxpwhuBVbEHOuO2rNklrARn3BH5OxT1l6qI95vjYUDBp+lihLcBbCWQUPD8WKm4l8SA97UNX3kbK149QuneWSiwVUUWNx6/rTknon0emvt3Rf4BFCT2eFxCY7HLbLDV0H8q7g7Kk5M1PDj0fU9EPjKEWj7oJTCCJyrr06j8ukT1kFWht3m9JcoB2XJD1Bx3gvsXce7SRb7gD2SwEBO1aP4Hr32A1Rl5ytOrRplohgS437gZYaimhsirmfMXs8wk5HUo+DRddJHHNo59Wjm3rgYPaQIeoM1xN1Vlh2qwPFIEIQmMYAHgjihaYkHUqGsq5ZzTxAnk5VPVvqpHwc5h6LIxty3SOV7GMMUrX9g7GyuytAMeizNLJobrXn5SI0BMji+yAoUTG6uXVKwVeIReiRUyOxRDON2TrXB3/msXEX2kPige4544VDTLHmdKqv4dRAhJ3l1WW6hqAAeIez5tkO5V0oPFrQC9FW2QlvDo9MFeCHsVUjvz/t5oO/q6f7/t6nQSQvLRmiuwTea6imEYtybNCxxeZH7cLRzXSyQvFR0UQzz1sfoxL6mKcFE0u5HWgtry6tMLRK2KZZwx57nvWWoQJb6qe9K4mYo90k68F5aBfm3llZpxGOIF6EqqGNacZkM5Qlt3cFI4+aSmLZvUcd9zTOd9lHdj4xMOtS4OqDROZQl8mpXZdj5t+Oej3cHjg/l6ZDr8vJ9Y7mtRzcWBJ0zzrAB30BGSXk9HRAQ/Mm8jwyeRRJCn5rhN4CzdrOgR/wlp5nw0OEbT13vJFGDrPHVT4TjkGfRUV4N5TdvNTbSua351QxjjlxZq2VOk5tYijFwK98y6QVRldkuB+8hpA0jEVxrh8p20y1GacD3pSpc3Sq88Q2+r3IaPsjGwxejqICLPegWRI9Qn+gSJ+hMmrlTEi0Eb07eyJpMsoYwiQNUQhqw/zMpYdEkfvVVknQSvaPx8jiMek7tOr46iBnJMoYTJvrCd1F/pGw+2raX6ZFXsIY5nnisCU9uYUTDYOc/bboSxdWr7l3KelHmVaXHNT9snC3jgrfxR7WpZvdY8C0dZ7tCG/h1wZUNAqNttu9cYHVEbcigh/q4ex1u2vzuFB6XGAOmnYQQ4WW4NeLvm1mtkcO5Barxr3JsPodxOFdDDGxNPFzRVBNnTKKurSropN4vq041B9OMU4+5BL36uvA4KaVObZ1N8lLsoPqGyp3ya1coagSxqEfw4b3+QHzbziuMrB8kQktN0tD6xV/pCD5useQ+8NNJvphQ7eVbYjTSB+WWECUEqKdI6KBNl2NqNWrrgTHcf94+fDyvOR5v6r5d/dZzx/S/5/9nv/20/vXe9vXO5osSj+97vXp30rxzw8vU1IBGd4uJuZ2Lb7+qP/DtcSvr1x+/a/XEvN9XrLuy+sd8m35elO1RMXz/w+9xFj8pHmufF5nAZH+5V4jjvrnzVGVjF/eb++/Uk7DujyHQML3Oz0gGP681Hv54/8AZJL7iUklAAA= -->
