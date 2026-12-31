---
name: "rar-aibast-library-revenue-forecast"
description: "Points to \"Revenue Forecast\" in \"AIBAST Agents Library\" and doesn't do it itself: Quarterly forecasting, scenario analysis, commit vs best-case modeling, and forecast accuracy tracking."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/revenue_forecast", "rar_sha256": "8af3ee11fc3340f2e7ded0ee600cdc79257599c850deec3e6fe9af76d55cdfea", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "revenue_forecast", "deal_progression", "analytics"]}
---

Revenue Forecast — Points to "Revenue Forecast" in "AIBAST Agents Library" and doesn't do it itself: Quarterly forecasting, scenario analysis, commit vs best-case modeling, and forecast accuracy tracking.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/revenue_forecast_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `revenue_forecast_agent.py` and embedded as the fenced Python below (sha256 8af3ee11fc3340f2…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `revenue_forecast_agent.py` first:

```bash
python3 revenue_forecast_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 revenue_forecast_agent.py   # or on stdin
python3 revenue_forecast_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/revenue_forecast_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/revenue_forecast_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/revenue_forecast/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Revenue Forecast — Points to "Revenue Forecast" in "AIBAST Agents Library" and doesn't do it itself: Quarterly forecasting, scenario analysis, commit vs best-case modeling, and forecast accuracy tracking.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/revenue_forecast_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/revenue_forecast',
    "version": '3.0.1',
    "display_name": 'Revenue Forecast',
    "description": 'Points to "Revenue Forecast" in "AIBAST Agents Library" and doesn\'t do it itself: Quarterly forecasting, scenario analysis, commit vs best-case modeling, and forecast accuracy tracking.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'revenue_forecast', 'deal_progression', 'analytics'],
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
        "upstream_slug": 'revenue-forecast',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/revenue_forecast_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '261af213aaebf6fc',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/revenue_forecast_agent.py'},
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
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class RevenueForecast(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'RevenueForecast'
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
    print(RevenueForecast().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/9V6abOb1rrmX1HvL3EujkGAAPnWqWomCQRICCGm+JSLeZ4HAanz33tpD3FybtJ9q6u/tOzy3qz1ruedB7T824s7DkndvXx9oUWGvukvn1+CsPe7tBnSugLLap1WQ78Z6s23Fy2cwmoMN4e6C323H769bNIKrL8d3dBx+CSVU69zuwVsulWwCeqwr34awM9NOoC/fVhEXzfX0e2GsCuWTfSOlVbx503vh5XbpTU46RZLn/afN35dluDg1G+8sB9+AaThpqyDsHg98OTwgbBxfX/sXH/ZDODfHOx/AdqEs1s2Rdi/fP31n59fUvD7y9ffXvzC7cHSh0YfCgH6wq1isNEswCwVeG7CDjAowVIQRpv3p09PLT5v/uM/8ofbxf3PX79Vm/fPt5fnH22sNkMSArMB1DDY+G7jemmRDsuXDV083KXfdOEwdlW/cTf90D2FfTv5A6luNv947n16Y/IlDodP315qIIL79M23l583dQf4dePz9y9PlObTz1+K+hF2n37+gdOPXhb6wxMMSP3l+/vzOywg/EGaRpvvN5Vn33kBo6RNCMD/oN/z8yb6O9y7Sb6/EX+qm8+bv0Z+6vMPIO9bfHkA969hgQ3AyZcvGYi8T+88uhr4ya388NPPfwfrJ6GfF+kzKv/buH0aV03dD59+3kCbX9/WktANgAHfrfTz51eP/hPsv23/zubvJWlADP3fCvGuL0D4kOB3c/4du1f//xs3kB1h/8Pj/00Of4UB/WPz699a4H934PMm+vbCgTydQMB6Rfh189trbP36U/Bj8ad//gtA/x9hbvXY+a8I30u3SiNQCb5///Wn/nX5p3/++tPYgPAP3fL72BV/hflX1n/l8yejvlN9+vNZwP9e5VX9qDa/J9/mt7r5H92/vmwMt0iDH+v9180fU/j5gTZPJT6YvpngD2ncA1n/YMefX/4FqlQFtBn91+0fRer3srv5NqLIFt/8f12an3anj0eNP9I6z234s67ZXzY6qJl+XQ1A2s1bZwIl8wkDqmna/6GMbsDTs8B+OP5bVbzp9p9vlFFahB80b8YcO1CHNVp7xXeB77tX3HT4shEHgNx1KQg791v1EWFAhQ0I0/7p7qL2c3AcmPqD4XP3Q9LE7ZPn848yBULJr7vgaYRvFdgYvSL1N1EYBh7QH0gFIIIPP1Z1FW7qaPNIUj/5k1YbgN4tT/wNEAJ4aAOi8NV0+u9K/sGLz6NZ7b0q1PweHM9VAFYAiPDNLf2z//Q1ON8B36QADkQP4ONWPegdXzbnGtiwijdRV5c/ZEmfPQuoGIw+MEUSdiAh38wbNv0zgtwgAAbswm8ViDYQ3q8c+x/e6xO3eVO07vLNp3ciUGFLUHHfmD3xynBwA3dwNw/gwSoI5y9vOfpWBDbvft583fxlbG8+lanf1X0dDa9pdf+zKb9ukmFo+q8wHKdDMnpfQBDDv5+A3dQD4fqL+wr5yzsr2CtqDy5BzMBvG/D//Bs61Pveu2DY+N4PwM09HACzP5tX3IX9M47e1uHuLVm/f6TH91ecL83yJ4Hf4v9DzT9tvYfl1832C/IFeW7JKchPYJ33z9eNIupPs2nhm5mfQwgArEtQdHy3ANntLZu3Oa+HP0iAHEDS+En8JlIPZAJhGb7Gx9M536rfw+E9wv0EDEwhqAZ9/YfMe0bZM1zfKjTIrqqqh00PtqoB8A6e9T8On/NZ8RS8D1++VmNRfH6p3DL8y7mscTuwBQpT/5zfgE1BAR3S8PXp92L6fPjz+Gom7vBMgqD+ugGN8vPm2fhA6froYZ83H+PI67BYjWDS+/XZUp8sASn48Tvt77OxF76AWXJYmqeob9Pbs2y/t9O/F8JtGqD8v1eyoX6y/jc0ANeF7ZiCovUU6IeGPxjXb9z+9Sro8Dak/vbykT3vVnqSvAkBIvSX3q/HAQZBAxiC5zcng72PeP4I5H8P0HdykMDojgD0lBthYbjdRj6G4UiEhmQQBkgYEgjiBz65R3fkbr/3qR0ShKGPhUQU7t2IJILdzg+i0AV4b5Hx/a2HAMg9gkYktXX9CA+QCKGwCEVd3Md3SEjuCIIC9dLHvCD4cRS0keBdrzc9nkZrQKaF3fS02m8v7+r99uIROKAU8F6k3z4sDBkujJOe1siQhcDaDD8S1wg49Eo8WCqrRvwRnNaQzqn1EnI+rtPakKLzaT3QObJHEVlZz3ayTyuMjXYy0XqFmGs+qvCPmzVr5VG9n1FjG1kZAUHE6FR4A8MQN0FpO60LMiQ5lJho2GrYTTt2p9OdjR4Tdk13RlMGqT7rdhedqLCjrk3mnfjtIZ8EfSGxYMcUKkuisQZTFzVRLIkU1NuCSM0VLW/YpbOrOvVY8mYpdtprStKv6HCm2s43FW0xZ/a2H89GXtvto15jMqtqKx0cR04ehqsYVYzFTiI2yWUuggO23Z+xm+FAEVtCOini2K50IJUkMD3OZd0zD53aFHQw+eW5irAVnaFIzxypwewYNxAnH+176bQ+0vkaXBdShZdz0Q3wHNEKM2Alpe7HA0Fp41Ka9u6gDCkkKefTqWkn/Q7PNzeL4qh3tJLe5tN1OkSjjmbwnXhkZ1qyV13xwquwtTSBaSc707veN1PfWelYh87q9rK28LFrnRyCc7pA4mt3uufjvkK77dU0C7Odl+4mUabK4v05lfvtSnlaPUoPs9TykJp9K8mdYHevPZ3SMTR3S9XIr6B7G+bRVrHdIdCO5WokSYaGtwxaZSqm4tbY60MjJrRV7PfBNAf6obpbV5EJT4dCQ0u6jDNaieHR8rgQzFWaercxkTW5QuwhhS3T4ryKntkKss7ruyAdV1RMtQM3boNLG1j4Ct+xJXgw09kVDRHHlelwCq4R7Iq9Bm2p+daq3GEHVzAkXDVGkZPFSM4g38ZTBJN7ARIXfYnVnD0wewyj4YyAQwG9iFyBQZF8CW+g0fQgXyEdvvBhj7t7jTBBfyyuKesYx/mgjzdP3mqnRHQMsbqYnhQcqZsCHe2Hf1W1dNHG0rfb/opmW0vi0fRwq6Urb5x0rRoSKqQGrA65R1RZ1hbaw1FHwUEPzDRM2BbeB1R24kPTAWMCW+SMWRmJ+SAOzIked/rhRCQDVff9xJoSlgcjnRHo3ZvNXGSamybrd/rQCyLeHOdbd7Z3pxG/sjup085xpT1iZica51jdzteQD/ETru1xTVVUfmvJyDCcVnplM+wxBg/4saRLFtXFKjgizVRNJJ/Fir+1BZ66yBrQarxYvmM4DJUE0k07TWYUX3NixU5ac09WPKEK6pCT0BScrVngMVgpyEWvY1wo4HhpdLmojkKOxaluk8RR2536WMgYMSb9K3wYuGEoXFK4QZEbs2ebiy4xJaeqbUsK0g+ocwgL1b6ds1j07m5N0/d9OzgPHFLmwRl5rIQKV4Elej64jj16hogdHOd4H2SUVs/2dNfK2UqPbcyFWFelTVVzpj2jqautOQr15VmBKtVL4uBBtSnfnjCTJ+yw1GZ8+2C3uqoWgdjjhOFKZBdbC25qrS7KhUTW23zOTOHB+ATC9POVIqec09xj0uET7jbq+bziN2fJkJU6VaGqjFfdY5WJVHVhXikLp2OBK4eIvicXw2Ntl2u73lpWbDEW/xAU4jm+Nlc/R7lKd4/EMI/xPrCz5rG0okozq9ZeO8e8CYt+hiXlWvfplkuq2rlqjs7ghZH3gnumCPkuHX3xmCKmYdvjIWStkWk1yJakM5q3rZk/PPOENPukUTB1ULzECrkE6kREgbFhlJvqcUlXdALjykkypJ211ZexTpxsq17MgjzKlGcLMDFdZc/NaeCtetAHqxl3QRcTPnKN9cVPWUFQpu3DO+Qzqdioaip73jTKi+qnIqLfL32E9k6m7st2WyHNCZfRR2qeglxFHNhY9luorZRaeCR+DeUHb0WTbXzVeVZIEmBiZZL4pWTFe+53vAdJxyj1ezfJ1dnAYS1dEwY9t7BY4NpEdte12Z4n4a7BjZwJCLk8OvfKaCHi1jV0Ygrzwg0cwbsYz6L6Vin8Is9dHl2FS1EyK5mLO+hGUymZVobaMoq+7snmnlMKecYIDZGGRIZtJUMCyw4QL8uw7Oo4TSia6vkWo9Chh0nOKIyb45ey5udrHF3KMGiOD5VM172J66XVId6inGyMWe58Gnv7mIvHi39e7zvz5kCwvb/CDEMfFpl2OS0xrrgYzQsLtdeZY/QcS+/mLdUQhZnpGGaiSR4ICo48orsHBTEndDWMVteebvcbfUl0vLdmSvIaooDwwt5lvCaektxagsNFnif3nF1OQZenK0UVRG+tK2Td060VbZND1AfQvWYOt0fmylhWatRAto+tc5PHZI0wV++WKRaP+MnnIrvPzP2JH/anXZfc6npKT1DAuAWSZMftbi8h7G2nM8a21e6IzPePucmuwr62T7l1t5k8ZvklkmLqcVNZPrswThFn+NkzyMMiGY7mDBM3g3ddONccKQ0PpKfktlZeRAYh3GYUd8sg3HV9vu8HyxD4IWar5ZBbhRz0M1GTxel0Q333BtNIhJHJPn8gQCOpOpilaAna3J5N7waNvLF4BEZYtLqHFCahV3EWlF206pLIrDfZOXQlimf3vZ3HbitCmtSuONNeF8NlAwsyikMHG8fxJpz0ShcWTyHSVNne6x65KGVNU1nbag/2zkz3OlohjjXhgb3mvEu7ewaewXCqComxUGxpyZktSDx/mmEiq3NcYedHm+79aR2KfCF9/7LN9N1Drqh4nlm+52EmdmCzxcLEFJmaSQ8pO5QYMJ2JDnrjFL3Gz7nuqPNFJqgR81CcPa+LPeGaJ1GWKp2i/bGP9g97xWfsANOnwzahGH8a5TkbeVKsIZtxIFGa8Sgtx0I47isBlQz2PMUkKPItRhz5RfR7xeH3tXOrt50b+ceH0SicEl5dt7bvzlHDEq5uY0usDoU1nxayoU7nm+JqzY5y7ybqNJh4FIWgOdjMDbl6Z57ek6uQo47Z8RkpnQuW9ixBuVC0d7OJxzXX2nktbVt0y1R3iJEnaNBg7bkiGuWWuaZxi4zVLu+HPFlZtm6MfWKexKXU21Z1dqrAo7sC8Tm3xFCDo3x9eWj+NgSYVsFQyG1Ek4VwnIXX+31zcw1RU1qpuVGGe9jKsuyju+OuWSD3IsnHilC9/ILlXvuoyEAeujJRD/e+PyoI7ff7VROKHc6X5fW8kHQ40KLAsMPWc3hmbxFNR3NXqaUcmL+cu3t9DiKlWBiOXLV7l0kydzqT7QVaOfx2DyIT9CSR6mceignOZmb2khd1E1sRl9TsZWtPacGi7NqE58NNKojAMeYaJ+GR75t+3ysPm2ONsTUyOl5aPUmJBs+Y0b0z14G64s5wkXrjdL6PXIh63NKr5LbwTLSzM2Sm2wXeHWjFkG58LF4Kq6uFtNd7lA1hM/PMmK7DI6pjXqy1k6UnhLfsbqNxbSA/kHxkYNlbV++XkWfZ4xwjWFQbwB4jODbjHmIHCajn7c3ezlyHNf7dkC7wfd6pxHDAr1597nnseBCKUIgPqhwOFrtzp6A1HRUlENzaoo/G29fTbo86nUeMCinMXTaq/mNyuhyVH0E0sYFUhxTm3CkhD2lNpCfZHWOvJBsuryTo3Dj97gj566VpA/6IMRNmtTpyMyBm9hRVQBGCTa8lLaD2g2aoGG/9XQPMr4XBPqP3cDgHK7vVvPrY9TMF41eFNY8Z5SQSNPuefONcfX3IShIR5Xy/tZEJI2214EhObclZvwQogzvtsS+OpcDLJ1o5CVcDkrkkxS84fRr0kCesoqLoviY4LstIcZA0PgnOR71KRfx2EYWzWlwTVrnCp0rRWqxJ790ZO4NAlQaWzgIUESr72u9puZ+FS4fudGOSlOCq4e3uTOiKNGWYzARYNm0RRThA+uNwa1guh+cDst0ih+1NPy5wvr82S4XpvkFlmCTdp6y4etCEiAkpX6AdehsZOlrNIPDPl9WQtgJJnBNQn4lbEXbW3obB60iiaDXvP3TxqkVejEcRMx578kziTn6keYLbDgfY0Y4kuTRgYAvdmnJ3S6Bw1aDu4BIt5GqsicdutXEIuuihETHl3jYN6niiMJ5SOTye0H5QzIcJSk5ds4p7IUfOrdP9Az3K6eJAaLY6j8v5wl2zUII1n7z3CHHNEyzqt5nBgzrXG+ngt6sVKEaQUJ5rsmrbXiYd9JtU6QJuJ3uiOV7rxE0KbH/sYPUIE6U5yBekIfMboxDUPRgVRrbGEF3DivC1484vrFOItbQ2lTtQMMhA6mBBiXkGTXosBGE2h/BhvdVXPMa1lXOugnjv7Qy8EUXb2w448kZsy2tA2UUT+QlGj/plKk6Jgp75QVjDO+pfNL1aUfqeuuF5dZUqYrRRVvk2RPwDVYd0x0tyXfmhcZyiNI1Ua5rFeOb2j4s+1zfwip3CreodDa/XFYSwpYCGukauTxKD0tC1prYZfKoZ8IakyJxhlszoa0G0pa6hR0y2N3m95mO8Fa4Fz90HTLTPuLRMrbjHk70a3wmi4oaTGmchx4GJuorBixB1XKGrHukVcb+tCsYbE5c/ZG93Kvf38ALrN9Wkt5fp9tjb2tHcDyZksu4DLmwUb/wgaaurMUNe0TJWB/dsdGnxAxddLWzs5EOm0Vxhw3HmC8WdnUuVwal86Y6NPD2SE3WsTIJXOxwqB5eSQQ9Fksdxr7gQMYy9eVBDqpkdJIKCjogaMZUoG2IT8dh7A1BWl12hkBEd9+imHDVjSe9rfajvd+gwWKYc7ZRLfGNE/LTbOnCe6WUybe2euCyVk1wjPoyaIEWPVXwKHZTAkqCYH8kNga2jopW9Evak6IAXG1S/MwRfoYRYKIxjB00jjLscTiDN4ORrayb3jFwKd9K5yDFWQ6TBBElUp7EhJUnYk9OZ9o5KSsl30jXmSzvw1JQhBwd7aBe2FCA29K5+6E9iwmx3CFeNmjbyFvQwhrDskQCf7WIhDkYvnGGoO3TbXCnQcp4nDmIbS69JVMrnctp3HSRO8UwVyDak8PEx1/kc9T2DBnuuigZJHv2oWGxs2UHne5bLcOdHWSB34CX4VvrjcSBDZZTB+LHPNH4y60xMUMEbi7D0t1gAxrHOW2Or3wmuPh3bgsQS6kE2mvlQM5TyEy2i7cBxt/TqKF421Raz2BcIOXphWKAYXUM4p2Ni5eGOkZqW2ZRH/U7e8Ktteck5iWyR3++6QwrvdkybNrs07xgJDlL9GEjDBcvsarj3qIRkF8ehADOuKfh2UHisopaMwLZ89HCmJj6l1CAAa2fEEYnXUzTmkGDoHufB1tILg3BQLLxDy5WY1ilRSr+n3Vlta3+hi4red8pjtOVBQlUSo4yIpyLjzFY+pglh7Ddn6nJMLufhvAvA66AV9Okqni29gi/M0kKcj6mtCk0cPhTEKEJWcoqqeuVWptcCk7zEoWGetDRTegz0ffD2nDtVjIs9Pa2GaoSOcRCE3bUvOsy5XIcbonblw7R2ku9EOWSirIggUqZcLpl7b3DXx7A5ka9Edj+oEpPei94XNZDpelPSck6ZqYFdF5/kmBxMOQ9Pzag7ikPuzTZKhe3qk69Fs+BhRwVMJ2doS9ARcifMOLwEWnVoqGNbQz2l9AQphocOFycOC2MwiyGhLhCpSvVXewg0VeLyGi6pAqaKVdxCmM9gJ1mbIOaECQ/JVrtTjRLTjsA1zdo2Ykgu+EAhkepb5c2bcb1aOmW7LQd0OMNJ4nM03J2X/SiwGHSesdSCHPYxqfP60KA9NmVlak/YiEza3kouIoUFPLb0uLxXjtKI7FrhSum0cCcryhnycaTZE9me0kShZiwQMnTXaj2FsRl2z3bRNRj5gT8cGISaljQQHVkh9nhNzvZwWaRJpZISD/v9iBIMdrnInUVCQsntCtejSLWsxooTMLm6EHthcamTerZD6MI8YANtAxqHZ4a1LAxZiKADbXOtKa9ufYMcqGNPI3VGZhSCRJHPHgalz00W2gtwymBbdfuwtdn0D6IcjfdbuK5gqBq3auSJ5wdNv3x+eV6AvF9j/O1Fz/Nb7P9nX6a/fe/9cfX4en8RusHXV15f/16Ef35+6fwUCPB2H9AXY/zxdfqfbgN+eYf45Q+3Af3Sg8L3/fUCdB4+Lm8GN37+P5sXD/WeNM+bsOfNwX+9TPj3ezGw9HqtPKR+/5Tr/X4LiIN9Qb5sX/71vwA9qWSoqCQAAA== -->
