---
name: "rar-kody-w-skill-toaster"
description: "Turns an aggregated third-party entry into a real, deterministic RAPP agent: licensed recipes are carried verbatim with attribution (prompt, prerequisites, steps, expected output), metadata-only entries get a method for their shape, and a model pass through the local Brainstem can enrich either into a cached, digest-keyed refinement the build consumes."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/skill_toaster_agent", "rar_sha256": "48aea57c434c6992922172546b2ae02f219015377a34be1ce5dfdb837d9d2b0c", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "2.0.0", "author": "Kody Wildfeuer", "tags": ["aggregation", "codegen", "engine", "rules_as_data", "toaster"]}
---

Skill Toaster — turns an aggregated third-party skill entry into a real RAPP agent.

RAR indexes skills from other libraries. Indexing alone produces a bookmark: a
name, a blurb, a link. A bookmark is not an agent. It cannot be called, it takes
no parameters, and it returns nothing a brainstem can use.

This engine is the toaster. It reads the metadata RAR legitimately holds about an
upstream entry — kind, tags, description, platforms — infers the SHAPE of the
capability, and emits a working procedure for that shape, bound to whatever the
caller passes in.

Two kinds of entry arrive here. A metadata-only entry (no licence to carry the
body) is toasted from its SHAPE: RAR's own method for that kind of work. A
licensed entry (CC BY and friends, `recipe` present on the record) is toasted
from its BODY: the upstream prompt verbatim, with attribution, plus its
prerequisites, steps and expected output — the recipe becomes a deterministic,
callable agent. That is the point of toasting: a prompt a model interprets
differently every time becomes code that returns the same thing every time.

A model may sharpen either kind out of band — `refine` passes an entry through
the local Brainstem and caches the structured result (a tailored description,
the inputs to ask for, when to use it) keyed by the entry's content digest. The
BUILD never calls a model: it reads the cache, so regeneration is byte-stable and
the drift gate stays meaningful. Stale cache (digest moved) is ignored.

Same analysis pattern as the curator reviews: score real metadata, pick from
rules-as-data, optionally let a model sharpen the result, fall back to the rules
when no model is available. Deterministic by default so regeneration is
byte-stable and the drift gate stays meaningful.

  Rules as data     — add an archetype by adding a row; no control flow changes.
  Deterministic     — same input, same toast, forever.
  Attributed        — bodies are carried only from sources whose licence allows it.

