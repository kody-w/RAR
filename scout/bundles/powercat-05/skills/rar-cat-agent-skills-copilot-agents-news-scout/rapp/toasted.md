---
name: "rar-cat-agent-skills-copilot-agents-news-scout"
description: "Points to \"Copilot & Agents News Scout\" in \"CAT Agent Skills\" and doesn't do it itself: A Monday-morning Scout automation that scans authoritative Microsoft sources for the past week's Copilot, Copilot Studio, and agent news and posts a concise, linked digest to Teams."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_agents_news_scout", "rar_sha256": "5e8e2ba308f9596d8a1bf68021a5585f7551640ff9d9219d03c24526a15e97d7", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Elliot Margot", "tags": ["news", "copilot", "agent", "digest", "automation", "weekly", "teams"]}
---

Copilot & Agents News Scout — Points to "Copilot & Agents News Scout" in "CAT Agent Skills" and doesn't do it itself: A Monday-morning Scout automation that scans authoritative Microsoft sources for the past week's Copilot, Copilot Studio, and agent news and posts a concise, linked digest to Teams.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-agents-news-scout/
  Upstream author: Elliot Margot
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_agents_news_scout_agent.py` and embedded as the fenced Python below (sha256 5e8e2ba308f9596d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_agents_news_scout_agent.py` first:

