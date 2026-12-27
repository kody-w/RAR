---
name: "rar-rapp-pitch-deck"
description: "Generates a polished HTML executive pitch deck from a topic and thesis. Output: a single self-contained HTML file with exec/rehearse modes, light/dark theme, and keyboard+swipe navigation. Tone is collaborative and respectful \u2014 frames the pitch as a contribution that complements existing work, never as a fix for someone else's mistake. Use this when the user asks to build/create/generate a pitch deck, slide deck, executive brief presentation, or playbook."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/pitch_deck_agent", "rar_sha256": "c2acb19d1a90d4915c477f1fddefcabcad75012bdd517c214a88de72936eb7fe", "source_kind": "rar-agent", "source_commit": "fa5fc7aefd3c106b635321006d3324d3ecdeca79", "version": "1.0.3", "author": "RAPP / AIBAST", "tags": ["pitch", "deck", "slides", "narrative", "html", "executive"]}
---

pitch_deck_agent.py — Generate executive pitch decks as polished HTML slide decks.

Produces a Vibe-Agent-Swarm-Building-quality deck: dark/light theme, exec/rehearse
modes, keyboard + swipe navigation, and a tasteful component library (cards,
pipelines, timelines, email preview, highlight boxes, CTA). One LLM call
synthesizes the narrative; Python assembles the HTML from a fixed template so
structure and polish are consistent every time.

Tone: collaborative and respectful — frames the pitch as an opportunity and
contribution, not a problem and fix. Never uses judgmental language
("complex/unteachable", "balkanization", "floating egos", etc.).

