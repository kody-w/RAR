---
name: "rar-rapp-pitch-deck"
description: "Generates a polished HTML executive pitch deck from a topic and thesis. Output: a single self-contained HTML file with exec/rehearse modes, light/dark theme, and keyboard+swipe navigation. Tone is collaborative and respectful \u2014 frames the pitch as a contribution that complements existing work, never as a fix for someone else's mistake. Use this when the user asks to build/create/generate a pitch deck, slide deck, executive brief presentation, or playbook."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/pitch_deck_agent", "rar_sha256": "c2acb19d1a90d4915c477f1fddefcabcad75012bdd517c214a88de72936eb7fe", "source_kind": "rar-agent", "source_commit": "fa5fc7aefd3c106b635321006d3324d3ecdeca79", "version": "1.0.3", "author": "RAPP / AIBAST", "tags": ["pitch", "deck", "slides", "narrative", "html", "executive"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@rapp/pitch_deck_agent`. The original RAPP
agent is preserved byte-for-byte in `pitch_deck_agent.py` and in the RCI capsule.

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

<!-- rci-capsule:v1:H4sIAAAAAAAC/6y6B7PjRpY1+Fde6IsvWhpIRQAkQFI7M7HwAOEIb1odErw3hAd7+79v8r0qqWRmZndjX1RUkUDmzZvXnnNf/fObYJ7ybvjmx2904n5/O7wRAkkY5jfffxMnYzQU/VR0LXjLJW0yBFMyvgVvfVcXY57Eb7wpS2/JlkTzVCzJW19MUf4WJ1H1lg5dA1ZOXV9Eb0Ebv015Mhbjpzd1nvp5+hG8G4s2q5O3ManTH6KunYKi/SIyLcCLtZjyd+GHIcmTYBiTt6YDSn3/VhdZPh3iYKheYpvk+/cTqmQPu2CIoXEt+uStDZYiC17af3ozuzZ5K8a3qKvrIOzAPV7qvjYNydgn0ZTO9dtPMwojJ6B50IBbAsGf7xO8rvxScCjC+SUPvAsm8KTpa3B4O41Ay2KcwHXe1m6ovn9rkyUZPvalxfaWdsPb2DXJS4mkHpO/jW8NWB9Uyac3C9xqyoFqa56074fO4/veCqjQvYVzUceHaEiA5Q/ZZxe8PPCrpb9/G+siTj5//s0X4VAk6VsP7gc0fDfD929Aj74OgJW66hNwcLIFryuM3/z49398/00BPn/z4z+/iepgBI++ub+OoIFUApw7geV10Gbgeb+DeGnB9z4ZwM0a8Ch+nfTx7duXO79/+7d/q9ZgyMbvfvypffv88xEL//H27cerT1kyffvTN+9Pf/rmu5dyP30DPnwagaH7b7/7bWORvrXd9LH/K3mvnyGZ5qF9K0fg5Xhu+vHbf/70DTDtNI8/ffMjEJgMQzf89M334CPw6hhkycdzuRhf8QcEPOZiAHHXBy+/T8nw49tnlf4FVPhKiRaE7QjU/+fvNfj1Bp/3ff+n1++B/3r/+3t/fvz972/9p+3BHBdJGyV/EvDbi5eI3xxfJ0GcDGNe9EDsX4h7ZftfCPt4/D9pMyVB8+ervD/8n7b2QxfP0fRzC8z8EvH7MPj92z9Hw581Adn0Z03eH740+V2m/94Q//rarf/rjRjfq8ibJMkfmToNQJH5FROvpAex/9vqzw9AFCivk359XtfNzyBvY/CCDUCGfxX0w/6HkAU3bfqXiFemfPr5PcN//nj47UeQffeHGA9WsPrn1xlRUNffGqolff9ZzB+W/qbfz8k2DQEw6Cs1vgUi/rDyK41BOai//bzzq1XJFiVAT+b9H1A+fvyvjvowxZ/S9fOC/3Lbz6BqBHM9/fz50W+X/9o7Rg6u3K0/NMmQvYrc+5YRlFNQvfdXGX3P4nEOf0iLpI6B94q6BlndvnLgN0Hv2+P/9tQvS18xACrpAjL+i7afiilpxm+/+8NdwEULcDwoNyANv12+f4uLaPruva189fzj6PcArb77vOYPgn7T8O/VPz7NfQyK/LfLHzz26hz/3T5wueWvIvVjwe+tSu41aLbvV32F/lRMr0b86iO/rQrf1/wM6uJ72fv7P37n4Q+z/f23yvGPP+j29fZPQd8Dj3yb/o3c3/4dJFj38tm018l/vGdqN/y4BMO3P/wwgaj97qdv/vOfPwPs8e2fz/juX/9++Nj+n3/77q/1+ShG/8+0+fexD9q/VCSIovds+JMqn8W/KwI2/06NzzYHq37+fF4+NTVYDcz30zcAX8BweAafPpVd0X77tUrfva7wO4O/vA2WCkDi0Ab154b/pXuD0vhXp6ZdB5Z/Pvy/OvcP1eg9CPpXsP/9z/b+/k92BQEMgnMqmuRT263fvtfn9PUVVN//Tb79bw/U2n+8btP/ds57Nf+ft30doi/DvbK1Bw37q9r0dQw7A8jKF0aKi7H67UX3ji/BRgAe/+P33eGrV59bzEcJ/lISXi++HPZft6X3Lv/df1vhg+Ej9brx00vmp7gYXgK+/UqB7/5USj52/UWGAykNwIpAyPjtx6LvPwDnz131H+YwJ3+Q9Y6bOxDiX5/36onrqzUCyNDFoGaCgJ+n9IfL61YAqaZ/cXD6aX3Z+NuXM/6bxvDanvz/g8vSn75hA4D945df3w9/x7U/vv0z+dcfAdlfHfEHjPD1geMMUnp8Aa4/AZP3ePjx68j5H8HLfxslf9r9XllBx5kBlgCbEfRPK76049frL5//LGZummDY38HTX3jrp185Wvw7JgZi9t/+7Z9fa/y3rxX+23f/+rd/e/u6onwlEXAi5Iq+/f2Xf35lnX/98o9vXwztx8Phd4+/+wn4B/z5a1EqiMhXmQkANelWQHI+vd0BOxnffjF/+dKJXlTuF/3j6+9I3/f/lYLB8BIGaOsH6QNh85n3JZ/+agcELAdg5SvffkVAye8A2+8s/nEhE7RIQgB1Jm7/NoH2Pq7J8P0Lgrww/Oe+Ob7lXf3Oct852/QDuOlnfvX9Oxzau3l4AwuDT395lffjqPzlsHd2CZa/gVwHJDl7sWIgDVztXQY5BC9skTTfv057ZV/1FmTg2af3Gvq1xD9HIqjCwc9jPY/vEQ9y8hUiP/9VBvyZ2Py/TYN/fY25v/vmX4Bith/gGhSNF8P8X//rTS6ioRu7dHozQHpMbwNIEdAVXnluvlhx8UHEhxehHosQoJSPdeCoMnkX9Nalb7/8nwPo6Yf3oP/5/UbBi7P+Aog/2NwNRVa8euhrwPFT+/7qJfidGw8LsG64T8kPIOZ+eH142fqXP4r61O+/fAC7D5KuU8JbFPTjXIM4A8o6L098qBYF7WcaDrhYBxD7+zRj/P41aujq5TPdH6sXTgU1HdyiG/aPWcT8Atk/tb/88ksYAA+1H1T7+PYxhxkPYMGv6rz98AO4QPo+CvmpTaK8e/vbP//1t7f/6+2/2/Uu/HXGHZD8z6YFGt4MVQHhls0f44z3+Arid9P+81+fzQjEgOryBhxRAKj9sRngjOqFLT9savDEDyiGv4UJsCWwY9N3w/tUpJg+vQnvw4gPfcGhr1ev+UjejROoUy9ABjrT/h78P7W/WvKVOSPgcGO6f/+ajLyf+kv4JQV+jsDyX95k6g5itKtfOQLUfF8ENndtAcz/q8d/G6/8bfwtiz69Ke/Tmhf/7/Mh+HxGGnz4BRSiL9uB8OCtTdaf2uLL5OfLeAlseB/OFNFnl/7wPsGKOlCw23j8cnb2a302uwAcPvzUjp+j+JXrYGMHVNnfsrmIX9zh//gcUmPezaC4vOyXfCD2z16IP3vlPQb/Ima/zLS+NIa/nNWNrwb++5HebyOl8V30/T2z32d/dhEmP7yPhH4wALhqfiBfBBZ4+YfHHNTFtH/u2K/p3OHD258L++9GeT+1n2d5X6Z2oDT/cW73MdYL3qaXrV4TutfIDZBN4I26ADEALPVtBLaO378u3ycv1AskvgrI549JA9DEy25Lkazfv+VAnQ+Vwm57vadM4rtPb2r7wf5f7Bp4ZG/fZzPPzzHeghbzPkX4P97u75kFzDUmDahFH+8/BpYf48602F7YJQHx8bL22P3U/jpOeL/Mh5nfvQ1q5whA3Os2ybvX39Hxe+UDd/zx//usEpTE/pVec/vyBtj4U/v19PKjHQWvEgru0LxLBnp/yQOQH+NbOcfZe3zXb6+p3/yCZ4A5fPMx89wOoEonAcg9IOADw4VBXQVt8Xz328ejtO6C9+xPsu59zpVM0afv3i9ovfDeO2L8DbP8bqj5DgD+/b3t/OdbAOwCwmB6+/cvI6///OigP33zHntg5697Xg0SpOjnnB3zYHhpAK7ad2NQf//hp+m9n7+m3G8vVvMS/Wsf+umb16SzAOxvTL75sZ3r+vtvXv3s64Hoa/b5ZVo4vkamL/kJKHXJ+7cvWr4+/36G7uTdV74CXeCl8ref6cePb3/7qyHe374Dx017/9LgNQtrs1cn/TK0/+MJxPvzt5fGv7L7Dzr4V1K+6vd/ISoE7erVxN6p1BdhH1veg/7TG/1F808fvTcZD/8OwEX2nz+8f/30Ig5/de7XQOHPBysv5UHrebfUx8pDAWK5+MgEUAxXEOLtZ9z1V/JfXv2zXBM8PXRD9hakoDoX76H69m3yKfv09rfP4fCZKv8aDX9t/I/R7Z8PoF5d70sXfdV85Af07TV+f0XDXysKMv3Pcn6f+V/i4zvQ2j+aC/iwFCNYCyrgX0sFefNX0RdMvw8/cAjw5WcTFF9GDX+dO39lCnDWl/n5Nz/+/fO5//h1WRe+MNq7w0E5/PhdwT8B3ZuCFwz9nDifYRxYDgr6D+Or3x2QTzA4DHz/aGTg3V8DvM+LgKoAdrwMhwZRiFxjJLjC8emKYNHpfE6RNAYmjIIwCuIzBiNoGMcYco5Q5BRcLnFyRq9HPAnP6StHRlBBohdXa5ridXAaYGl0DpI0PkYIjIf4ETuiCAzj8fGInuJjEgF1gvP1t61V0cafb/Oh5L/eI/4z1nwvEB+X+uc3IX4CK/nTKBAfP9QBsq/oUSgNN/TU86WwA8QnaIVgNNMP6dA7k865Od9p2754ZhqoW74HFkzYGdk5j4G0SV/waNItKXa6A/ab21HhaNkJY29SHSllrsDLHepNjEgqM6Vw3/ZrRIip64gJ6ELzocSaNZaYtwpKkkY7MNfjYefTtT3meNIKpcUjGPZwH7a5bEx5fxLMgXZPuqSixGIuXU6Z100WlhxOqN0QnxchJw8Giims2tXUowmlvA6h6cASvHBghH7gvTlkKVs/VsVy38yoKC1NU4PzCp/9dc1c4KLNmn3PUxsmnOETKMrJ7Xa3G0OHAvQsseO13LRjtrERrKfcRMuw3AbC3MvH7TkvrUFDyRGCbs/70SgbXFvu5fWKhoJeVE3wXB5hg+gnprD7A8If4ThsNl6lYkqKdmZiONEiDFcqtzgzD87lVK53nTOcVsJriMiQSE/wIkLV+8HVdv6aQxNZnUek4gVXpFZhPGK+GpuycfRmomLQYvBPy70bDPqEIrSyS2jHrDLO4FEAQ2mZU2tV4ZdU2JWciziqMkgIAwqbyGW+NIhyvPBdvEdQUq/RXOMrPklJc7izD8Es4kM6EcljvcAVP4matCju2KEimj0VziKiBKBtDpxjM/v1JvCLKigA+lKZlc9iGC8Fn8IE10+Yl9rwRNjaKjch/FQ3w4InycmyZTFp1NwRaBT3MJ5xdI/kLT6NDkVfiQ7xMvnqs1SQ5CZ8jS83TpxvmCiEeqw+mLAQg3IoNzJ7JieXHzZIaO8zGffw1Mk9W/ndaBISdCAeMMIpMEMofsTfr4fDEOdO7HOsjkCHK5oWt+up06Pzw0guDno5mUfOeIgl0Q2EwZScRJSQTxALdlaftoExzDIvm36cytNuqMd7q2lYiMrHQxZr+IZH577Ulbt6OTTpTOOnsHxezpUJqQ0lLg6LX3S3OTGH9qELhK1kt6l8+vNKuqfMBFKC2T4bbJ0mXk5gozFCTNQo91V5xPj5Ovp33PJKeT9ZibUmgv/U7pVaEOyDbZm0WHNVZAMCB5VY5KwIuqwEtK2xkT6qeMGXgmxkF6CKQzzJFpNxHEFOzJS2VyjOMvlMIOvpFi3uhSuoTlR8kimWdEhXNt8kT1dpNqNDFR6kGa4KM4rJu3A+OZ2lIyoRQWZKLH5mRxdK5zUjNPT+TkLN5VqUlUlRuSYf8jNVpWRm07JzvjZERtFuBmk7h5ySRUsIWZhx7zELj6vg9ULGtNGmna21Isz9JvNnignoQDq1WnIqdGLQjt3NO15Xf9cNc/VGkiEvrPJgNQrdnJEhpPomDHgyQ3K/qhojtDR10VchEJVeiD36fPSf/CNICGiMHvU0eRoaneTudnCu3WOhWYrPV6rVsoXnrJUYFz7uJk6Rzz7bXmmDG0vCi8s0IKBLWBj6oBxU1jxpRODJvXmJDH8+n1x6QFt28iquUx6O5lYSzh7XbYtupNxuPZZHktxpXs1aJ+mkmhvwQS7TMJV6w7wcOCa6xUw3OQUS3nNTvzUCs1hWAnW942jLsnpQ32NbP5nP2w3mivskpSyxaG5HJPFjux5kbBclytkhtTsWdMfLJHMtvIpyrfN6hJ43iSRLvqWPVf84SfcL6UyrgCplNEkn+Q5R/ANfSI33hoa0RkXMB7riVXO4MaKfomffDRblCKsZf9iCp1PbYhzfs5vm1vgAU75/JiJnJ+rTXt5h37KIQ4tcK+ZUuSUNXEvRPctAvVcij4tOkAV1aJfk7NBFzQZVW2AyLj7ObOw252YuTLSOM9HiIjV4xhzHVCWK6VVnnmmqKisQwbfr4OPtcyhJFk+cVVuYoZa6NWKsw3KqZY65Y4R64S6oNU+UUloMJ8f6IhOQP+rKyZRHW3Fs/4a7j+SitwrbYcT1ekPotPK3i0eortsWisAiFQiE4nhybNAlZLGCer30fErBp2xfMGbgHuaW7OX86CttVGIqWuiOGSx+jh+T28DSwAI06dPVyg503QisYkzhFnr85KkeSnAnv+SUU2xJTIM6beG49prW9/oQhRzuT0cJZTCiO2BEru/+vTGwo7UnHXdcT01K1POR1IMgkRk5l0NLgzr+qtP1sKqySgSsdBp4LjjEDd27EOW4lPEM1K46bFUVqA9yPsUmOXHekzwdc266N2pKRBb/MAvzQvMLfCGyYhGOFwGdLhGykTdOJ2lYQ7pwYA6mILPjQi/LYRwuRq1OvXYKYUw9Dus1OaQ4pO5S1hHkbIK/0nsAe+Y9ovM7LkVTcxwkDSfsZLuz9i5SPVZ4cXQTKFQgGMQQKS5nd6PPMpxKtao63Eqp6DJ5JYRS7cPt0W3Px0xzsmKYNXLuyQod5WnqtK3D5MA8mTvdF/vm86Jg6RcNo4k142m/DLQLpXlF0vUaqRCwQXKNU+itYNxCvEqoa8hJa9YOVyxOpR1XXB1/qgkhVcTINqx8NU6tAZq3O9GP9FhSajSt1oNQjasWXC0bhHOGdmaZ06e60A6EpU47p6zrwpBVIjbtSu+M6gZbcKUj4nARYwKhS0UR/dwBtVhhppg+O01XDGGoxQTJTQUPrzbFuIg2tOjc1WlGpoUBC1dB19FSXG/xjeQpY9Koe+CFCkrOpGb5O594N/9GuBnquRlcuQzhCwy2895dssv4QpNdUbEk5yEkbZNkXiDUKqVUB6CSH8wwC8WJjHg8LN9pqiaEhcjBlxsHKqJ4gmTVY+7V/Sa7Nw3iLPpmKLrJCfw1KHx2Zdgsc/CKPFCQCwoifDwJT5ZLalPhfY6iCjXNjsA7AtnZOYUnycZfTrqlRRf/iTPIc5d3nm8S9UhxXAITrcO5OztlgguRj/uKc4vGUls9iif2QcjY3bxCF3biswDZVtAPRWabOMdqRaJEC9PLkAGu8XCiHgTDD4KbyZhGWchWwkSfnQttzGlnDLho2pBptS8nnm3m+cyhpMU81G3zJmHhseetwQiPZWiSIi9tJ9UnxjsK2orot5F2/FqKYNziQoVcL/ItO7lK06+5BhWlUuCWGCtY9RAWgaQP3GzSlwukuvmxofrJosybjR8NqsnPUFfWN5Jmlo7g9Sv3zHLiaHmgusNucSMzRDYTAXH6IchyT5u6O/d01oQuIulBPJ+EltVnkudvTmQZ7kDMhcytSmsYcSC0J3EmZM/E2daDHzFE3/MSyTkFvZe+NQGMZuTCLXZAiobcmNyNjN4zQk+8gKbFxybTM8Nst5CKSvgxhzd2NHB23M+bjdyExfNo79ZHF7sU1Di2SZZFb+khO0dmIXmOi8zDMc4fj96xYq1JWZXHz1oGx6IN3zzyukgE1oqDIbdpf3dt8VgLuI771E57gP0ea9e219PkqHW155kh72op2FkfeZpyNYcQNdf6cjMayBBY93G/HQTS1fQjDbfOLpIpQ4xPMYkeO9sTUIRK8EA4KD2uBLfEhlUEz/pQHHrNCTTSUKODUOkihxfw6WjVPT1gqu44ppjCqHZT/BhFs2CxLueMfKx3hbnXLnqGZUbsZt5+QrHeTByCP9q7QxPVgF26U7rgZ/W4jce43dBrUmHjyHhIxF8s1qZYm3toy+1+tkgIkbJCzqfm1JBJRzLSE5YLme1vKcMFkqf16GCGnmx1VhEKRnQH4PoqNLGiCkiQ+XQJ7/0mnwWA6HJGqqv7XYOJhZ39lToKOfPokSQiout6ejz8qxCP5/RpuofzbdmV561ffAbvTTW0/Q1xzStGtfR2lFaUVEHLtOWMJBgqbK7K1jJ9ZnkUkUq38UQsR7oVAC1yNiRWdcHXdmulzQfgGuTTuA6aLBuzT89bzCyHzdsqC94MB9mzKOtn7XJMyulwpWNOvYK+qB9ULYjpQJ+uhqAcoDI9QPfkICvL+Kj8ODz29wazpVB91M/ZgucRcziFmzYOxKVQHVoMcIHFOnYKymnqSNQkq4Xukwoh8kwFI2Oxoqi48q2yF7UF/5htdxt1H2Ll7eaZFgVfn0PXyZieIwZeOR2E0Q2MtF10aqEQDQGTpG4lq2eRQYZ+roQ8pcYjOZqLfi+YgyemvriVJ8vLpO12AaySuHXH0sSpK2uNmJSRTf2oeAXucfUuGB0mhVJJhiUR63frlrnPet6xNcue3NLkl3IgLYUxI7eVaaQkEfKKhJQ9afqQEtN+pnEhcGaFj7V8NyWXYy9rjHveEJC9WfG1kmUze4pWjAvoPMrIgJorT7zWGaz4w509mzpxFDuC8AisuHuVh1t+ixWyQDTmw4MzX3TCTEb7m8McjY7LFpMpct7JZ/Z8bmdJgsW9Pd7GfbF5j9sIZyXL6pAn+BH2jvsDwwzdHWhcL3pAx2vcVDKI8odxSGTU8B4unMDiAddqlfADSmVF9fx8KLc6LtyMODCibtvJuLp3qUPyESqOyHJjsGq/OqLRtTZW3DykuFd4a/VErW2SRrvI+WTpCxTend4gtxP1iFlLZyVFeMB0CreYTTMxesnP/NivFg7PJwuNgickStfUiE1hvTFuZKgPna2DWukUS17lXS/zxxoRdmWvD9uHW4+KnykVdNvhDD2ru3aIGcV4YEVyV5p2PDdyv0e5s3IqZynVU/ceeQ5nlj8gDrWFmpGj0BXNEgwSw/4qMEMHSgNf63ZcKfR6u9A9oLy5LEl3rKUQpyKvU8NTK99lT8y3yJjo1oB3PVDfkR205tE2yYtjoqROP+iuupecfqmVEyfg8joKFGfxx8uxZKGClvRw27We7HoyTSb4Rl15bFwWwjxQi9qVoAqh41gtaQ24IUECHBTLAu2sbU+3bQEVDzjzkJyhLPhCuvKphglQcuY+T7JRY+J64wrHC3aubKd7zgCoYCkPbmMrcSCog0Ic+C4imygA1BQ1rIdoN6Ol04kbPCnPPeDIs6HUsOapZYd41OGbrmfgSK0ENsU2mhLPdX/qa0lw1hPfbLbvk9HVk/i6LyTEyeIYmxmhAE3rLhkrjJ7y2keugtSwbmLQNKCrJ77GHyxBGr7qE7Kychfqntn9HDE+VVMBFZswZgkcuweUcMtkmnUJaSTPto0otBYvlPXYkzsgaGaPkogdCxkULILs9aNfWPX8IJ86MXszCZFT206o5bFbgslqt18FF9DACeAdcjitLaOwriEyUVAU2sAeSHJVawNtCt5DsQ5HCLZ+UKot2ITEdL0URDBdPqDHLiQ9GQ5X6dYZM3bmr6xaOwWBVCJ39JhHuoU0cYKdmlKPI6U+GinIT9mIMWKBQqxBSIH/OAzBDe171tDVhFWOIqHJZW0UeMJE6xU380wJqBN3YsmVZviiksusyNX6WMOtaJYZ+ugWLppxKnGlIcZFe5qsopfguTMZUcv4LIf8E3SduAZH2c5iIlLl7k+P2Csdz3XnIpc5j6FRlEchFJTBWbHzbU9NNm4P91sWklczDW4m6HJxoNa3m/tauZHISWLEPK1DBca9qbOk4ZZSLcHAOHIHUlqDvcbEuTOG2/FpDkHgwts2CPhi9GffYpwufApKs6+BqkRi+ox8/nnRefepB6A69vaMzOKliLL2oIg9Wd7a5xIHnh2gNpULjiF3feUSUUsEsuerqN6jotxWhzp9EpGHa+QYjuMpyu5mSbNdxd6xS2YuUeDHnEkQlUYDwHDkCydcJYG3rM6gKR82bvJdBpcUrjqca4soZaDJtoSVMykNjTeAJYktiUWnt7HMZwEd3A2VZm3huQP0pB/TPGaMZdk03XdvYTdSIqVePVfyCJSiG5DqfT+4Gj/pm9NxMLX3seWqVq/v+hV02lLLOorHaHPnNQjF0LtCGTkl7CLCe2bWsSfHUmBdIkCI69HN6bKDtcYsZBI0VRCmfcPOw/O2kxKiWjD/aHTBCnkAScQJqW5x3jLPNr9sRFyVoNgRO8948+4U7e2ZFdCp12WRivWqb2SmYWYeVQmR0D02ISzcOzP7ChfNzY5uWH7mXLgKVi44Vkaca8kzz2pNbbOHOfo5aQEyJ0enJcphS7LJ4WE7DQWrCCj9SYbpnGbT6Sxg8lWieW1XtCUq2/PRyW+y0ZAxO09hPBfKULhPtOyVVtxvMNxDXa4BQj2qGSA0N4ne+5Xd/cygymyh2DkicPEgqbG4W5C9kGKwXZbKOoSnNuT8c6JtDiYck+0p2rky+9x6rJy+QaRSE1fS7W0VUrT1UrB8w8WwaRRddcthdzMuGMRMuXCK03Npm+dqOsoV1JLkJozQ/VYYEbNBgCswJsJS45GQWrLZ9WxzySsX2WX6ME224602LibjMh4O8fkOWznsVcDQ7Lm70h2klM/i1sQjv9eONm3NwGvkshGLk1AUe/d77KkD/LUgK7kf4sNFv8oWgdVQd5MFkyYg2lCXjOdiCWGzWEeHTm+hCJvgqvPr2roeDk1qWNC6NTQ9BpedCLfQEVVjdaqVV/vIObm+aifh4hKWrgo24/Jdqtrw4W4flIg9tQ/oquTVVDOSTD1OqimFKINKOWEbLUsWaFIXqnE0CoxlyacKgt06qbstj8DrzD3eBPeq2pHmm+OzREQ6sWnLV5WbvV3oJ6vXAoi+JFIEy/F0TsAuV/209AlRrchsPHBCZGxFCD2haOZd7b0tXTgRw/iTTjp19UTWsnb8rmkmubKq6dkH3XTEhGd6bj2MlnaDVQI13jbxyGmdLuRTpA2O1wOafq5bxtTzyww/i9ojLuZpY3rDN9tbXWARnFrYWlvnIqDxZBebyvHuWHDOBszvdOPZns9McVHL7syKh+Sg7p357OpX2vKarO89K2hHt5BDFjVndu+QyiGqgNy0vveNojEryl53lK3kRfCWW9lwZvLojYH1unEdXIsWR653N00kHUIL7vxEmPJKPD22Q/toTrxnRAThWQvbW3UzoyJy7bxJzJzBnBuZRtVEMesER3BYuiRbZzKMkd2oiS7vNR0lHY9sAizErSJJDgiXG5QmPAeStuybk7IEtAbw6DH8zKTTpJeq6PkwPSXrnSoHoledqHTbW6lwB1p3Y1nbgh73vSySwgsOqIY182SP3RCCttnHGV7W01FGAxdjj7jBFZVrOZZx0qnegiCMqgGPFbF0tVB+IKStwJLeyx6xPuIF6eyHGsYh0zCCl9tjWSRPWWnh9qHv6wrh8M1/XqoqH6uSWmB9aBcVlfUmY1OcBHjCaui5NHjelEwQvjUvkXHm8lodhtQ5C2lFvXfJ6ejm+y1I9AIU6zZkg0c4G+aJQYrVkmYxVbzClntPFbBIiAgf8BZSlwcnazlxPk6VmIouAt2Sq04Gtmtgtl9iQmoeG2KXiSEnSRQZ4Jux9bk5Ei0proZYUirkPCgGzyOYzHV7udt3uBi4U8YfGhUReZ6gCE7Cm7WbrdFQTQZJoDHjJ9HmjTraODtqTrp4t5Ve7jNxqx7q7Un3m00228ATwJY8aEhXTbVzH18znOS8U3msSl3EhJGXGZUg9zZjZk+7YncOYTsSPkNh0EqK4TyOkRUzMk0908ySZfO2MzypBvBD19HNMXdpHwgbEhhE4+TrCQW9zTJoBIB9J2odSu8Vvx3OKbwsIUI71jRc0oqJwm2Ojgc4XZ+r1RjITIEK2QI8Pd+EtJ7H4C6dl0NxtzrbLN1TAl2GlJmdSuMYulRTvlNi5mIN9xXvsovcE5EUXIujEmvmGFVnNaVEeTEXBJayI1xvGcN5wiWMlPCpCDy/jKa/ovMgQ9xlOkZVj6aFcgAFUpQd3URgZQvvMDe3h8lI42cRzwHLMYw2YE8/mPzB7N3RnK5DP8PxjgVcDC3ZOaO2MmT0YppP5aLPg5rfG9j1WbzKqOSSNtkFV6/wfIHOVNOos4kxR1amqvEBBaF5d4Yq9X3cNF0mGnHldMTZM41FA3kFUPCiXtKcu2ZJrobUvt5ZwLtDBtTAxBMLR1fleZ9rcYSt7SysvVREyCHk4caU0so17zpcTw9lH1vZi7GmkSINFNDn3sixP89tI/CTVZn+04yrC4QNo+C2QaxvB0cTgnaW41LqZEQM8HI+s7EZnLhYxZnaFkR7TSWBOlIoe+pPXFgEXiwoq5zKFm7IzqYmnsodmtmgXbsV3cty9KHN03efNKhcQiHaTAe7ecqkvi76fkrvZ7IlnJHhx826d82VNTTFmM3mTuhdfoxrNDcd8kCuw3NhALKUttkKyz0d466p1m18nBnKpgFmf3bJeKB2uslJfzfrZtnpszpwhwWGL9CgxYVzkw+eLj6iBvQvx8rs02bbaQvfjecBFm3bO122Bt5sx0Gya17UUd1tutWiwsMYjruFObz1WA4tn4tQyp3aYhkemlXeK4fTfMayiXN+wZygtCy6lqAlSuDGfuKT68YqmxPJvNAkVm1sOo7mlc0Ok1vbLtwJrj4dj8+z33OX0+Wcx64Ll1FFTR6B3JL2Fp278a7fKF6+r51xj+3keQn6wxyW5GJfjXL1T0YW846FU3bWT2t46oDBqVCpG5CFUd/aKuVIHNEMg1iOFeCh9dM/PacypqHb7iDERVWhpAGYWlgZdHCwpejOwoJjQwPBQud0Wjsut5y0q4FxZiT0tStQ/G7gNd1bBgSBgofrj/XkXzF6uLuRi3FR/GAQOyx1q8RevzU60VeqZxY1w9LIrh5O4gnz1qQ3+0GrUke2CmLesCC7N8lRdI/PGirO9sHHDWGwU+uglPqhydTr5MudZ8MEjTEZ7eh2djyc2oPGibg3hIfd3wg0P5OjphljeLguh75Mobo/EgnAidjdSdWhQMpAu9+cMGcvve0EVnHs58zW+hQ7l3eWszFMoOY6oWYdybysW576BG0bkteXqrV3ExrssrzrhbkHvhAzq/fEG19hiOtqaZ3jN9Im69FolPBk7D2jJeiMpgkTZ3qEu8f7hVvVxjNvFYbo7bE8Xh+Wsx14M7Ykh3qeKaxK/Msjw41BWWr/eIvJ2nRPRJ3vm5sACNA4zJWhif5pQRKHjZqFlRr17Dp8kqpr1JHoLQ4jOW+1ouezeopVq37cErvn3ErBkUx0IFPDFWW7CTGJjg2MIeaEBoDI0Vi426c9Tnouj/qta1wDjjJa15tjI0gPWz4mBVZf6YvRZoJ+w1pygApFZBY6Qvo0Dw+XrH/mV849+feceEi3cRIOYpTqzeN6bp49klHB+WBfsuJA36CyOE/rAJAvzhfDxhkkrmc7CvoH5nN3rw5zqinZ2BFd53iaJ+eRBzG3+sNFvkQr8MP1ivd0vcXzZDtsFB9kb9qsLq1pZz3BCitY8gZ3fZB4x2NxGYpLo9xMRCmOLTtxV54bSahbNKosd3OT54a+6mfl1mH8jaYuA82KxummNpvMeNUybuQJfdrifTAVldToozgCdPfwJdU/sIxM+t1eMzcp74ihvpN2ucYNt218OEGHBWKv1rwgEoG36rPYquB+fs1msRgXGjO8F7q4m9UFQeQyltr0WaQXSdbvXLCEK6JibN8W4xlKnEP/PG6sexS2hjF8N7rUoBfRZtCutHb0T/TFJ2V4cMznVTW72USQ+0pR58NhTQ/P8ni4Ugcg9Y6Nd6QLKZwr7LCgDuxNCXDLCDnpXhXUBsHrqet0PZC2CrUjb7zwlriGR07Ai32N5osD8Gj1cMuy2e/8rVeq21HT60mjp5TsYVxLRFhBzVPDUI3yACatWSMWdBli1CSShaejRONT7G/Hsh1FBgtjDYdupuwiOdoM4WW1FM422/4Y8mx9J0DagjWNCbD2nSXOojTI0rZM+uNuz+28i9GowU9C6sbyXlTs0wY1+Nmp25Dk0eTYjl2XF3kwx2GXDyEjXmmmNUSXum0TtFBw49Ed38P0xj07nFBS+hofoZoOLmuniDv3tLwloL2sDoebXJEKrnF0BDHOUkITy9rowVkeaAzAFDntgOlv+8bsffbQGjgvRjRBRuoYdfv2jB2redbNZSuYMjBTbtlN72a2ftCpe2QQXindWgpVeTFl/CTLBP5IzbQC+IZ5I8tLnAmUmoUx/JBdaNLlo7qhM3IWAq6qqWgTOeLiSsfhmj8eydGBI/4uTA8oZ1ykF4PFmOScbbTBzDBcv9kH8azoYtFcJYzb78ITxUlXrdrIxkBkSDK0BI8lPPBSqp7kSykEMSppm4i2x8OB5C8zBxgMv86isRBoxF27yKhFU/LO642U6TUx/EgIqlU79WJ8w6nSFn2LOtCzdbygo1ZaTEiNle89EVbAhvx0Es1B2yCpkCLJc4qTW9PI8xKyOHz2DBCHpSHlKVOzvX05yW3jMwuq2HeEXDDPV46IxDhOpxjAsXS6peYU8IfHkffnlE7iK58e50EJF/2QJCMXP+WuzOcroI1ToIcunTlLY9wKO5II+s4bAWEG4kUhnodtXsLnFeIEtb/tgFLZKwPwGyVdQa92SLIkXNaDFCqDTtdkKk11Kh+BjkYbWYTk8ijGve0ezPMkMAfpKhv3tWJ29ADxC6Qesmo8zPrjZF6gJFSFdAosyYTE6opCyBXqLUB8sQtlRkxl71RM6OpmVzwBPwUgOifXp7NjyuM8slHjn8J55WazcN15l+x6XNBK1XNyMcYnqmJLPB2EM7eLrPyEnhKBaRBjQuVZUO4i12QWN/FIIu4SemtrMhDvnOaN6+s/f1BnVNFRbLNaUNzS/qgR3oMn9eueRUvqTmHKb4HOs1Z/49FHjnL38VreE1VMR5dHM0kkjUtBpAFzWzqsU9ZeRyKxGxnPrVp6IELvcuxBaXsG7sFIoNk3YQSiMC3Gc2aYcM2pp17qSYWvetFARli2nGseSSYFxeY4PqpuUHTv0SESS+/3cq1gqOqC+ZhdrOswyvfbtAwCJZ+xk9dGx0wfg3q0z7WzbfIVU1cv3dekTjb7Qh4IvGwRF0OR+814OAo9XfAq5JLJDzxloHbdD0hFiVxWHSKnvBp9tqs0aCxNms0cAORX1Ghv2E0w+yVikGYs5rWZnBwzuOHKPXy/Zp2Y8PWmCs3D5CdSQWWy1lGI0PGmyDuYdU96Ujgle75eM2SrGbQS7OFGUa7xoB+UocubxV0SQqC4u2Zoe5VwrPXwrgR3hxLcGzODVP22zi6Y9OiZAxo908FCZgVToyeHe0+eovfzJUpSq0qSevcsFJ8zDt+XNGfFXOoB59MG0dlBo9N7yesEruW8ywD3PlJiDyV9eGto13fFQJ/ZQ4RlXH/9Lqm+xF1HA/KRaOGN3YsekuWI6PHpqZNCFdukt5lbQBYtfANmaXRjYJrn+eImCINLpZpFt6EfSZDeeuPXlYPlsobpN0lAcuY6XseimBmn8OjkiAdwn9225+wD5NnYXnTNDlc3nIvTlTkJtnKYGnxnpnwxXVnYRVDAL4166qqY7b01g6yJFa55IOKhdWoKI4e8HaFQwB/aUMTkfUb0I5aAzuAwEzOmNDMRmT9n/aU2VypddCs44bUnSHDsUrS2OG1KYNKz1Am3aZol8wRujNQVa+wQ49YeuiEPTr7cB920Lo/btHsTzLtaLeG9YZlXYV8sWL7kvpg4RH90UNDxnyW+VEdJyCU7KqJR0ZxZgo8ieh6bNjTCYLzbZ2chE9bGBCtttKnykmqQHGfhG1qJNzZb+6VKmFYD1xU4f20bZ3DFfSjS89OKZ1Vv0OAcAuTC5S3X4N0oLiwfISCPcdESnZEDtWI+Gcne3H0ol27HtqbTovdg1Ee8Eg86lh+pYHiWD2p/yr1vKKjaqiKjoXdfdtqjUsdHhK3t4nh7Pl1YwcvJE+tBK/s6UqJC7C4lTj4WS09dsw+xnabZ8XK7V/vYgzQbOfFBMcjqrve6cMTDiDkH7ekuBuam8NJXFqQIu4VqkSeGSopYpR7eTF+c8Rhz8CB97BS2PYLOS4o7PjlTgFpHfmSfsW+5ZThb9t3uszmX50pKmgf71OSMvd7nAu8qIbQpAo79Pm1vfM+VJpt0/XK3ImQMykW1zsdOlPCWmkOxUSFXOPsxPqFVW/rwunoIcjDbZkrYHDqMK80RNR8Q66m6hgTXsMhwXeBRnk8LbJ3PXmYGWHGVhpRJO97WhOcVJS0Pv+792raiAh1Pnk5BprCper/dCuqYw3Vn+KddlxqKbryzX46Rpe6Irgt2hV03BJeGNS3atMtacX3WW3HBH7r0ZCE4zYZYu7dHzhFxf3QpY4m1RpYUSEpjN8cFpy9S6bnLUna8Q42BPkyuJFns1rJXJ4hF33FvB+l+vx5ya2CHxgCM/iwjYTe2WnLPIOVcT2vAWvd4dfSOhSfKyNH2UTLoVMxyMQNOVAP46CDWwEwOPDwViluY/GZh4XSVLOPI6uHhcH5cLU7UIqje8z0PEFR9aD7sP7v1qvvu5Xq7h0IlOSWNUUiHHHwhLELqOul9SE3XtozC/XJ9DIYr9s42ecX9kJ78swbTt/Jk00vmNhfi6q0iv2qpLLDegwSKHx7m0tfGhafPl0xpUzgRWdAGAIN1tJvs5nNuBZwUJD16OUqDAGeDcjpP1uB7Hp+MccCntNs9uHsCHcpWxPa7WFVEKYxyEmN1IAc63rb6lICrxRs/t5ejks22dFMf7AGZHFY4uo7r0Ot9PLiIdnsags1eBi+Xtl2+JZHl3/ZS9Pb0WbpU9rRZe64O2pVqxcF2Tp6AghwYQ27R+thA+qlbYd7snDJV+TGcm2tEPHq11gZjzx8cNwI6HwnNOjZNGk7yzlTs7b7sx6TfR5fGI4ZepHCdCcZRnQtySm6BsrvM0U53aO8Gfafygtd0/+ETZxDXETX7aH5E5PkgTu5j1LebDkDOLU4vLKsGeEywdw6np3kkQtvJnxm/L1Gr2gGSVUfGEfNefdplxfScUOx5ct9OjNiuc8dKfSvHkW+fbht7mvsVC6BxHOWztQwME8STeY/7syyGUNdi7eAOuPvw88fThmsleTjC7mV2dhoNK23ru3WLubpOHxHMyqOssmJNPOxFigp2qMhu0lChE9DWCRZZO7WbSjh1AWEzWe7RjplpcUgU/34IxmMp2o15PxbW02pvLnHHIM45VlfIqFOckPkTqzswut5j6Ype9VgMfLvXZC8x9YZEbgaXH0cWU7CSPPX0GXEsmMCLQA7hvabh8+XRBqV4PkuxeM5uKA/lxLl0hZWoT0E7cDV84SxbhKkBK5uTWKln9vFEnrjX83MqempyR6JcZ7WbsCdw2yzV4KfNpWFAzfevOxleNBhuoYd8PQdxfOnroJwfWMVbdiKu1xhxz3bmIbDOhk4H4WdMVWdRZGP2mKYR9liHSq+4WLO9IWgms3yGTwIRRc22mqP7TFUVXZTVLlmihNOlulAxX2OXmA/xFfNZ0UyW/TI/T2fV1bHAtbHWD2cOflaXSSaXQhVfaweoevKtdfXxFFA9vsXOBWgT1clQ00CUb2F2PuLSRt0VwEQG++LgHp5ei6bmlQ5rk6tjPI5DwDz3muVxkeKL5rQbB+GqdNYZkB8XsTzoVpECrZgACcXJwtfQdXRvjH0EdEpX4/KUILySAZbCsti5XPOLWE1gP4vhngSfobPx9PHWLWSLpnb5MVGIxrv21SP5RXWpa3A8dADCU6F5g0CPI29bhY98uTk11uUtjSmyPPtBaLZC5k78gEEXz0S7S5CcWFiu8lvB9Cp/LRVUmeRhTNIjg9PXKg2fEKuvnOrxtFn1KXFUnin6DL14S+6KO6ThFgmKmh9Rx9XPsFqIw1TOqwsp5Tm4dzSAPgNzCu46yu1SaRzIJ32GSlYQ9gYphAJVhotglCd3Jlv0BOs4TZzOQeFny1F5uJs2YxuIPhY+nhT4KBEOVK/D2s+tlhZ3Br8GoUKil8CjinwaYz54ooOKCwCsUPghW/35oFBK2Ow4klKAMj5USOHuewGFZRCM29N38v0kXO+Pixsc7IBnfenSnjvvtM3YmB1SP4RNHT8MbDeSsXhlLFp6bgDECTOK6Qi9YlZn+2gozhPfnU4ap9G6jjapUkwIumvb2Jdhk9hjwpxlSxMaBBuSMN4QdKAMlAbtx74bJCAZaX56RGZ2GLftEq8bANIlTUX3FM6ezPUchaleenf4JPhH1VO2A8w7x2nwkrMb4bu5JqszLPdrGRz1AU6WJuSHNXj9n/PkQIkc1B0Aw5rPKH4G9bkjMhtNoBM0eUsFu4fs7A5zALI3PfqEv0TpmYCT8/OJXh9uhj8PHhqP/h1AQGNe9/PzeprVdCyr8CxXTDznncKXh/FcjOW0HIgk1I4c3a4E6Pm8rEqWGy/hNoVlyCtwfKYH/8gfKf+xPJ9im2BzvOZsnivaDNXxnTydnja+HN3FOk5Yj56uZynA6bnC2scBUFFzedBLimLenBB6cUHlE3EyeMAuNc9r+lN8nq9TmqxLHE8oqHzIcBoFISZuYYDy5yjVDtF5Rnamqbh6eMpql08+YEMa1ZoA4Z1DYD5rjsfTc6/YmNFwDBKK9gLrBwtKnzE/BwK01hHUYMcyeYip0k8Twp+b5N4vaiARx6NyayN0sdDdM3YufZ6Se3y2kUlZEq7cLhDfN0/URS/QNUcuUxtFOa5M+bUfz62bgGc6+Eh33nlFMfeZ+CuiLsgi30a/kR+AWNDaLb0sZ/RoY6XWzst45ssg5x7rxdNFh+raSUrDY3YzVt8fbmdDulyPQxjHd1y9o3aeZui1H9AnGpi5dgljHa83GV8l7oAkCDQJB/4UUObDPGxuHEmOxUSqLR+cu3aeed7Ed01Cs/uV5lxaROOTUV4OuStN26M6luVzOw+lDiCmNAxHi38O07oVlfmctvWh0UnnHdAxKk+Rt/HLqYujkpwlO4WL9mglOcpyJbqe0jNL7GVyOpwT/S67ghsnWAFfLsmZdmKf1fWSWkSO0SEaWaESlqYnlMvRNZROlYPT2l7OSktDKBLR0wrLSdCUPc/jIITtXOe70T/go6Em2oXlEgg79gthaEc9UY+LUavodI6raTp3o2epc12HnHll0plYHjNq1Anv9ne1XXzuspJC2WLLPFf3spo0/aF41EXP4pC/BqRnwhdivufhqHCDk2HVNTavMLt11P/d2nksua50V/pd7hTqhneK0ADeW8J39ADeEd4RiNC7N869vzTSsGcVVWQlkNi59voYyVy7TO/9oNS61zKo1l9aFKCMBDHQRkQQyHKC2Pcu8dhLdzEvzJ/kTCk9H7L1UPKYSaMyeXT063udDyyVXkFTLN+8a9g+0kqLpIO0ZAbLfm2eYyRTd0vZc2rQCCq5I4TSEY3W8PMzJ77ZMCn87cUR3HFUTMtNo+8VjFBG0DfV3xeDaDs0baXVNhHkDpfT2uOjsATRQREE/mYhmz6eIp+kijUU6wRFN0TI+vTJsYUgk90v0O35NRbN/vbfj9eh405ekmyq1QCPZKLAhOGP1ZaFeIoY3V1ouvCbb2wiyJ4NMwSyIynLgoDnX64AwcBA8X3HmPfftLz2gDshvt1QKujI5MnvB0jMHxcmNTFcDDudaXScVh28yqj8vrDVp2cbUqFLI13/NiqSnjOR9CrRG1Yc7laVsTP+BZHKc971sWahkf+St90VzkZRYhN+LibyxFeHIIUsIXuDJsBvUQk1eJkjvrZa93t0XLCqa/ZtUozjrTx6/V42QKhg68JFrc9X325sLcnh+TjKeYNbSCJXeOaHZrxm/MkWgYrh6nJ1wwA+Ub/7Etp2e/Yrsdfm8Il1JVYSvfIsQqSxFOEQuMvSS6ujgOS19KxNjAt6LEU9qOGpg5nYF2KivqZlbAEGSln5ras8Jlnjuh8kbD7rL84HmRKZSPVHEUGNz92BFEMu+YO/702On1ohm8+BHQjubUJnpesj+/ZBqhfED4eMUgQl7O8qB4ZmJmlDxneEnqGsb6w1fca7D9LPIczrcWsPi+DGoMwCNqR+JHu33bvHgUtVzQYAWtefu0wsiV3MXaTUfq41XoVXOMgz+BRq6/GloLTdnCaRdrhMLsOhRo/YCiSTz9bUlDbnh06aqhGUU6EifAtE4pejDrKRYLiAJa24dpyrE8RTU5zlEtFnrRP1t+a+2mQEM61+J1AWxwkOgxP94E/By0Urtx0/oN8ngD+aAqSx6xUQOtUKaPl0lbPjFZO5MFdGrolPvn6/e7J02d4Q9GZ8QFw06p+/59CsnS9dHfpP3wum5tugG/Kn5wUyWLBgs1HzBbtlnryZF+kI54Hh+1M+ypB3cPCKRPfLsXofJ5bA+k3GZ9Yua6RtxumxrV5ut7Vh8v7XbcbAe52+lfcEfQQ6i2zBWiMD1ZGvrA1dx43RRZSN7iF2YPImeI2/pYisXULUTqAU81drpPSWwS/0xE3SzZ4ikcMIMeljNpA3cQdXJRq3B1biR9CdJNHVr8WiKV+bS+rwteliLmVI379yAjmbfqGYZq6iiLA+sjr84464RUQ4NBFuRARHqB5nYJaok+nE158asLzaB8L3MgsZ+DwUrj3XJjC+lKunof7ldJciwBD7sP2Rb7Kf57e21aGEUAdKSScDix+6oURfzAHx0bCbEZx53cZ71mcizJ4NNtTBosYgX6OjThbDs9st5x3/eXQFn3qIDLCGE665GILA0aOKvChKsD7T4xnZK27ITWBaOo+x5308rzFgfwt5KoxUIolcB0/BdLSQ3EKugrHIacfJ2jwaM84Zm7qC6HI9PWPL20UhQfUOqOV7UegliDs+oN4spaKXEnMfqjqtc4NF+LoSQewHp4ioxrfRxTA2oegj7k4HpTUwkgsgCnhq2nJUugDOHq1vQyNmMve+y0sXznE3ZC9fQte3iBpa+jqwiai3GXx8nGLJyTsU8eAAHdQSXE36PfiKuga7q4eAsXuu5bYvk+kPeyu9RuIJueIXPX7dlb5TH+2FPSPKhr8kXogwtYdQaoAR3oLX/GwKGUjj9kCMliEIdIXwkSzfEWrgT47DuogBH1zmAZ9b03H6zWTyNW+5zV9BG9PTzHvoQZYQ6NgHYvMXTQPLI8BUTgjSLvwn5rSg02O4k9n7m5JQ2CyW7SFLB9uuF16zPqp/NuoCRJw8c9hl1vkg+4Ts4gQBJe0R0P4g5ja3sdw+SyeXcLBk3zB3E5q29dQjZVaNQa9Q2VQV1TEM7sQzA8TImAtEjz4QTbmHXYwqu+f1uDH80zXxPFft7bi8EtgIzcQwjUpI8OXvQCNCal+jAYZNbNjl7dfkyRqnmxG9NiM9AweAElkMzg3YKE/jWhiF0lYwxnLP73eZ7DixfrW4/F044/oiPT1LzQTgYeQxXC4pTEGQrOMt4GZ0GUbgWzX1DvTZYZbfRbq851CGFeOhBIuxo7DT3rfyH3bDVBq6BveTgM2pF9l1xFe1b1w7gWIJX2/Ee+vRWz5x2rWwWgn+RWGnVzqO/lQFk0CLZxxR+sShwUqRnt5oZJxV4D/SxcLx9JF67IS82buyIJ1bGaZmZJmkPNSanfsVjoHwT7qgeet7IkZ45/W9SIBSKhpmR8NJQA7FxqEqunmIYxmIaHeV2NuNi9P/81G6rdvkMn6dCFPdYrMpiJ+5LqmE+/dd9BRGijFscgF8qJUlIrqi2uK7Q9ohGTPJZDL8tQlA2tIQ5jnot8t2z+wFNpYiSRuT1q9fYr/S3Af5bccIOH4AlTGkpnk+H1l6/Jn3+2aV1XKesgAumCbY6QrcURUMSYDRyYTe4Sm6AoF7bwVztj02EAAts0tNPj/Ac3JvnbneqQOtTGgTQLXZiMo2GdY0NCeDKIV+1WlDW39484gq/Ta6NIAiZ/+ugyq/3PR1dPa74Zv5MjLh0dEVbp82WtGBc+Bmiw+GFYrYNYerNunnVMPNeo11Vf8aueR2l0Jlny50nnrXBNqb1dC5T1Q+RYbNb2ERpViZopCTDfyF4rRvV70IdrRJnCDOj53tT+CD3LzVZK8Pz9XxC55/NiOpYwRncr6u15oqqa6TB/aly4DEKzU7wNJHbyIiATT3UWKMZCwT47UaAmXIKAF09FHURlPdZn0fT+doedinscuXTvdA3XFWU/bXEybDKXOyI1F/zDDJICsPL0/cD7i4+xAwznAxOaXffHqX6rX+Y7IenxobMIeTHiFi6glDGANlS+7axpKd37nz5tp22kJrcB8D8A234OZ5i7pAfPU6Fd9uz8WLH0ShGEfNWzG4jDljryqT1IRQe3uB7ezqoyWhybZ9Fv0Ha7pLxrKYPHtW/qTfai1oiH0hpUhokcIeG3ksxFwE4TfCfgU2Y9qU3gtGwnFGEACCN+qBAPgB++RXF/yVy8l8n/F2ITz2q+xvdS6y4Unu8jmcBVgEWdTAxq+vsXsVpZX75IH03/S5vEPlOa09kqxw0uYoZf2CkQoFAdyp5x0M5O47H0xniR31XEw5LoSTHDw1QdUuo/a9HK2ZMAU+oqZZiawLC0il/ESRKYD6lNSUwRWwwsAKr/jkID3nMGVnesVuzpq4KbBHGH4tXV38vIIQSK+mBDgNQugLN44yRD/lJP6whA2KlUzZWzCYvgSaajNA6VpfCQzrSC7ESQrPLWcEDP5RmLhtXBjuDsSJGCdGtD2cqzAqxFj0tBgiP8KZCs5CS1/OZF2hu3ZD02OpuUsJGqpEXUaYkUlHhpdRry1rQuypgWzMb7ocVe2xlcmuCT6JFdlN30JJXFPR+5K164EpmJHeqPDHQSzf+kkYbSQBBkGvpFdQyo1t7tDTYyLxTpyl1xMhiNBhWlHxtCf6Cxl8sOnz/PnmyxpKctJ0LwAwQjsJo+aupqW+jnerIPchY5BXphshOn0i746Ej1Jq0OM4q0lrpDJ4Ir8h5mB44BSVGet1jl/lZKdnfzYMxtVxNVZ1QcIv1RM5VhVz25O+mqTuspt7uLWJ0ywsBUBOFM9At2FBn/ZvnTgfhed751H3dylhnWaLgFIVYmPnaLypQNPZu+3rRiO5XtKChUAYtVGXjbsvVMYc4NehI38xrcC3CMifLXXh3RNOsi748/nSIZvt1DReJqgUw6R87CcVHJuWszOrG2gptYYf2c9YhQH8sT7blY8BmQYN6hem2UwNcS9cAf4k7FXLRti2ZduijtMuufxquhx1jaXeCA5XTIlzzpDvabLFv0li9uYmapF7MWdOI5cLCsz/9lSG16oSADdrz3TEJK+g+PYPjvg884GQ63rmJ2i5hRuU22drxo+Z+K4RJawyS7RuLItFvpsDp5H+bM0ahdoFQRbFFljifwY4uUePB5ntk+p8dd/ypB+mC2t7U0BnlMNwEnZh9HW1RybMqtX6ib/Ct8KE6KBXPtN98zdT2joHpneIw7oQu/lzluu1Koi3Tj3H4qTWcLfndDaSFzfliLjCp0TdsfvOnVagkFJBBVgbTNve75BKWdoWWhNYPli2HGQlGsXaK9H0pEcyaSpzBpMGI3HIYqFRuQkzxfg+oGUN67S6p5EiB9vmDnWjwGv97HTPxHRrZr3CoLC1SlIVbYDAT2Ds+IRdUn2iDcy5t3cLWIy8nRsfOrrhnibEWePZdMkPZ5QPpl/Dp4ySwLxB9lrmhTaR92r74c6ngXJTFBknqXl/L2PRIc3BGsDmdyAidiyC91Lb9huj4i/PynVoDGGqGDQdtnvx3IrvcDtIdrIVPlofq8NvKHDRp4cfPueO7v14aD6vgt4ZPwagnjNN2MbI18PAa8Fgr3I6xPdVhq89xR7KevU4hwQzOI8mLHh1hL1Ab4kqoOheRzkRClHvaLutid8f6yjaPYzS5b5zkx8MlkRfRnWeJFbFgoxM30Dy6+JkvNeNbvTnNp32i3QtOg5DGgmZY0Erk2Gjyb5+GWorKT2X4/xR0AauM9hWpJlsvSpp67Ibz0ygCMEGzgAttbhfvhYm/0ZB3anuQ8RDVqYVVA6EkmDNEID5ECAl4upn7n8LQbhOqvK0pNFNx3UbaNu+MurPHk44X4LwzBU19Noe7ESkuIdRPblV9cArVaJe4tIcxBQhrQc3mLBVRk52osSLo7Hbfw/zK7SMwzIap8FsojZUhcqTx6ijg2/aQpsbtDcbwbmv9Gw3OOsBVFEo3wO2jj4o4Syn8kW/1ly04A5q+oRbUUbiWOE4xQ5NnRg1OKSugQ5T1dnNrSTO2pSvUjcU1L3L/fy8XTNj5NDtSXy28lWATEHqeGRz9Hfe8FJy+rTjQyqdd5typEe3+hda3T3+yAcEUca+/kzU7FX11EGjKJYCqhjsU6TvtWNGwa70TiLW98Ai6r5p4eYp5K7GC5RVKndUEQ5hR06Nu1UlmMtKNvgu6ovCK8yZjTjEeBQME58GlSHhbzXbEJFgW9KnO5KV5wBfY0XEuXMtD5M8PVjQ4yZ+SsCRiL3qIgwJwxTSeDOHmCj94uc3LG9xdOCHneJohfG8+nyeyUrnBCpOc1YCS14DSDQLH27knPQ+rkeiMJscc5/v/HaKTTbN3QDhULC9ZIgVuSoKv/rZ+PtqmlwFvvxY50X0CBBTP3WMS1x0Id3AwuKyl7WhVbcAK8m4HJy5yJ++naMK3YllUPmNIKLO/LN5fGwxOYHrGSIpNXwfcHgHpJWVbqsC+fggSLaPnXS/PqO1eOTWB2ywVYxs4rLJxXxu6fOSQviHmQjmR7sOY9uHeIufeQILh8Uz6khx2AAMbQWUQsi7x1vsDG90l9lT/zYt8ZXh1DrgT1VSIcuVMejOhjSvn1ISjshQNGj5JQwQfRYRaDnu4hXIJbZA2EwoHzjKJ/1FUk7l6o5TYRxJEwcj0Jb0qn8JPSXZkw0uTd5pyIt4ygw74x40fO9Usiy362W2nPvzExwb0xV0UlR2sHp3KfMwTsokCZFfGLclXaL8oGCg8uCvJMKRyuh1SSQu56meEiWN3CZDfP9RQHJ3Sx2O386bvEXWdxx0iBZeV8/rBkouNdyBKoilzNXdrKkJiXgHAg1NA+KI1Bdvequ/93TCKrlkL9TuYE8sa4nFxRzwJYam5Q4pbiSVMTi8eO06n7SMDgRQFjBGYLxhFWcHlKnYjk9BdPVY5vVVsUDZUwedXU8lfb8JfByJ8OCUCgmVXzBeuT3nkxRGeE+sXKN1LLtQtwznpve/zSKDRcLu6rxWFsWPHB2/hGFpX1GDTYB4p41gZATM1eCAdyw36eNusa76Fkub49r9XZ5GZRTRzoRjMsVnTz4bhwa8rh1hEncTxLEbl8bMl8NhQUrBfqq/Syjj0JjjcIQtvw2DmRaifJGKhI586fwlYs4pVxj0VJOEdSm3Wka+qCgulT0nmW0jsonE8i3pjMjj3GlGY8rFru6O2Rz6vk1yRUodZxnzoxU47lTOrgUbJrXQMa0jkwKGV/2e2w/ZGdYSXaekP9/nu7woUVyrNabsxfisopJpisJO3etcVGPWTqp0AxtAZnCKqRCb7bqmSk4gBL0AqbLC/k1O3gvFgxdqDG1ZH1Ki3AsQvI4TRpTUW6bVJlMDla3wJ3Utgi0qfQiksWW/oZdwM8PwtBps4mkPDD28HuqAoU9ACrj2YYNkXabPPP1MxmgXzB+ro732eNZYMd3VQn86gfvuga0D/mrwff0rpmxWc93vVCQbDaCIuesDA7rCEgaDj3bIZb9V/zGgHaFP2H8gDruPEIu/xNXG1upG4g/GfQ44apTdNCiW7ssLCqutWWa7xW+SUNKF4lC8K9EI6CD08e9XG6fcHy8rh2TUqFklNr6HF7I+XQoYNfJuRxDHeQ4rcLzuPz1R7Aa8Dp8LHQCMk4TXixMBZshF3wGFKKMwKyJJY1eDmW8Wzlj93xz2kroewvuU5jzprMYqaWYwirKBiBK6Cku4S0Gfg/L4yNlupvg0ORU6tccZdixscKm1M4UCZRCXDWBYqVYW+SfSPD2QJL+ASUncLMWD+OBzxgr7tKACb/5KamnRCsJWleZKjV1ETtbmATRf0MV3vwYFANG3yaAjYo7i/G2z1Uw9dT5dEvAKVWsCGtg5kObYzFyjnaIoyAnkPxXkBPoza/UvQtTml5RRl/08ITQDmxmzzBXrxIATdayo2BUSzcQ+OoufT1zY+/vwHiEwtxNGOFm8v3BiZpk/pLW6xSjjwXzqG44JVuqTn+eT54vPxYIbf2oVFIrSvxRKqwQvhF+83EHH/Iw0shv94uZ3G7dejAKZO8eidFbfZI2gt4QTg1LY5JzqfNBRgSTjsCCXjsHA3E3fjk+ZuXvGtakjccAEemiQt7mwX4wcmGxsE1ZJUbrlQplx/OSz17sgtvNS6wZxLv2yhG2ace9K3REAccumOVoBNiv1bDOqF/J6qVkrUHWmmGG+PCploarJggTrBq9ENDFN0rvUx5z+52B3n40alsNWQcbDM1BwqwYrnkkRMAogXZu31a+bZ/eDezNYYL6AJKbNibc8QanKpej498hpH+m27bwXg/d+XVFm4lLSwU5xu8LLLU5c9Hcsp3w+oQxFrXK2Uo9/lkJhPxswJjG8QZogvKZVd5qEtVXXkBFKXGufa61e6pIijHM2PmswZEqWYLMjE2JQeyaoS4jTEbC57NMQip7msftmJggMg16W01wzgaziqicEo36OvIY/Eyw2EJPfDgkDR9oFGqJYn4CIVdtdcHkECgNGTooX5sM9xdjizFr2CHdWF+ACzLEhilFSXbrJC0elhekMC+V3SnQKRnS4WmpiwaY9DaGgjA0j3GZfvzp9UQi3VxtkuXF6Jin2PVmVylgGioepYew2BdduANaj96oHXx+VLIL4atp+Q+rTdrQhi/eorYnt/FIZByaVqggUKHrd7n3C3AwYMaS2Lws3tFRTAJuvR8gdkLYWSaX/vP5idz4wyK/GXt2Yf5lpiL71x+RDt03dycMHdjaZbDpsmySI2g8TQseuflTkaftWX9PQlPAKPOFXUJBdDP0UkDGc04jKp9LYsOH+IuwRNldaf6vDpExotSFZ1dyP5BqJDdAXa327e+yteCQ+m/LpkI9M6Tw/dyEVK0AYZDIMNOOWvni2JsSTaiev8Vu+7h89afdeOUlgr6h649PxJVoc5couH+CqCUdzb1HyR3nJWi+/1qDTyaZboprrggPS62KEtrVJqvW+i4UMqKZ9ja9PkHMyFXXZD+Pb9hXvBzuStdA7qErHZYYCR6smzrMHF3udNkI1Ncgz/sJIbnsmQJf74K/J9vpOXU/SHR/62tC13na+bBQVDhT6Ipun0ox6LLz1Q1He3yqZ9Ai3VJT5aFbGzw0c0x9mEVQuISyZoz0hZYWBgsQRl7d3Ou3eXxwew61NTtcd3ctvdW6iJo5RwQjSlxRnHAJdHwkIiCCzyw5lLTv1vapyw5XbwD9CrdjnyFopYtPKB76haAHN8LNWzmD71/qJuWXtyWe6R1yqH8KRRny3mU5Yf/rEcJqDwSkm+LUxJCq0qiPbXIsbPR9QKbPMyhycin3rV5aodAjpytV4qyE7e7mjJTpsX9Bppsj8i1i586nuMgRVjsum5MkVfBM5vK9ygRA5SJAcfn1B6SHFTyr2ZiAtZFBIQR4H4uJZ3lLw0DOzwINtSubmlwtgYEcoZBx5nqrFxNS1Nl0ID1UIUTAd1G+1KWuM+nM5F5x1xvX38U2kn+BFcXEr/60cArXwBR75wmfZ98PqARwtxPq5YWRo9TFQjtQZ6AUuMoWfNWiNjnhrTe8HTc25Pqe/t4aGh5Gmf9gCDzgBGryb4Gn2yLok8sSd6ILGtqCnZyE05illLreOzJGPUYxewp6JSdX+fCgAOiHRIcgVQgWp5NLEWbObGMY2sHi86DnxCpEOWM6pWfvI2J+3e4cxrBh08P3YRermC0jkDKWK3KppkH8xv2jJKl8b8QBrJHDZio6puOlsPiuZQUlYLYNJLjGrnQ+GEb6VCIa87RIBgF3HtSBz2yvAg3g8ygAM2+xF04EokBAE5rCJodF6g7y+aYtqQmwhq0r8M9/WsYWIpfQ//XwCJCg0Q+M4cA8ycBixylwC35TdDBtj0XoKJnyLuSFtvalAl3f29sZ5H1/kGdgVa5h/HK/32Dkdv+/Pf5TlJHyIKj6nrTJzvg8u2/gTSTAtUBT8CN0xnLCyGV+COH4Wm3cCgyIbM4haSaIazhKDZqi2XA/fR6Io7Hfl1OZxr9CXXTe06yptUpNSIIWafa0Y/L5ebPywhRRSmIt3Q8YtylmrbPvZiSKug0h/ljnItV2thfFnkad5SKkIzwqGIxkGlWIgNsx7o83NuMxF+fa6Gxdnr6SBqlRkM1Pitryv+higHdPhji5RyTP8daPhJZsnUHjeY2IFdBlZfXuOmRV/DnKp0rXfVGFbTBcqwOb4VbJLAJWMjIwWHauwEt6O0OUp74DaMerqcN/bmbSNi+sfbEDjWx3kzTlTycEM/7wuEM2cb7mJRGNNy1AFe0xbz0wFvvMlGGAlSBivQs8Itk7R1KIPG1u5a72BvMiYDQI18luDAMnOhVDoUz6vgucULZQyvs+Ai2dCfY8B9sozQnFWMjXludKOTZGxMRvBiLiB+uC06w4Lu1DTyKi07UTP5tz341Qmwq/gDpHjgJBjXlatgH8quWrH2xEpQ3LHikMC3v3YfGN+4V6b4fELzujRiJ/pOJFXdhMJS4TR5lEH2eZYgd4/guEAgw0oyvwx4kfPMMx//Mdf//bXn+SVfyU2/A+JKH/Oaf//dlz8Pye7T+c73t95D//nr7VMi3//e6x//58G/7//9teat+/Q/5xw/ycr4V9Hxf853/6f1IT/VfwTMbHd/yTc/IlY+u3/lUWxp/WfvN5/bu3vkOZ/XvxfWQj/nVby/vyv+IX/TpX4M/zfOUp/H7f/XsL/Rv/6z/8HLPQMgAF6AAA= -->
