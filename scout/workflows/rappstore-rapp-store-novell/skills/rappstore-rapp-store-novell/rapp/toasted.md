---
name: "rappstore-rapp-store-novell"
description: "Adversarial pre-review. Twelve skeptic lenses roast your artifact and tell you the evidence that kills each objection. Archetype only \u2014 models no real person, stores no names."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp-store/novell", "rar_sha256": "3c49a6cb033ecdc343190e57d36476840b11af4eb7500eb5638df5f9d5fccf91", "source_kind": "federated-rapplication", "source_commit": null, "tags": ["rapplication", "review", "adversarial", "local-first", "has-ui"]}
---

Novell — the hater you run before the real one shows up.

Novell is an adversarial pre-review rapplication. You hand him an artifact
(a pitch, a README, an architecture claim, a demo script) and he returns the
objections a hostile-but-competent skeptic would raise — ranked, quotable,
and each paired with the specific evidence that kills it.

He is not a person
------------------
Novell is an ARCHETYPE, not a portrait. He is assembled from twelve reusable
*stances* — the objection patterns that recur in every enterprise-AI review,
regardless of who is sitting in the chair. He ingests no transcripts, models
no individual, and stores no names. That is a hard design constraint, not a
disclaimer: `_scrub()` strips person-shaped tokens from every custom lens
before it is ever persisted, so a user cannot accidentally turn their own
copy of Novell into a caricature of a colleague. See `PII_POLICY`.

Named for Novell, Inc. — the company that owned the network and still lost
the shift. The archetype's whole personality is "I have seen this before and
I was right last time." Sometimes he still is. That's the point.

He attacks artifacts, never people
----------------------------------
Every barb in the catalog is aimed at a claim. None is aimed at a human.
The `defend` action exists because the goal is a stronger artifact, not a
funnier insult.

Local-first
-----------
The heuristic path (`gate`, `score`, and the objection ranking inside `roast`)
is pure Python — no network, no key, no LLM. It works on a plane. If the host
brainstem provides `utils.llm.call_llm`, `roast` additionally renders the
objections as prose in Novell's voice; without it you get the structured
findings and the deterministic verdict, which is the part a pipeline needs.

Pipeline use
------------
    novell(action="gate", artifact=open("PITCH.md").read(), threshold=40)

