---
name: "rar-cat-agent-skills-maintenance-triage"
description: "Move a fault forward: read the fault note, alarm codes and asset history, rank the likely failure modes against OEM manuals and past work orders, prioritise by asset criticality and downtime cost, and draft the work-order update with a recommended action."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/maintenance_triage", "rar_sha256": "0018356dbab912fc1d3ebe935c0bf7420d3ff43d5aa6cab455c98c6f0437899a", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.3.1", "author": "Microsoft", "tags": ["maintenance", "triage", "cmms", "reliability", "failure_mode", "work_order"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/maintenance_triage`. The original RAPP
agent is preserved byte-for-byte in `maintenance_triage_agent.py` and in the RCI capsule.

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

Maintenance Triage — Move a fault forward: read the fault note, alarm codes and asset history, rank the likely failure modes against OEM manuals and past work orders, prioritise by asset criticality and downtime cost, and draft the work-order update with a recommended action.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#maintenance-triage
  Upstream author: Microsoft
  Upstream version: 1.3.1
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `maintenance_triage_agent.py` and embedded as the fenced Python below (sha256 0018356dbab912fc…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `maintenance_triage_agent.py` first:

```bash
python3 maintenance_triage_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 maintenance_triage_agent.py   # or on stdin
python3 maintenance_triage_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/maintenance_triage_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/maintenance_triage_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/maintenance_triage/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Maintenance Triage — Move a fault forward: read the fault note, alarm codes and asset history, rank the likely failure modes against OEM manuals and past work orders, prioritise by asset criticality and downtime cost, and draft the work-order update with a recommended action.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#maintenance-triage
  Upstream author: Microsoft
  Upstream version: 1.3.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/maintenance_triage',
    "version": '3.3.1',
    "display_name": 'Maintenance Triage',
    "description": 'Move a fault forward: read the fault note, alarm codes and asset history, rank the likely failure modes against OEM manuals and past work orders, prioritise by asset criticality and downtime cost, and draft the work-order update with a recommended action.',
    "author": 'Microsoft',
    "tags": ['maintenance', 'triage', 'cmms', 'reliability', 'failure_mode', 'work_order'],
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
        "upstream_slug": 'maintenance-triage',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#maintenance-triage',
        "upstream_version": '1.3.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8582458089a52a86',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.333, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class MaintenanceTriage(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'MaintenanceTriage'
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
    print(MaintenanceTriage().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+V6abPayLblX6HP/VCuJ9uS0OwXN6KFQEhoADQgULnCpVkCzTOqrv/eKcBDvVt1+3VEf2vOCVtD5s49rrXzJL+/OV0bF/Xbpzcl8eqiKcL27f2bHzRenZRtUuTzm6IPFs4idLq0XYRFPTi1/2lRB46/aOPg9Twv2uD9wkmdOlt4BRCwcHJ/4TRN0C7ipGmL+v5+UTv57TEnTW5BegdTk7Srg0X2nBA5Sd60i/1GWWRO3jnpU0jpgIdDUd8WRe0HdfN+UdZJUSdt0gQL9/5axJsfeE6atPfHLL8Y8jbJAqBN075/PqqdsH2sP0v78JC26ErfacGTpI2BkXXgFVkW5H4AlPdmB3wE/ghGJyvToHn79Muv798ScP326fc3LwUrz/4BardB7uReYNSJEwVgRurkEXhV3oF3c3BfBjXwXAYe+UG4eN29a4I0fL/4j/+4AZdGzc+fPueL1+fz2/yjdflD3bYALgAaeU7puMls4scFmw7OvQEKt12dA0ctmrZO8ujjc+Z3SUW5+Of87t1zkY9R0L77/FYAFZzZvM9vPwO3gvXqbr7+OEsp3/38MS2GoH7383c5TedeA6+dhQGtP3553b/EgoHfhybh4ot+2HCvtYBPkzIAwn+wb/48VX+Je7nky3Pwu6J8v/hrybM9/wT6PnPUBXL/WizwAZj59vFaJPm71xo1yORHnN79/HdivTjwbilI2P+W3F+egmNQC8BbL5f8/P4Rvl8X0Mu2bzL/ftkSJMz/jSVg+Nflvjnq72Q/IvtfRKdJDiruayz/UtxfTYD+ufjlb237dxPeL8LPb+sgTXqQd24afFr8/kiRX37yvz/86dc/gOj/oxi96GrvIeELgIkkDJr2y5dffmoej3/69ZefuhJkceBkX7o6/SuZf+XXxzp/8uBr1Ls/zwXrm/ktB+Cy+FZDi9+L8n/Uf3xcnAD8+N+fN58WP1bi/IEWsxFfF3264IdqbICuP/jx57c/ANwATKy7BxbNaPOPfyy+QfVC94quXYAAz0g3K28ArF2A3xk16gD4tUmAY1/jQP7PEZ41LsLFb//Tc9oPAK7y9kNzS9K0gbPvSPalfUDZbx8XBhAF0DZKciddaOzh8Dl/TJqXKeugCeoeQJN7b4MPoII/zBeLJF/89q/CvjzmfSzvvz3gOHmCm8aJM7A1XRp8nE2w4iB/Kew5+SIYA68DItMCgPsiTAAMAyIJmiIFrNTO5j6UX/gJgI6ZZh6ygUs+zcJ+++0312niz/kTibHFk9gaGAz4ps7iwwdgSJgmUdx+zgMvLhY//f7HT4v/tfh3sx7C5zUOgAZeDgca7vS9ugAF1AEWaUEsQPRmppwd/vsfL3cCMTmgHhCeJEyC5kWJ+S3wv/pWF9gPS4JcuAHwKfBnVhZ1C+B9kbQfF2K4+KYvWHR+NRNADIhu4QflzF65dwdSHWDON08Chl40IMuaEDBx1wSPVX9z6wfpBhmoZKf9baFwB0A3RQr+mdV8DAKTi3zm1m+Rfz4HQuqfmsXqq4iPC3VOOUDYtVPGtfNaI3SecQE083U6EO4s8mD4nM9kGsyueuT/0z1gEPCM9wrphznmi5mWQWCbr2s/xjgzKRoPcqw/580rt506ePA4UOW+iLrEn1PwP18p1cRFl/oP/wFNZ0mvKPivqDxy8AdKXzw5ffG5WyIovvj/vBmancNut9pmyxqb9WKjGtrlGTSvmD3WLp4N5bww8M6zQL+3LV+h6StCf87TBGRgff/P58hHqF9jnqgHPOID1NEe8oFLgJKz3EcZzGld13MBOZ/zr1QArFs8cA9kAsAMUFNzKn9dcH77VdMYAMN8/70teFhc+7N/QKovys5NQRqGQeC7jjcH6xHnVyaAmgjmsh7ixIv/ZNUCSAepB+QvgBIJKE7g/ofr1AKYCao4rIvs+/BkbuOAFn7nAW3joA4+LixQjXNGNgACQC82jwFe+OkhapEFwMdAxW8ebmKnfCozZ8ZLwTmAfRIMP/r/9ep79Tw0mZUHMh0QfODJYcZvPxifcf2m5StSQOiM7M8Y/TnYL0sXPzLWf37OHxp+owyQlelM9j+4ZgHKN3um94yCDUAykKpP40AePHj945Oan9z/TZdPC441FuwTMh8ctniXfWXHB5Gaf47Jp0XctmXzCYa/DfsYgWzv3I9JAf8LIf7jBxL78CSxPwl92v/pOyP/6e0rDT8t0I/YR3R+JSdeMOfZ6/Np0eXf4OfdD9evMD3CEPjvAVTOuAqSZM7IJg78R6eiBd/jCDQpMudR9ABLABB8payvQwBvRXUQzYOfFNbMzDcAsn3IBp7+nH+L9asOACXk0cy3TfFDfT64G0TuGZhv1AJe5S1Y25/buSiY903pbG4TvH3KuzR9/5Y7WfA3+6WZMkAGAofNOytQC6AjapPgcTeDGXCMM1//eWe6f1w46TNTmxZoBuD4QV3PzH+h6Pu5Hc4BVsybmpkXnxwCtmIzXM+atvdyVu25h5q7rm8t2b+u+ihNsIZffJorFCAwaJ/fL751wu8XX/cmj71j3oFt3y9zFz7bCYaC/76N/bbZdoO3X/9CjVdT/jdKJDM6zHjyNPd74jjPSJVOCxDO1GSgUuE9OpKZhZv7g63/1WywYB1UHaBdf1b5uw++q1Y89fnjYUr73NP+/vYVPF7Be3WZYDio0g/NTLww+hEBC4L7Z/aBd/+d/vM1BeAb6IbAHARBaYwgAR67DLoMPdTHAjdgMMJD3JDCl4iPhSGO+YTjkJ7j4gThMbRHhgiOUTTDOEDeM22/zNSWzGpQjk8FKO46oecEDoYzmOsTKJDPuBTFUDjiBS7mu/T3qTdQly/bnrbMjvvWCs8+eJn4+5tL4mCkgDci+/xwMHRyqLPsjvGZuZLhZbgyYhkbxZW0UdKtVPyalHY5XsQpV33+uG8G3cJvlyjiBtYcx1NuEJv8ujog+aGXbyy74kzCsQLd8S6G7q07zO2BDePkw7wIH67rHuYP+WoZ5kXJxWhQVSv8JBFLubyQp2HDlBody6mmGTfdllz+Up7jZZgcRmmkhCNn0AymObW658tIUxFqgvubEdtJhjrbclPelntykhhT2zCb26XAU1s4jqeraG/6eu2rFbZJNkqcG0hzliTufD9mZ4LfS8FqvzNEzOJWy2Y872V/u91x2wvMW4XdT3e/9/ld0I/rkOQ0SYVTMxQOkB3rRx7k5l1yDO7IBOX5NsLe4XqY7na905WEsESztOQdt4x0l9Di1E1gWtbH/a7IbAjGwxux4u8pEtrFBp2qS2p2bInur8r9LjI7caw39w3suzcJ3hzoE0ckvRjEldiTLr8JUOy6tTamFl8ve8LrU1/17/qg17zeTcje6xp7vbleSVZB91MDZczVviEMZ2nTSCFhg57v9zGqeD076lWexqpKqdB5eXS9kyb1OMppzmlTHrxYnlQoILUb1gm81Jd7aMhMP+A5Prhvtt2JwOIDFp/Sa4Sc2cuF4WjjDLNhIqPqrif7LdvyI9S7dG4nQ7VqQrYZvR2a2hB/iFeIEGEUEZFjdhpPneR6+mGNtrlji3WO2uTOVleiebeT9cqvl6YO3FmM5qWthVrYkXs44WgkVCXFulyV8zHa4rFRGRA9Qpd9c7hsyDVyv8I0A+cdTGGlR3V4irnrcMQpBt7wUEbvNqaO5tuVIa9dSd+VPUvR4pEb1oRwiBTf5iZ125H7254f9iu2WI1iQlxq01VC7r7XJYI2SD3hqzSVhfLEJ67ue159l1sSglcyfisv9/a2mRJcv6CnIZbsrQnxZa5V/pbXqmPTZsCvKzyKc2skTilbSsbRwY9wlJeNMGaELMTMLXc3CCgEzZXZDXI8qdnNHJ1SEiMuX7OdvyuEXDjD4+jntYxTYR8SSn+gKszPQxYhEYU7XVnvJF1kK7atjZvcoXjaa1xzr/FkvDQNdWdH3w7qnWDZfZecNb/gWMe8HPlJ4yLdvg8BU3Db3cohJIQElZ8pu1QllN0qkFrSDljoeuQPnB3t6IGvUEFetgw/rATQOkwKF6JNhljjXnONgZbHYFw3J72yoni4N90qZ0fNXHGqnvpFei099exc8dWtuZ/tiu+Pmyu9tGWpN7uh7zRNvpEEFlG8MYinXTFJmzxpU1NdQqI+sPpeS4pghxyX+wE+bmS2MFZtyZ+3kx3evbE6djxblYKMZR3q+JWXR8ohFfmrSDYceRzjTU1aWOGyB1Q+owWE+g2ObjYReykx3a8oNyfZYWeFK/Jwk68T8OlKbqApsTgqRu2B0SR5v2y0qSa44lyN2ugYHt8PB+YYWS53FvY940iGYtU4FiYZZ4UKpe/wUyXsGsywDYGDJNg9t/HKNpZVZNuUcsiKyFYFPglcpcOsEpJlPXWn8tgRknHlGojdYfWkFY509HpG1ew0uvJEFWzXF2iH0gNtn0875JSnqmjur6k0WuphzyjUaRB4X0IJ+bi1kvXJW2pEDDJ1bQpMNxnVLXJdE4C/5i+bdGcqNFahAbocCvhyS4ciulWBKnBGeJODRiHj2+Ym7Gi9AAmrb5TM7HBd53SLhmpq1x9irx8vqLCH3ckTz2wR1OJOPJ8yY9gJfXuFJlJzcAuL8NCs8K2L06OCECSwqc9vHjlZWypPvZEhJEKQsmbaQWdYUJq6Yq4Xu1BN5LRkpE5Lr7F3jnD7vMqUsVoN11XHk7mvHoql3IpiCPmsc7kNQuEyu3rKC9W+4cuDRHcXA3WWoj2cOYwKvdzNNd+5nXDI5PoYY1CqoPBeDa6nM3fudRe1KR9S/DLZSGyPYAdoU2Q0J1fjOhslaAuXYq66ooDHPbDwoo21bQp3Wd2snK2QrKEtLeMZlvR7DjmWIn6xejHqW8f2psaLvVpYIbFIS7U73ZBaGfkq2Iu39YYTRA4klhHn4uGultsmgip67FWsTI0rZjRUWFEl6nCuIR6Y6GTpvrJF7HuMHwqMFldxm1RpozbwlS7FG2WqDQVzYdOR1xVddhclMVaFOxS7+LhfhjW15kib5uigCLT8vj9nEAEwTwLER400GcAQfCVwyIfTFQ2nHgNTgxGccl48aeFwOq5gNL+FucnBfpWxRLCb3FBOJHFYccSEYkQouVJGmpl/1gIpUXnNRgSItTqt2K6jjLaYNcrtLLnENYNmuwY7tSW8JlTjJOzukmVrUpevx27NQ2l2ITS2IWWllcpsz64Gxt7koldmFTeKyH7fq7elkPZRf23HW1cELhJm/K2wfJYcbspKWsIH96ApvijBuUacSp2/46D31Zd4N971ct0Jch1oZGZgN9Mc0fNqbETxcCR1BIkP1UnI2W3QRcTpVKwdbWk1R/UCGXRzCzIAt1dCbhI3NOyrBReUaTYARq3C7JfbDk9OXnQ8uiisVe2qlWFme4w2TmS20gG2w5PG3gvJrvOlwZZmfFT2QihQzUV1ioCjL3nLJT6A7ZvvpqMriySfMLSIR6vrtjM0C+zrkHQZFeNWZI4ncUQLxdVBP8Tf5VtXC5y8WenhYUKYoJfzgcJ2EBOtm3q8wPpKtobedM7Ttc5iaHXdR93q2rJbPB1KHT3bMhlTIMhXoUBKPuwznMVptJCLEWEddrsEjZ0W6am1I9frs2TKYbhZj3RcUstY3mj3Y4Oy1smRV0AL4Z45WJec1udqB/hir1ZluArZ4KgyF2HTH3v5bl0zpE04vayMPq6j2ykOBtajAscUEE5j62jaJxdG2xt+tXWao6St9f1RuG+DOJXgilvGvr5mCs2a7I3sXwkdEVdI5g9XZWWaK4u/iYnUNVR02SCKbANXwqxbK4R7YiZ7EI6ia1TcwCe7arO2hrUNdp8aqJo0u+JqPhFUfLnonNE3fF+y6fXerT0/0JGY1y8EZCu34HT0suONLocbM7W+K5voUmmozXhZelOXdsmuvsBiJSfAUgQpaC6rC4mJK1LMQcd0Y6rQ3okrEqlot+Jxlbgh3g2d3Ajkt8uRJbukbb/IL0yfDwKzW8mlADtCnWmjvB06RtviCTT5SpaY4YBy2WZEb1O4u9Ma5mmpRFz8g1n3gpXbra/QtiLuFH7fLPuJIRXQIMiquTni1zBEMt5S5DilIsON3GPfxvepWTFGlY7hMYWoYKltVMF06IQiTCXZKrDLCRe1zlVs6+7uYj3EDbSxtmt+mZTQid0td6V/tFdJbcnrRGbqmwQt15ah9htDXW86MhLOoUDKiQKxoXFhVol/2qtxgGgaaLdpAc8tztDUDedZO5s83U9oxO0VczgiXMTiNy3K9pFm66m0Lq9yrGRXMzQzXFdRvrvW5dFLybVvKQWReMlddCi+umxgVk1NpRsS/njqs+za3Pnh1CpXyLOx0RUZhLXzvgkOmJJQLXSB2/I07YYK0tYZeuwlMSlsX+yTiuKZdnmOlQuu3qTQWC4vynJTc2t6U0JkKIVrYs/oEUBP/YjIq1RQTSVvcfNUnDbb1HcQgBRnheTXm7KlLl1VR/SYrCfNQsm4Ic/Q2vAFSy2V1KbT7OTvTHrN+bV1LmOEGfgDIevqJTtNPZeNl3tBHF1T74/Z7Wha6f06WRxhGjLva0fLStyrXQecfY8GdS+rh2q3dqu2LYhs6FVmOl1OvodcnOCkZ40kSNU+u9ksP9o05O3bocIjCGkJEeMwfXKiCWVWLRlDOWZUHXG6o628pfzQp+qLnbYMcsYJkiYa37X85IJi2PmmpGyU36jQuYYFw5+Eqk93y+IKB8KwlZKQrV05PEVt5x6tQwpPMn1qzn4T8VtELi2Gw9StuOSLXJPsZXst2h4PUXTFKvcurFf4yp3IRqyNguE67aDXNKZKWgNJ7YTtPRO9jyI6uA7oCtZahgEU7jxjwPW4sC9HdZk75nUaBarFGOxW875wHh2qDJy9DntEcaVTz1V5gmCHQPRTsgRqWkcGUlc2NlHm+ZhtCLniD1cMZS9HilnDCaL3pD5RzuYkZGt8w+0EgqdCYTjfpuWAOzd0fejXCmmTsnlspRuTYOfOjzkmtvRoB/bKpEdEWLrdETsl7LYpn5MhUuqeddiFx1CwKc8UlcGBuxFDUYxEdX3LqLdWKTgQjcsJv7oEVHEp7VVsJ+MmTykQSXXWMIpMOLltVnTb/jyUTgy3Fk5ZKJKVcB1Cjd+Ig7xmncIZ1htdO5yveG3A1bIh9y6R7AopbFuNuI4Bt3e5fj+p9Xlquil0Do5nm3K+vveNhlBNjYQdXfbNZeq9O7xpyBAyDqN15kZGtMhBxC66aq72ozJQymrprRo9VtmCCxpnOAiIm6y6pDPJTuhVVdp0vbQ/H+OjNF1Mzg1U+QJgXN/XwTK9Jkh+BtsBKUV0GDLvYmQwoRgSwUEwCHp7tFZwEUh3lrUmyoot6oIEOiRgnNQRkLTZcFNBTnIVD32BbciiMlLsjjd2CCleLJzloXCvbax1UDeyk6cp5B4PVF5WrrCfNVvbQIfgFpiGGA9Vqx7VkQB1BJ/l5dKwCIcebHW87UUFm8JtsCZ5eXD9y3Tyg/V6e+JzvN3BrdsKOLTfOcFyxIzNOj0oFII71LWuAmSb3Jf3ujdkhVplo3uztoUXXHlPMDSuN0jbhC6nYX3LGYEXW9Sgzo7CSSt6LRPrabKa+DJusety12RQtcG6A9iMuHXOrYPNqqBo0m/CLeMEqNstb0x9vjnhPqDJzN77e3l9aKFw2Z69Em7TYMjOFIpePHRPTxnYMySAqtbWfUTdpYdDSwxehgGY7+8tpjQZnZJQ3UvOt6gi64jLxNX1nqY1B03n87msUa290Bf1hNY5K3EDAlPraC0wx1uEWDrZDWY6sW2ELjeBbYVQyu1CxeYqHVBRLfki4+3IFtpZ0bgymdrP0DNSFPA1pY+7/MKtx/21Lc6IUiBX0sOOfuxBvCtdjHFFxNxIIHAyrc1px++PfRJFNeNXy15DDITGb2vCuxdLo/JhM1uS96Xuni4VtqdYhC9PrdUGl2kNOxWIDOoijM/20dahcT70zGNXGBe3cUlR3TYDc2XoThMCaw+TOb3aU3XSZYyjdhWslMfgvLb8fHu2Y/oSDE6C8W19zHtaP8Z1fY6nJX5v1a3SUaSEAMg/1fD+AHYWKe+y3cEe7zxPQzGa1uZavWnVHoo9YQW71NEuCdJodGOAzaAlrV233pwjst6Y2cFslHQFtaAPBvsOZyCPWEpOe3UDT0cWbY3xtgoZY6VhxB05QwO/OZ+t0jbPUUYNA5Hc6NyrS8rRpYPF5CCO9R5ixykvL3zrJ9dQBw5XxpxJ2iQ1p/FEITSl4ppmCFBPabZvjMiw1SxLVEUKNfeEqIM2EM3OlTEpaYhRGFyGyD7c+SzmYgYaDErJ4/ttfEBblfB1lJCKqRy9IxGe/TuJMSI8SYifQlJ3dupsn8rdmZD2Bsxu9wc934AeSthpTrpXDtxVX61Rnz2zhF+ZMHkNgmhZUWAnMjDSqWuCqzzymX8gIXuU6UZR+vtJrlcbx9ncM0HQWukIqZ1L4Me08MeKFXh2lO4YshGbAxkjI4vi/nT2ppKFLWp94TZutAyoS9uODVIO086HhjVLHTxecNGtSba2CqEkGyJH0ooCxddyfkVvqz5o6INCknXHyzB28Pug70hyCvSUusIwfqukSwxLzK0PM7qFKnkUazFj1x1nXUN6u+4Ot+Mg6EbMYIFcp1K1zqo1ifGGXTNjs8JCYj9ec/dws/y2bg+NXWIrHz8wS4tKqWaLwmayckeKryGXXfabUaOPEJQlh7gVVGubuvcD2mvDbhS2cAEWqldhpQ8nPKcl9LK7iGyl9oS6xQ2X9Tc0f8SOJq+cpkC95XZoMuGmGy+tvRdxsjrRoMddcla2TvLiINOFoG/1ad8H0p7WZaYzUIG+LzcWgYVtAFssLR+cI5aPKWYULWVreCflvrhvr1cmoPiObG+HyIjt3JeqXXfxIwuh/FXUtvD5IE1giyoPd0dFcK7cC6i7PlPaLvemfMpy2g/KAcYImud13BRbyDFUhDggwlV3InY3YCzL/vPt/dt8TvE6F/o3XxiZ//b+/+wI4PnX+q9nvo+zmcDxPz3W+vTvlPj1/VvtJUCF51lGk3bR6xjgv55kfPjXc8N5wv35RYv5/Hlsv56KtU40f7HwR/Pnk5mvk7wsa+ZTkCBNXoe4s9ee3xX4Mn9XANzOp75fHif4s46vY0egGjafO7798b8BQVU6T+YpAAA= -->