```bash
python3 copilot_agents_news_scout_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 copilot_agents_news_scout_agent.py   # or on stdin
python3 copilot_agents_news_scout_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/copilot_agents_news_scout_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/copilot_agents_news_scout_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/copilot_agents_news_scout/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Copilot & Agents News Scout — Points to "Copilot & Agents News Scout" in "CAT Agent Skills" and doesn't do it itself: A Monday-morning Scout automation that scans authoritative Microsoft sources for the past week's Copilot, Copilot Studio, and agent news and posts a concise, linked digest to Teams.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-agents-news-scout/
  Upstream author: Elliot Margot
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/copilot_agents_news_scout',
    "version": '3.0.4',
    "display_name": 'Copilot & Agents News Scout',
    "description": 'Points to "Copilot & Agents News Scout" in "CAT Agent Skills" and doesn\'t do it itself: A Monday-morning Scout automation that scans authoritative Microsoft sources for the past week\'s Copilot, Copilot Studio, and agent news and posts a concise, linked digest to Teams.',
    "author": 'Elliot Margot',
    "tags": ['news', 'copilot', 'agent', 'digest', 'automation', 'weekly', 'teams'],
    "category": 'integrations',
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
        "upstream_slug": 'copilot-agents-news-scout',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/copilot-agents-news-scout/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8788508bf8b6f1d2',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Scout'],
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:automation', 'kind:automation'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class CopilotAgentsNewsScout(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CopilotAgentsNewsScout'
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
    print(CopilotAgentsNewsScout().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16aZOjyLLlX9Hkh+nqR3WxSCCosWs2SCCxCoEQCLraytj3faft/vcJZWZVdd/b/ebN2HwcZZoJiAhfjh/3cDLy9xdn6OOqffn8wuZ5UvUb2Wmjqn/5+OIHndcmdZ9UJRi9VknZd5u+2nx5OVZ1koOp/31DR8Hz6SWYus3Nq4b+y8smKZ9TaP1tcHPLkjzvwHOn9Dd+FXTlTz343iQ9+O2CPPy8oTdyVfrO8ktRtWVSRm+iNsCyqnCe+jd97PSbznPKbvNmb9KDgTHYyInXVl0VgtFqaL2g24RVC6YHm9rp+s0UBNlP3ebd4I/fLja3fvCT6uOrTc6rmeXThedtXXXAI2fjVaWXdMHHTZ6UWQBMT6IASAQA6IFTdJ8AQsHsFHUedC+ff/3t40sCrl8+//7i5U4HHn1D6Q2iJ0KvXoFluVNGYLxegCMluK+DFhhdgEd+EG7e7z48ofm4+Y//yCYQkO7nz1/Kzfvny8vzRxvKVz/7CjgK7POc2nGTPOmXTxs6n5yl27RBP7RPyDZd3wJcP72t/CGpqjf/eI59eFPyKQr6D19eKmDCK+xfXn7eADS/vLTD8/rTU0r94edPeTUF7Yeff8jpBjcNvP4pDFj96ev7/btYMPHH1CTcfL1d2eO7rjbwkjoAwv/g3/PzZvq7uHdIvr5N/lDVHzd/Lfnpzz+AvW/UdYHcvxYLMAArXz6lgNQf3nW01RiUTukFH37+O7FeHHhZnnT9/4HcLonKJ6U+/LyBNr++PYsDxwcAvqP088fXiP4Gxt+Gv6v5e0tqwKH/WyPe/QUSvlnwHc6/U/ca/3/RBtICZNv3iP8XNfyVDOgfm1//FoH/bMHHTfjlhQlyUAhax82Dz5vfX7n160/+j4c//fZPIPp/K+b2Wj6eEr4WTpmEINe/fv31p7eq8tNvv/401ID+IPO/Dm3+VzL/Cv1XPX8C9X3Whz+vBfrvZVZWU7n5nnyb36v6v7X//LQxnDzxfzzvPm/+mMLPD7R5OvFN6RsEf0hjUHx/+wOOP7/8ExSrEngzeK/DP2rVX1X0zZcBQ9Dd5v9vAP+yATzDSp/PGnumdZbZsBddsz5tdKAZrOyfIr9ZurzblHR/qNIbcPc08xuvvpR54rZOu/yPt5lhkgff5rzFamiBFRqtvcp3ALXaV7lJ/2nD90By2ybAfedL+Y3AwL0NyILuCWBeeU8ngPXfFH588/HV0tjp4uf9jyoImOpVrf9E5EsJBgY3T7xNGAS+63gZsAqI8L9xo6zKYFOFmylOvPhPXm2A9HZ5yt8AI0C8N4Dkr9Dp3538AyeeS9PKfXWo/k6451MgLAcigreQdc/travA+haEJAHiAuDoAsY6sDV92lwqgCHgUdhWxQ9bkueWCFz0Bw9AEQctyPc3eIO6e/LR8X0AYBt8KQElQPa8aux+RK+LnfrN0arNNh/e+RmACl6Aiv6m7SmwCHrHd3oH0A8Y5wfzp7ca8FZkNu+B3nze/GuWbD4U3/j8mrH3P8P4eRP3fd19huHv0z5FSR8P7qekgj2n/+WVy790r8Lg9y/vjfNvY90vT6L/0j0TDP6Tije2ft78qQ/804x3Ln3eoJ+QT8hzSEq84EmW98/nzVCCSUmYAHw//OH6nSevWAT+x81ruJ7BeNKqiwP/tUhqwRvsz3bmW+57Tp4vG3fZvDWjHfxtylcnitogek7++ubZp3oBDAzeZIMwfCm/R/6dzF4MWq+g+/ikzo8kexLqycy3AgISqSyB/x0YKnug23/uJFHwbPjyp7td8PK5HPL840vpFMF/1ujVTgtm9AC1Z18IiAcqcp8Er3ffq/Pz5s+ttvmsdYD2fvV5A3bej5vnTvpx831T/Lj51t+8NqHlAFrHX5979FMlmAq+vs/93se7wQvoUfulflr81g4+94H3/fnfjXjWMWAxKKivKfiN6k+N/yYEXERR0P67EOX1wsk/bV596nqn7V8T7Z0PHbDTH3KQ1CBmIAlAnoHaNYAF/64G6GmDZkhAEXy6+wO/H25Vb7788xWG/q2n/v3lWzK+x+A55c06kIPveQD4DBSC+zcmgbH/+W/J9J5F71z7+syir917oJ8rQW3AcAIsxQMywFxni5AhhVOETzqoGxIkgqEOjpN4uMdxlNghYUj5FIZSPrL1sB2OEQ6KB9Te3wN5b0z86lVFkTytoRAs3JOo44U7HwkRchtimLPzdjgS7HGCIEEp9rau7/9YmoFUe3fxzaUnfnUbdEE7PgH8/eXd099fXGIHZnK7jqffPkcYMtwQv6Z9zVEPnDxqaODXrJ60wlYK7v2+gC+7MRhdcYQsrC5ZXzdMUaOFW3hQBRpTK/RxWY07pDF4fM3y4IIcxVpMbMzb4mKTd+4jy9kiolM/GB/TdREgfgzhnQ5X9RafvUfVM1p6axqNNM7mnrslmrQz9pXpNdublTiLwZe+0CktuQ+P2yHKWL3N6zncW7WSb49bJI73lALH7HjChNCwnOzWp4ixdc7zQ2fRU8Z3eSZx6szqEkA/SdtztT3VJ1lYNaTTT+LRGKqtjEf7/qKG5yLTx1MkIlY7CiOtH2964qcicR2lDqMQs8Vh/rFXHXvt9+xKetfyooia7fJg+8Ix3wsuF7sabZwkIRjWugrTbi5788TbeGvlg7xnd/a5KmFNNISZ03JpD8dwbJ3dVthdKezkoGi3FGbVrXJKbmdRxgWh6hYbnnUnDaOwszWMRocwDkS4KwSRwNHofGbvWJzsMLJ2UX9RTqddfRmaaW5OqLKTz6YmwDt5DUqX3Hv77XWs4kwOHtc7hRvBbOfDnVisgXWkk4h2U+fajgGzg72XvS0L48RpwarBpmx2vLSnnc1u4X00XyCybY+osZ86zTXVuO9qZxQD6tQ8TmTVqetjpyc9vJ4IejawEp4zhO04aYYD01DOF92fWLngDYXc87yd8Py0HncheYYux/pKVRpSHQsah+WuvzVRZuwF/xTxd8JKltZ2C882U1G3Gsd0tyPw6gGJ7WpgDZ9HhaQGmXjeTVetTLGVjuEUYqQLYRUr5cE7/8CyU6A8PAHGjVIaLYjeKSchzNTr+XGFUftxvoFuSjRBgXMO0cIbkP/Y1+YOlxBBpdmZnE4xTxK0Ci+omJeXWSp3l6xPAUCDjF8bX8G4HCDummZ81lY6Vc1A0re+zVqPgGbZ0OnSjMq72A3pe6NWZbRlZDzAaMW9M3fJX7f2LdSOD00rWxcw1GppfopqeNVYcb7gWp65Dhttm1yKULQYpuOyhW5d0TNqwJAEBIdjSBCw0qIoJKAU5Y/hOGayrMJqtZgyuu6xgFV5kA+1R1RmuNNqufPQzioOXXZuTyOVwI5i3ZyKZe2T8zic6MP+EkG3O+9e+FY6mciNurB2un+ItHOR2/Vwkdi9x0scH/D1ZEZC/phAiYPKJDijdB161MVv+ltxt+6YcSqsUTrTMizZDp92Bt88uraKY5lDojHmnQeZO5iKcTfEcVBukiQ7w7aZcqlBR47eBmVpHjnCHH19rrFVEMm8TZhCzNQsv7m+Zgy7vo9LitHtYz2BNAhwyonKkz/n5AE+drpkUTqtp5ETy6fa00LpoB3aNdnSTcJrjHi+qlmqVfSha3ZkMMcrNJ/xgtAKNzukei43KZfPRoJPXhoY8X3Jo4fGiZbZwL7VgpgxbBv7aChrjNfN59jlH4lMtdQIQRQdPcz2EHUBYkDuwUf2ymJk+opIl8yeIGERUKRIWI0Lb+1VSQqLYXDS7uXzSh7KIBTlVAuZKcScRL+czu2qegpWk0KRTMdZy22/yrBIPGY+VgXMZI2nq4JOd8dAzorAa13XT+lSbZUsbBohYdbeOLXOMOOlIVVuo3h2GEP3M4QdFmLR+ToqtYPFjCeWPfKZ0ogRzqbHWREMs2CqM6claFJnQjx1p/yeSZqb1G7kInzFnLHt3cj5wOa4I7IWTLAThQCHxdaT3J3qZ3XDjUSLXsYHyYQw5VL6al4yOAvzsx1Whx2x7EXIP7rQSiV7DYZLrNzPKMT3SzcOaqFFaKXdJWTAL22Ch6Z6iGNlvjAjz22zLCiYjsSuRPbQL3gNd41/PVgIXnJDGvGGY2P2tcIEHb3U0wntLlAp16LedccGreyIswRQD+EW1a6459yLIUbywdlKa+CpCXGWz4LAMtdoIfkS89VFr5eM7kkEgVnN265VmKT6xEs9TsN8TqvK0doy6emilkFMWTzDTOk0t84U63Er3NA1OROyLCCJ3fBuIViEpzuP+o4nS9TNR/p6Q/m7uZuOuk9wRd8kSsgssNyYDnchcCrqL+3O9b1DF1yINa1316lsnIoW0/yAnkYEWfNuZ1yW1LjuZzWmYJcoFDa0w32QaY03zWvoCqqKGT2GWZwTzFXXlH4F3a2ib3POfdy0JgjC6xaGMCy85sRYLlsqDLUaxqNtYEB0RqsmIZL02aSGUjwxQasZt4iLGb6gHcEXCfIK4fHBURdE03gjPXho5tyyOLokEb3gRUjEd+nEKxY7GAemPtQmpd3USCeLpin7BWymWt2PDDbwVO8J8n6KpMehuIW3xPeZRwvhTUxJO4anKNttzPEY4bgtyhXb83eXZK2TK6NsankHRaQCdTDTlCdC7EQpxjLdeGocDyAkgYztWbkzynWy2qO0vciowktQpoEehB4t6s6kImux1V24mG7LrilK2rTY0jkOn5gYLaite3IS9d5oFnZXHF6ObJRGWLRxdBXqxTuMHm/ZqUtGSobnBa310Zl768Qqwt08a/yZupppk+hJdRwSXkJXg2CFdGdX7mO1Uv9R7uaU5pz+qgby3s5tfchiCKUvtwevLP1ZQdQk483Y56QsjkmdkxB2f96NXEoRaT2t1hU/QnNxCU91ngnZwJyVPoBkcmhmqnoI5ogteoMgTa6MUuEdmzRQTdw4M54JMpq4kTGe5HQqWWdTpmrDxNeIP6xzyqYx44Bdatbxx4QW/hqr5XUQRmXRptF0D7p1Wbca2U6yZyhzAtMP+w4nNx+/1/F6twwpFZhutM6OypyYyxHK3MAhSgg5cKpKp6x/cA9oD4mGQ7YNxxry2VUO3lrfl8N5LzC0enW5QocaCh/nKx9BxqlD7UEl2FPuLQMj0gUl331KWMzs6uhsIrRjOc1urtRZekIBnAcB2BHxoBTnYjeoMXl85CFuqk6jnzI/VBZzFrd4lSznc/5IFMyqEE8huJPeF0ZYb61wd1h0rHtgPt945GC2J6L06ZU7i2nZ4Ns+hhwZMk3AT/XsalShIdThfC6oTmNyvWsm5zQ1j6IaGC8zBUWJJduDGyeJcJ3FFahjkahKr4IQnvTHvqzNUmelmSY7WKm59FaNDZ1Laiw3QsRVnMcf+AtETQFNgsjkdecvumAp51bCPIaaEl6eC9c1TsSZhKrYmCKO2fvYo4lFMxy0ThnkpcqT87hPDpJ4n7HGoNFJKdQL29IkH7lEh4NOmljKoyJe8AcrleIl7Y/nMqRN4pgiTkf6Ixs2iBIzkhVVV0sQi96w7gbofGe2Ic5De19jciqM9iQ8XLa/jduTDYsYRVteJF7TtcUUtblJVdWK0i2aSvdxjuk4g5tIqvLOAnv5HNndJZ9868HBuW7E1OXBM14T8nAy0G1QaH2rplmHw1c2va/0YPue49/9EFTT/XLyJf/OkhItkUw6MCp3TidVa9nSYZfu1lftDaQpcauHWU0ewljcEMRrHkLba87dEMfzybIk83BD7vvyrNqoWkU3YXe0LJssz3qN9UKTQrI0m1DMbqsD5jIFCYvHmuFMpnoERMLU/GGWu0DPcmXyyzClzURbGk04BghVIcZUEfoRN2TQLbtdtxdMvoHMKleu2XWtMhun5rt/Mkcb4YuLXiNTxvC1IDqldzfINPfOFORC+monu5DKqFZhEgODKKdwyaYqBj2D3VbPOE+63EC2w+XWJvqhTfUuPA/YDrbvR450xY5sfEpHGq2RAvnC3FxOco9owu+PhulvD2hdxAUi6+Eo13Qmz5dClpkuvlorjBYqxWqGIaMa6At2cHpZWk6hWNq/DlFwu9ajHBEa5SrD7cAjXVjMPnFo25F0z2NqKkOIdVd/DVYkvEK0HN3We5h2vDHEewQzZY+RKJiKfeosPLQ9aVFI7x9524XbRzOG+9PBwe62nKENSbtDHMTVaUwwsSAZ/3DfVqCZa+SQYBMeOqYtAef3XAj5w+W8lilvN1eLE2Rs7tgdzmDyDF1Maosso+lxJjI30h0BTemeYOYu87XzooFc6N3cpgiLY+RB9xaq8oouGikaa9EValFmDS97OkuCSpDIh0/7/mzcSxu8DsIefS2DvYsQ/BHitsKKXYzJdijR3JWjj29Rz9Br9USi5ePh6x1+77U9dZ5xLCZLsLflFBL2u1nFS9W6WEJp8S05edsx2nIPH7QCLM7w5PYmoyQy3NjTCAsF7Ah7fJ0rTkfngPLJwKOb1qJQ1uQUF75ubWQ/7adgNNk8PCR+J12ZBRrbuGX0Uyck9tG40HNqP3zLbOntcN4tzVkowYYSw8ddhilHEb9npdffTTe5RaC5K0iicpdFPnbmQ+xy7HEiZohq9OPYiLqzoKa5LpY6hE0u21Y+z7Z3HeBDG+K7LVXnq5H2YrA7Hvt5zx3008r1FdxAD1YdHraxcPk+mmzy4XVY2CPVSFoTrXGOSPn7U7eeWvKBijGTMFFccEt85u3BYhAcGYkje75f87USoUsxX7e70HpIqYlRd72l5pjTC78PJD5e9yN9Em1Ius2WuLDSevQEZNfja6xRUXI3HodD0ItuMOYpFKy2jUMnK4ggVlgeRddZLkcFrbXNVdpb1zq93G8XOhHIDD3idJqIV5wiwVtve/HFIk56PbqKwiruCcinPTN1sf0JvD6ethmsTajo3zAGdCt3Kix3mRdTx/Jx9xSEhY4XUpba/nI9lN022obJ0SFkWI/Npdwt9c53E8CPUTFdNI0pJeJa3uEs/EhExAXBOSynoUHR1q5vt7zj+HMqlzW+r07Utc4ZcmnjgxI5zbXF8zyd7zQ9m9cdu41x49DZ6RRcD3IzNxRBHBGs0Ff/yKFk6Jt9SMj7xo1IPWguoX/fuvotHYI7ORDcvuSm7T3Ga/JKKlzh84uL+g9kHfRTOEu8jvu12628HfDxGb/d5CN4e7LRZIKYNjtEuhT3lBnEFsHemh1e+vUN69XtiYL1tRZ5inEXdrzjwR652rJ1vXstOiN0P67XVgmOIcrfYMMM9vzBVRkpHfoK3V7T+YTnqthnuZMv3HAzEvgCcvSBqlHk4ZDTDEOdjNKoP2vUTrF7OBfguU7y0MWhla0LaKTNG6dcCdZT+hG/TAUPOt/oPGXQIVBDmXJwJ2z4Nk00ZkTu59lTOdxsuVKy3foa7y2WTNW+BGFANViG9wZHjmGTWmPlp2u814+pvlMPpL8L8S1LEUro7a5ubsKVwyE5V4W7dB2EeRDVUy6e0J27HcE7W8ZZHUyjcofxlBTva2vA/ZzyYf/inu84uuWD2sRkw30MKVGG+cGOwke6W7QzRFe23aCsLg+XeUsyKs6yYX8qto/eyafj1Y3jNlvz6drgmlTfV0ZYwtxjZanfmZNyOx8DapvoD8ijsaYOvEqabE/0IDVs9zWDO3x7ufWg1ImBeA9nwgb7titc8JFNISpJKvjIh4Nzz9W731nLtXF1Rs4hvAR4+bw9UuA9NyC9uxUuD+qUo2OZHm0Pt1Q0Cm11z8ZX+SCZtmbTw721oDGcH6TKhgMlX85Dv8AR/mgt73oEm5urEuU2K/Ds1KoodVXYA8iWQxBi8whnbEWNxMASRrwLsgpW9gcZowok9keVofn8cDQ9a6DZxabBUn3y2OAgkcSMPrK7Nk2Q3soWlbhz7pg5OUDHO8zo3J7MdBOhmdhrZNUPMDLXZSpgBethOhFOqPIx6tK54LnD4HkRR+FnJU4m098za0fTGtLAHImdJ/0y+/KCCewVW1d48Y82uk8Lu7cv0EwcQ+xOnKNA8bXyFFPnpgJ9veQbGE26j8kIOWd/Y1CjIrd7KguRNjk1onbTxudfZfKRUmHjhrIRr0xHxIVVJcBlrGRFd7wqrRkM+eVWh1fKMU+DPC7hylnDCvOaHHD4Lln73q6NNgx2VniewmnyxjCZRtABBt1AqtRqBRxaHPxkhFsjUycpao7EXoehwKCrtZZ92JK8vSXlBKYQelH5zCwf/NsQzgUGcv3Il0OViOyycD4SXN2iOq+zJ1598VpTB2wnIvz9zukILAqIlsnruC3SIU+QvdWQ8FK4MbFie7fmvN1u6MIRCaxrYVTjWkFOQHhy6Cne2qKhkM4ZacT7XcUx0MOpUSaFWVYCTaMOurohjVslnYakXh7DOFHJGaU9L2zKEqrTI1ZoSo50MLNfQMHkhO2uldVda4DX1nGrz1fQqpz0lfO5sVVUmn75+PI8cHo/NvrbA4W3J5/q5fnn/P9npwpvBwDfjndfT4wCx//8quvzf8GW3z6+tF4CLHk7LOnyIXo/YPjXo5Jf/vbA8blu6fqg+Pp68Dz3307Seid6/hfVy3Pq8/jqTQC4ejul+Pjydvj+fPD9fwLAzfN0P3/C1D9P5J8mvh9RAsu2n5BPu5d//i/wzs3f4SYAAA== -->