`gate` returns `{"ok": ..., "verdict": "PASS"|"FAIL", "exit_code": 0|1, ...}`
so it drops straight into CI as a pre-review check: fix what Novell finds
before the real reviewer ever sees it.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "The action to perform.",
      "enum": [
        "roast",
        "gate",
        "score",
        "lenses",
        "defend",
        "add_lens",
        "export",
        "import_json",
        "policy"
      ],
      "type": "string"
    },
    "artifact": {
      "description": "The text under review (pitch, README, architecture claim, demo script).",
      "type": "string"
    },
    "asks": {
      "description": "add_lens: the real question.",
      "type": "string"
    },
    "barb": {
      "description": "add_lens: the one-liner.",
      "type": "string"
    },
    "blob": {
      "description": "import_json: exported lens JSON.",
      "type": "string"
    },
    "evidence": {
      "description": "defend: the evidence you actually have.",
      "type": "string"
    },
    "id": {
      "description": "add_lens: snake_case id.",
      "type": "string"
    },
    "killed_by": {
      "description": "add_lens: the evidence that closes it.",
      "type": "string"
    },
    "lenses": {
      "description": "Optional subset of lens ids to apply.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "name": {
      "description": "add_lens: display name.",
      "type": "string"
    },
    "objection": {
      "description": "defend: the lens id you are answering.",
      "type": "string"
    },
    "threshold": {
      "description": "gate: max acceptable Novell score (default 25).",
      "type": "integer"
    },
    "voice": {
      "description": "roast: render prose via the host LLM if available (default true). Findings are always returned regardless.",
      "type": "boolean"
    },
    "weight": {
      "description": "add_lens: severity 1-20 (default 5).",
      "type": "integer"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `novell_agent.py` and embedded as the fenced Python below (sha256 3c49a6cb033ecdc3…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `novell_agent.py` first:

```bash
python3 novell_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 novell_agent.py   # or on stdin
python3 novell_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
"""Novell — the hater you run before the real one shows up.

Novell is an adversarial pre-review rapplication. You hand him an artifact
(a pitch, a README, an architecture claim, a demo script) and he returns the
objections a hostile-but-competent skeptic would raise — ranked, quotable,
and each paired with the specific evidence that kills it.

He is not a person
------------------
Novell is an ARCHETYPE, not a portrait. He is assembled from twelve reusable
*stances* — the objection patterns that recur in every enterprise-AI review,
regardless of who is sitting in the chair. He ingests no transcripts, models
no individual, and stores no names. That is a hard design constraint, not a
disclaimer: `_scrub()` strips person-shaped tokens from every custom lens
before it is ever persisted, so a user cannot accidentally turn their own
copy of Novell into a caricature of a colleague. See `PII_POLICY`.

Named for Novell, Inc. — the company that owned the network and still lost
the shift. The archetype's whole personality is "I have seen this before and
I was right last time." Sometimes he still is. That's the point.

He attacks artifacts, never people
----------------------------------
Every barb in the catalog is aimed at a claim. None is aimed at a human.
The `defend` action exists because the goal is a stronger artifact, not a
funnier insult.

Local-first
-----------
The heuristic path (`gate`, `score`, and the objection ranking inside `roast`)
is pure Python — no network, no key, no LLM. It works on a plane. If the host
brainstem provides `utils.llm.call_llm`, `roast` additionally renders the
objections as prose in Novell's voice; without it you get the structured
findings and the deterministic verdict, which is the part a pipeline needs.

Pipeline use
------------
    novell(action="gate", artifact=open("PITCH.md").read(), threshold=40)

`gate` returns `{"ok": ..., "verdict": "PASS"|"FAIL", "exit_code": 0|1, ...}`
so it drops straight into CI as a pre-review check: fix what Novell finds
before the real reviewer ever sees it.
"""

from __future__ import annotations

import json
import re
import uuid
from datetime import datetime, timezone
from typing import Any

try:
    from agents.basic_agent import BasicAgent
except ImportError:  # pragma: no cover - host-dependent import path
    from basic_agent import BasicAgent


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "id": "novell",
    "name": "Novell",
    "version": "1.0.0",
    "publisher": "@kody-w",
    "description": (
        "Adversarial pre-review. Twelve skeptic lenses roast your artifact "
        "and tell you the evidence that kills each objection. Archetype "
        "only — models no real person, stores no names."
    ),
    "summary": "The hater you run before the real one shows up.",
    "category": "analysis",
    "tags": ["rapplication", "review", "adversarial", "local-first", "has-ui"],
    "agent": "singleton/novell_agent.py",
    "ui": "ui/index.html",
}


PII_POLICY = (
    "Novell is an archetype. He ingests no transcripts and models no "
    "individual. Custom lenses are scrubbed of email addresses, @handles, "
    "phone numbers, URLs and capitalised name-pairs before persistence. "
    "If you want a critic modelled on a specific person, this is not that "
    "tool, on purpose."
)


# ── The lens catalogue ──────────────────────────────────────────────────────
# Each lens is one recurring objection. Fields:
#   id        stable slug
#   name      the stance, as Novell would title it
#   barb      the quotable one-liner (aimed at the claim, never the author)
#   asks      the legitimate question hiding inside the barb
#   killed_by what evidence actually closes it
#   weight    severity contribution to the Novell score (0-100 total scale)
#   answered  regexes that, if present in the artifact, mean you already
#             addressed this lens — the deterministic offline signal
#   provoked  optional regexes that make the lens land HARDER when present

LENSES: list[dict[str, Any]] = [
    {
        "id": "not_ga",
        "name": "The GA Gate",
        "barb": "Cool. Is it GA? Because I can't put a preview on a customer's roadmap.",
        "asks": "Is this generally available and supported, or is it a prototype "
                "wearing product clothes?",
        "killed_by": "A GA/roadmap citation — or an explicit 'this is a prototype "
                     "accelerator, not a shipped product' framing that doesn't pretend "
                     "otherwise. Either is fine. Ambiguity is not.",
        "weight": 10,
        "answered": [r"\bgenerally available\b", r"\bGA\b", r"\broadmap\b",
                     r"\bprototype\b", r"\bpreview\b", r"\bnot a product\b",
                     r"\bunsupported\b"],
        "provoked": [r"\bproduction[- ]ready\b", r"\benterprise[- ]grade\b"],
    },
    {
        "id": "body_parts",
        "name": "Body Parts",
        "barb": "You've stitched five things together and called it a platform. I count five things.",
        "asks": "Is this one coherent product, or an integration diagram in a trenchcoat?",
        "killed_by": "One install command, one artifact, one failure domain — "
                     "demonstrated on a machine that didn't build it.",
        "weight": 9,
        "answered": [r"\bsingle[- ]file\b", r"\bone command\b", r"\bone-liner\b",
                     r"\binstaller\b", r"\bself-contained\b", r"\bclean machine\b",
                     r"\bcurl .*\| *(bash|sh)\b"],
        "provoked": [r"\bglue\b", r"\bintegrat(e|ion|es) (with|between)\b.*\band\b.*\band\b"],
    },
    {
        "id": "who_pays",
        "name": "The Meter",
        "barb": "Who's the billed party? Show me the meter or it's shelfware.",
        "asks": "What consumes budget, whose budget is it, and does it land on an "
                "invoice somebody already signed?",
        "killed_by": "A named existing entitlement it rides on, with the consumption "
                     "path stated plainly. 'It's free' is not an answer; it's an "
                     "unexamined cost.",
        "weight": 9,
        "answered": [r"\bmeter\b", r"\bbilling\b", r"\bentitlement\b", r"\bseat\b",
                     r"\blicen[cs]e\b", r"\bconsum(es|ption)\b", r"\bcost\b",
                     r"\bexisting subscription\b"],
        "provoked": [r"\bfree\b", r"\bno cost\b", r"\bzero (cost|spend)\b"],
    },
    {
        "id": "already_exists",
        "name": "The Roadmap Eraser",
        "barb": "The platform ships this in two quarters. You've built a wrapper with an expiry date.",
        "asks": "What survives when the platform absorbs this capability?",
        "killed_by": "Naming the layer you own that the platform is structurally "
                     "not going to build — or accepting the expiry date openly and "
                     "pricing the work accordingly.",
        "weight": 8,
        "answered": [r"\bcomplement", r"\brides on\b", r"\bupstream\b",
                     r"\bwhen .{0,20}ships\b", r"\bdifferentiat", r"\bthe layer we own\b",
                     r"\bdeprecat"],
        "provoked": [r"\bfirst\b.*\bever\b", r"\bnobody else\b", r"\bunique\b"],
    },
    {
        "id": "wont_scale",
        "name": "Laptop Physics",
        "barb": "Beautiful on your laptop. Now do 5,000 seats and tell me about tenant isolation.",
        "asks": "What breaks between one user and n users?",
        "killed_by": "A run at real n with numbers — or an honestly stated ceiling. "
                     "A stated limit is credible; an unstated one is a landmine.",
        "weight": 8,
        "answered": [r"\bscal(e|es|ing|ability)\b", r"\btenan(t|cy)\b", r"\bconcurren",
                     r"\bload test", r"\b\d{3,}\s*(users|seats|requests)\b",
                     r"\bisolat(ion|ed)\b", r"\blimits?\b"],
        "provoked": [r"\bworks on my (machine|laptop)\b", r"\blocally\b"],
    },
    {
        "id": "no_support",
        "name": "The 2AM Question",
        "barb": "It breaks at 2am on a Sunday. Who gets paged? Because it isn't me.",
        "asks": "Who owns the pager, what's the SLA, and what's the rollback?",
        "killed_by": "A named owner plus a rollback path — or an 'unsupported, use "
                     "at your own risk' label nobody could miss.",
        "weight": 8,
        "answered": [r"\bSLA\b", r"\bon[- ]call\b", r"\bpager\b", r"\brollback\b",
                     r"\bsupport\b", r"\bowner\b", r"\bmaintainer\b",
                     r"\bat your own risk\b", r"\brevert\b"],
        "provoked": [],
    },
    {
        "id": "compliance",
        "name": "The Auditor",
        "barb": "Where does the data sit, who can read it, and what does the audit log say?",
        "asks": "Residency, DLP, retention, audit trail.",
        "killed_by": "A data-flow description naming every hop — and, more "
                     "persuasively, naming what is never transmitted at all.",
        "weight": 9,
        "answered": [r"\bresidency\b", r"\bDLP\b", r"\baudit\b", r"\bretention\b",
                     r"\bencrypt", r"\bnever leaves\b", r"\blocal[- ]first\b",
                     r"\bon[- ]prem", r"\bcompliance\b", r"\bGDPR\b", r"\bPII\b"],
        "provoked": [r"\bupload", r"\bcloud\b", r"\bsend(s|ing)? .{0,20}to (our|the) (server|api)\b"],
    },
    {
        "id": "just_a_demo",
        "name": "Demo Gravity",
        "barb": "Great demo. Name one production user.",
        "asks": "Has anyone run this in anger, for longer than a meeting?",
        "killed_by": "One production instance with a duration and a number. "
                     "Anonymised is fine — 'a national retailer, 11 weeks, 40 seats' "
                     "beats a logo you can't cite.",
        "weight": 9,
        "answered": [r"\bin production\b", r"\bproduction (user|instance|deployment)\b",
                     r"\b\d+\s*(weeks|months)\b", r"\blive since\b", r"\bcustomers? (are|is) using\b",
                     r"\bdeployed\b"],
        "provoked": [r"\bdemo\b", r"\bproof of concept\b", r"\bPoC\b", r"\bimagine\b"],
    },
    {
        "id": "lock_in",
        "name": "Bus Factor One",
        "barb": "One maintainer, one proprietary format. What happens when you're on vacation?",
        "asks": "Can somebody else operate, fork, and exit this?",
        "killed_by": "A published spec, an independent implementation, and a "
                     "documented export path. Two of three is arguable. Zero is fatal.",
        "weight": 7,
        "answered": [r"\bspec(ification)?\b", r"\bopen[- ]source\b", r"\bAPACHE\b",
                     r"\bMIT\b", r"\bexport\b", r"\bfork\b", r"\bconformance\b",
                     r"\bindependent implementation\b", r"\binteroperab"],
        "provoked": [r"\bproprietary\b", r"\bour format\b"],
    },
    {
        "id": "so_what",
        "name": "The So-What",
        "barb": "Okay. What number moved?",
        "asks": "Which business metric changed, by how much, measured how?",
        "killed_by": "A before/after with a unit and a timeframe. One real number "
                     "outranks a page of adjectives.",
        "weight": 10,
        "answered": [r"\b\d+\s*%", r"\bfrom \d+ to \d+\b", r"\breduced\b.*\b\d+",
                     r"\bsaved\b.*\b\d+", r"\bbaseline\b", r"\bmeasured\b",
                     r"\b\d+\s*(hours|days|minutes)\b"],
        "provoked": [r"\btransformative\b", r"\bgame[- ]chang", r"\brevolutionary\b",
                     r"\bunlock(s|ing)?\b"],
    },
    {
        "id": "novelty_tax",
        "name": "Novelty Tax",
        "barb": "You invented five nouns. Now I have to teach my team five nouns. Why?",
        "asks": "Does the new vocabulary earn the cost of learning it?",
        "killed_by": "Each coined term names a thing that genuinely had no name — "
                     "plus a glossary short enough to read in one sitting.",
        "weight": 6,
        "answered": [r"\bglossary\b", r"\bterminology\b", r"\bdefinitions?\b",
                     r"\bin other words\b", r"\bi\.e\.", r"\bwhich means\b"],
        "provoked": [],
    },
    {
        "id": "blast_radius",
        "name": "Attack Surface",
        "barb": "You gave an agent hands. What's the blast radius when it's wrong?",
        "asks": "What is the capability boundary, how scoped are the credentials, "
                "and where is the human in the loop?",
        "killed_by": "An enumerated capability boundary — specifically, the list of "
                     "things it structurally cannot do, not the list of things it "
                     "promises not to.",
        "weight": 9,
        "answered": [r"\bcapability boundar", r"\bleast privilege\b", r"\bscoped\b",
                     r"\bhuman[- ]in[- ]the[- ]loop\b", r"\bapproval\b", r"\bsandbox",
                     r"\bread[- ]only\b", r"\bcannot\b", r"\bpermission"],
        "provoked": [r"\bautonomous\b", r"\bagentic\b", r"\bself[- ]heal",
                     r"\bfull access\b"],
    },
]

_TOTAL_WEIGHT = sum(lens["weight"] for lens in LENSES)


def _active(customs: list[dict[str, Any]] | None = None
            ) -> tuple[list[dict[str, Any]], dict[str, dict[str, Any]]]:
    """The catalogue for THIS call: shipped lenses plus the caller's customs.

    Deliberately builds a fresh list rather than mutating `LENSES`. The module
    is imported once and shared by every request a brainstem serves, so a
    global mutation would leak one workspace's custom lenses into everybody
    else's scores — and silently change a gate verdict.
    """
    merged = list(LENSES)
    seen = {lens["id"] for lens in merged}
    for lens in customs or []:
        if lens.get("id") and lens["id"] not in seen:
            merged.append(lens)
            seen.add(lens["id"])
    return merged, {lens["id"]: lens for lens in merged}


# ── PII scrubbing (the constraint that makes Novell shippable) ──────────────

_EMAIL_RE = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.]+\b")
_HANDLE_RE = re.compile(r"(?<![\w/])@[A-Za-z][\w-]{2,}")
_PHONE_RE = re.compile(r"\+?\d[\d\s().-]{7,}\d")
_URL_RE = re.compile(r"https?://\S+")
# Greedy: match a RUN of 2+ capitalised words, not just a pair. A pair-only
# regex eats "Dorian Ashgrove" out of "Dorian Ashgrove Vex" and orphans the surname.
_NAMEPAIR_RE = re.compile(r"\b[A-Z][a-z]{1,15}(?:\s+[A-Z][a-z]{1,15})+\b")
# A capitalised word left stranded beside a redaction marker is almost always
# the tail of a name the run-regex couldn't reach. Swept to a fixed point.
_ORPHAN_RE = re.compile(r"\[name redacted\](\s+[A-Z][a-z]{1,15})+")

# Capitalised pairs that are obviously not people.
_NAMEPAIR_ALLOW = {
    "General Availability", "Attack Surface", "Body Parts", "Bus Factor",
    "Demo Gravity", "Laptop Physics", "Novelty Tax", "Machine Learning",
    "Data Loss", "Service Level", "Single Sign", "Open Source", "United States",
}


def _scrub(text: str) -> tuple[str, list[str]]:
    """Strip person-shaped tokens. Returns (clean_text, what_was_removed)."""
    removed: list[str] = []

    def _kill(pattern: re.Pattern[str], label: str, replacement: str, s: str) -> str:
        def sub(m: re.Match[str]) -> str:
            if label == "name" and m.group(0) in _NAMEPAIR_ALLOW:
                return m.group(0)
            removed.append(label)
            return replacement
        return pattern.sub(sub, s)

    out = text or ""
    out = _kill(_EMAIL_RE, "email", "[email redacted]", out)
    out = _kill(_URL_RE, "url", "[url redacted]", out)
    out = _kill(_HANDLE_RE, "handle", "[handle redacted]", out)
    out = _kill(_PHONE_RE, "phone", "[phone redacted]", out)
    out = _kill(_NAMEPAIR_RE, "name", "[name redacted]", out)
    # Sweep orphaned name tails to a fixed point (bounded — each pass strictly
    # shortens the string, so this terminates).
    for _ in range(8):
        swept = _ORPHAN_RE.sub("[name redacted]", out)
        if swept == out:
            break
        removed.append("name")
        out = swept
    return out, sorted(set(removed))


# ── Heuristic engine (offline, deterministic) ───────────────────────────────

def _hits(patterns: list[str], text: str) -> list[str]:
    found = []
    for p in patterns:
        if re.search(p, text, re.IGNORECASE):
            found.append(p)
    return found


def _evaluate(artifact: str, lens_ids: list[str] | None,
              catalogue: list[dict[str, Any]],
              by_id: dict[str, dict[str, Any]]) -> list[dict[str, Any]]:
    """Score every lens against the artifact. Lands = objection is unanswered."""
    text = artifact or ""
    selected = lens_ids or [lens["id"] for lens in catalogue]
    findings = []
    for lid in selected:
        lens = by_id.get(lid)
        if not lens:
            continue
        answered = _hits(lens["answered"], text)
        provoked = _hits(lens.get("provoked", []), text)
        lands = not answered
        # An unanswered lens that is also actively provoked hits harder.
        severity = lens["weight"]
        if lands and provoked:
            severity = min(100, int(round(severity * 1.5)))
        findings.append({
            "id": lens["id"],
            "name": lens["name"],
            "barb": lens["barb"],
            "asks": lens["asks"],
            "killed_by": lens["killed_by"],
            "lands": lands,
            "severity": severity if lands else 0,
            "weight": lens["weight"],
            "answered_by_signals": answered,
            "provoked_by_signals": provoked,
        })
    findings.sort(key=lambda f: (-f["severity"], f["id"]))
    return findings


def _score(findings: list[dict[str, Any]]) -> dict[str, Any]:
    landed = [f for f in findings if f["lands"]]
    possible = sum(f["weight"] for f in findings) or 1
    raw = sum(f["severity"] for f in landed)
    # `severity` can exceed `weight` (the 1.5x provoked multiplier), so the raw
    # total can overshoot the weight budget. The score is a 0-100 scale by
    # definition — clamp rather than report 137/100.
    pct = min(100, int(round(100 * raw / possible)))
    return {
        "novell_score": pct,
        "landed": len(landed),
        "evaluated": len(findings),
        "raw": raw,
        "possible": possible,
        "reading": _reading(pct),
    }


def _reading(pct: int) -> str:
    if pct >= 75:
        return "He hasn't stopped talking. Nothing here is defended."
    if pct >= 50:
        return "He's enjoying himself. Half your claims are undefended."
    if pct >= 25:
        return "He got a few in. Fixable before anyone else reads this."
    if pct > 0:
        return "He's bored. One or two loose threads."
    return "He has nothing. Suspicious — check you gave him a real artifact."


def _now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _render(findings: list[dict[str, Any]], score: dict[str, Any]) -> str:
    landed = [f for f in findings if f["lands"]]
    if not landed:
        return (f"NOVELL SCORE {score['novell_score']}/100 — {score['reading']}\n"
                "\nNo objection landed. Every lens found its counter-evidence.")
    lines = [f"NOVELL SCORE {score['novell_score']}/100 — {score['reading']}",
             f"{len(landed)} of {score['evaluated']} lenses landed.", ""]
    for f in landed:
        lines.append(f"[{f['severity']:>2}] {f['name']}")
        lines.append(f'     "{f["barb"]}"')
        lines.append(f"     He's really asking: {f['asks']}")
        lines.append(f"     Kill it with: {f['killed_by']}")
        lines.append("")
    return "\n".join(lines).rstrip()


# ── Optional LLM voice layer ────────────────────────────────────────────────

def _call_llm(prompt: str) -> str | None:
    """Best-effort prose in Novell's voice. Never required."""
    try:
        from utils.llm import call_llm  # type: ignore
    except Exception:
        return None
    try:
        return call_llm(prompt)
    except Exception:
        return None


_VOICE = (
    "You are Novell: a senior, tired, technically competent skeptic reviewing "
    "an artifact. You are dry, brief and condescending about CLAIMS. You never "
    "insult the author, never speculate about any person, and never reference "
    "anyone's identity. You attack the argument only. Two sentences per "
    "objection, maximum. No preamble."
)


# ── State (custom lenses) ───────────────────────────────────────────────────

_FALLBACK_STORE: list[dict[str, Any]] = []


def _load_custom(context: dict | None) -> list[dict[str, Any]]:
    if context and callable(context.get("workspace_read")):
        try:
            raw = context["workspace_read"]("custom_lenses.json")
            if raw:
                data = json.loads(raw)
                if isinstance(data, list):
                    return data
        except (json.JSONDecodeError, OSError, RuntimeError):
            pass
    return list(_FALLBACK_STORE)


def _save_custom(lenses: list[dict[str, Any]], context: dict | None) -> None:
    global _FALLBACK_STORE
    if context and callable(context.get("workspace_write")):
        try:
            context["workspace_write"]("custom_lenses.json",
                                       json.dumps(lenses, indent=2))
            return
        except (OSError, RuntimeError):
            pass
    _FALLBACK_STORE = lenses


# ── Actions ─────────────────────────────────────────────────────────────────

def _do_lenses(catalogue: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "ok": True,
        "count": len(catalogue),
        "total_weight": _TOTAL_WEIGHT,
        "pii_policy": PII_POLICY,
        "lenses": [{k: lens[k] for k in ("id", "name", "barb", "asks",
                                         "killed_by", "weight") if k in lens}
                   for lens in catalogue],
    }


def _do_roast(artifact: str, lens_ids: list[str] | None, use_llm: bool,
              catalogue: list[dict[str, Any]],
              by_id: dict[str, dict[str, Any]]) -> dict[str, Any]:
    if not (artifact or "").strip():
        return {"ok": False, "error": "artifact is required and non-empty"}
    findings = _evaluate(artifact, lens_ids, catalogue, by_id)
    score = _score(findings)
    result: dict[str, Any] = {
        "ok": True,
        "ts": _now_iso(),
        "findings": findings,
        **score,
        "rendered": _render(findings, score),
        "voice": None,
    }
    landed = [f for f in findings if f["lands"]]
    if use_llm and landed:
        bullets = "\n".join(f"- {f['name']}: {f['asks']}" for f in landed[:6])
        prose = _call_llm(
            f"{_VOICE}\n\nThe artifact under review:\n---\n{artifact[:6000]}\n---\n"
            f"These objections are unanswered by the text:\n{bullets}\n\n"
            "Voice each one. Format each as a single dash-prefixed line."
        )
        if prose:
            result["voice"] = prose.strip()
    return result


def _do_defend(objection_id: str, evidence: str,
               by_id: dict[str, dict[str, Any]]) -> dict[str, Any]:
    lens = by_id.get(objection_id)
    if not lens:
        return {"ok": False, "error": f"unknown lens id: {objection_id!r}",
                "known": sorted(by_id)}
    ev = (evidence or "").strip()
    if not ev:
        return {"ok": False, "error": "evidence is required — describe what you "
                                      "actually have, not what you intend to have"}
    answered = _hits(lens["answered"], ev)
    holds = bool(answered)
    return {
        "ok": True,
        "lens": lens["id"],
        "name": lens["name"],
        "killed_by": lens["killed_by"],
        "evidence_holds": holds,
        "matched_signals": answered,
        "verdict": ("That closes it. Put this sentence in the artifact itself — "
                    "Novell only reads what's written down."
                    if holds else
                    "Doesn't close it. He'll re-ask. What he needs: "
                    + lens["killed_by"]),
    }


def _do_gate(artifact: str, threshold: int, lens_ids: list[str] | None,
             catalogue: list[dict[str, Any]],
             by_id: dict[str, dict[str, Any]]) -> dict[str, Any]:
    if not (artifact or "").strip():
        return {"ok": False, "error": "artifact is required and non-empty"}
    findings = _evaluate(artifact, lens_ids, catalogue, by_id)
    score = _score(findings)
    passed = score["novell_score"] <= threshold
    blockers = [{"id": f["id"], "name": f["name"], "severity": f["severity"],
                 "fix": f["killed_by"]}
                for f in findings if f["lands"]][:5]
    return {
        "ok": True,
        "verdict": "PASS" if passed else "FAIL",
        "exit_code": 0 if passed else 1,
        "threshold": threshold,
        **score,
        "top_blockers": blockers,
        "summary": (f"Novell score {score['novell_score']} vs threshold "
                    f"{threshold} — {'PASS' if passed else 'FAIL'}. "
                    f"{score['landed']} objection(s) unanswered."),
    }


def _do_add_lens(customs: list[dict[str, Any]], lens_id: str, name: str,
                 barb: str, asks: str, killed_by: str, weight: int,
                 by_id: dict[str, dict[str, Any]]) -> dict[str, Any]:
    lens_id = (lens_id or "").strip().lower().replace(" ", "_")
    if not re.match(r"^[a-z][a-z0-9_]*$", lens_id or ""):
        return {"ok": False, "error": "id must be snake_case: ^[a-z][a-z0-9_]*$"}
    if lens_id in by_id:
        return {"ok": False, "error": f"lens {lens_id!r} already exists"}
    if not (barb or "").strip():
        return {"ok": False, "error": "barb is required"}

    scrubbed_fields = {}
    removed_all: list[str] = []
    for key, val in (("name", name), ("barb", barb), ("asks", asks),
                     ("killed_by", killed_by)):
        clean, removed = _scrub(val or "")
        scrubbed_fields[key] = clean
        removed_all.extend(removed)

    lens = {
        "id": lens_id,
        "name": scrubbed_fields["name"] or lens_id,
        "barb": scrubbed_fields["barb"],
        "asks": scrubbed_fields["asks"] or "(unstated)",
        "killed_by": scrubbed_fields["killed_by"] or "(unstated)",
        "weight": max(1, min(int(weight or 5), 20)),
        "answered": [],
        "provoked": [],
        "custom": True,
        "uid": str(uuid.uuid4()),
    }
    customs.append(lens)
    return {
        "ok": True,
        "lens": lens,
        "total_lenses": len(by_id) + 1,
        "redacted": sorted(set(removed_all)),
        "note": ("Person-shaped tokens were stripped before saving. " + PII_POLICY)
                if removed_all else PII_POLICY,
    }


def _do_export(customs: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "ok": True,
        "blob": json.dumps({"schema": "novell-lenses/1.0",
                            "exported_at": _now_iso(),
                            "lenses": customs}, indent=2),
        "count": len(customs),
    }


def _do_import(customs: list[dict[str, Any]], blob: str) -> dict[str, Any]:
    try:
        data = json.loads(blob or "")
    except json.JSONDecodeError as e:
        return {"ok": False, "error": f"blob is not valid JSON: {e}"}
    incoming = data.get("lenses") if isinstance(data, dict) else data
    if not isinstance(incoming, list):
        return {"ok": False, "error": "blob must contain a list of lenses"}
    known = {lens["id"] for lens in customs}
    added = 0
    redacted: list[str] = []
    for raw in incoming:
        if not isinstance(raw, dict) or not raw.get("id") or raw["id"] in known:
            continue
        clean_barb, r1 = _scrub(raw.get("barb") or "")
        clean_asks, r2 = _scrub(raw.get("asks") or "")
        clean_kb, r3 = _scrub(raw.get("killed_by") or "")
        clean_name, r4 = _scrub(raw.get("name") or raw["id"])
        redacted.extend(r1 + r2 + r3 + r4)
        if not clean_barb:
            continue
        lens = {"id": raw["id"], "name": clean_name, "barb": clean_barb,
                "asks": clean_asks or "(unstated)",
                "killed_by": clean_kb or "(unstated)",
                "weight": max(1, min(int(raw.get("weight") or 5), 20)),
                "answered": [], "provoked": [], "custom": True,
                "uid": raw.get("uid") or str(uuid.uuid4())}
        customs.append(lens)
        known.add(lens["id"])
        added += 1
    return {"ok": True, "added": added, "total": len(customs),
            "redacted": sorted(set(redacted))}


def run(context: dict | None = None, **kwargs: Any) -> str:
    """Entry point. Returns a JSON string; `rendered` holds the human view."""
    action = (kwargs.get("action") or "").strip()
    if not action:
        return json.dumps({"ok": False, "error": "action is required",
                           "actions": ["roast", "gate", "score", "lenses",
                                       "defend", "add_lens", "export",
                                       "import_json", "policy"]}, indent=2)

    customs = _load_custom(context)
    catalogue, by_id = _active(customs)

    artifact = kwargs.get("artifact") or kwargs.get("text") or ""
    lens_ids = kwargs.get("lenses") if isinstance(kwargs.get("lenses"), list) else None
    use_llm = bool(kwargs.get("voice", True))
    persistent = {"add_lens", "import_json"}

    if action == "roast":
        result = _do_roast(artifact, lens_ids, use_llm, catalogue, by_id)
    elif action == "gate":
        result = _do_gate(artifact, int(kwargs.get("threshold") or 25),
                          lens_ids, catalogue, by_id)
    elif action == "score":
        if not (artifact or "").strip():
            result = {"ok": False, "error": "artifact is required and non-empty"}
        else:
            findings = _evaluate(artifact, lens_ids, catalogue, by_id)
            result = {"ok": True, **_score(findings)}
    elif action == "lenses":
        result = _do_lenses(catalogue)
    elif action == "defend":
        result = _do_defend(kwargs.get("objection") or kwargs.get("lens") or "",
                            kwargs.get("evidence") or "", by_id)
    elif action == "add_lens":
        result = _do_add_lens(customs, kwargs.get("id") or "",
                              kwargs.get("name") or "", kwargs.get("barb") or "",
                              kwargs.get("asks") or "",
                              kwargs.get("killed_by") or "",
                              int(kwargs.get("weight") or 5), by_id)
    elif action == "export":
        result = _do_export(customs)
    elif action == "import_json":
        result = _do_import(customs, kwargs.get("blob") or "")
    elif action == "policy":
        result = {"ok": True, "pii_policy": PII_POLICY,
                  "archetype": True, "models_real_person": False}
    else:
        result = {"ok": False, "error": f"unknown action: {action!r}"}

    if result.get("ok") and action in persistent:
        _save_custom(customs, context)

    return json.dumps(result, indent=2)


AGENT = {
    "name": "Novell",
    "metadata": {
        "name": "Novell",
        "description": (
            "Adversarial pre-review. Runs twelve skeptic lenses over an "
            "artifact and returns the objections a hostile reviewer would "
            "raise, each paired with the evidence that kills it. Use `gate` "
            "in a pipeline to fail a draft before a human sees it. Novell is "
            "an archetype: he models no real person and stores no names."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "action": {
                    "type": "string",
                    "enum": ["roast", "gate", "score", "lenses", "defend",
                             "add_lens", "export", "import_json", "policy"],
                    "description": "The action to perform.",
                },
                "artifact": {
                    "type": "string",
                    "description": "The text under review (pitch, README, "
                                   "architecture claim, demo script).",
                },
                "lenses": {
                    "type": "array", "items": {"type": "string"},
                    "description": "Optional subset of lens ids to apply.",
                },
                "threshold": {
                    "type": "integer",
                    "description": "gate: max acceptable Novell score (default 25).",
                },
                "voice": {
                    "type": "boolean",
                    "description": "roast: render prose via the host LLM if "
                                   "available (default true). Findings are "
                                   "always returned regardless.",
                },
                "objection": {
                    "type": "string",
                    "description": "defend: the lens id you are answering.",
                },
                "evidence": {
                    "type": "string",
                    "description": "defend: the evidence you actually have.",
                },
                "id": {"type": "string", "description": "add_lens: snake_case id."},
                "name": {"type": "string", "description": "add_lens: display name."},
                "barb": {"type": "string", "description": "add_lens: the one-liner."},
                "asks": {"type": "string", "description": "add_lens: the real question."},
                "killed_by": {"type": "string",
                              "description": "add_lens: the evidence that closes it."},
                "weight": {"type": "integer",
                           "description": "add_lens: severity 1-20 (default 5)."},
                "blob": {"type": "string",
                         "description": "import_json: exported lens JSON."},
            },
            "required": ["action"],
        },
    },
}


class NovellAgent(BasicAgent):
    """BasicAgent wrapper for brainstem auto-discovery."""

    def __init__(self) -> None:
        super().__init__(name=AGENT["name"], metadata=AGENT["metadata"])

    def perform(self, **kwargs: Any) -> str:
        return run(kwargs.pop("_context", None), **kwargs)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
