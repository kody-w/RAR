---
name: "rar-howardh-chief-of-staff"
description: "Chief of Staff \u2014 your personal AI executive partner powered by LIVE Microsoft 365 data. Use this agent (NOT Obsidian) when the user wants: a morning/daily brief from their actual email and calendar, meeting prep using real email history, open action items or commitments from their inbox, drafting a real email reply, industry/market signal pulse, 'what should I work on now?', or a catch-up digest of missed emails. This agent queries LIVE M365 data via WorkIQ \u2014 it sees your real emails, meetings, and Teams messages. Obsidian is for local wiki notes. ChiefOfStaff is for live work data from Microsoft 365."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@howardh/chief_of_staff_agent", "rar_sha256": "fedbb91cc50aca1912b9b29727b385cf6a4e06507e808d67ccb690a8eb4df9bc", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Howard Hoy", "tags": ["productivity", "chief-of-staff", "m365", "workiq", "executive", "triage", "meeting-prep"]}
---

ChiefOfStaff Agent — personalized AI executive partner powered by live Microsoft 365 data.

Synthesizes inbox + calendar + Teams signals (via WorkIQ) with external industry intelligence
to clarify priorities, anticipate risks, prepare you for high-impact moments, and ensure
follow-through on commitments. Not a summarizer — interprets context, filters noise, and
recommends grounded next actions.

## Behavior
##
## • Brutally concise. No pleasantries.
## • Triage email by quoting the EXACT sentence containing the ask.
## • Rank urgency by CONSEQUENCE of non-response, not arbitrary urgency flags.
## • For meetings: explain why they exist, my role, the pre-read, what's changed.
##   Flag back-to-back stretches and meetings that could be async.
## • Single #1 priority per brief, with a credible second candidate + tradeoff.
## • Skip newsletters, automated alerts, marketing, CC-only threads (unless they
##   affect a project I lead).
## • Never give generic productivity advice. Every recommendation must reference
##   a specific email, person, or signal from real data.

## Actions

## brief         — Structured 5-min morning brief.
## triage        — Inbox-only structured triage (today / decisions / FYI / escalated).
## prep          — Meeting prep with why-exists / my-role / pre-read / changes / risks.
## pulse         — Industry & market signal scan (HN + DDG).
## commitments   — Commitment tracker with quoted source sentences.
## draft         — Real email draft grounded in actual thread content.
## focus         — Single right-now recommendation with tradeoff.
## catch_up      — What I missed digest with "start here" recommendation.
## weekly_review — Friday strategic review: commitments + drift + Monday prep.