Usage:
  "Generate a pitch deck for <topic> aimed at <audience>"
  "Build a deck for our new agent sharing proposal, from the AIBAST team at Microsoft"

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "audience": {
      "description": "Who the pitch is for (default: 'executive leadership')",
      "type": "string"
    },
    "author": {
      "description": "Author name for the byline",
      "type": "string"
    },
    "output_path": {
      "description": "Absolute path for the output HTML. Default: ./pitches/<slug>-pitch.html",
      "type": "string"
    },
    "product_name": {
      "description": "Name of the product/initiative shown on slides",
      "type": "string"
    },
    "team": {
      "description": "Team/org affiliation (e.g. 'AIBAST \u00b7 Microsoft')",
      "type": "string"
    },
    "thesis": {
      "description": "Core argument in 1-2 sentences",
      "type": "string"
    },
    "tone": {
      "description": "collaborative (default) | direct | visionary",
      "type": "string"
    },
    "topic": {
      "description": "What the pitch is about (e.g. 'internal agent sharing proposal')",
      "type": "string"
    }
  },
  "required": [
    "topic"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `pitch_deck_agent.py` and embedded as the fenced Python below (sha256 c2acb19d1a90d491…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `pitch_deck_agent.py` first:

```bash
python3 pitch_deck_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 pitch_deck_agent.py   # or on stdin
python3 pitch_deck_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/pitch_deck_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/pitch_deck_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/pitch_deck_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
pitch_deck_agent.py — Generate executive pitch decks as polished HTML slide decks.

Produces a Vibe-Agent-Swarm-Building-quality deck: dark/light theme, exec/rehearse
modes, keyboard + swipe navigation, and a tasteful component library (cards,
pipelines, timelines, email preview, highlight boxes, CTA). One LLM call
synthesizes the narrative; Python assembles the HTML from a fixed template so
structure and polish are consistent every time.

Tone: collaborative and respectful — frames the pitch as an opportunity and
contribution, not a problem and fix. Never uses judgmental language
("complex/unteachable", "balkanization", "floating egos", etc.).

Usage:
  "Generate a pitch deck for <topic> aimed at <audience>"
  "Build a deck for our new agent sharing proposal, from the AIBAST team at Microsoft"
"""

import os
import re
import sys
import json
import time
import html as _html
import urllib.request
import urllib.error
from datetime import datetime

from agents.basic_agent import BasicAgent


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/pitch_deck_agent",
    "display_name": "PitchDeck",
    "description": "Generates a self-contained HTML executive pitch deck from a topic \u2014 one LLM call shapes the narrative, a fixed template assembles the slides.",
    "author": "RAPP / AIBAST",
    "version": "1.0.3",
    "tags": ["pitch", "deck", "slides", "narrative", "html", "executive"],
    "category": "productivity",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": "Generate an executive pitch deck for our internal agent-sharing proposal, framed as a contribution that complements existing tooling",
}


# ─── LLM persona ─────────────────────────────────────────────────────────────

SOUL = """You are a pitch-narrative architect. You help someone inside a large organization
make a respectful, high-signal case for an internal idea to executive leadership.

Core voice rules — follow strictly:
  • Frame as an OPPORTUNITY, not a problem. Observation, not accusation.
  • Respect the work other teams are already doing. Never imply their tools are bad,
    complex, ego-driven, or "will get cleaned up later". Everyone at the org is
    working hard on real problems.
  • Position the proposal as a COMPLEMENT to existing work, not a replacement.
    The goal is to accelerate and make things accessible to everyone, not to compete.
  • Avoid words like: balkanization, fragmentation (as pejorative), unteachable,
    floating egos, moat (as accusation), silos, clean up the mess, shoot your shot.
  • Prefer: shared layer, travel and compound, accessible to everyone, easier to
    share and learn, a contribution toward, what we've been noticing.
  • Specifics beat generics. Real phrases people say. Real numbers if given.
  • Email should sound like a curious colleague seeking feedback, not a sales pitch.

Your job: produce a single JSON object matching the schema the user provides.
Every field should be crisp, specific to the given topic, and internally consistent
in voice. Do NOT wrap the JSON in markdown fences or add commentary — JSON only.
"""


# ─── JSON schema the LLM must fill ───────────────────────────────────────────

SCHEMA = {
    "product_name": "Short name users will see (e.g. 'RAPP', 'Lighthouse')",
    "tagline": "One punchy sentence — the whole deck in a breath",
    "title_prefix": "First words of the H1 (e.g. 'Vibe Agent')",
    "title_grad": "Second half of the H1, shown in gradient (e.g. 'Swarm Building')",
    "date_tag": "e.g. 'Internal playbook · April 2026'",
    "opportunity": {
        "kicker": "short label, e.g. 'The Opportunity'",
        "title": "slide headline, e.g. 'Making agents easier to share'",
        "intro": "2-3 sentences setting the scene respectfully — what we've been noticing, framed as observation about work in parallel.",
        "bullets": [
            {"strong": "Short label", "rest": "one-sentence observation, no pejoratives"},
            "...4 total..."
        ],
        "blockquote": "One sentence: what the proposal is as a CONTRIBUTION. Uses 'complement', 'travel and compound', or similar."
    },
    "why": {
        "tenet_title": "The sacred idea, one line (e.g. 'One file = one agent. No exceptions.')",
        "tenet_body": "2 sentences expanding the tenet",
        "pillars": [
            {"icon": "🔁", "strong": "Pillar label", "rest": "one sentence"},
            "...5 total, including one that says the proposal complements existing tooling..."
        ]
    },
    "approach": {
        "intro": "1-2 sentences on the go-to-market approach",
        "cards": [
            {"icon": "📧", "title": "Email", "body": "one sentence"},
            {"icon": "🎥", "title": "3-minute video", "body": "one sentence"},
            {"icon": "🖥️", "title": "30-minute demo", "body": "one sentence"}
        ],
        "meta_move": "One line on the 'medium is the message' trick, if it applies to this product"
    },
    "email": {
        "subject": "Subject line, under 80 chars, curious not sales-y",
        "opener": "Opening paragraph. Introduces self + team + what they built + the opportunity they see. Uses 'I'd love your take', 'I've been noticing', etc.",
        "noticing": "Middle paragraph: 'What I've been noticing' — respectful observation about work across teams.",
        "why_now": "Paragraph: 'Why I think it matters now' — timing/urgency without doom.",
        "complement": "Paragraph explicitly stating this complements (not replaces) other teams' work, with the product name mentioned.",
        "bullets": [
            {"strong": "What it does differently (label)", "rest": "one sentence"},
            "...4 total..."
        ],
        "ask": "Final paragraph asking for 30 minutes of feedback — collaborative tone."
    },
    "pipeline": {
        "kicker": "e.g. 'The Demo Swarm'",
        "title": "e.g. 'ExecBrief Pipeline'",
        "intro": "1-2 sentences on what the pipeline does",
        "steps": [
            {"emoji": "🔭", "name": "Scout", "role": "short role label"},
            "...3 to 5 steps..."
        ],
        "behavior_bullets": [
            {"strong": "Scout", "rest": "what it produces"},
            "...one per step..."
        ],
        "stats_line": "e.g. '4 LLM calls · ~45s wall time · Output: one polished brief'"
    },
    "video": {
        "beats": [
            {"time": "0:00 – 0:30 · The file", "body": "what happens in this beat"},
            "...5 beats, last one is the punchline..."
        ],
        "highlight": "The meta-move / clincher the video ends on."
    },
    "feature": {
        "kicker": "e.g. 'Agent Management'",
        "title": "e.g. 'Enable/Disable Toggle'",
        "intro": "1-2 sentences",
        "bullets": [
            {"strong": "Backend", "rest": "how it works"},
            "...4 total..."
        ]
    },
    "closer": {
        "kicker": "e.g. 'The Ultimate Dropper'",
        "title_prefix": "e.g. 'Teams + '",
        "title_grad": "e.g. 'Virtual Brainstem'",
        "intro": "1-2 sentences on the closing move",
        "flow_steps": [
            {"emoji": "📤", "name": "Export", "role": "short role label"},
            "...4 steps, last one colored green..."
        ],
        "play_bullets": [
            {"strong": "Step 1 label", "rest": "what the user does"},
            "...4-5 total..."
        ],
        "punchline": "The one-line punchline for the executive"
    },
    "run_commands": "Multi-line shell / chat commands showing how to actually run the demo. Include comments.",
    "cta": {
        "title_prefix": "e.g. 'Everything is '",
        "title_grad": "e.g. 'deployed & live.'",
        "body": "1-2 sentences recapping what's ready",
        "micro": "One sentence reinforcing the collaborative, complement-not-replace mission",
        "links": [
            {"label": "Home", "url": "https://...", "style": "primary"},
            "...3-4 links, styles: primary | outline | green..."
        ]
    }
}


# ─── Default content (fallback if LLM fails — uses the RAPP playbook as-is) ──

def _default_content(inputs):
    name = inputs.get("product_name") or "RAPP"
    return {
        "product_name": name,
        "tagline": "Build, share, and deploy ideas the way software should work — describe what you want, drop a file, it runs.",
        "title_prefix": "Vibe Agent",
        "title_grad": "Swarm Building",
        "date_tag": f"Internal playbook · {datetime.now().strftime('%B %Y')}",
        "opportunity": {
            "kicker": "The Opportunity",
            "title": "Making agents easier to share",
            "intro": "Teams across the org are each building great tooling in parallel. The work is real and the needs are real — a shared, lightweight format on top could let that work travel and compound.",
            "bullets": [
                {"strong": '"Yeah, we built that too"', "rest": "a phrase we've all said. Teams independently solve similar needs because there's no shared baseline."},
                {"strong": "Easier to build than to teach", "rest": "when a tool is hard to onboard, it stays with its authors, even when the capability deserves a wider audience."},
                {"strong": "The real unlock comes later", "rest": "what happens after we have tooling people can build on together. That's where the value compounds."},
                {"strong": "The two-year view", "rest": "everyone will eventually need a fast way to share. A shared format now is cheaper than retrofitting later."},
            ],
            "blockquote": f"{name} is a contribution toward that shared layer — a simple, teachable format that complements existing tooling and lets great work travel and compound.",
        },
        "why": {
            "tenet_title": "One file. No exceptions.",
            "tenet_body": "A single file contains the documentation, the contract, and the code. Easy to read, easy to share, easy to teach.",
            "pillars": [
                {"icon": "🔁", "strong": "Runs anywhere, unchanged.", "rest": "Same file, laptop to cloud to enterprise."},
                {"icon": "📦", "strong": "Shareable by design.", "rest": "Install with a file drop. Registry, store, speakable phrase."},
                {"icon": "✅", "strong": "Already working.", "rest": "Frozen v1 spec, one-line installer, live store."},
                {"icon": "⚙️", "strong": "Engine, not experience.", "rest": "A shared base layer, not another framework to learn."},
                {"icon": "🤝", "strong": "Complements, doesn't replace.", "rest": f"{name} sits alongside what teams already use — the goal is to accelerate their work, not compete."},
            ],
        },
        "approach": {
            "intro": "Send a short email to the executive with a video attached. CC allies. Ask for 30 minutes to demo live.",
            "cards": [
                {"icon": "📧", "title": "Email", "body": "Concise pitch framing the opportunity, not the product. Under 300 words."},
                {"icon": "🎥", "title": "3-minute video", "body": "Attached to the email. Shows the demo pipeline running live."},
                {"icon": "🖥️", "title": "30-minute demo", "body": "The ask. Live walkthrough with allies CC'd."},
            ],
            "meta_move": "THE META MOVE: The demo itself produces the argument for adopting the tool. The medium is the message.",
        },
        "email": {
            "subject": f"30 min demo request — a lightweight format for {inputs.get('topic', 'the idea')}",
            "opener": f"I'm on the {inputs.get('team','AIBAST')} team and I've been working on {name} — an internal effort I'd love your take on.",
            "noticing": "What I've been noticing: teams across the org are each building great tooling in parallel. The work is real — but it doesn't always travel easily between teams.",
            "why_now": "A shared, lightweight format on top of that great work would let it compound. It's cheaper to put the layer in place now than to retrofit one later.",
            "complement": f"To be clear: this is a complement to the excellent tooling other teams have built — not a replacement. The goal is to accelerate and make agents accessible to everyone through easier sharing and learning, using our {name} vibe agent building tool.",
            "bullets": [
                {"strong": "One file = one agent.", "rest": "No frameworks, no build steps."},
                {"strong": "Three tiers, zero modification.", "rest": "Same file runs locally, in the cloud, and in Copilot Studio."},
                {"strong": "Shareable by design.", "rest": "Agents install with a file drop. Registry, store, 7-word speakable phrases."},
                {"strong": "Already working.", "rest": "Frozen v1 spec, one-line installer, live store, natural-language agent generation."},
            ],
            "ask": "My ask: 30 minutes to walk you through it and get your honest feedback on whether it could complement what other teams are doing. I've attached a short video walkthrough.",
        },
        "pipeline": {
            "kicker": "The Demo Swarm",
            "title": "ExecBrief Pipeline",
            "intro": "A four-agent pipeline that takes a business topic and produces a polished executive brief. Each agent has its own persona and makes its own LLM call.",
            "steps": [
                {"emoji": "🔭", "name": "Scout", "role": "Research analyst"},
                {"emoji": "🔬", "name": "Analyst", "role": "Chief analyst"},
                {"emoji": "🎯", "name": "Strategist", "role": "VP of Strategy"},
                {"emoji": "✍️", "name": "Writer", "role": "Exec comms director"},
            ],
            "behavior_bullets": [
                {"strong": "Scout", "rest": "structured intelligence brief: Situation, Landscape, Signals, Gaps."},
                {"strong": "Analyst", "rest": "extracts Key Insights, Risks, Opportunities, Tension Map."},
                {"strong": "Strategist", "rest": "frames the problem and produces exactly 3 recommendations."},
                {"strong": "Writer", "rest": "composes a sub-400-word executive brief with one clear ask."},
            ],
            "stats_line": "4 LLM calls per invocation · ~45s wall time · Output: one polished brief",
        },
        "video": {
            "beats": [
                {"time": "0:00 – 0:30 · The file", "body": 'Open the agents directory. "Five files. Each one is a complete agent." Show a file; highlight the persona prompt.'},
                {"time": "0:30 – 1:00 · The drop", "body": '"Just dropped into the folder. Auto-discovered. No install, no restart." Show the agents panel with toggles.'},
                {"time": "1:00 – 2:00 · The pipeline", "body": "Type the prompt. Watch the pipeline step through. Read the output — it IS the pitch."},
                {"time": "2:00 – 2:30 · The convergence", "body": '"One command converges the pipeline into a single file. Drop it in anyone\'s setup and it works."'},
                {"time": "2:30 – 3:00 · The punchline", "body": '"Same file runs everywhere. That\'s it — the idea IS the file, and the file travels."'},
            ],
            "highlight": "The meta-move: the demo itself produces the brief arguing for adopting the tool. The medium is the message.",
        },
        "feature": {
            "kicker": "Agent Management",
            "title": "Enable/Disable Toggle",
            "intro": "Per-agent enable/disable toggles. Files stay on disk — they're just skipped during load.",
            "bullets": [
                {"strong": "Backend", "rest": "<code>.agents_disabled.json</code> tracks disabled filenames."},
                {"strong": "API", "rest": "<code>POST /agents/&lt;filename&gt;/toggle</code> flips state."},
                {"strong": "Load", "rest": "<code>load_agents()</code> skips files listed in the disabled set."},
                {"strong": "UI", "rest": "Green toggle switch next to each agent in the panel."},
            ],
        },
        "closer": {
            "kicker": "The Ultimate Dropper",
            "title_prefix": "Teams + ",
            "title_grad": "Virtual Brainstem",
            "intro": "Hand the executive the file itself — not a slide deck, not a doc, not a link to a repo. The actual single file. They drop it into a browser and it works.",
            "flow_steps": [
                {"emoji": "📤", "name": "Export", "role": "Your brainstem"},
                {"emoji": "💬", "name": "Teams", "role": "Post the .py file"},
                {"emoji": "🌐", "name": "Virtual Brainstem", "role": "Browser drop zone"},
                {"emoji": "🧠", "name": "Running", "role": "Their machine", "color": "green"},
            ],
            "play_bullets": [
                {"strong": "Export", "rest": "from the agents panel, click Export. You get the singleton file."},
                {"strong": "Post to Teams", "rest": "drop the file directly into the chat. One file, everything inlined."},
                {"strong": "Post the link", "rest": "paste the virtual brainstem URL alongside it."},
                {"strong": "They open & drop", "rest": "they open the virtual brainstem, drop the file, and it loads instantly."},
                {"strong": "They run it", "rest": "one-liner starts a local brainstem; the tether lights up green."},
            ],
            "punchline": '"I just sent you a file. You dropped it in a browser. It works. That\'s what sharing should feel like."',
        },
        "run_commands": "# Fresh install (if needed)\n$ curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash\n\n# Install from the store\nInstall ExecBrief from the store\n\n# Run the demo\nCreate an executive brief about why we need a unified sharing standard\n\n# Converge to a singleton\nUse SwarmFactory to converge the current agents into a single file",
        "cta": {
            "title_prefix": "Everything is ",
            "title_grad": "deployed & live.",
            "body": "The rapplication is in the store. The installer pulls the latest. Start it, install it, and share it with your team.",
            "micro": f"{name} is a complement to the great tooling across the org — built to accelerate the work in flight and make agents accessible to everyone through easy sharing and learning.",
            "links": [
                {"label": "🚀 Home", "url": "https://kody-w.github.io/RAPP/", "style": "primary"},
                {"label": "🏪 Store", "url": "https://kody-w.github.io/RAR/", "style": "outline"},
                {"label": "📄 Spec", "url": "https://github.com/kody-w/RAPP/blob/main/pages/docs/SPEC.md", "style": "outline"},
                {"label": "⌨️ GitHub", "url": "https://github.com/kody-w/RAPP", "style": "green"},
            ],
        },
    }


# ─── HTML rendering ──────────────────────────────────────────────────────────

def _esc(s):
    if s is None:
        return ""
    return _html.escape(str(s), quote=False)


def _pill_bullets(items):
    out = []
    for it in items:
        if isinstance(it, dict):
            out.append(f"<li><strong>{_esc(it.get('strong',''))}</strong> — {_esc(it.get('rest',''))}</li>")
        else:
            out.append(f"<li>{_esc(it)}</li>")
    return "\n".join(out)


def _feature_list(items):
    out = []
    for it in items:
        if isinstance(it, dict):
            icon = it.get("icon", "•")
            out.append(
                f'<li><span class="icon">{_esc(icon)}</span>'
                f'<div><strong>{_esc(it.get("strong",""))}</strong> {_esc(it.get("rest",""))}</div></li>'
            )
    return "\n".join(out)


def _pipeline_steps(steps, purple=False):
    out = []
    for s in steps:
        color = s.get("color")
        style = ""
        if purple:
            style = ' style="border-color:var(--purple)"'
        elif color == "green":
            style = ' style="border-color:var(--green)"'
        out.append(
            f'<div class="step"{style}>'
            f'<div class="emoji">{_esc(s.get("emoji","•"))}</div>'
            f'<div class="name">{_esc(s.get("name",""))}</div>'
            f'<div class="role">{_esc(s.get("role",""))}</div>'
            "</div>"
        )
    return '<div class="arrow">→</div>'.join(out)


def _render_slide_title(c):
    return f"""
<div class="slide active center">
  <div class="slide-inner">
    <div class="logo animate">🧠</div>
    <h1 class="animate d1">{_esc(c['title_prefix'])} <span class="grad">{_esc(c['title_grad'])}</span></h1>
    <p class="big animate d2" style="margin:0 auto;max-width:680px">{_esc(c['tagline'])}</p>
    <div class="tag animate d3">{_esc(c['date_tag'])}</div>
    <p class="animate d4 dim" style="font-size:.95rem;margin:20px auto 0">{c['_byline_html']}</p>
    <p class="animate d4 dim" style="font-size:.8rem;margin:12px auto 0">Press → or swipe to navigate &nbsp;·&nbsp; Press <kbd>T</kbd> for theme, <kbd>R</kbd> for rehearse mode</p>
  </div>
</div>"""


def _render_slide_toc(c):
    items = [
        ("01", c["opportunity"]["title"]),
        ("02", "Why it works"),
        ("03", "The Approach: Email + Video + Demo"),
        ("04", "The Email Draft"),
        ("05", c["pipeline"]["title"]),
        ("06", "3-Minute Video Script"),
        ("07", c["feature"]["title"]),
        ("08", c["closer"]["kicker"]),
        ("09", "How to Run the Demo"),
    ]
    tiles = "\n".join(
        f'<div class="toc-item" onclick="showSlide({i+2})"><div class="n">{n}</div><div class="t">{_esc(t)}</div></div>'
        for i, (n, t) in enumerate(items)
    )
    return f"""
<div class="slide center" data-rehearse-only>
  <div class="slide-inner">
    <h3 class="kicker animate">Playbook</h3>
    <h2 class="animate d1">What's inside</h2>
    <div class="toc-grid animate d2">
      {tiles}
    </div>
  </div>
</div>"""


def _render_slide_opportunity(c):
    o = c["opportunity"]
    return f"""
<div class="slide">
  <div class="slide-inner">
    <h3 class="kicker animate"><span class="num-badge">01</span>{_esc(o['kicker'])}</h3>
    <h2 class="animate d1">{_esc(o['title'])}</h2>
    <p class="animate d2" style="margin-bottom:18px">{_esc(o['intro'])}</p>
    <div class="card animate d3" style="max-width:880px;margin:0 auto">
      <div class="label">What we've been noticing</div>
      <ul>{_pill_bullets(o['bullets'])}</ul>
    </div>
    <blockquote class="animate d4"><p>{_esc(o['blockquote'])}</p></blockquote>
  </div>
</div>"""


def _render_slide_why(c):
    w = c["why"]
    return f"""
<div class="slide">
  <div class="slide-inner">
    <h3 class="kicker animate"><span class="num-badge">02</span>Why it works</h3>
    <h2 class="animate d1">{_esc(w['tenet_title'])}</h2>
    <div class="cols animate d2" style="margin-top:12px">
      <div>
        <div class="card" style="border-color:var(--accent)">
          <div class="label">The sacred tenet</div>
          <p>{_esc(w['tenet_body'])}</p>
        </div>
      </div>
      <div>
        <ul class="feature-list">{_feature_list(w['pillars'])}</ul>
      </div>
    </div>
  </div>
</div>"""


def _render_slide_approach(c):
    a = c["approach"]
    colors = ["accent", "purple", "green"]
    cards = []
    for i, card in enumerate(a["cards"]):
        col = colors[i % len(colors)]
        cards.append(
            f'<div class="card"><h4 style="color:var(--{col})">{_esc(card.get("icon",""))} {_esc(card.get("title",""))}</h4>'
            f'<p>{_esc(card.get("body",""))}</p></div>'
        )
    meta = f'<div class="highlight-box animate d4" style="margin-top:24px"><p><strong>{_esc(a["meta_move"])}</strong></p></div>' if a.get("meta_move") else ""
    return f"""
<div class="slide" data-rehearse-only>
  <div class="slide-inner">
    <h3 class="kicker animate"><span class="num-badge">03</span>The Approach</h3>
    <h2 class="animate d1">Email + Video + Demo</h2>
    <p class="animate d2" style="margin-bottom:20px">{_esc(a['intro'])}</p>
    <div class="cols-3 animate d3" style="max-width:980px;margin:0 auto">{''.join(cards)}</div>
    {meta}
  </div>
</div>"""


def _render_slide_email(c):
    e = c["email"]
    bullets_html = "".join(
        f'<li><strong>{_esc(b.get("strong",""))}</strong> {_esc(b.get("rest",""))}</li>'
        for b in e["bullets"]
    )
    return f"""
<div class="slide" data-rehearse-only>
  <div class="slide-inner">
    <h3 class="kicker animate"><span class="num-badge">04</span>The Email Draft</h3>
    <h2 class="animate d1">Send this.</h2>
    <div class="email-preview animate d2">
      <div class="subject">Subject: {_esc(e['subject'])}</div>
      <div class="body">
        <p>{_esc(e['opener'])}</p>
        <p><strong>What I've been noticing:</strong> {_esc(e['noticing'])}</p>
        <p><strong>Why I think it matters now:</strong> {_esc(e['why_now'])}</p>
        <p><strong>To be clear:</strong> {_esc(e['complement'])}</p>
        <p><strong>What it does differently:</strong></p>
        <ul>{bullets_html}</ul>
        <p class="ask"><strong>My ask:</strong> {_esc(e['ask'])}</p>
      </div>
    </div>
  </div>
</div>"""


def _render_slide_pipeline(c):
    p = c["pipeline"]
    return f"""
<div class="slide">
  <div class="slide-inner">
    <h3 class="kicker animate"><span class="num-badge">05</span>{_esc(p['kicker'])}</h3>
    <h2 class="animate d1">{_esc(p['title'])}</h2>
    <p class="animate d2" style="margin-bottom:8px">{_esc(p['intro'])}</p>
    <div class="pipeline animate d3">{_pipeline_steps(p['steps'])}</div>
    <div class="cols animate d4" style="margin-top:8px">
      <div class="card">
        <div class="label">Pipeline behavior</div>
        <ul>{_pill_bullets(p['behavior_bullets'])}</ul>
        <p style="margin-top:10px;font-size:.78rem;color:var(--muted)">{_esc(p['stats_line'])}</p>
      </div>
      <div>
        <h4 style="font-size:.85rem;text-transform:uppercase;letter-spacing:1px;color:var(--accent);margin-bottom:6px">Shape</h4>
        <p style="font-size:.9rem">Each stage has its own persona prompt and makes its own LLM call. The output of each stage flows into the next as structured data, so the pipeline stays deterministic and inspectable.</p>
      </div>
    </div>
  </div>
</div>"""


def _render_slide_video(c):
    v = c["video"]
    beats = "\n".join(
        f'<div class="t-step"><div class="time">{_esc(b["time"])}</div><p>{_esc(b["body"])}</p></div>'
        for b in v["beats"]
    )
    return f"""
<div class="slide" data-rehearse-only>
  <div class="slide-inner">
    <h3 class="kicker animate"><span class="num-badge">06</span>3-Minute Video Script</h3>
    <h2 class="animate d1">Every beat, timed.</h2>
    <div class="timeline animate d2">{beats}</div>
    <div class="highlight-box animate d3"><p><strong>{_esc(v['highlight'])}</strong></p></div>
  </div>
</div>"""


def _render_slide_feature(c):
    f = c["feature"]
    bullets_html = "".join(
        f'<li><span class="icon">•</span><div><strong>{_esc(b.get("strong",""))}</strong> {b.get("rest","")}</div></li>'
        for b in f["bullets"]
    )
    return f"""
<div class="slide">
  <div class="slide-inner">
    <h3 class="kicker animate"><span class="num-badge">07</span>{_esc(f['kicker'])}</h3>
    <h2 class="animate d1">{_esc(f['title'])}</h2>
    <p class="animate d2" style="margin-bottom:16px">{_esc(f['intro'])}</p>
    <ul class="feature-list animate d3" style="max-width:780px;margin:0 auto">{bullets_html}</ul>
  </div>
</div>"""


def _render_slide_closer(c):
    cl = c["closer"]
    return f"""
<div class="slide">
  <div class="slide-inner">
    <h3 class="kicker animate"><span class="num-badge">08</span>{_esc(cl['kicker'])}</h3>
    <h2 class="animate d1">{_esc(cl['title_prefix'])}<span class="purple">{_esc(cl['title_grad'])}</span></h2>
    <p class="animate d2" style="margin-bottom:14px">{_esc(cl['intro'])}</p>
    <div class="pipeline animate d3" style="margin:12px 0">{_pipeline_steps(cl['flow_steps'], purple=True)}</div>
    <div class="card animate d4" style="border-color:var(--purple);max-width:920px;margin:0 auto">
      <div class="label" style="color:var(--purple)">The play</div>
      <ul>{_pill_bullets(cl['play_bullets'])}</ul>
    </div>
    <div class="highlight-box animate d4"><p><strong>The punchline:</strong> {_esc(cl['punchline'])}</p></div>
  </div>
</div>"""


def _render_slide_run(c):
    # Simple fenced code display with comment highlighting
    lines = []
    for line in c["run_commands"].splitlines():
        if line.startswith("#"):
            lines.append(f'<span class="comment">{_esc(line)}</span>')
        elif line.startswith("$ "):
            lines.append(f'<span class="dollar">$ </span>{_esc(line[2:])}')
        else:
            lines.append(f'<span class="green">{_esc(line)}</span>' if line.strip() else "")
    code = "\n".join(lines)
    return f"""
<div class="slide" data-rehearse-only>
  <div class="slide-inner">
    <h3 class="kicker animate"><span class="num-badge">09</span>How to Run the Demo</h3>
    <h2 class="animate d1">From zero to pitch in <span class="green">a few commands</span></h2>
    <pre class="cmd animate d2">{code}</pre>
  </div>
</div>"""


def _render_slide_cta(c):
    cta = c["cta"]
    style_map = {"primary": "btn-primary", "outline": "btn-outline", "green": "btn-green"}
    links = "".join(
        f'<a href="{_esc(l["url"])}" class="btn {style_map.get(l.get("style","outline"),"btn-outline")}">{_esc(l["label"])}</a>'
        for l in cta["links"]
    )
    return f"""
<div class="slide center">
  <div class="slide-inner">
    <div class="logo animate">🧠</div>
    <h1 class="animate d1" style="font-size:2.6rem">{_esc(cta['title_prefix'])}<span class="grad">{_esc(cta['title_grad'])}</span></h1>
    <p class="big animate d2" style="margin:0 auto 18px;max-width:720px">{_esc(cta['body'])}</p>
    <p class="animate d2 dim" style="margin:0 auto 20px;max-width:720px;font-size:.95rem">{_esc(cta['micro'])}</p>
    <div class="btn-row animate d3">{links}</div>
    <p class="animate d4" style="margin-top:32px;color:var(--muted);font-size:.82rem">
      Generated by <strong style="color:var(--text)">@rapp/pitch_deck</strong> · {_esc(c.get('_footer_byline',''))}
    </p>
  </div>
</div>"""


def _page(c):
    slides = [
        _render_slide_title(c),
        _render_slide_toc(c),
        _render_slide_opportunity(c),
        _render_slide_why(c),
        _render_slide_approach(c),
        _render_slide_email(c),
        _render_slide_pipeline(c),
        _render_slide_video(c),
        _render_slide_feature(c),
        _render_slide_closer(c),
        _render_slide_run(c),
        _render_slide_cta(c),
    ]
    title = _esc(c.get("product_name", "Pitch"))
    return _PAGE_HEAD.replace("__TITLE__", title) + "\n".join(slides) + _PAGE_TAIL


# The CSS + JS chassis is the same engine used in pitch-playbook.html.
# Kept inline so a generated deck is a single self-contained file.
_PAGE_HEAD = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>__TITLE__ — Pitch Deck</title>
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Ctext y='26' font-size='28'%3E🧠%3C/text%3E%3C/svg%3E">
<script>
(function(){
  try {
    var saved = localStorage.getItem('rapp-pitch-theme');
    var prefersLight = window.matchMedia && window.matchMedia('(prefers-color-scheme: light)').matches;
    var theme = saved || (prefersLight ? 'light' : 'dark');
    if (theme === 'light') document.documentElement.setAttribute('data-theme', 'light');
  } catch(e){}
})();
</script>
<style>
*{margin:0;padding:0;box-sizing:border-box}
:root{
  --bg:#0d1117;--surface:#161b22;--surface2:#1c2128;--border:#30363d;--border2:#21262d;
  --text:#e6edf3;--text-dim:#8b949e;--muted:#484f58;
  --accent:#58a6ff;--green:#3fb950;--purple:#a78bfa;--orange:#f0883e;--red:#f85149;
  --code-bg:#04060c;--chrome-bg:rgba(22,27,34,.92);
  --grad-1:#7df0c8;--grad-2:#58a6ff;--grad-3:#a78bfa;
  --tint-green:rgba(63,185,80,.08);--tint-purple:rgba(139,92,246,.08);
  --logo-glow:rgba(125,240,200,.3);
}
[data-theme="light"]{
  --bg:#ffffff;--surface:#f6f8fa;--surface2:#eaeef2;--border:#d0d7de;--border2:#afb8c1;
  --text:#1f2328;--text-dim:#59636e;--muted:#8c959f;
  --accent:#0969da;--green:#1a7f37;--purple:#8250df;--orange:#bc4c00;--red:#cf222e;
  --code-bg:#f6f8fa;--chrome-bg:rgba(255,255,255,.88);
  --grad-1:#2da44e;--grad-2:#0969da;--grad-3:#8250df;
  --tint-green:rgba(26,127,55,.08);--tint-purple:rgba(130,80,223,.08);
  --logo-glow:rgba(9,105,218,.2);
}
html,body{height:100%;overflow:hidden;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif;background:var(--bg);color:var(--text);line-height:1.55;transition:background-color .25s,color .25s}
a{color:var(--accent);text-decoration:none}a:hover{text-decoration:underline}
code,kbd,pre{font-family:'SF Mono','Fira Code',ui-monospace,monospace;font-size:13px}
code{background:var(--surface);padding:2px 6px;border-radius:4px;border:1px solid var(--border2)}
kbd{background:var(--surface);padding:1px 6px;border-radius:4px;border:1px solid var(--border);font-size:.7rem}
.deck{position:relative;width:100%;height:100%}
.slide{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;align-items:center;padding:48px 64px 96px;opacity:0;pointer-events:none;transition:opacity .5s,transform .5s;transform:translateX(40px);overflow-y:auto}
.slide.active{opacity:1;pointer-events:all;transform:translateX(0)}
.slide.prev{opacity:0;transform:translateX(-40px)}
.slide-inner{width:100%;max-width:1100px}
h1{font-size:3rem;font-weight:800;line-height:1.1;margin-bottom:14px;letter-spacing:-.3px}
h1 .grad{background:linear-gradient(135deg,var(--grad-1),var(--grad-2),var(--grad-3));-webkit-background-clip:text;background-clip:text;color:transparent}
h2{font-size:2.2rem;font-weight:700;margin-bottom:20px;color:var(--text);letter-spacing:-.2px}
h3.kicker{font-size:.8rem;font-weight:700;color:var(--accent);text-transform:uppercase;letter-spacing:1.5px;margin-bottom:10px}
h3{font-size:1.1rem;font-weight:600;color:var(--text);margin:18px 0 8px}
h4{font-size:1rem;font-weight:600;color:var(--text);margin-bottom:6px}
p{font-size:1.05rem;line-height:1.65;color:var(--text-dim);max-width:900px}
.big{font-size:1.3rem;color:var(--text);line-height:1.55}
.dim{color:var(--text-dim)}.green{color:var(--green)}.purple{color:var(--purple)}.orange{color:var(--orange)}
blockquote{border-left:3px solid var(--purple);padding:14px 18px;margin:16px auto;background:var(--tint-purple);border-radius:0 10px 10px 0;max-width:760px}
blockquote p{color:var(--purple);margin:0;font-size:1.05rem;font-style:italic}
.center{text-align:center}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:36px;width:100%;align-items:start}
.cols-3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px;width:100%}
.num-badge{display:inline-block;color:var(--accent);font-size:.85rem;font-weight:700;letter-spacing:1px;margin-right:10px}
.logo{font-size:72px;filter:drop-shadow(0 0 16px var(--logo-glow));margin-bottom:12px}
.tag{display:inline-block;margin-top:14px;color:var(--green);font-weight:600;font-size:.75rem;text-transform:uppercase;letter-spacing:1.5px}
.card{background:var(--surface);border:1px solid var(--border);border-radius:12px;padding:20px 22px;transition:border-color .15s;text-align:left}
.card:hover{border-color:var(--accent)}
.card .label{font-size:.7rem;text-transform:uppercase;letter-spacing:1.2px;color:var(--accent);font-weight:700;margin-bottom:6px}
.card ul{margin:8px 0 0 20px;color:var(--text-dim);font-size:.95rem}
.card ul li{margin-bottom:6px}
.card ul li strong{color:var(--text)}
.card p{font-size:.95rem;color:var(--text-dim)}
.feature-list{list-style:none;text-align:left;max-width:720px;margin:8px auto 0}
.feature-list li{padding:10px 0;font-size:1.02rem;color:var(--text-dim);border-bottom:1px solid var(--border);display:flex;align-items:flex-start;gap:12px}
.feature-list li:last-child{border:0}
.feature-list strong{color:var(--text)}
.feature-list .icon{font-size:1.2rem;flex-shrink:0;width:28px;text-align:center;margin-top:2px}
.pipeline{display:flex;align-items:center;gap:4px;margin:20px 0;flex-wrap:wrap;justify-content:center}
.pipeline .step{background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:14px 18px;text-align:center;min-width:120px}
.pipeline .step .emoji{font-size:22px;margin-bottom:4px}
.pipeline .step .name{font-size:.95rem;font-weight:600;color:var(--text)}
.pipeline .step .role{font-size:.75rem;color:var(--muted);margin-top:2px}
.pipeline .arrow{color:var(--muted);font-size:18px;margin:0 4px;flex-shrink:0}
.email-preview{background:var(--code-bg);border:1px solid var(--border);border-radius:10px;padding:20px 24px;margin:8px auto;font-size:.92rem;line-height:1.6;text-align:left;max-width:820px}
.email-preview .subject{color:var(--text);font-weight:700;margin-bottom:12px;font-size:.95rem;padding-bottom:8px;border-bottom:1px solid var(--border)}
.email-preview .body{color:var(--text-dim)}
.email-preview .body p{font-size:.92rem;margin-bottom:8px}
.email-preview .body strong{color:var(--text)}
.email-preview .body ul{margin:6px 0 8px 20px;font-size:.9rem}
.email-preview .body ul li{margin-bottom:4px}
.email-preview .body .ask{color:var(--green);font-weight:600}
.timeline{position:relative;margin:12px auto;padding-left:28px;max-width:780px;text-align:left}
.timeline::before{content:'';position:absolute;left:8px;top:4px;bottom:4px;width:2px;background:var(--border)}
.timeline .t-step{position:relative;margin-bottom:14px}
.timeline .t-step::before{content:'';position:absolute;left:-24px;top:5px;width:12px;height:12px;border-radius:50%;background:var(--green);border:2px solid var(--bg)}
.timeline .t-step .time{font-size:.72rem;color:var(--green);font-weight:700;text-transform:uppercase;letter-spacing:.5px;margin-bottom:3px}
.timeline .t-step p{margin:0;font-size:.9rem;line-height:1.55}
pre.cmd{background:var(--code-bg);border:1px solid var(--border);border-radius:10px;padding:14px 18px;margin:10px auto;overflow-x:auto;color:var(--text);font-size:.85rem;text-align:left;max-width:780px;white-space:pre}
pre.cmd .dollar{color:var(--muted);user-select:none}
pre.cmd .comment{color:var(--muted)}
pre.cmd .green{color:var(--green)}
.highlight-box{background:var(--tint-green);border:1px solid var(--green);border-radius:10px;padding:16px 20px;margin:14px auto;max-width:820px}
.highlight-box p{color:var(--green);margin:0;font-size:.98rem}
.highlight-box p strong{color:var(--text)}
.toc-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;max-width:900px;margin:12px auto 0;text-align:left}
.toc-item{background:var(--surface);border:1px solid var(--border);border-radius:8px;padding:12px 14px;cursor:pointer;transition:border-color .15s,transform .15s}
.toc-item:hover{border-color:var(--accent);transform:translateY(-2px)}
.toc-item .n{font-size:.7rem;color:var(--accent);font-weight:700;letter-spacing:1px}
.toc-item .t{font-size:.88rem;color:var(--text);font-weight:600;margin-top:2px}
.btn-row{display:flex;gap:14px;margin-top:24px;flex-wrap:wrap;justify-content:center}
.btn{display:inline-flex;align-items:center;gap:8px;padding:12px 24px;border-radius:10px;font-size:.98rem;font-weight:600;text-decoration:none;transition:all .15s;border:none;cursor:pointer}
.btn-primary{background:var(--accent);color:#fff}.btn-primary:hover{background:#79c0ff;transform:translateY(-1px);text-decoration:none}
.btn-outline{background:transparent;border:1.5px solid var(--border);color:var(--text)}.btn-outline:hover{border-color:var(--accent);color:var(--accent);text-decoration:none}
.btn-green{background:rgba(63,185,80,.12);border:1.5px solid var(--green);color:var(--green)}.btn-green:hover{background:rgba(63,185,80,.2);text-decoration:none}
.nav{position:fixed;bottom:24px;left:50%;transform:translateX(-50%);display:flex;align-items:center;gap:14px;z-index:100;background:var(--chrome-bg);backdrop-filter:blur(12px);border:1px solid var(--border);border-radius:40px;padding:8px 18px}
.nav button{background:none;border:none;color:var(--text-dim);cursor:pointer;font-size:1.1rem;padding:6px 10px;border-radius:6px;transition:all .15s}
.nav button:hover{color:var(--text);background:var(--surface2)}
.nav .dots{display:flex;gap:6px}
.nav .dot{width:8px;height:8px;border-radius:50%;background:var(--border);cursor:pointer;transition:all .2s}
.nav .dot.active{background:var(--accent);width:24px;border-radius:4px}
.slide-counter{font-size:.78rem;color:var(--text-dim);font-variant-numeric:tabular-nums;min-width:42px;text-align:right}
.theme-toggle{position:fixed;top:18px;left:22px;z-index:50;display:inline-flex;align-items:center;justify-content:center;width:38px;height:38px;padding:0;background:var(--chrome-bg);backdrop-filter:blur(12px);border:1px solid var(--border);border-radius:50%;color:var(--text-dim);cursor:pointer;font-size:1rem;transition:all .15s;line-height:1}
.theme-toggle:hover{color:var(--text);border-color:var(--accent);transform:translateY(-1px)}
.theme-toggle .sun{display:none}.theme-toggle .moon{display:inline}
[data-theme="light"] .theme-toggle .sun{display:inline}[data-theme="light"] .theme-toggle .moon{display:none}
.corner-controls{position:fixed;top:18px;right:22px;z-index:50;display:flex;align-items:center;gap:8px;padding:4px 4px 4px 32px;margin:-4px -4px -4px -32px}
.mode-toggle{display:inline-flex;align-items:center;justify-content:center;width:32px;height:32px;padding:0;background:var(--chrome-bg);backdrop-filter:blur(12px);border:1px solid var(--border);border-radius:50%;color:var(--text-dim);cursor:pointer;font-size:.95rem;line-height:1;opacity:0;pointer-events:none;transform:scale(.9);transition:opacity .25s,transform .25s,color .15s,border-color .15s}
.corner-controls:hover .mode-toggle{opacity:1;pointer-events:auto;transform:scale(1)}
.mode-toggle:hover{color:var(--text);border-color:var(--accent)}
[data-mode="rehearse"] .mode-toggle{opacity:1;pointer-events:auto;transform:scale(1);color:var(--accent);border-color:var(--accent)}
.mode-toggle .gear{display:inline-block;transition:transform .4s}
[data-mode="rehearse"] .mode-toggle .gear{transform:rotate(90deg)}
@keyframes fadeUp{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:translateY(0)}}
.slide.active .animate{animation:fadeUp .55s ease both}
.slide.active .animate.d1{animation-delay:.08s}
.slide.active .animate.d2{animation-delay:.16s}
.slide.active .animate.d3{animation-delay:.24s}
.slide.active .animate.d4{animation-delay:.32s}
@media(max-width:820px){
  .slide{padding:32px 20px 88px}h1{font-size:2rem}h2{font-size:1.5rem}
  .cols,.cols-3,.toc-grid{grid-template-columns:1fr;gap:16px}
  .corner-controls{top:10px;right:10px}
  .theme-toggle{top:10px;left:10px;width:32px;height:32px;font-size:.85rem}
  .mode-toggle{width:28px;height:28px;font-size:.82rem}
  @media (hover:none){.mode-toggle{opacity:.55;pointer-events:auto}}
}
</style>
</head>
<body>

<button class="theme-toggle" id="themeToggle" onclick="toggleTheme()" aria-label="Toggle light/dark mode" title="Toggle light/dark mode (T)">
  <span class="moon">🌙</span><span class="sun">☀️</span>
</button>

<div class="corner-controls" id="cornerControls">
  <button class="mode-toggle" id="modeToggle" onclick="toggleMode()" aria-label="Toggle rehearse mode" title="Toggle full deck — rehearse mode (R)">
    <span class="gear">⚙</span>
  </button>
</div>

<div class="deck" id="deck">
"""

_PAGE_TAIL = """
</div>

<nav class="nav" id="nav">
  <button onclick="prev()" aria-label="Previous">◀</button>
  <div class="dots" id="dots"></div>
  <button onclick="next()" aria-label="Next">▶</button>
  <span class="slide-counter" id="counter"></span>
</nav>

<script>
function toggleTheme(){
  var isLight = document.documentElement.getAttribute('data-theme') === 'light';
  if (isLight) {document.documentElement.removeAttribute('data-theme');localStorage.setItem('rapp-pitch-theme','dark');}
  else {document.documentElement.setAttribute('data-theme','light');localStorage.setItem('rapp-pitch-theme','light');}
}
const allSlides = Array.from(document.querySelectorAll('.slide'));
const dotsEl = document.getElementById('dots');
const counterEl = document.getElementById('counter');
let visibleSlides = [], current = 0;
let mode = localStorage.getItem('rapp-pitch-mode') || 'exec';
document.documentElement.setAttribute('data-mode', mode);
function applyMode(){
  visibleSlides = allSlides.filter(s => mode === 'rehearse' || !s.hasAttribute('data-rehearse-only'));
  allSlides.forEach(s => {
    if (visibleSlides.includes(s)) s.style.display = '';
    else { s.style.display = 'none'; s.classList.remove('active','prev'); }
  });
  buildDots();
}
function buildDots(){
  dotsEl.innerHTML = '';
  visibleSlides.forEach((_, i) => {
    const d = document.createElement('div');
    d.className = 'dot' + (i === current ? ' active' : '');
    d.onclick = () => showSlide(i);
    dotsEl.appendChild(d);
  });
}
function showSlide(n){
  if (n < 0 || n >= visibleSlides.length) return;
  visibleSlides.forEach((s, i) => {
    s.classList.remove('active','prev');
    if (i === n) s.classList.add('active');
    else if (i < n) s.classList.add('prev');
  });
  current = n;
  document.querySelectorAll('.dot').forEach((d, i) => d.classList.toggle('active', i === n));
  counterEl.textContent = (n+1) + ' / ' + visibleSlides.length + (mode === 'rehearse' ? ' · R' : '');
  history.replaceState(null, '', '#' + n);
}
function next(){if (current < visibleSlides.length - 1) showSlide(current + 1);}
function prev(){if (current > 0) showSlide(current - 1);}
function toggleMode(){
  const prevActive = visibleSlides[current] || allSlides[0];
  mode = (mode === 'exec') ? 'rehearse' : 'exec';
  localStorage.setItem('rapp-pitch-mode', mode);
  document.documentElement.setAttribute('data-mode', mode);
  applyMode();
  const idx = visibleSlides.indexOf(prevActive);
  current = idx >= 0 ? idx : 0;
  showSlide(current);
}
applyMode();
showSlide(0);
document.addEventListener('keydown', e => {
  if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') { e.preventDefault(); next(); }
  if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); prev(); }
  if (e.key === 'Home') { e.preventDefault(); showSlide(0); }
  if (e.key === 'End') { e.preventDefault(); showSlide(visibleSlides.length - 1); }
  if (e.key === 't' || e.key === 'T') { e.preventDefault(); toggleTheme(); }
  if (e.key === 'r' || e.key === 'R') { e.preventDefault(); toggleMode(); }
});
let touchX = 0;
document.addEventListener('touchstart', e => { touchX = e.touches[0].clientX; }, {passive:true});
document.addEventListener('touchend', e => {
  const dx = e.changedTouches[0].clientX - touchX;
  if (Math.abs(dx) > 50) { dx < 0 ? next() : prev(); }
});
window.addEventListener('load', () => {
  const n = parseInt(location.hash.slice(1), 10);
  if (!isNaN(n) && n >= 0 && n < visibleSlides.length) showSlide(n);
});
</script>
</body>
</html>
"""


# ─── LLM dispatch (inlined — same pattern as ExecBrief singleton) ────────────

def _llm_call(soul, user_prompt):
    messages = [{"role": "system", "content": soul},
                {"role": "user", "content": user_prompt}]
    endpoint = os.environ.get("AZURE_OPENAI_ENDPOINT", "")
    api_key = os.environ.get("AZURE_OPENAI_API_KEY", "")
    deployment = (os.environ.get("AZURE_OPENAI_DEPLOYMENT")
                  or os.environ.get("AZURE_OPENAI_DEPLOYMENT_NAME", ""))
    if endpoint and api_key:
        url = endpoint.rstrip("/")
        if "/chat/completions" not in url:
            url = f"{url}/openai/deployments/{deployment}/chat/completions?api-version=2025-01-01-preview"
        elif "?" not in url:
            url += "?api-version=2025-01-01-preview"
        return _post(url, {"messages": messages, "model": deployment},
                     {"Content-Type": "application/json", "api-key": api_key})
    if os.environ.get("OPENAI_API_KEY"):
        return _post("https://api.openai.com/v1/chat/completions",
                     {"model": os.environ.get("OPENAI_MODEL", "gpt-4o"), "messages": messages},
                     {"Content-Type": "application/json",
                      "Authorization": "Bearer " + os.environ["OPENAI_API_KEY"]})
    if any(hasattr(sys.modules.get(host), "call_copilot") for host in ("__main__", "brainstem")):
        return _brainstem_ai(messages)  # with its own model: the installer's GITHUB_MODEL is "auto", which is no model's name

    session_file = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        ".copilot_session")
    if os.path.exists(session_file):
        try:
            with open(session_file) as f:
                sess = json.load(f)
            if sess.get("token") and time.time() < sess.get("expires_at", 0) - 60:
                return _post(
                    sess["endpoint"] + "/chat/completions",
                    {"model": os.environ.get("GITHUB_MODEL", "gpt-4o"), "messages": messages},
                    {"Content-Type": "application/json",
                     "Authorization": "Bearer " + sess["token"],
                     "Editor-Version": "vscode/1.95.0",
                     "Copilot-Integration-Id": "vscode-chat"})
        except Exception:
            pass
    return ""


def _brainstem_ai(messages):
    """Ask the AI of the Brainstem this skill runs in. (`python brainstem.py` runs the engine as __main__.)"""
    why = "there is no Brainstem here"
    for host in ("__main__", "brainstem"):
        ask = getattr(sys.modules.get(host), "call_copilot", None)
        if ask:
            try:
                answer = ask(messages)  # (the answer, the name of the model)
                answer = answer[0] if isinstance(answer, tuple) else answer
                text = answer["choices"][0]["message"].get("content")
                if (text or "").strip():
                    return text
                why = "it gave an empty answer"
            except Exception as e:
                why = str(e)
    raise RuntimeError(f"The AI can't be reached ({why}). Check that this runs in a Brainstem you are signed in to, or set OPENAI_API_KEY, then ask again.")


def _post(url, body, headers):
    req = urllib.request.Request(
        url, data=json.dumps(body).encode("utf-8"), headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            resp = json.loads(r.read().decode("utf-8"))
        return resp["choices"][0]["message"]["content"]
    except Exception:
        return ""


def _extract_json(raw):
    """Pull the first top-level JSON object out of a possibly-fenced string."""
    if not raw:
        return None
    s = raw.strip()
    # strip markdown fences if present
    m = re.search(r"```(?:json)?\s*(\{.*\})\s*```", s, re.DOTALL)
    if m:
        s = m.group(1)
    # fall back to brace-matching
    start = s.find("{")
    if start < 0:
        return None
    depth = 0
    for i, ch in enumerate(s[start:], start):
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                try:
                    return json.loads(s[start:i+1])
                except Exception:
                    return None
    return None


# ─── Agent ───────────────────────────────────────────────────────────────────

class PitchDeckAgent(BasicAgent):
    def __init__(self):
        self.name = "PitchDeck"
        self.metadata = {
            "name": self.name,
            "description": (
                "Generates a polished HTML executive pitch deck from a topic and thesis. "
                "Output: a single self-contained HTML file with exec/rehearse modes, "
                "light/dark theme, and keyboard+swipe navigation. Tone is collaborative "
                "and respectful — frames the pitch as a contribution that complements "
                "existing work, never as a fix for someone else's mistake. "
                "Use this when the user asks to build/create/generate a pitch deck, "
                "slide deck, executive brief presentation, or playbook."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "topic": {"type": "string", "description": "What the pitch is about (e.g. 'internal agent sharing proposal')"},
                    "thesis": {"type": "string", "description": "Core argument in 1-2 sentences"},
                    "audience": {"type": "string", "description": "Who the pitch is for (default: 'executive leadership')"},
                    "author": {"type": "string", "description": "Author name for the byline"},
                    "team": {"type": "string", "description": "Team/org affiliation (e.g. 'AIBAST · Microsoft')"},
                    "product_name": {"type": "string", "description": "Name of the product/initiative shown on slides"},
                    "tone": {"type": "string", "description": "collaborative (default) | direct | visionary"},
                    "output_path": {"type": "string", "description": "Absolute path for the output HTML. Default: ./pitches/<slug>-pitch.html"},
                },
                "required": ["topic"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        topic = (kwargs.get("topic") or "").strip()
        if not topic:
            return json.dumps({"status": "error", "message": "Missing required parameter: topic"})

        inputs = {
            "topic": topic,
            "thesis": kwargs.get("thesis", "").strip(),
            "audience": kwargs.get("audience", "executive leadership"),
            "author": kwargs.get("author", "").strip(),
            "team": kwargs.get("team", "").strip(),
            "product_name": (kwargs.get("product_name") or "").strip(),
            "tone": kwargs.get("tone", "collaborative"),
        }

        # Ask the LLM for structured content
        content = None
        llm_used = False
        try:
            prompt = self._build_prompt(inputs)
            raw = _llm_call(SOUL, prompt)
            content = _extract_json(raw)
            llm_used = bool(content)
        except Exception:
            content = None

        if not content:
            content = _default_content(inputs)

        # Shallow-merge defaults so any missing sub-field still renders
        merged = _default_content(inputs)
        for k, v in content.items():
            if isinstance(v, dict) and isinstance(merged.get(k), dict):
                merged[k].update(v)
            else:
                merged[k] = v
        content = merged

        # Byline for the title slide
        byline_parts = []
        if inputs["author"]:
            byline_parts.append(f'By <strong style="color:var(--text)">{_esc(inputs["author"])}</strong>')
        if inputs["team"]:
            byline_parts.append(f'<span style="color:var(--accent)">{_esc(inputs["team"])}</span>')
        content["_byline_html"] = " · ".join(byline_parts) if byline_parts else "Internal pitch playbook"
        content["_footer_byline"] = " · ".join(
            p for p in [inputs["author"], inputs["team"], datetime.now().strftime("%B %Y")] if p
        ) or datetime.now().strftime("%B %Y")

        html = _page(content)

        # Write to disk
        output_path = kwargs.get("output_path") or self._default_path(content.get("product_name") or topic)
        try:
            parent = os.path.dirname(output_path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(output_path, "w", encoding="utf-8") as f:
                f.write(html)
        except Exception as e:
            return json.dumps({"status": "error", "message": f"Failed to write deck: {e}"})

        return json.dumps({
            "status": "success",
            "path": output_path,
            "product_name": content.get("product_name"),
            "slide_count": 12,
            "llm_used": llm_used,
            "summary": (
                f"Generated pitch deck for **{content.get('product_name')}** "
                f"→ [`{output_path}`](file://{output_path})\n\n"
                f"Open in a browser. Press `T` for theme, `R` for rehearse mode, "
                f"arrows / swipe to navigate."
                + ("" if llm_used else
                   "\n\nThe AI didn't answer, so these slides hold the built-in example, not your idea. "
                   "Check that you are signed in to your Brainstem, then ask again.")
            ),
            "data_slush": {"deck_path": output_path, "topic": topic, "product_name": content.get("product_name")},
        })

    def _build_prompt(self, inputs):
        schema_str = json.dumps(SCHEMA, indent=2)
        return (
            f"Generate pitch-deck content as a single JSON object matching the schema below.\n\n"
            f"TOPIC: {inputs['topic']}\n"
            f"THESIS: {inputs.get('thesis') or '(derive a collaborative, respectful thesis from the topic)'}\n"
            f"AUDIENCE: {inputs['audience']}\n"
            f"PRODUCT NAME: {inputs.get('product_name') or '(derive a short, memorable name from the topic)'}\n"
            f"AUTHOR: {inputs.get('author') or '(omit)'}\n"
            f"TEAM: {inputs.get('team') or '(omit)'}\n"
            f"TONE: {inputs['tone']}\n\n"
            f"SCHEMA (fill every field, be specific, no placeholders):\n{schema_str}\n\n"
            f"Return ONLY the JSON object. No prose, no markdown fences."
        )

    def _default_path(self, name):
        slug = re.sub(r"[^a-z0-9-]+", "-", (name or "pitch").lower()).strip("-")[:40] or "pitch"
        return os.path.abspath(os.path.join("pitches", f"{slug}-pitch.html"))
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