Usage:
    python skill_toaster_agent.py                     # describe the engine
    python skill_toaster_agent.py analyze <slug>      # show the inferred shape
    python skill_toaster_agent.py toast <slug>        # show the generated spec
    python skill_toaster_agent.py refine <slug>       # one pass through the local Brainstem -> cache
    python skill_toaster_agent.py refine_all [N]      # refine up to N entries that lack a fresh refinement

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "operation": {
      "description": "What the toaster should do.",
      "enum": [
        "describe",
        "list_rules",
        "analyze",
        "toast",
        "census",
        "get_state"
      ],
      "type": "string"
    },
    "slug": {
      "description": "Aggregated entry to analyze or toast. Defaults to a built-in example.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `skill_toaster_agent.py` and embedded as the fenced Python below (sha256 48aea57c434c6992…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `skill_toaster_agent.py` first:

```bash
python3 skill_toaster_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 skill_toaster_agent.py   # or on stdin
python3 skill_toaster_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/skill_toaster_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/skill_toaster_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/skill_toaster_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Skill Toaster — turns an aggregated third-party skill entry into a real RAPP agent.

RAR indexes skills from other libraries. Indexing alone produces a bookmark: a
name, a blurb, a link. A bookmark is not an agent. It cannot be called, it takes
no parameters, and it returns nothing a brainstem can use.

This engine is the toaster. It reads the metadata RAR legitimately holds about an
upstream entry — kind, tags, description, platforms — infers the SHAPE of the
capability, and emits a working procedure for that shape, bound to whatever the
caller passes in.

Two kinds of entry arrive here. A metadata-only entry (no licence to carry the
body) is toasted from its SHAPE: RAR's own method for that kind of work. A
licensed entry (CC BY and friends, `recipe` present on the record) is toasted
from its BODY: the upstream prompt verbatim, with attribution, plus its
prerequisites, steps and expected output — the recipe becomes a deterministic,
callable agent. That is the point of toasting: a prompt a model interprets
differently every time becomes code that returns the same thing every time.

A model may sharpen either kind out of band — `refine` passes an entry through
the local Brainstem and caches the structured result (a tailored description,
the inputs to ask for, when to use it) keyed by the entry's content digest. The
BUILD never calls a model: it reads the cache, so regeneration is byte-stable and
the drift gate stays meaningful. Stale cache (digest moved) is ignored.

Same analysis pattern as the curator reviews: score real metadata, pick from
rules-as-data, optionally let a model sharpen the result, fall back to the rules
when no model is available. Deterministic by default so regeneration is
byte-stable and the drift gate stays meaningful.

  Rules as data     — add an archetype by adding a row; no control flow changes.
  Deterministic     — same input, same toast, forever.
  Attributed        — bodies are carried only from sources whose licence allows it.

Usage:
    python skill_toaster_agent.py                     # describe the engine
    python skill_toaster_agent.py analyze <slug>      # show the inferred shape
    python skill_toaster_agent.py toast <slug>        # show the generated spec
    python skill_toaster_agent.py refine <slug>       # one pass through the local Brainstem -> cache
    python skill_toaster_agent.py refine_all [N]      # refine up to N entries that lack a fresh refinement
"""

import fcntl
import hashlib
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/skill_toaster_agent",
    "version": "2.0.0",
    "display_name": "SkillToaster",
    "description": "Turns an aggregated third-party entry into a real, deterministic RAPP agent: licensed recipes are carried verbatim with attribution (prompt, prerequisites, steps, expected output), metadata-only entries get a method for their shape, and a model pass through the local Brainstem can enrich either into a cached, digest-keyed refinement the build consumes.",
    "author": "Kody Wildfeuer",
    "tags": ["aggregation", "codegen", "engine", "rules_as_data", "toaster"],
    "category": "devtools",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent", "@kody-w/rappter_engine_agent"],
}

BASE_DIR = Path(__file__).resolve().parent
RAR_DIR = BASE_DIR.parent.parent


# ── base class ──────────────────────────────────────────────────────────────
# Prefer the real Rappter Engine so this participates in the engine ecosystem
# (state, ticks, export, commit). Degrade to a minimal shim when loaded outside
# the repo, so the single-file promise holds: this file always runs.

def _load_engine_base():
    try:
        import importlib.util

        path = BASE_DIR / "rappter_engine_agent.py"
        if path.exists():
            spec = importlib.util.spec_from_file_location("_rappter_engine", path)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            return mod.RappterEngine
    except Exception:
        pass

    try:
        from agents.basic_agent import BasicAgent as _Base
    except ModuleNotFoundError:
        class _Base:  # noqa: D401
            def __init__(self, name, metadata):
                self.name = name
                self.metadata = metadata

    class _Shim(_Base):
        ENGINE_NAME = "Rappter Engine"
        RULES = {}

        @staticmethod
        def load_json(path):
            path = Path(path)
            if not path.exists():
                return {}
            try:
                return json.loads(path.read_text())
            except Exception:
                return {}

    return _Shim


RappterEngine = _load_engine_base()


# ── the toaster ─────────────────────────────────────────────────────────────

class SkillToasterEngine(RappterEngine):
    """Infers a capability's shape from metadata and generates a method for it."""

    ENGINE_NAME = "Skill Toaster"
    STATE_FILE = RAR_DIR / "state" / "toasted_skills.json"
    AGGREGATED = RAR_DIR / "state" / "aggregated.json"
    COMMIT_PATHS = ["state/toasted_skills.json"]
    GIT_DIR = RAR_DIR

    # The four operations every toasted agent exposes. Fixed, because a caller
    # that has learned one aggregated agent has learned all of them.
    OPERATIONS = ["run", "plan", "checklist", "describe"]

    RULES = {
        "review": {
            "weight": 3,
            "verb": "Review",
            "subject_label": "artifact under review",
            "match": {
                "accessibility", "audit", "checker", "compliance", "governance", "lint", "quality",
                "quality_assurance", "review", "risk", "security", "testing", "validation"
            },
            "words": {
                "against", "assess", "audit", "check", "compliance", "inspect", "review",
                "validate", "verify"
            },
            "params": {
                "subject": "What is being reviewed \u2014 a file path, URL, document or system.",
                "criteria": "Optional. The standard to review against, if narrower than the default.",
            },
            "steps": [
                "Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.",
                "Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.",
                "Assess each unit against the standard, recording rule ID, location and observed value \u2014 never a bare verdict.",
                "Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.",
                "Propose a concrete remediation per finding, with the corrected value where one exists.",
                "Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.",
            ],
            "checks": [
                "Every finding cites a rule ID and an exact location.",
                "Coverage is stated as a fraction of the inventory, not as 'reviewed'.",
                "Severity reflects consequence, and blocking items are listed first.",
                "A clean result explicitly says what was checked and found compliant.",
            ],
            "deliverable": "A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.",
        },
        "author": {
            "weight": 3,
            "verb": "Draft",
            "subject_label": "document to produce",
            "match": {
                "communication", "content", "copywriting", "deck", "documents", "email",
                "narrative", "powerpoint", "presentations", "report", "slides", "word", "writing"
            },
            "words": {
                "author", "compose", "deck", "document", "draft", "generate", "produce",
                "summarize", "write"
            },
            "params": {
                "subject": "What to produce, and about what.",
                "audience": "Optional. Who reads it \u2014 this drives register, length and what can be assumed.",
            },
            "steps": [
                "Fix the reader and the decision. A document that does not change a decision does not need to exist.",
                "State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.",
                "Outline to the claim: every section either supports it or is cut.",
                "Draft at full length without editing, so structure problems surface before sentence problems.",
                "Cut to the shortest version that still lands, then check each remaining paragraph earns its place.",
                "Close with what the reader should do next, stated as an action rather than a summary.",
            ],
            "checks": [
                "The claim is stated in the first paragraph, not withheld.",
                "Every section maps to the claim.",
                "Numbers are sourced and current.",
                "The ask is explicit and actionable.",
            ],
            "deliverable": "A finished draft with a stated claim, an outline that serves it, and an explicit ask.",
        },
        "analyze": {
            "weight": 3,
            "verb": "Analyze",
            "subject_label": "question under analysis",
            "match": {
                "analysis", "assessment", "benchmark", "chart", "comparison", "data",
                "decision_making", "evaluation", "insights", "metrics", "reporting", "research"
            },
            "words": {
                "analyze", "assess", "compare", "evaluate", "insight", "investigate", "measure",
                "research"
            },
            "params": {
                "subject": "The question to answer, stated as a question.",
                "data_source": "Optional. Where the evidence comes from.",
            },
            "steps": [
                "Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'",
                "Declare in advance what result would change the decision \u2014 this is what separates analysis from justification.",
                "Identify the evidence available and, explicitly, the evidence that is missing.",
                "Compute the comparison, holding the method constant across every option.",
                "Quantify uncertainty. A point estimate with no interval invites false confidence.",
                "Answer the original question in one sentence, then show the working beneath it.",
            ],
            "checks": [
                "The question is falsifiable and answered directly.",
                "The decision threshold was stated before the result.",
                "Missing evidence is named rather than silently excluded.",
                "Uncertainty is quantified.",
            ],
            "deliverable": "A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.",
        },
        "convert": {
            "weight": 2,
            "verb": "Convert",
            "subject_label": "input to convert",
            "match": {
                "conversion", "convert", "etl", "export", "extraction", "format", "import",
                "migration", "parsing", "transform", "translation"
            },
            "words": {
                "convert", "export", "extract", "import", "into", "migrate", "transform",
                "translate"
            },
            "params": {
                "subject": "The input to convert \u2014 path, URL or payload.",
                "target_format": "Optional. The desired output format.",
            },
            "steps": [
                "Characterise the input completely before writing any mapping: schema, encoding, size, and every optional field actually present.",
                "Define the target contract with the same rigour, including what the consumer requires versus merely accepts.",
                "Map field by field, and write down the fields with no counterpart \u2014 silent drops are how conversions lose data.",
                "Decide the policy for the unmappable: fail, default, or carry through as an extension. Never drop by accident.",
                "Convert a representative sample first and diff it against the input on the fields that matter.",
                "Run the whole set, then reconcile counts and checksums between input and output.",
            ],
            "checks": [
                "Record counts reconcile between input and output.",
                "Every unmapped field is listed with its disposition.",
                "A round-trip on the sample is lossless, or the loss is documented and intended.",
                "The conversion is rerunnable and produces identical output.",
            ],
            "deliverable": "Converted output plus a mapping table, an unmapped-field list, and a reconciliation showing nothing was lost silently.",
        },
        "design": {
            "weight": 3,
            "verb": "Design",
            "subject_label": "thing being designed",
            "match": {
                "architecture", "blueprint", "design", "go_live", "ideation", "modeling",
                "planning", "prototyping", "roadmap", "specification", "strategy"
            },
            "words": {
                "architect", "blueprint", "define", "design", "plan", "shape", "specify",
                "structure"
            },
            "params": {
                "subject": "What is being designed.",
                "constraints": "Optional. Hard constraints \u2014 budget, platform, deadline, compliance.",
            },
            "steps": [
                "Write the constraints down first. A design produced before the constraints are known is a preference.",
                "State the success condition in terms someone else could measure without you present.",
                "Produce at least two genuinely different approaches; a single option is a decision already made, not a design.",
                "Compare them against the constraints, and name what each one gives up. Every design gives something up.",
                "Choose, and record why the rejected options were rejected \u2014 that record is what survives the next reorganisation.",
                "Identify the riskiest assumption and the cheapest way to test it before committing.",
            ],
            "checks": [
                "Constraints are written down and the design respects them.",
                "At least two options were genuinely considered.",
                "The trade-off accepted is stated explicitly.",
                "The riskiest assumption has a cheap test attached.",
            ],
            "deliverable": "A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.",
        },
        "automate": {
            "weight": 3,
            "verb": "Automate",
            "subject_label": "process to automate",
            "match": {
                "agents", "api", "automation", "connector", "deployment", "devops", "integration",
                "mcp", "orchestration", "pipeline", "provisioning", "scripts", "workflow"
            },
            "words": {
                "automate", "connect", "integrate", "orchestrate", "pipeline", "schedule",
                "trigger", "workflow"
            },
            "params": {
                "subject": "The process to automate.",
                "trigger": "Optional. What starts it \u2014 schedule, event or manual.",
            },
            "steps": [
                "Run the process manually once and write down every step, including the ones people do without noticing.",
                "Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.",
                "Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.",
                "Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.",
                "Add an observable signal \u2014 a log line, a status file, a notification \u2014 so a broken run is noticed without being looked for.",
                "Run it alongside the manual process until they agree, then retire the manual path deliberately.",
            ],
            "checks": [
                "Every step is idempotent and the whole run is safely retryable.",
                "Failure behaviour is defined per step, and failures are loud.",
                "A completion condition exists and is checked.",
                "The first production run was reconciled against the manual process.",
            ],
            "deliverable": "A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.",
        },
        "diagnose": {
            "weight": 2,
            "verb": "Diagnose",
            "subject_label": "symptom to diagnose",
            "match": {
                "debug", "diagnostics", "error", "incident", "monitoring", "observability",
                "runtime", "support", "troubleshooting"
            },
            "words": {
                "debug", "diagnose", "error", "failure", "fix", "investigate", "troubleshoot", "why"
            },
            "params": {
                "subject": "The symptom \u2014 what was observed, not what you think caused it.",
                "environment": "Optional. Where it happens, and where it does not.",
            },
            "steps": [
                "Separate the symptom from the theory. Write down only what was observed, with timestamps.",
                "Establish a reliable reproduction. An intermittent bug you cannot trigger is not yet being debugged, it is being guessed at.",
                "Find the boundary: the nearest case that works and the nearest that fails. The cause lives between them.",
                "Bisect that gap, changing one variable at a time.",
                "Confirm the cause by making the failure appear and disappear on demand.",
                "Fix the cause, then add the check that would have caught it \u2014 otherwise it returns under a different symptom.",
            ],
            "checks": [
                "The symptom is recorded separately from any theory about it.",
                "A reliable reproduction exists.",
                "Causation was demonstrated by toggling it, not inferred from correlation.",
                "A regression check now covers the failure.",
            ],
            "deliverable": "A diagnosis: observed symptom, reproduction, the boundary that isolated it, demonstrated cause, fix, and the check that pins it.",
        },
        "general": {
            "weight": 1,
            "verb": "Run",
            "subject_label": "task",
            "match": set(),
            "words": set(),
            "params": {
                "subject": "What to apply this capability to.",
            },
            "steps": [
                "State the goal as an outcome someone else could verify without you.",
                "List what you have and what is missing before starting.",
                "Do the smallest version end to end, so unknowns surface while they are cheap.",
                "Check the result against the goal as stated, not against what turned out to be convenient.",
                "Record what would have to be true for this to be wrong.",
            ],
            "checks": [
                "The outcome is independently verifiable.",
                "Assumptions are written down.",
                "The result was checked against the original goal.",
            ],
            "deliverable": "A completed pass with the goal, the method, the result, and the assumptions it rests on.",
        },
    }

    # ── analysis ────────────────────────────────────────────────────────
    #
    # Deterministic, and deliberately so. The same entry must toast to the same
    # agent on every run or the drift gate is noise. Tags outrank description
    # words because a publisher chose the tags on purpose; the description is a
    # tiebreak. Remaining ties resolve by RULES insertion order, which is
    # stable in Python 3.7+.

    TAG_WEIGHT = 2.0
    WORD_WEIGHT = 1.0
    KIND_WEIGHT = 1.5

    @staticmethod
    def norm(text):
        return re.sub(r"[^a-z0-9_]+", "_", str(text).lower()).strip("_")

    @classmethod
    def signals_for(cls, item):
        """Extract the comparable signal sets from an aggregated entry."""
        tags = {cls.norm(t) for t in item.get("tags") or [] if str(t).strip()}
        text = " ".join(str(item.get(k) or "") for k in ("name", "description"))
        words = set(re.findall(r"[a-z]+", text.lower()))
        kind = cls.norm(item.get("kind") or "")
        return tags, words, kind

    @classmethod
    def analyze(cls, item):
        """Score every archetype against the entry. Returns the full analysis."""
        tags, words, kind = cls.signals_for(item)
        kind_words = set(kind.split("_")) if kind else set()

        scores, matched = {}, {}
        for aid, rule in cls.RULES.items():
            if aid == "general":
                continue
            hit_tags = sorted(tags & rule["match"])
            hit_words = sorted(words & rule["words"])
            hit_kind = sorted(kind_words & (rule["match"] | rule["words"]))
            score = (
                cls.TAG_WEIGHT * len(hit_tags)
                + cls.WORD_WEIGHT * len(hit_words)
                + cls.KIND_WEIGHT * len(hit_kind)
            )
            scores[aid] = score
            matched[aid] = (
                [f"tag:{t}" for t in hit_tags]
                + [f"word:{w}" for w in hit_words]
                + [f"kind:{k}" for k in hit_kind]
            )

        best = max(scores, key=lambda a: scores[a]) if scores else "general"
        top = scores.get(best, 0.0)
        if top <= 0:
            best, top = "general", 0.0

        # Confidence is the winner's share of all scored evidence. A capability
        # that reads equally as three things should say so rather than pretend.
        total = sum(v for v in scores.values() if v > 0)
        confidence = round(top / total, 3) if total else 0.0

        runners = sorted(
            ((a, s) for a, s in scores.items() if s > 0 and a != best),
            key=lambda kv: (-kv[1], kv[0]),
        )[:2]

        return {
            "archetype": best,
            "score": round(top, 2),
            "confidence": confidence,
            "signals": matched.get(best, []),
            "runners_up": [{"archetype": a, "score": round(s, 2)} for a, s in runners],
        }

    # ── toasting ────────────────────────────────────────────────────────

    @classmethod
    def toast(cls, item):
        """Produce the full agent spec for an aggregated entry.

        Pure function of the entry plus RULES plus any cached model refinement,
        so regeneration is byte-stable.
        """
        recipe = item.get("recipe") if isinstance(item.get("recipe"), dict) else {}
        if recipe.get("prompt"):
            return cls.toast_recipe(item, recipe)

        analysis = cls.analyze(item)
        rule = cls.RULES.get(analysis["archetype"], cls.RULES["general"])

        cached = cls.cached_refinement(item)
        steps = cached.get("steps") or list(rule["steps"])
        checks = cached.get("checks") or list(rule["checks"])

        params = {"subject": rule["params"].get("subject", "What to apply this to.")}
        for key, desc in rule["params"].items():
            params[key] = desc

        return {
            "archetype": analysis["archetype"],
            "verb": rule["verb"],
            "subject_label": rule["subject_label"],
            "confidence": analysis["confidence"],
            "signals": analysis["signals"][:6],
            "operations": list(cls.OPERATIONS),
            "params": params,
            "steps": steps,
            "checks": checks,
            "deliverable": rule["deliverable"],
            "refined_by": cached.get("model") or "rules",
        }

    RECIPE_OPERATIONS = ["run", "prompt", "plan", "checklist", "describe"]

    @classmethod
    def recipe_digest(cls, item):
        """Fingerprint of the carried body; a refinement is valid only for the
        body it was made from."""
        recipe = item.get("recipe") if isinstance(item.get("recipe"), dict) else {}
        basis = json.dumps({"ref": item.get("ref"), "recipe": recipe, "description": item.get("description")},
                           sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(basis.encode("utf-8")).hexdigest()[:16]

    @classmethod
    def toast_recipe(cls, item, recipe):
        """A licensed recipe becomes a deterministic agent: its prompt verbatim,
        its prerequisites as the checklist, its steps as the plan."""
        cached = cls.cached_refinement(item)
        steps = [str(x) for x in (recipe.get("steps") or []) if str(x).strip()] or [
            "Paste the prompt into the target platform and answer what it asks for.",
            "Review the output against the expected result below.",
        ]
        prereqs = [str(x) for x in (recipe.get("prerequisites") or []) if str(x).strip()]
        expected = str(recipe.get("expected_output") or recipe.get("what_it_does") or "").strip()
        checks = [f"Prerequisite: {p}" for p in prereqs]
        if expected:
            checks.append(f"Output matches: {expected}")
        inputs = cached.get("inputs") if isinstance(cached.get("inputs"), list) else []
        params = {"context": "Optional. Details the recipe should use — the record, scope, dates or filters it asks for."}
        for inp in inputs[:6]:
            if isinstance(inp, dict) and inp.get("name"):
                key = re.sub(r"[^a-z0-9_]+", "_", str(inp["name"]).lower()).strip("_")[:40]
                if key and key not in params:
                    params[key] = str(inp.get("description") or "")[:200]
        platforms = item.get("platforms") or []
        return {
            "archetype": "recipe",
            "verb": "Run",
            "subject_label": "context for the recipe",
            "confidence": 1.0,
            "signals": ["recipe:prompt"] + (["refined"] if cached else []),
            "operations": list(cls.RECIPE_OPERATIONS),
            "params": params,
            "steps": steps,
            "checks": checks,
            "deliverable": expected or "The recipe's output, produced on the target platform.",
            "refined_by": cached.get("model") or "recipe",
            "recipe": {
                "prompt": str(recipe.get("prompt") or "").strip(),
                "prerequisites": prereqs,
                "steps": steps,
                "expected_output": expected,
                "business_value": str(recipe.get("business_value") or "").strip(),
                "what_it_does": str(recipe.get("what_it_does") or "").strip(),
                "tenant_caveat": str(recipe.get("tenant_caveat") or "").strip(),
                "authors": [str(a) for a in (recipe.get("authors") or [])],
                "verified_against": str(recipe.get("verified_against") or "").strip(),
                "platform": ", ".join(str(p) for p in platforms) or "the target platform",
            },
            "refinement": {
                "description": str(cached.get("description") or "").strip(),
                "when_to_use": str(cached.get("when_to_use") or "").strip(),
                "example_request": str(cached.get("example_request") or "").strip(),
                "inputs": [{"name": str(i.get("name")), "description": str(i.get("description") or "")}
                           for i in inputs if isinstance(i, dict) and i.get("name")][:6],
                "model": str(cached.get("model") or ""),
            } if cached else {},
        }

    # ── the pass through the local Brainstem ─────────────────────────────

    REFINE_CONTRACT = (
        "You are toasting a recipe into a deterministic agent. Read the recipe below and answer with ONE JSON "
        "object and nothing else, keys exactly: description (one sentence, <=220 chars, says what a caller gets "
        "and when to call this; no marketing), when_to_use (<=200 chars), inputs (array of up to 5 objects "
        "{name, description} — the concrete things the prompt asks the user for, e.g. warehouse id, account "
        "name, date range; empty array if none), example_request (<=160 chars, how a user would ask for this "
        "in chat). Do not invent capabilities the prompt does not have.\n\n"
    )

    @classmethod
    def brainstem_url(cls):
        return os.environ.get("BRAINSTEM_URL", "http://localhost:7071").rstrip("/")

    @classmethod
    def _brainstem_model(cls):
        try:
            with urllib.request.urlopen(cls.brainstem_url() + "/health", timeout=10) as resp:
                return str(json.loads(resp.read().decode("utf-8")).get("model") or "brainstem")
        except (urllib.error.URLError, OSError, ValueError):
            return "brainstem"

    @classmethod
    def refine_via_brainstem(cls, item, timeout=180):
        """One pass: recipe -> local Brainstem /chat -> validated JSON -> cache entry.
        Returns the cache entry, or raises with a reason. Never called by the build."""
        recipe = item.get("recipe") if isinstance(item.get("recipe"), dict) else {}
        body = {
            "title": item.get("name"), "summary": item.get("description"),
            "prompt": recipe.get("prompt"), "prerequisites": recipe.get("prerequisites"),
            "steps": recipe.get("steps"), "expected_output": recipe.get("expected_output"),
            "platform": ", ".join(item.get("platforms") or []),
        }
        user_input = cls.REFINE_CONTRACT + "RECIPE:\n" + json.dumps(body, ensure_ascii=False, indent=1)
        req = urllib.request.Request(
            cls.brainstem_url() + "/chat", method="POST",
            data=json.dumps({"user_input": user_input}).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            answer = json.loads(resp.read().decode("utf-8"))
        text = str(answer.get("response") or "")
        m = re.search(r"\{.*\}", text, re.S)
        if not m:
            raise ValueError("brainstem answer carried no JSON object")
        data = json.loads(m.group(0))
        desc = str(data.get("description") or "").strip()
        if len(desc) < 20:
            raise ValueError("refinement description too short")
        inputs = [{"name": str(i.get("name"))[:60], "description": str(i.get("description") or "")[:200]}
                  for i in (data.get("inputs") or []) if isinstance(i, dict) and i.get("name")][:5]
        return {
            "model": cls._brainstem_model(),
            "content_digest": cls.recipe_digest(item),
            "archetype": "recipe",
            "description": desc[:220],
            "when_to_use": str(data.get("when_to_use") or "").strip()[:200],
            "example_request": str(data.get("example_request") or "").strip()[:160],
            "inputs": inputs,
            "refined_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        }

    @classmethod
    def save_refinement(cls, item, entry):
        """Read-modify-write of the cache under an exclusive file lock, so
        several refine workers can run side by side without losing entries."""
        cls.STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
        lock_path = cls.STATE_FILE.with_suffix(".lock")
        with open(lock_path, "w") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            try:
                state = cls.load_json(cls.STATE_FILE) or {}
                refs = state.setdefault("refinements", {})
                refs[str(item.get("ref"))] = entry
                state["updated_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
                state["schema"] = "rar-toasted-skills/2"
                tmp = cls.STATE_FILE.with_suffix(".tmp")
                tmp.write_text(json.dumps(state, indent=1, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")
                os.replace(tmp, cls.STATE_FILE)
            finally:
                fcntl.flock(lock, fcntl.LOCK_UN)
        return entry

    @classmethod
    def cached_refinement(cls, item):
        """Model refinements are cached in state, keyed by upstream digest.

        The build reads the cache; it never calls a model. That keeps codegen
        deterministic and offline while still letting a model improve the
        wording out of band — exactly how curator reviews accumulate.
        """
        digest = str(item.get("ref") or item.get("content_digest") or "").strip()
        if not digest:
            return {}
        state = cls.load_json(cls.STATE_FILE)
        entry = (state.get("refinements") or {}).get(digest)
        if not isinstance(entry, dict):
            return {}
        if isinstance(item.get("recipe"), dict) and item["recipe"].get("prompt"):
            # a refinement is only valid for the body it was made from
            return entry if entry.get("content_digest") == cls.recipe_digest(item) else {}
        if entry.get("archetype") and entry["archetype"] != cls.analyze(item)["archetype"]:
            return {}
        return entry

    # ── engine surface ──────────────────────────────────────────────────

    def load_items(self):
        data = self.load_json(self.AGGREGATED)
        items = [dict(it) for it in (data.get("items") or []) if isinstance(it, dict)]
        if not items:
            # Older snapshot shape nested items under each source.
            for src in data.get("sources") or []:
                for it in src.get("items") or []:
                    merged = dict(it)
                    merged.setdefault("source_id", src.get("id"))
                    items.append(merged)
        return items

    def find_item(self, slug):
        want = self.norm(slug)
        for it in self.load_items():
            if want in {self.norm(it.get("source_slug")), self.norm(it.get("ref")),
                        self.norm(it.get("name"))}:
                return it
        return None

    def tick(self, state, ctx=None):
        """One cycle: analyse every aggregated entry and record its shape."""
        items = self.load_items()
        counts, log = {}, []
        for it in items:
            a = self.analyze(it)
            counts[a["archetype"]] = counts.get(a["archetype"], 0) + 1
        state.setdefault("shape_census", {}).update(counts)
        state["items_analyzed"] = len(items)
        for aid in sorted(counts, key=lambda k: (-counts[k], k)):
            log.append(f"{aid}: {counts[aid]}")
        if not log:
            log.append("no aggregated entries found")
        return log

    # ── agent surface ───────────────────────────────────────────────────

    def __init__(self):
        self.name = __manifest__["display_name"]
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "operation": {
                        "type": "string",
                        "description": "What the toaster should do.",
                        "enum": ["describe", "list_rules", "analyze", "toast",
                                 "census", "get_state"],
                    },
                    "slug": {
                        "type": "string",
                        "description": "Aggregated entry to analyze or toast. "
                                       "Defaults to a built-in example.",
                    },
                },
                "required": ["operation"],
            },
        }
        try:
            super().__init__(self.name, self.metadata)
        except TypeError:
            pass
        self._state = None

    def _resolve(self, slug):
        if slug:
            found = self.find_item(slug)
            if found:
                return found, None
            return DEMO_ITEM, f"No aggregated entry matched {slug!r}; showing the example."
        items = self.load_items()
        return (items[0] if items else DEMO_ITEM), None

    def perform(self, **kwargs):
        """Always returns a string."""
        op = (kwargs.get("operation") or "describe").strip()

        if op == "describe":
            return (
                f"{self.ENGINE_NAME} — {__manifest__['description']}\n\n"
                f"Archetypes: {len(self.RULES)} "
                f"({', '.join(sorted(self.RULES))})\n"
                f"Operations emitted per toasted agent: "
                f"{', '.join(self.OPERATIONS)}\n"
                "Deterministic: the same entry always toasts to the same agent.\n"
                "Licensed recipes are carried verbatim with attribution; metadata-only "
                "entries get a method for their shape; `refine` passes an entry through "
                "the local Brainstem and caches the result for the build."
            )

        if op == "list_rules":
            lines = [f"{self.ENGINE_NAME} — {len(self.RULES)} archetypes"]
            for aid, rule in self.RULES.items():
                lines.append(
                    f"  {aid:<9} {rule['verb']:<8} "
                    f"weight={rule.get('weight', 1)} "
                    f"steps={len(rule['steps'])} checks={len(rule['checks'])}"
                )
            return "\n".join(lines)

        if op == "analyze":
            item, note = self._resolve(kwargs.get("slug"))
            a = self.analyze(item)
            lines = [
                f"{item.get('name', 'entry')} → {a['archetype']}",
                f"score {a['score']}  confidence {a['confidence']}",
                "signals: " + (", ".join(a["signals"]) or "none"),
            ]
            if a["runners_up"]:
                lines.append("runners-up: " + ", ".join(
                    f"{r['archetype']}({r['score']})" for r in a["runners_up"]))
            if note:
                lines.append(note)
            return "\n".join(lines)

        if op == "toast":
            item, note = self._resolve(kwargs.get("slug"))
            spec = self.toast(item)
            lines = [
                f"{item.get('name', 'entry')} → {spec['archetype']} "
                f"({spec['verb']}, confidence {spec['confidence']}, "
                f"via {spec['refined_by']})",
                f"operations: {', '.join(spec['operations'])}",
                f"parameters: {', '.join(spec['params'])}",
                "",
                "procedure:",
            ]
            lines += [f"  {i}. {s}" for i, s in enumerate(spec["steps"], 1)]
            lines += ["", "acceptance:"]
            lines += [f"  - {c}" for c in spec["checks"]]
            lines += ["", f"deliverable: {spec['deliverable']}"]
            if note:
                lines.append(note)
            return "\n".join(lines)

        if op == "refine":
            item, note = self._resolve(kwargs.get("slug"))
            if not (isinstance(item.get("recipe"), dict) and item["recipe"].get("prompt")):
                return f"{item.get('ref')}: no carried recipe body; only licensed recipe entries are refined."
            try:
                entry = self.refine_via_brainstem(item, timeout=int(kwargs.get("timeout") or 180))
            except (urllib.error.URLError, OSError, ValueError) as exc:
                return f"refine failed for {item.get('ref')}: {exc}"
            self.save_refinement(item, entry)
            return (f"refined {item.get('ref')} via {entry['model']} (digest {entry['content_digest']})\n"
                    f"description: {entry['description']}\n"
                    f"when_to_use: {entry['when_to_use']}\n"
                    f"inputs: {', '.join(i['name'] for i in entry['inputs']) or 'none'}\n"
                    f"example: {entry['example_request']}")

        if op == "refine_all":
            limit = int(kwargs.get("limit") or 25)
            # workers: pass offset=i stride=n to N processes and they partition the
            # list without coordination; the cache write is locked, so nothing is lost.
            offset, stride = int(kwargs.get("offset") or 0), max(1, int(kwargs.get("stride") or 1))
            done, failed, skipped = [], [], 0
            candidates = [it for it in self.load_items()
                          if isinstance(it.get("recipe"), dict) and it["recipe"].get("prompt")]
            for item in candidates[offset::stride]:
                if len(done) + len(failed) >= limit:
                    break
                if self.cached_refinement(item):
                    skipped += 1
                    continue
                try:
                    self.save_refinement(item, self.refine_via_brainstem(item, timeout=int(kwargs.get("timeout") or 180)))
                    done.append(str(item.get("ref")))
                except (urllib.error.URLError, OSError, ValueError) as exc:
                    failed.append(f"{item.get('ref')}: {exc}")
            return (f"refine_all: {len(done)} refined, {len(failed)} failed, {skipped} already fresh\n"
                    + "\n".join(f"  + {r}" for r in done) + ("\n" if done else "")
                    + "\n".join(f"  ! {f}" for f in failed))

        if op == "census":
            state = {}
            log = self.tick(state)
            return (f"Analyzed {state.get('items_analyzed', 0)} aggregated entries\n"
                    + "\n".join(f"  {line}" for line in log))

        if op == "get_state":
            state = self.load_json(self.STATE_FILE)
            if not state:
                return ("No toaster state yet. Refinements are optional; the "
                        "engine falls back to its rules, which is the default.")
            refs = state.get("refinements") or {}
            return (f"Toaster state: {len(refs)} cached refinement(s), "
                    f"updated {state.get('updated_at', 'unknown')}")

        return (f"Unknown operation {op!r}. Valid operations: "
                "describe, list_rules, analyze, toast, refine, refine_all, census, get_state")


# ── module-level helpers, used by scripts/generate_aggregated_agents.py ─────

_ENGINE = None


def _engine():
    global _ENGINE
    if _ENGINE is None:
        _ENGINE = SkillToasterEngine()
    return _ENGINE


def analyze_skill(item):
    """Infer the capability shape of an aggregated entry."""
    return SkillToasterEngine.analyze(item)


def toast_skill(item):
    """Generate the full agent spec for an aggregated entry."""
    return SkillToasterEngine.toast(item)


DEMO_ITEM = {
    "name": "Agent Evaluation Designer",
    "slug": "agent-evaluation-designer",
    "description": "Design a rigorous, platform-aware evaluation for an AI agent.",
    "kind": "skill",
    "tags": ["evaluation", "testing", "quality_assurance", "decision_making"],
}


if __name__ == "__main__":
    engine = SkillToasterEngine()
    argv = sys.argv[1:]
    op = argv[0] if argv else "describe"
    slug = argv[1] if len(argv) > 1 else None
    if op == "refine_all":
        # refine_all [limit] [offset] [stride]
        print(engine.perform(operation=op, limit=int(slug or 25),
                             offset=int(argv[2]) if len(argv) > 2 else 0,
                             stride=int(argv[3]) if len(argv) > 3 else 1))
    else:
        print(engine.perform(operation=op, slug=slug))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