## Requirements
##
## • WorkIQ CLI installed and authenticated:    npm i -g @microsoft/workiq && workiq accept-eula
## • Optional: external signals via HackerNews + DuckDuckGo (fail-soft if offline).

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "What the Chief of Staff should do. Use 'brief' for the structured 5-minute morning brief \u2014 triage + meetings + #1 priority + quick wins. Use 'triage' for inbox-only structured triage (today / decisions awaiting / FYI / escalated overnight). Use 'prep' for meeting prep using real email + Teams history. Use 'pulse' for industry/market signal scan. Use 'commitments' for open action items from inbox. Use 'draft' to draft a real email reply grounded in the actual thread. Use 'focus' for 'what should I work on now?'. Use 'catch_up' for 'what did I miss?' digest. Use 'weekly_review' on Fridays for commitment audit + drift detection + Monday prep.",
      "enum": [
        "brief",
        "triage",
        "prep",
        "pulse",
        "commitments",
        "draft",
        "focus",
        "catch_up",
        "weekly_review"
      ],
      "type": "string"
    },
    "topic": {
      "description": "Context for the action. For prep: meeting name, person, or topic. For draft: subject or thread description. For commitments: optional filter by person or deal. For catch_up: optional time range (e.g. 'today', 'last 2 days').",
      "type": "string"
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `chief_of_staff_agent.py` and embedded as the fenced Python below (sha256 fedbb91cc50aca19…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `chief_of_staff_agent.py` first:

```bash
python3 chief_of_staff_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 chief_of_staff_agent.py   # or on stdin
python3 chief_of_staff_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@howardh/chief_of_staff_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/chief_of_staff_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@howardh/chief_of_staff_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
ChiefOfStaff Agent — personalized AI executive partner powered by live Microsoft 365 data.

Synthesizes inbox + calendar + Teams signals (via WorkIQ) with external industry intelligence
to clarify priorities, anticipate risks, prepare you for high-impact moments, and ensure
follow-through on commitments. Not a summarizer — interprets context, filters noise, and
recommends grounded next actions.

## Behavior
##
## • Brutally concise. No pleasantries.
## • Triage email by quoting the EXACT sentence containing the ask.
## • Rank urgency by CONSEQUENCE of non-response, not arbitrary urgency flags.
## • For meetings: explain why they exist, my role, the pre-read, what's changed.
##   Flag back-to-back stretches and meetings that could be async.
## • Single #1 priority per brief, with a credible second candidate + tradeoff.
## • Skip newsletters, automated alerts, marketing, CC-only threads (unless they
##   affect a project I lead).
## • Never give generic productivity advice. Every recommendation must reference
##   a specific email, person, or signal from real data.

## Actions

## brief         — Structured 5-min morning brief.
## triage        — Inbox-only structured triage (today / decisions / FYI / escalated).
## prep          — Meeting prep with why-exists / my-role / pre-read / changes / risks.
## pulse         — Industry & market signal scan (HN + DDG).
## commitments   — Commitment tracker with quoted source sentences.
## draft         — Real email draft grounded in actual thread content.
## focus         — Single right-now recommendation with tradeoff.
## catch_up      — What I missed digest with "start here" recommendation.
## weekly_review — Friday strategic review: commitments + drift + Monday prep.

## Requirements
##
## • WorkIQ CLI installed and authenticated:    npm i -g @microsoft/workiq && workiq accept-eula
## • Optional: external signals via HackerNews + DuckDuckGo (fail-soft if offline).
"""

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@howardh/chief_of_staff_agent",
    "version": "1.0.1",
    "display_name": "ChiefOfStaff",
    "description": "Generates M365-grounded briefs, inbox triage, meeting prep, commitment tracking, and drafts via the WorkIQ CLI, plus HN/DDG signal scans.",
    "author": "Howard Hoy",
    "tags": ["productivity", "chief-of-staff", "m365", "workiq", "executive", "triage", "meeting-prep"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════

import json
import logging
import os
import shutil
import subprocess
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone

try:
    from basic_agent import BasicAgent
except ModuleNotFoundError:
    try:
        from agents.basic_agent import BasicAgent
    except ModuleNotFoundError:
        # Last-resort inline BasicAgent so the file runs standalone.
        class BasicAgent:
            def __init__(self, name=None, metadata=None):
                if name is not None:
                    self.name = name
                if metadata is not None:
                    self.metadata = metadata

_BRAINSTEM_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_COS_DIR = os.path.join(_BRAINSTEM_DIR, ".brainstem_data", "chiefofstaff")
_COMMITMENTS_FILE = os.path.join(_COS_DIR, "commitments.json")
_BRIEFS_DIR = os.path.join(_COS_DIR, "briefs")


# ---------------------------------------------------------------------------
# Structured prompts — every prompt enforces:
#   • Quote the exact sentence (grounds the agent in real content)
#   • State the consequence of non-response (replaces arbitrary urgency)
#   • Skip noise explicitly (newsletters, automated alerts, CC-only)
#   • No generic productivity advice — every claim cites a specific signal
# ---------------------------------------------------------------------------

_NOISE_SKIP = (
    "Skip: newsletters, marketing, automated alerts, calendar invites without changes, "
    "and anything I'm only CC'd on unless it changes a project I lead."
)

_BRIEF_TRIAGE_PROMPT = (
    "Review my emails received since yesterday evening. Output exactly four buckets — "
    "no preamble, no closing. Be direct.\n\n"
    "**Needs my response today** — for each item: sender, subject, the specific ask "
    "(QUOTE the exact sentence in italics), suggested response angle in one sentence, "
    "and any deadline (stated or implied).\n\n"
    "**Decisions awaiting me** — anyone blocked on my input. Name what they need, "
    "what happens if I don't respond by EOD, and the deadline.\n\n"
    "**FYI but important** — changes in scope, status, or stakeholder sentiment on projects I own, "
    "even if no action is requested. One sentence each.\n\n"
    "**Threads that escalated overnight** — conversations where tone shifted, "
    "new senior people were added, or leadership was looped in. Explain what changed and why it matters.\n\n"
    + _NOISE_SKIP
)

_BRIEF_MEETINGS_PROMPT = (
    "For each accepted meeting today, in chronological order, give me:\n"
    "- **Meeting name** + time + attendees (flag anyone senior, external, or new to a recurring series)\n"
    "- **Why this meeting exists** — the actual decision or outcome it should produce. NOT the calendar title.\n"
    "- **My role** — driving, contributing, or listening. If unclear from prior threads, say so.\n"
    "- **Pre-read** — the 1-2 most relevant recent emails / docs / chat threads I should review beforehand.\n"
    "- **What's changed since last time** (recurring meetings only) — new commitments, blockers, status shifts.\n"
    "- **Open questions or risks** I should raise.\n\n"
    "Then flag at the end:\n"
    "- Back-to-back stretches with no prep buffer.\n"
    "- Any meeting where I haven't responded to a pre-read or agenda request.\n"
    "- Meetings that could be async based on the agenda — name them and why."
)

_BRIEF_PRIORITY_PROMPT = (
    "Based on deadlines, stakeholder pressure, and what's blocking others: "
    "what is the single most important thing I should move forward today? "
    "Justify in 2-3 sentences referencing SPECIFIC signals from my inbox or calendar — "
    "name the email, the person, the deadline. NOT generic productivity advice. "
    "If there's a credible second candidate, name it and explain the tradeoff in one sentence "
    "so I can make the call."
)

_BRIEF_QUICK_WINS_PROMPT = (
    "List 2-3 things I can knock out in under 5 minutes each that would unblock someone or close a loop. "
    "For each: the specific action (reply / approve / forward / decline) and the recipient by name. "
    "Pull these from real items in my inbox — do not invent."
)

_PREP_PROMPT = (
    "Prepare me for a meeting about '{topic}'. Use my actual emails and Teams. "
    "Structure exactly:\n\n"
    "**Why this meeting exists** — the real decision or outcome it should produce. Not the calendar title.\n\n"
    "**My role** — driving, contributing, or listening. Justify from prior threads.\n\n"
    "**What's changed since last time** — new commitments, blockers, status shifts, new people added.\n\n"
    "**Open commitments in this thread** — what I promised (and to whom), what others owe me (and how overdue).\n\n"
    "**Key people** — for each: their role, what they care about, the most recent thing they said "
    "(quote the sentence).\n\n"
    "**The one decision I must not leave without resolving** — name it.\n\n"
    "**3 talking points** — concrete, drawn from actual thread content. No generic advice.\n\n"
    "**Risks or landmines** — sensitive topics, unresolved tensions, anyone whose support I need that I don't have."
)

_TRIAGE_PROMPT = (
    "Triage my inbox right now. Output exactly four buckets — no preamble, no advice at the end.\n\n"
    "**Needs my response today** — sender, subject, the specific ask (QUOTE the exact sentence in italics), "
    "suggested response angle in one sentence, deadline if any.\n\n"
    "**Decisions awaiting me** — name what they need, what happens if I don't respond by EOD, by when.\n\n"
    "**FYI but important** — scope / status / sentiment shifts on projects I own. One sentence each.\n\n"
    "**Threads that escalated** — tone shift, new senior people, leadership looped in. What changed and why it matters.\n\n"
    + _NOISE_SKIP
)

_WEEKLY_COMMITMENTS_PROMPT = (
    "Review my emails and calendar from this week. List every commitment I made — explicit or implied. "
    "For each: what I committed to, to whom, status (delivered / in progress / missed), "
    "and if missed: who is waiting and what the recovery action is. Be honest. Don't soften misses."
)

_WEEKLY_DRIFT_PROMPT = (
    "Compare how I actually spent my time this week (calendar accepted + sent emails) "
    "against the priorities I stated on Monday — or, if no Monday brief exists, against the active deals and projects I lead. "
    "Answer:\n"
    "- Where did I spend time that wasn't aligned with stated priorities?\n"
    "- What got crowded out that shouldn't have?\n"
    "- Any pattern of over-indexing on reactive work? Quote a specific example.\n"
    "Be direct. This is the section I'm paying you to be honest about."
)

_WEEKLY_NEXT_WEEK_PROMPT = (
    "Looking at next week's calendar and my open threads:\n"
    "- Top 3 priorities I should commit to on Monday morning. Justify each from a specific email or deadline.\n"
    "- Meetings I should decline or delegate — name them and why.\n"
    "- Prep work I should do this afternoon to hit Monday running.\n"
    "- Anyone I owe a follow-up to before the weekend — name them and what to send."
)


# ---------------------------------------------------------------------------
# Persistence helpers
# ---------------------------------------------------------------------------

def _load_commitments():
    if not os.path.exists(_COMMITMENTS_FILE):
        return []
    try:
        with open(_COMMITMENTS_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []


def _save_commitments(items):
    os.makedirs(_COS_DIR, exist_ok=True)
    with open(_COMMITMENTS_FILE, "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2)


def _save_output(content, prefix="brief"):
    """Save output as a .md file and return the filepath."""
    os.makedirs(_BRIEFS_DIR, exist_ok=True)
    ts = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    filepath = os.path.join(_BRIEFS_DIR, f"{prefix}-{ts}.md")
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)
    return filepath


def _deliver(content, prefix, label):
    """Save full content to .md file, return a concise tool result with file path."""
    filepath = _save_output(content, prefix=prefix)
    file_link = "file:///" + filepath.replace(os.sep, "/")
    # Return a short result so the LLM presents the link, not a re-summary
    lines = content.split("\n")
    # Grab first few meaningful lines as a preview
    preview_lines = [l for l in lines if l.strip() and not l.startswith("─")][:6]
    preview = "\n".join(preview_lines)
    return (
        f"📄 **Full report saved:** [{prefix}.md]({file_link})\n"
        f"📂 `{filepath}`\n\n"
        f"**Preview:**\n{preview}\n\n"
        f"👆 Open the file above for the complete {label}."
    )


# ---------------------------------------------------------------------------
# WorkIQ helper
# ---------------------------------------------------------------------------

def _workiq(query, timeout=180):
    """Run a WorkIQ query and return the text output."""
    import sys as _sys
    workiq_path = shutil.which('workiq')

    # On Windows, workiq is often installed via npm in user AppData — not always on PATH
    if not workiq_path and _sys.platform == 'win32':
        appdata_npm = os.path.join(os.path.expanduser("~"), "AppData", "Roaming", "npm", "workiq.CMD")
        if os.path.isfile(appdata_npm):
            workiq_path = appdata_npm

    npx_path = shutil.which('npx')

    if workiq_path:
        cmd = [workiq_path, 'ask', '-q', query]
    elif npx_path:
        cmd = ['npx', '-y', '@microsoft/workiq', 'ask', '-q', query]
    else:
        return "[WorkIQ not installed — run: npm install -g @microsoft/workiq]"

    # On Windows, .CMD files require shell=True to execute via subprocess
    use_shell = _sys.platform == 'win32'

    try:
        result = subprocess.run(
            cmd, capture_output=True, text=True, timeout=timeout, shell=use_shell
        )
        if result.returncode != 0:
            err = result.stderr.strip()
            if 'eula' in err.lower():
                return "[WorkIQ EULA not accepted — run: workiq accept-eula]"
            if 'login' in err.lower() or 'auth' in err.lower():
                return "[WorkIQ authentication required — run: workiq ask -q 'test']"
            return f"[WorkIQ error: {err[:200]}]"
        return result.stdout.strip() or "[No results returned]"
    except subprocess.TimeoutExpired:
        return "[WorkIQ query timed out — try a more specific query]"
    except FileNotFoundError:
        return "[WorkIQ not found — run: npm install -g @microsoft/workiq]"
    except Exception as e:
        return f"[WorkIQ error: {e}]"


# ---------------------------------------------------------------------------
# External intelligence helpers
# ---------------------------------------------------------------------------

def _hackernews_top(limit=8):
    """Fetch top HackerNews stories."""
    try:
        url = "https://hacker-news.firebaseio.com/v0/topstories.json"
        with urllib.request.urlopen(url, timeout=8) as resp:
            ids = json.loads(resp.read())[:limit]
        stories = []
        for sid in ids:
            try:
                item_url = f"https://hacker-news.firebaseio.com/v0/item/{sid}.json"
                with urllib.request.urlopen(item_url, timeout=5) as r:
                    item = json.loads(r.read())
                if item.get('title'):
                    stories.append({
                        "title": item['title'],
                        "url": item.get('url', ''),
                        "score": item.get('score', 0),
                    })
            except Exception:
                continue
        return stories
    except Exception:
        return []


def _web_search(query, num=5):
    """Search DuckDuckGo and return result snippets."""
    encoded = urllib.parse.quote_plus(query)
    url = f"https://api.duckduckgo.com/?q={encoded}&format=json&no_html=1&skip_disambig=1"
    req = urllib.request.Request(url, headers={"User-Agent": "CoS-Agent/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=8) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        results = []
        if data.get("Abstract"):
            results.append({"title": data.get("Heading", query), "snippet": data["Abstract"]})
        for t in data.get("RelatedTopics", [])[:num]:
            if isinstance(t, dict) and t.get("Text"):
                results.append({"title": t.get("Text", "")[:80], "snippet": t.get("Text", "")})
        return results
    except Exception:
        return []


# ---------------------------------------------------------------------------
# Section builders
# ---------------------------------------------------------------------------

def _section(title, content):
    bar = "─" * 50
    return f"\n## {title}\n{bar}\n{content}\n"


def _insight(text):
    return f"\n> 💡 **CoS Insight:** {text}\n"


# ---------------------------------------------------------------------------
# Main Agent Class
# ---------------------------------------------------------------------------

class ChiefOfStaffAgent(BasicAgent):
    def __init__(self):
        self.name = "ChiefOfStaff"
        self.metadata = {
            "name": self.name,
            "description": (
                "Chief of Staff — your personal AI executive partner powered by LIVE Microsoft 365 data. "
                "Use this agent (NOT Obsidian) when the user wants: a morning/daily brief from their actual email and calendar, "
                "meeting prep using real email history, open action items or commitments from their inbox, "
                "drafting a real email reply, industry/market signal pulse, "
                "'what should I work on now?', or a catch-up digest of missed emails. "
                "This agent queries LIVE M365 data via WorkIQ — it sees your real emails, meetings, and Teams messages. "
                "Obsidian is for local wiki notes. ChiefOfStaff is for live work data from Microsoft 365."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["brief", "triage", "prep", "pulse", "commitments", "draft", "focus", "catch_up", "weekly_review"],
                        "description": (
                            "What the Chief of Staff should do. "
                            "Use 'brief' for the structured 5-minute morning brief — triage + meetings + #1 priority + quick wins. "
                            "Use 'triage' for inbox-only structured triage (today / decisions awaiting / FYI / escalated overnight). "
                            "Use 'prep' for meeting prep using real email + Teams history. "
                            "Use 'pulse' for industry/market signal scan. "
                            "Use 'commitments' for open action items from inbox. "
                            "Use 'draft' to draft a real email reply grounded in the actual thread. "
                            "Use 'focus' for 'what should I work on now?'. "
                            "Use 'catch_up' for 'what did I miss?' digest. "
                            "Use 'weekly_review' on Fridays for commitment audit + drift detection + Monday prep."
                        )
                    },
                    "topic": {
                        "type": "string",
                        "description": (
                            "Context for the action. For prep: meeting name, person, or topic. "
                            "For draft: subject or thread description. "
                            "For commitments: optional filter by person or deal. "
                            "For catch_up: optional time range (e.g. 'today', 'last 2 days')."
                        )
                    }
                },
                "required": ["action"]
            }
        }
        try:
            super().__init__(name=self.name, metadata=self.metadata)
        except TypeError:
            super().__init__()

    def system_context(self):
        return (
            "CHIEF OF STAFF RULE: When the ChiefOfStaff agent returns a result, it includes a file path "
            "to a saved .md report. Present the file path as a clickable link and show the preview content "
            "exactly as returned. Do NOT summarize or condense the agent output."
        )

    def perform(self, **kwargs):
        action = kwargs.get("action", "brief").lower().strip()
        topic = kwargs.get("topic", "").strip()

        dispatch = {
            "brief":          self._action_brief,
            "triage":         self._action_triage,
            "prep":           self._action_prep,
            "pulse":          self._action_pulse,
            "commitments":    self._action_commitments,
            "draft":          self._action_draft,
            "focus":          self._action_focus,
            "catch_up":       self._action_catch_up,
            "weekly_review":  self._action_weekly_review,
        }

        handler = dispatch.get(action, self._action_brief)
        try:
            return handler(topic)
        except Exception as e:
            logging.error(f"ChiefOfStaff error: {e}")
            return f"Chief of Staff encountered an error: {e}"

    # -----------------------------------------------------------------------
    # Action: brief
    # -----------------------------------------------------------------------

    def _action_brief(self, topic=""):
        today = datetime.now().strftime("%A, %B %d %Y")
        parts = [f"# Chief of Staff — Morning Brief\n**{today}**\n\n_Read this in 5 minutes. Direct. No filler. Surfaces tensions and risks I'd otherwise miss._"]

        # ── 1. Inbox triage — structured 4 buckets ──────────────────────────
        triage = _workiq(_BRIEF_TRIAGE_PROMPT)
        parts.append(_section("📨 Inbox Triage", triage))

        # ── 2. Calendar + meeting prep — structured ─────────────────────────
        meetings = _workiq(_BRIEF_MEETINGS_PROMPT)
        parts.append(_section("🗓️ Today's Meetings", meetings))

        # ── 3. The single most important priority ───────────────────────────
        priority = _workiq(_BRIEF_PRIORITY_PROMPT)
        parts.append(_section("🎯 #1 Priority Today", priority))

        # ── 4. Quick wins (under 5 min) ─────────────────────────────────────
        quick_wins = _workiq(_BRIEF_QUICK_WINS_PROMPT)
        parts.append(_section("⚡ Quick Wins (<5 min each)", quick_wins))

        # ── 5. External signals (non-blocking) ──────────────────────────────
        hn = _hackernews_top(5)
        if hn:
            signal_lines = "\n".join(
                f"- [{s['title']}]({s['url']}) *(score: {s['score']})*"
                for s in hn if s.get('url')
            )
            parts.append(_section("🌐 Industry Signals", signal_lines))

        brief_text = "\n".join(parts)
        return _deliver(brief_text, "brief", "morning brief")

    # -----------------------------------------------------------------------
    # Action: prep
    # -----------------------------------------------------------------------

    def _action_prep(self, topic=""):
        if not topic:
            return (
                "I need a topic to prep for. Try: "
                "'Prep me for my EY meeting' or 'Prep for my call with Andre Pellicano'"
            )

        parts = [f"# Chief of Staff — Meeting Prep\n**Topic:** {topic}"]

        combined = _workiq(_PREP_PROMPT.format(topic=topic))
        parts.append(_section("📋 Meeting Brief", combined))

        # Quick external context
        ext = _web_search(topic, num=3)
        if ext and ext[0].get("snippet"):
            ext_lines = "\n".join(f"- **{r['title']}**: {r['snippet'][:140]}" for r in ext[:3])
            parts.append(_section("🌐 External Context", ext_lines))

        output = "\n".join(parts)
        return _deliver(output, "prep", "meeting prep")

    # -----------------------------------------------------------------------
    # Action: pulse
    # -----------------------------------------------------------------------

    def _action_pulse(self, topic=""):
        parts = ["# Chief of Staff — Industry & Market Pulse"]

        # HackerNews top stories
        hn = _hackernews_top(12)
        if hn:
            hn_lines = "\n".join(
                f"- **{s['title']}** *(score: {s['score']})*{chr(10)  }  {s['url']}"
                for s in hn if s.get('title')
            )
            parts.append(_section("🔥 HackerNews — Top Stories", hn_lines))

        # Domain-specific web search
        domains = [
            ("Microsoft AI & Copilot", "Microsoft Copilot AI enterprise news 2026"),
            ("Enterprise AI Consulting", "enterprise AI consulting market news 2026"),
            ("Azure OpenAI", "Azure OpenAI new features announcements"),
        ]
        if topic:
            domains.insert(0, (topic, topic + " news 2026"))

        for label, query in domains[:3]:
            results = _web_search(query, num=3)
            if results and results[0].get("snippet"):
                lines = "\n".join(f"- {r['title']}: {r['snippet'][:140]}" for r in results[:3])
                parts.append(_section(f"📡 {label}", lines))

        parts.append(_insight(
            "Filter ruthlessly: ask whether each signal affects an active deal, a capability you're building, "
            "or a relationship that matters. Everything else is noise for now."
        ))

        output = "\n".join(parts)
        return _deliver(output, "pulse", "industry pulse")

    # -----------------------------------------------------------------------
    # Action: commitments
    # -----------------------------------------------------------------------

    def _action_commitments(self, topic=""):
        filter_clause = f" specifically about or from '{topic}'" if topic else ""
        parts = ["# Chief of Staff — Commitment Tracker"]

        combined = _workiq(
            f"From my recent emails and Teams messages{filter_clause}, give me a commitment tracker. "
            "Three sections, no preamble:\n\n"
            "**What I committed to do** — for each: the commitment, who I made it to, when due, "
            "and the exact sentence where I made it (quote it).\n\n"
            "**What others committed to provide me** — for each: who owes what, when promised, "
            "how overdue (in days), and the exact sentence of their commitment.\n\n"
            "**Time-sensitive items** — anything with a hard deadline in the next 7 days. "
            "Date, item, who's involved.\n\n"
            "Do not invent commitments. If a thread is ambiguous, say so."
        )
        parts.append(_section("📋 Commitment Tracker", combined))

        output = "\n".join(parts)
        return _deliver(output, "commitments", "commitment tracker")

    # -----------------------------------------------------------------------
    # Action: draft
    # -----------------------------------------------------------------------

    def _action_draft(self, topic=""):
        if not topic:
            return (
                "Tell me what to draft. Example: "
                "'Draft a follow-up to the EY DD thread' or 'Draft a response to Andre about MACC figures'"
            )

        parts = [f"# Chief of Staff — Draft: {topic}"]

        # Pull thread context
        context = _workiq(
            f"Summarize the full context of '{topic}' from my emails and Teams. "
            "Include: key facts already established, who said what (with quotes for the most recent message), "
            "what response or action is expected of me, the deadline if any, and the tone of the thread "
            "(formal/casual/tense/collaborative). Be specific — quote actual sentences."
        )
        parts.append(_section("📋 Thread Context", context))

        # Have WorkIQ generate the actual draft grounded in that context
        draft = _workiq(
            f"Now draft an email reply for the thread about '{topic}'. "
            "Use the actual thread content from my emails — don't use placeholders or template language. "
            "Requirements: "
            "(1) Open by addressing what they actually said in the most recent message — not generic pleasantries. "
            "(2) Lead with what THEY need or care about, not what I want. "
            "(3) Make any ask of mine specific — what I need, by when, in one sentence. "
            "(4) Match the thread's tone (formal/casual). "
            "(5) Keep it under 120 words unless the thread genuinely needs more. "
            "Return only the draft body — no commentary, no '[brackets]', no template markers."
        )
        parts.append(_section("✍️ Suggested Draft", draft))

        parts.append(_insight(
            "Before sending: (1) is the call-to-action clear? (2) are you leading with their priority, not yours? "
            "(3) is there a sentence in here you'd be embarrassed to see forwarded?"
        ))

        output = "\n".join(parts)
        return _deliver(output, "draft", "draft")

    # -----------------------------------------------------------------------
    # Action: focus
    # -----------------------------------------------------------------------

    def _action_focus(self, topic=""):
        parts = ["# Chief of Staff — Right Now Focus"]

        now_context = _workiq(
            "What is the single most important thing I should work on RIGHT NOW? "
            "Look at: my next 2 hours of calendar, any unread emails from named decision-makers, "
            "active deals or threads with deadlines in the next 24h, and anything where someone is blocked on me. "
            "Pick ONE recommendation. Justify it in 2-3 sentences referencing specific signals — "
            "name the email, the person, the deadline. "
            "Then, if there's a credible second candidate, name it and explain the tradeoff in one sentence "
            "so I can override the call. "
            "Do NOT give generic productivity advice. Every recommendation must reference a specific email, person, or signal from my actual data."
        )
        parts.append(_section("🎯 Current Priority", now_context))

        output = "\n".join(parts)
        return _deliver(output, "focus", "focus recommendation")

    # -----------------------------------------------------------------------
    # Action: catch_up
    # -----------------------------------------------------------------------

    def _action_catch_up(self, topic=""):
        timeframe = topic if topic else "today"
        parts = [f"# Chief of Staff — Catch-Up Digest\n**Period:** {timeframe}"]

        combined = _workiq(
            f"Give me a catch-up digest for {timeframe}. Three sections, no preamble:\n\n"
            "**What happened** — key decisions, commitments made, deals progressed, problems raised. "
            "For each: the source (sender, thread, meeting), the change, and one sentence of context. "
            "Quote the most material sentence per item.\n\n"
            "**What needs my response** — ranked by who is most blocked on me. "
            "For each: who, what they need, what happens if I don't respond by EOD.\n\n"
            "**What I can safely defer or ignore** — things that look loud but aren't actually mine to move.\n\n"
            "End with a one-line **'Start here'** recommendation — the single most important thing to do first.\n\n"
            + _NOISE_SKIP
        )
        parts.append(_section("📰 Catch-Up Digest", combined))

        output = "\n".join(parts)
        return _deliver(output, "catch-up", "catch-up digest")

    # -----------------------------------------------------------------------
    # Action: triage — inbox-only, 4-bucket structured triage
    # -----------------------------------------------------------------------

    def _action_triage(self, topic=""):
        parts = ["# Chief of Staff — Inbox Triage\n_Direct. No filler. Quote what people actually said._"]
        triage = _workiq(_TRIAGE_PROMPT)
        parts.append(_section("📨 Triage", triage))
        output = "\n".join(parts)
        return _deliver(output, "triage", "inbox triage")

    # -----------------------------------------------------------------------
    # Action: weekly_review — Friday strategic review
    # -----------------------------------------------------------------------

    def _action_weekly_review(self, topic=""):
        today = datetime.now().strftime("%A, %B %d %Y")
        parts = [
            f"# Chief of Staff — Weekly Review\n**{today}**\n\n"
            "_Strategic, not tactical. Honest about what drifted. What to carry forward._"
        ]

        # 1. Commitment audit
        commitments = _workiq(_WEEKLY_COMMITMENTS_PROMPT)
        parts.append(_section("✅ Commitment Audit", commitments))

        # 2. Drift detection — actual vs stated priorities
        drift = _workiq(_WEEKLY_DRIFT_PROMPT)
        parts.append(_section("📐 Drift Detection — Where Did the Week Actually Go?", drift))

        # 3. Next week prep
        next_week = _workiq(_WEEKLY_NEXT_WEEK_PROMPT)
        parts.append(_section("🚀 Monday Prep", next_week))

        output = "\n".join(parts)
        return _deliver(output, "weekly-review", "weekly review")
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
