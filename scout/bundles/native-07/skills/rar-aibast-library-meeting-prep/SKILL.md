---
name: "rar-aibast-library-meeting-prep"
description: "Generates pre-meeting briefs, talking points, objection prep, and follow-up templates."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/meeting_prep", "rar_sha256": "32f2165ba513061fdbf573b10cabf03091fc043961fe340700e343badd3aea68", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "meeting_prep", "briefing", "objection_handling"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/meeting_prep`. The original RAPP
agent is preserved byte-for-byte in `meeting_prep_agent.py` and in the RCI capsule.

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

Meeting Prep — Generates pre-meeting briefs, talking points, objection prep, and follow-up templates.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/meeting_prep_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `meeting_prep_agent.py` and embedded as the fenced Python below (sha256 32f2165ba513061f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `meeting_prep_agent.py` first:

```bash
python3 meeting_prep_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 meeting_prep_agent.py   # or on stdin
python3 meeting_prep_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/meeting_prep_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/meeting_prep_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/meeting_prep/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Meeting Prep — Generates pre-meeting briefs, talking points, objection prep, and follow-up templates.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/meeting_prep_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/meeting_prep',
    "version": '3.0.0',
    "display_name": 'Meeting Prep',
    "description": 'Generates pre-meeting briefs, talking points, objection prep, and follow-up templates.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'meeting_prep', 'briefing', 'objection_handling'],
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
        "upstream_slug": 'meeting-prep',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/meeting_prep_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'dd77577311a9503e',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/meeting_prep_agent.py'},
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


class MeetingPrep(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'MeetingPrep'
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
    print(MeetingPrep().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/7V6ebOb1rbnV1Gf90ech21AIAG+daueJAYhJGYhiTjlMM/zKNL57r3R0TlO7nNud1d1yy5LwNprXr+1Ntu/v1hdGxb1y5eXDb/daPrLxxfXa5w6KtuoyMFtzsu92mq9ZlHW3qfM89ooDxZ2HXl+83HRWmkyX5dFlLfgurBjz5lXztTlx4WVuwu/SNNi+NSVi9bLynTm9RmI8UYLXHnNy5dffv34EoHfL19+f3FSqwG3Xk6vgmTABdCmVh6Am+Ud6JqD69Kr/aLOwC3X8xfPqw+Nl/ofF//5n8lg1UHz85ev+eL5+foy/1G7fNGG3qItrKb13IVjlZYdpVF7/7zYpIN1bxa113Z13iysRdPWQP7n15XfORXl4p/zsw+vQj4HXvvh60tRzj4CZn99+XlR1EBe3c2/P89cyg8/fwYO8OoPP3/n03QPT83MgNafvz2vn2wB4XfSyF9802Rm95RVe05UeoD5n+ybP6+qP9k9XfLtlfhDAULxY86zPf8E+r4G3QZ8f8wW+ACsfPkcg0B/eMqoi97LrdzxPvz8d2yd0HOSNGra/yO+v7wyDj3LBd56uuTnj4/w/bqAnra98/x7sSDL8v8bSwD5m7h3R/0d70dk/4V1GuWgQN5i+UN2P1oA/XPxy9/a9u8WfFz4X19oL416kHd26n1Z/P5IkV9+cr/f/OnXPwDr/y0brehq58HhW2blke817bdvv/zUPG7/9OsvP3UlyGLPyr51dfojnj/y60POXzz4pPrw17VA/jlP8mLIF+81tPi9KP9H/cfnhWGlkfv9fvNl8edKnD/QYjbiTeirC/5UjQ3Q9U9+/PnlDwA0ObCme2DUjDP/8R+LU+TURVP47UJziq5dgAC3UebNyuth1CzA3xk1ag/4tYmAY590IP/fwK7wF7/9lxXZAFc+pZFdW/UdfkLltxkIf/u80AGLoo6CKLfShbqR5a+5FXh5O7MHJI1X9wCS7HvrfQKV+2n+sYjyxW9/ZvPtseJzef/tAazRK5ypO36GsqZLvc+z0pfQy58qOla+8EbP6QCztHCAZD8CkPsRGNMUaQ+gcDawSaI0XbgRAIu2qO8P3sAJX2Zmv/32G7Aq/Jq/Yi+2eO0NDQwI3tVZfPoE1PPTKAjbr7nnhMXip9//+GnxPxf/btWD+SxDBpD/dDHQ8KBJ4gKUTJcBMuB9EC+ABw8X//7H05GADehKCxCQyI+818Ug5RLPffOqtt98Wq7WC9sD3gSezMqifnSuqP284P3Fu75A6PxohvywaNqF65Ve7nq5cwdcLWDOuyfzol00IK8a//5x0TXeQ+pvINgPFTNQu1b72+K0k0GDKVLwz6zmgwgsLvIIuP895q/3AZP6p2axfWPxeSHOSbYordoqw9p6yvCt17iAxvK2HDC3Frk3fM3nxunNrnpk/Kt7grlnR84zpJ/mmC+cIgPl7TZvsoNnX3cX+qMd1l/z5pnNVj2HwgHoDoQGXeTOGP+PZ0o1YdGl7sN/QNOZ0zMK7jMqjxx8tu/F3L8XX7slguKL/z+TxCxtw3Eqw210hl4woq7eXr3gFHk7e+t1wgFdHqyvXzP+e+d/q+43kPuaP+v3H6+UD989aV6Bo6uBqepGffAHgQNemPk+8mrOk7qeM9L6mr+hKdB98YAOYAsoQpCkc268CZyfvmkagkqbr7931kccane2HuTOouzsFMTV9zzXtpwEaFXPtfF0MEgyb66TIYyc8C9WLQB3EEvAfwGUiEC2A8R9uE4sgJnA7X5dZN/Jo3kSAlq4nQO0Db3a+7y4gPSeQ9yAmgJRmGmAF356sFpkHvAxUPHdw01ola/KFHXypqD1zLr0zwF4Pvuejw9VZu0BU8u1WuDKYcZC1xtfA/uu5jNUQNdsrqDHor9G+2nq4s+o/4+v+UPFd/gFhZnODfNPvgEJVmfNI+lmXGkANmTeM39AIjx64+fX9vbaP991+bJ4HaQXm+CBX8fn/Q/ZW5t5dKTzXyPzZRG2bdl8geEgasPO/gzKFX5fAT9by0Pj5r3D2Glhw7Pl8OsD+L/+hm5pf2ssgPvfmhZkTQNbDijlvP0GKs1LAQoCtPNen8E/bDd/UfjVwW9m/uXRM8u/LNDPyGdkfnSMnJn5Wwf+sjjx+uw21fseb8CwyAB6zWG4gw743izeSIAeQe0FM/GrSs3ccwbQ5h5oCSLyNX/PiWfBADDOg7nTNcWfCvnRNUFQXgP4DurgUd4C2e48OgXevDtJZ8Ub7+VL3qXpx5fcyrz/tiuZYRrkKDB63rmAcgFzRxt5j6v3GWS++OuO6lFIAAHc4stcTx8X87z4cfE++n1cvA3jj21S3oF9zi/z2DmLBKTg6532fbtmey9gF9Xey1nN173LPO08p9C/V8Iqy/T+30CxLWbR/8INsKu9qgM9xZ0V+m7hd8GvoD0LntH5dYv2+8tbHT+99MR1QA6y81MzdxUYJAwQCK5fAwye/btx6kkKMAa0eECLLf0lul7Z1grFkDXqu7a/IjAbRRzL9hEMoVDfQXCMAo88DEcIBAFfmG25LmZ51poE/F4z4tvcJaNZPGFZCOH7GO6sKNJarT2M9BGLXPtL0rNJwlmv/bVFOej3paB7uU+bXm2YHfY+2c22P037/cVe44Byjzf85vWzgyHDgpdEPIZ76IpAo+mvFfRUn6+3Y3Rml318lVbXAHWYRoLEKHQU68qntoKqukDcqdMB4ASkHqBBpw69WTpnzeCWyX27icL1qUGmbmoIKV5C0NI953gMw3DoQqN4Xa2syyDUa6PNy0QkKz49V+kgwXx8iy+n+jQlF1cj6NvqWqL+bi/VSKoV8YHyiA7JJiy01pszBcUyrrL3ZqTxvtWiRCwDLzM6E9mKobPaZ2dNOOe3oFhS4rogBksczTFl0MKye/UclLF5YTNGdkiWhQuNM/Bme4lZdyXyO0tCivym9gyGUiImRA3ch7pfRdPBXd6yvkYhcVgdInyJjpdhvXI4GxNjM1o6fZ6Q2CmpWzXSVuLueDzqyiit0/Lg49d0Kgzz3k7wjci5IcInU6aW2soRiKZM13uhnIoqimVNYEq9snzovAyWeEhFnJmI5h6xohjOqGJaSiRzV5LuhOg7LNIJvoyb++VkdCuOkxXoRAYDu8ryUZ4sQqrXZkf1+qQxzLUSdhepPRJrwxQq4ogW7e5+kXe3RoyODTqRzlh0FXnJ1cYje+caJqZ/lSi4pEJibcJCzPpM1mR8HTssQVZOQdtmoQwTcdyqMB6TinO7nqASmZhbtL8voQ7DmzIiiiPPbHqDtc5iGR34zUTjMp4uh9Yq951gJuppIzUX72Imyq6j4loIWbs+qYexb1HuwtGcMDJ4l1/rnIVkPyIc4ZqFnHBWrD2mhR2vrxvEO8HClipROo6UfILhZNrxh4A8XKbsGDGjo8Jwb/SkYWbnxLlEShLneUZHlXFxsnO2idOlhpFXyeQ5H/KPPdnfhDiSdWatJCktlHLe1buB4WuX14wbzh3usH/t0VWHraDJ9aPY9XsCXmtkoHKQZ6qqdqw2+sm6XLFMQF2rMVVGQw2tgQcWN+yLGtWmrbje3oNt5lTRDrc5geFk2xahkgbkOQkrtmgSZuvyCRPGIhkPG+Wg18pGQNiWVDaTJpebU3gwNiFXrLy0LzuFuyMixE4xzB9PZaQVPI4OeevzdL7SD0ZjhIdMu8fQwRxZLjyGDcJP/ckAoWQzyoS2O72WnYRbMeIRFsv0JOZXyb/tb2sK6WPkNCYrMFghuakMlIgK8Wk/HrWb0ZyWfHm7NlYAIfJF3Q2boyluayOctFuV76xVn10Nvmazeu2KBSUdWwXiRindaIlopYyy5LqBl7byCtGzu9HAxDYuu5094nrbEX4h7Qp+SW4tMH0O4iXWWLGRZV1k6109eDR/qBE03zGlVhHiRdDt9Vlmp8CTtocjxyx5C17dhImnl/k40nFAuHgMTTHp28alcVZST2wjHW715aiwK1lSNmNlo6GQ7fc3XxD9okGwYVUaKIYD3CVaOR0SrRQ3/bmA44sunPCp6U+bTGp1VmIRmwXwjgd+Ivom1VYJiWBydcgrkZCHzMVJhGAPbI77kzyizpUYvK2wr4fTzU+Wm2y5hXw36lQnQ6t6o1dFeOa4dmUWnLRETqxNu9sKGvf7NDoz3k4fho1fAwDdVLoICwbGRJJ7XcdSciYHaWuYNYsEbRWg8Ca/uWoAonN3bUapSd0NREXWj+M2ZtnDLSI26+Q+oks6wjJfNbpjSwpMdPLVuLfQAuLcBDS9VREMin2ECpO+hk2Ix7l5JeEDySlCz+bHttx7/rCuMxENTNnGb3zdsQxNZ9CaEYl2eeSjbrP1Lfx6Jbd77VzKK3Tlxez12rmEroW4U1UXSLifdhFvGEl43oqcjnTXql9dvXQTtre7NNCVrvWEokuJttltbAKR5ciBaYu1Ub0JonxQJmjray1JO1dfloOOyTSuuZJ6eSTOoXY7tsX+HLrjkU4iJh29ZagNd98Wb2tGPt/wy3QiVc3f9GpyrtyJu5RIoQcHiq22vp0oxTpmnYpg9opX6afdRMH1OcElgprw0DpcBxQfuO1arjOhZQlzPRaShvQboeGqs1XvUj8cq3tVnjp6W3aaOcoZIXFpru3b0KQ6j08IdC2iR8rTZMMztsKOS50yhUgCS+mGMgTKT9bKhWVIdjvQQq8OtLIKj9ujOnRQFYw0qw/YPTpux82aU6hC5/gWY9ew7+8xakykxNUUYoLQo7EsDoUF8i3R766xPDCWXvqRcPHOQrPt7Bs6JCrdkTZX21NEW+ZhR3mwXLMRCXkyTkEk1OY5ksG3iSwHgU+3EnKVZSle2ZgRRkPUrfci7KpSL1Cb4Bpwg8ZWcGsjJy1E3GV3SCIdKmgFiVyZl07H4arlaN4HDHVjjONuPCocu+uV/pYy3DQou20+LsfKUNcOw96FSdjZ6IEdBKhs7EKxDDUjHfuITzawZV2wh2uzLK3DvTmf6VWY6c4ZbTOQ2J4L5xW0LkPKxnc4Ra6O1dTTm+vKuTe5WjX8HaF2DmM3FBPsompi05QL+as9jRHq2xHe7Nimw6udN/Vb/LQdTyMuHk7klbrZzW46t02Esgas8LgVB/5wu5OCUJPb3XnIPCjwcHGfxaIZ8BomZDJyv6EGd7sfjNsgJ0J7HRPzWO20YYsnU+WMuDdSPMSFtLIDmQHtbaghIdoITFDV0cqx+bUSHk5yv7c1/ngOpANETPlROKRLHHfrfR4HV7lk9IgR27NHi1NXGjTFtXKs7Jgjw4RUJSTntrUIA+x41GzEA1VjS4BGq5WvSjju7MmDO1rCdcV17mgWZJ/InguKWdBDhJZXZ3E8Wud47Q3XxFNGQzpdNqlUgXyn5e19YBstC0uWo2yZCCquOvZmdKevKr1Lh/vhxmOroBBhnzB0Jm+625C4fF1yeT6Wql0mJ/7C6DXdDH63EVtEvCqB7DmGZZ5qN1DzlrlvObSOk97bHCu2dWolEaZJ2CBqJW6yCbWE9UYqd6B6C0TLxq1YmsaRyje4vYuULtyez/5yhBlQDYf0SmxCUfI5S6eL1eSYvXZmR1OO1lFcjOgUdAJ3rVkq2YFBEVKvRtpWqjKcLlobbcjucGldla4tpLwThZaZdsllmEBuj+ZOalgIw+zzCrdvNys6VLxYH2UHU8uLCxRFQ861aKOjJya1q2UkVGsY1SplC5APnyCeXJ8PiWXV7THZ9svs3m44xtif7MlwqWg/IJv1SZyUi5qa0YHaIBZyD8OsVdmtOo5oCfqIB1VnQp1EWyo1OhWqMg1TDJVj1j7vTOxy47ehVp8rKMq4HUiydUbEaXQ7rYsbz/V3eyOaxGVXilVaXLGJceFQvrS1NmBEoqQFpZ19Ed9ehKTskpxIpVDxuqWkkxzhXmQtI/ONhZtEq+yv12N4p8TRLc5LQ4BrTu20S5jKBEKNxi4UaUOx2H4vhD23RQPkcnKz8H5ym4Co9P2x0BmqDsKspNYstp3QICto9dBspOxenNS7o7QcwTbmxTeU1qQOEHbJ1KzGLN3v057uJlQP0UNse67njnq0P7aXZCT9glLUDAU7B2qn2XsepYfEgS+idsBCSM9kDmkwZzIOB1hlnI4RNjFUoyLEVxWzWkXaxc4pP9yqvAXRVkOQG1RzDMlBXFnjewkagwusMxnBWkGLxGCT4F1JPtseaRWSBvbKd2Jbb8XtClc7qVfo2720ZQ9eG9PybO08i8LRXCA2VIPEZyWujwEbFKwSBzzM5kPv7PycgWo1Mon7gaAZSQqGXKHUSypoQ5bEh2liyC3LxF3Ky0HM8X42cTxqI5QuTObgdkZ43CQ05rbb1ZLhpYFDdiFRUp6D2Pd4zySXY0dr2bTL1/bKO0onM5HYhuiF805gJX3tIiyGGYaiXwQnB8PouM8t3ziF2BJymlj1LI+GhFHfyF1L+J0h2NPOdx2UHdA1xdQXOY7Q/XrdNSkNtT41LJVMue+6E58WTNEEjtwPMHd1uxWpgL2DbSG9a8b1VnGCDGMzIyeWebvys/Esrlf3wHQwi5v28WXqxzV2F+6DfuZ3sFuL+WBMpNbem02075qduGRCxPbG/TTc8jKdKtk0DtVOAe0GjbwugNm9yfhH1BUhqeJLRaIzT5D9XTCog4BEnifSl1PuS3Zx3LOVRPqbpSEqRsOk7DXp163h35dg1OgRhGZkLHAy+lYK5ZrVFQJH1etGoQawEUazXYqXJzD6mUi2d+nQN/pDqhq+XTcDD8E7ZxWvuxhXG3mEC7u3G9XBTldvypl4dCf+Rq/6bWZQ7t5n1L12Irn66l2hSIxJCUX29iH3Ws85ZY1GM9wVK2iZPjMQzO0vIrr3QwRvObPblN7+XvTUUpiWmbTPg1rYmmhZIKf+jFBFS7ttqkCZZI5UK2D8SdQLaptJdlptrzXc7PyTEPARfa7JyYKGGwM6LAcGAoPKCjbmPXpcHVJO1K9+QB85AbWLMzFuxB2E0UV0Q3z90vt3cqosB43vGz83fCcuwpNP9PmICkS2cZG4a0+Yg2gYtLXoS4O3ObXXwptZn0SM8sS+H24QyQ8dQdbrUMLulga7IZ/WWZ27W1HalnFs9X2tT+1Sos7Xy4mjDdcax1Wwq2UowYlDb4xbmA26iqcPunJZ7i+WSmSmvNZ5Y7gnQsobPNSU53o5YNUSR7UNk/r9uT6WsqkqsIwSAa0MCRbecsJqDqpb5GfHCWqO3B3w8wAHqr4+xpM6clwW59pSvbMXcvSJdVojbhLL0oGB/FMlFkTkg52e14RJhyyldvAGdLM2rkZ9zU53eFn1OEcsY/mqHAHU9tJWkllGWLeF3xLVRpaaBIpppFOXYLMDdQkZymsN1s1iGdtVP2pnLB/Q3hzT0fdP8A1R5QybCr3j+EFB03wkaty8YPn2Kq72lt5zVUrk9SrFtKgN/GuJr7QI2gTrCa222Z2f9r7S0cHgUoWDkJRZ8Qfcr/klcTxhXG7jphFZV67iOD2BNWy4YvbIej5/XFJmz0X+KthaWQmKtt6y0DpJGFxfq214z63SPF/DzB6mFRNAuU4LWisy+xq6T3dsxeh3sy8yJV2ZFiEzY7o3lVXSY+q5Myd/e+31qcFClj35K31ZDWt4SsNT5DWKpclC4N6HNtuItTRAFo+Q/Z6q8UO/BtjVty1DoSiW7PnJZgIcy81J8JMRYPzEi74Cexx9Xy93DibXlTJ4GGUfXUsh+53i52aQSzIYJULMjc7GLZV4sBHwdjRr0JgyUlWDgd2lVS7rSeADHBbYrPWm4z2tLiHlLHcafNTpIwkSY1C5LDyZ4YjYWirHdgZ5zMHKHSs4jMpJa9p4uzvS28o9KQDId8vzldpiXjgswV4fF/MQOtqOLR4c6c5tDWTX4Z2ht+v44krNkrAo5bgW3KMqc0Ix3SNovw6gphHk9Trw2RoX+nhyfJA8U2exy50MNYPSuiG73y91xNoR8PIK18XFho/F1j71xVXmM1sf2JOM5WfCwxzK5Ap6jbFXgyCVRsR8kDGpevd4Eraugm9O14reD7c9ScoCdhNr9y4fr1ShwdNpj5Zr2dOOyztKeoi+hYmlShzJknZMoitqbLxWm35PAOg/rpZVoiib/ZnISbMNum6zOxDVIQpP5Ii5+/i+qi59dL01AKEZh0J56AqwMDyqW1Vx5SNZ5BqnTVLvCRJ5Ocadju7J+5LxVoPfevBlQx5lC1TKmGJ60RKmiXdCQPFSm8eUt0pJlj74m3o3qRDYTDgjodTFstqH8DHqPaOm4GseIDitBVaD+1pygauDWGX3kWSImEA8Ket9CSe2u5CtC2Hl2TjJwhvvhpUZtBI3m83Lx5f5UOD5av+HBx/z293/Zy+ZX98Hv53sPd7pe5b75SHry4/F//rxpXYiIPz1/XiTdsHbK+a/vB1/O0399Hw73txfT6Tnc8WxfTvEaK1g/t9WL/bSnmnmEyHw/S8v1h/nsfP7/o8v70ew30Ird9P5JlDoecgze2Q+5Xn5438B4mb+5UQmAAA= -->
