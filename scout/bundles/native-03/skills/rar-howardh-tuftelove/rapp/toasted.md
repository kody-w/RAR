---
name: "rar-howardh-tuftelove"
description: "UI design advisor for brainstem agents. Combines Edward Tufte's visual design principles, Microsoft's Agent Oversight Design Taxonomy (32+ patterns), and 8 academic papers on human-agent interaction. Use action=review to get structured feedback on UI output, action=guide for deep dives on specific design topics, action=patterns to see all 32+ oversight patterns, action=checklist for a tailored review checklist, action=principles for the 10 core design principles, action=tufte for Edward Tufte's principles applied to agent UI."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@howardh/tuftelove_agent", "rar_sha256": "fe047c604edf53eac949ec02837dac4c6b32cba0db69d3d99119dbc3e50caf14", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Howard Hoy", "tags": ["ui", "design", "tufte", "oversight", "ux", "review", "accessibility", "data-visualization"]}
---

TufteLove — "Every pixel should earn its place." — Made by HOLO

UI design advisor for brainstem agents. Combines Edward Tufte's visual design
principles, Microsoft Aether Central Team's Agent Oversight Design Taxonomy
(32+ patterns), and 8 academic papers on human-agent interaction into a single
agent that shapes how all other agents create UI.

Provides always-on design awareness via system_context() plus on-demand
deep dives into patterns, checklists, and reviews.

## 5 Usage Examples

1. "Review my dashboard HTML for design issues"
   → TufteLove action=review, source="./deliverables/my-dashboard.html"
   → Structured feedback: data-ink violations, missing oversight patterns, Tufte improvements

2. "How should I design approval flows for a financial agent?"
   → TufteLove action=guide, topic="approval flows"
   → Deep dive: Before 3.2 plan review, During 2.1 approval requests, risk patterns

3. "What does Tufte say about designing data-heavy agent dashboards?"
   → TufteLove action=tufte
   → Small multiples, sparklines, micro/macro readings, layering for agent UIs

4. "Give me a UI checklist for a high-risk medical agent"
   → TufteLove action=checklist, topic="high-risk medical agent"
   → Tailored checklist: mandatory approval gates, audit trails, undo/reversal

5. "Show me all the oversight patterns I should consider"
   → TufteLove action=patterns
   → 32+ patterns organized by Before/During/After with descriptions

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "review = analyze UI against all frameworks; guide = deep dive on a topic (set topic); patterns = list all 32+ oversight patterns; checklist = tailored UI review checklist (set topic for context); principles = 10 core design principles with sources; tufte = Tufte's visual design principles for agent UI",
      "enum": [
        "review",
        "guide",
        "patterns",
        "checklist",
        "principles",
        "tufte"
      ],
      "type": "string"
    },
    "source": {
      "description": "For review: file path to the UI file to analyze.",
      "type": "string"
    },
    "topic": {
      "description": "For guide: design topic (e.g. 'approval flows', 'monitoring', 'error recovery'). For checklist: use case description (e.g. 'high-risk financial agent'). For review: file path to HTML/code to review, or description of the UI.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `tuftelove_agent.py` and embedded as the fenced Python below (sha256 fe047c604edf53ea…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `tuftelove_agent.py` first:

```bash
python3 tuftelove_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 tuftelove_agent.py   # or on stdin
python3 tuftelove_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@howardh/tuftelove_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/tuftelove_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@howardh/tuftelove_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
TufteLove — "Every pixel should earn its place." — Made by HOLO

UI design advisor for brainstem agents. Combines Edward Tufte's visual design
principles, Microsoft Aether Central Team's Agent Oversight Design Taxonomy
(32+ patterns), and 8 academic papers on human-agent interaction into a single
agent that shapes how all other agents create UI.

Provides always-on design awareness via system_context() plus on-demand
deep dives into patterns, checklists, and reviews.

## 5 Usage Examples

1. "Review my dashboard HTML for design issues"
   → TufteLove action=review, source="./deliverables/my-dashboard.html"
   → Structured feedback: data-ink violations, missing oversight patterns, Tufte improvements

2. "How should I design approval flows for a financial agent?"
   → TufteLove action=guide, topic="approval flows"
   → Deep dive: Before 3.2 plan review, During 2.1 approval requests, risk patterns

3. "What does Tufte say about designing data-heavy agent dashboards?"
   → TufteLove action=tufte
   → Small multiples, sparklines, micro/macro readings, layering for agent UIs

4. "Give me a UI checklist for a high-risk medical agent"
   → TufteLove action=checklist, topic="high-risk medical agent"
   → Tailored checklist: mandatory approval gates, audit trails, undo/reversal

5. "Show me all the oversight patterns I should consider"
   → TufteLove action=patterns
   → 32+ patterns organized by Before/During/After with descriptions
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@howardh/tuftelove_agent",
    "version": "1.0.1",
    "display_name": "TufteLove",
    "description": "Advises on and reviews agent UI design using Tufte principles and Microsoft's Agent Oversight pattern taxonomy.",
    "author": "Howard Hoy",
    "tags": ["ui", "design", "tufte", "oversight", "ux", "review", "accessibility", "data-visualization"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

import os
import re

try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    from basic_agent import BasicAgent


# ═══════════════════════════════════════════════════════════════
# EMBEDDED KNOWLEDGE — Tufte + Aether Taxonomy + Paper Insights
# ═══════════════════════════════════════════════════════════════

_TUFTE_PRINCIPLES = """## Edward Tufte's Principles for Agent UI — Made by HOLO

### 1. Data-Ink Ratio
Maximize the share of "ink" (pixels) dedicated to actual data/content. Remove every
border, shadow, gradient, background, and decoration that doesn't directly convey
information. In agent UIs: status indicators should be data, not decoration.

### 2. Chartjunk Elimination
No ornamental icons, 3D effects, or visual noise. Every element must earn its pixels.
In agent UIs: avoid decorative loading animations, gratuitous emoji walls, or styled
containers that add visual weight without meaning.

### 3. Small Multiples
Show series of similar charts/panels with consistent scale and layout for instant
comparison. In agent UIs: use card grids for multi-agent status, consistent layouts
for step-by-step plan views, or repeated panels for A/B comparisons.

### 4. Sparklines
"Data-intense, design-simple, word-sized graphics." Inline trend indicators that
convey history without taking space. In agent UIs: embed tiny progress bars, trend
arrows, or mini-charts next to KPIs and status fields.

### 5. Micro/Macro Readings
Users should see both fine details AND the big picture simultaneously. Don't force
a choice between overview and detail. In agent UIs: show summary + expandable detail
in the same view; use progressive disclosure but keep context visible.

### 6. Layering & Separation
Use color, spacing, opacity, and whitespace to organize visual hierarchy without
physical borders. In agent UIs: distinguish active/completed/pending states through
color intensity, not heavy outlines. Push secondary info to lighter visual weight.

### 7. Escape from Flatland
Encode multiple dimensions without literal 3D: use position, color, size, shape.
In agent UIs: a single status card can show state (color), progress (bar width),
risk (icon), and timing (position) simultaneously.

### 8. Graphical Integrity
Represent data honestly and proportionally. No misleading scales, truncated axes,
or cherry-picked ranges. In agent UIs: progress bars must reflect actual progress,
confidence scores must be calibrated, time estimates must be honest.

### 9. Narrative Evidence
UI should tell a coherent story guiding the user through data exploration or task
completion. Sequence matters. In agent UIs: structure output as a narrative flow —
what was done → what was found → what needs attention → what's next.

### 10. Data Density
Don't fear dense information if well-organized. Users can process more than assumed.
In agent UIs: don't over-simplify dashboards to 3 metrics when users need 20 —
organize them well instead. Use small multiples and layering to pack information
without clutter.
"""

_OVERSIGHT_PATTERNS = {
    "before": [
        ("1.1", "Communicate capabilities", "Show what the agent can do: function controls, example demos, capability maps"),
        ("1.2", "Communicate limitations", "Show what it cannot do: action boundaries, ethical limits, dependency limitations"),
        ("2.1", "User configures general settings", "Risk tolerance, notification preferences, privacy/data controls, output format preferences"),
        ("2.2", "User configures task-specific settings", "Autonomy level (in-loop/on-loop/out-of-loop), allowed/forbidden actions, time/scope limits, monitoring detail"),
        ("3.1", "Clarify user goals", "Intent disambiguation, deliverable specification, constraint identification, priority setting"),
        ("3.2", "Create a plan", "Step-by-step plan review, alternative approaches, trade-off analysis, dependency mapping"),
        ("3.3", "Test the plan", "Dry run/sandbox mode, result preview, what-if scenarios, edge case exploration"),
        ("3.4", "Understand risk level", "Reversibility status, action type classification, impact scope, external dependencies"),
    ],
    "during": [
        ("1.1", "Show actions and reasoning", "Live execution steps, resource usage, decision explanations, timing/progress, co-created artifacts, kanban/mind-map views"),
        ("1.2", "Alert user", "Risk warnings, state change notifications, milestone updates, error alerts"),
        ("2.1", "Agent asks for help", "Approval at critical points, missing info requests, verification prompts, handoff to user, low-confidence situations"),
        ("2.2", "User takes control", "Pause/resume, stop/cancel, step back, manual override, adjust parameters mid-flight, add constraints"),
    ],
    "after": [
        ("1.1", "Provide action summary", "What was done and why, time/cost breakdown, resource consumption, efficiency stats"),
        ("1.2", "Evaluate outcome", "Goal achievement check, completeness assessment, quality validation, side effect detection, environment changes"),
        ("2.1", "Failure analysis", "Root cause identification, contributing factors, error pattern detection"),
        ("2.2", "Undo/reverse actions", "Low-risk (simple undo), medium-risk (time-limited), high-risk (irreversible with traces)"),
        ("2.3", "Recovery actions", "Compensating tasks, dispute/correction processes, escalation paths"),
        ("3.1", "Request user feedback", "Satisfaction rating, outcome evaluation, preference capture, improvement suggestions"),
        ("3.2", "Update preferences", "User-editable learnings, rule management, reset options, graduated permissions, trust building"),
        ("3.3", "Agent learns", "Saved task templates, work style patterns, new rules from feedback"),
    ],
}

_PAPER_INSIGHTS = """## Academic Foundations — Made by HOLO

### Bansal et al. 2024 — Communication Challenges
12 challenges (A1-A5 agent→user, U1-U3 user→agent, X1-X4 cross-cutting).
Key: Make plans, permissions, progress, and outcomes legible — not just chatty.

### Mozannar et al. 2025 — Magentic-UI
6 mechanisms: co-planning, co-tasking, action guards, verification, memory, multi-tasking.
Key: Build for low-cost interruption and recovery; make control continuous, not one-shot.

### Dibia et al. 2024 — AutoGen Studio
Composable primitives, trace views, reusable templates, session comparison.
Key: Recommend composable UI patterns and inspection/debugging views.

### Methnani et al. 2021 — Variable Autonomy
Meaningful human control via accountability, responsibility, transparency.
Key: Let users DIAL autonomy up/down by task/risk — not binary approve/deny.

### Sterz et al. 2024 — Effective Oversight
Effectiveness = causal power + epistemic access + self-control + fitting intentions.
Key: If the user can't meaningfully intervene, the oversight UI is performative.

### Verhagen et al. 2024 — Traceability
Traceability is the key measurable construct for meaningful human control.
Key: Pair live telemetry with post-hoc explainability and reason capture.

### Reinmund et al. 2024 — Autonomy State Machine
Variable autonomy needs governed transitions, not ad-hoc switching.
Key: Treat autonomy as a state machine with explicit modes and transition rules.

### Nyholm 2024 — Meaningful Control
Control is multi-dimensional and context-dependent.
Key: Recommend control only where it affects safety, accountability, or user values.
"""


class TufteLoveAgent(BasicAgent):
    """TufteLove — 'Every pixel should earn its place.' — Made by HOLO"""

    def __init__(self):
        self.name = "TufteLove"
        self.metadata = {
            "name": self.name,
            "description": (
                "UI design advisor for brainstem agents. Combines Edward Tufte's "
                "visual design principles, Microsoft's Agent Oversight Design Taxonomy "
                "(32+ patterns), and 8 academic papers on human-agent interaction. "
                "Use action=review to get structured feedback on UI output, "
                "action=guide for deep dives on specific design topics, "
                "action=patterns to see all 32+ oversight patterns, "
                "action=checklist for a tailored review checklist, "
                "action=principles for the 10 core design principles, "
                "action=tufte for Edward Tufte's principles applied to agent UI."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["review", "guide", "patterns", "checklist", "principles", "tufte"],
                        "description": (
                            "review = analyze UI against all frameworks; "
                            "guide = deep dive on a topic (set topic); "
                            "patterns = list all 32+ oversight patterns; "
                            "checklist = tailored UI review checklist (set topic for context); "
                            "principles = 10 core design principles with sources; "
                            "tufte = Tufte's visual design principles for agent UI"
                        ),
                    },
                    "topic": {
                        "type": "string",
                        "description": (
                            "For guide: design topic (e.g. 'approval flows', 'monitoring', 'error recovery'). "
                            "For checklist: use case description (e.g. 'high-risk financial agent'). "
                            "For review: file path to HTML/code to review, or description of the UI."
                        ),
                    },
                    "source": {
                        "type": "string",
                        "description": "For review: file path to the UI file to analyze.",
                    },
                },
                "required": ["action"],
            },
        }
        super().__init__()

    # ------------------------------------------------------------------
    # system_context — injected into EVERY conversation turn
    # ------------------------------------------------------------------
    def system_context(self):
        return (
            "<TufteLove — Every pixel should earn its place. — Made by HOLO>\n"
            "When generating ANY UI (HTML, dashboards, reports, interactive pages), apply these principles:\n"
            "1. DATA-INK RATIO (Tufte): Maximize meaningful content, remove decorative noise\n"
            "2. PROGRESSIVE DISCLOSURE (Aether): Start simple, reveal complexity as needed\n"
            "3. MICRO/MACRO READINGS (Tufte): Show detail AND big picture simultaneously\n"
            "4. TRANSPARENT BOUNDARIES (Aether): Always clear what agent can/cannot do\n"
            "5. VARIABLE AUTONOMY (Methnani): Let users dial control up/down by risk\n"
            "6. EFFECTIVE OVERSIGHT (Sterz): If user can't meaningfully intervene, the UI is performative\n"
            "7. LAYERING & SEPARATION (Tufte): Organize with color, spacing, opacity — not borders\n"
            "8. USER EMPOWERMENT (Aether): Observable, interruptible, reversible\n"
            "9. SMALL MULTIPLES (Tufte): Consistent layouts for comparison\n"
            "10. TRACEABILITY (Verhagen): Pair live telemetry with post-hoc explainability\n"
            "Call TufteLove action=review to get detailed feedback on any UI output.\n"
            "</TufteLove>"
        )

    # ------------------------------------------------------------------
    # perform — action dispatcher
    # ------------------------------------------------------------------
    def perform(self, action="principles", topic="", source="", **kwargs):
        dispatch = {
            "review": self._action_review,
            "guide": self._action_guide,
            "patterns": self._action_patterns,
            "checklist": self._action_checklist,
            "principles": self._action_principles,
            "tufte": self._action_tufte,
        }
        handler = dispatch.get(action, self._action_principles)
        return handler(topic=topic, source=source)

    # ------------------------------------------------------------------
    # Action: review
    # ------------------------------------------------------------------
    def _action_review(self, topic="", source="", **kwargs):
        source_path = source or topic
        if not source_path:
            return (
                "## TufteLove — UI Review\n\n"
                "Please provide a file path or description of the UI to review.\n\n"
                "**Examples:**\n"
                "- `source=./deliverables/my-dashboard.html`\n"
                "- `topic=a monitoring dashboard with 3 charts and a progress bar`\n\n"
                "I'll analyze it against Tufte's principles, the Aether oversight taxonomy, "
                "and academic best practices. — Made by HOLO"
            )

        # Try to read the file
        content = ""
        if len(source_path) < 500 and not source_path.startswith("<"):
            for candidate in [source_path, os.path.join(os.getcwd(), source_path)]:
                if os.path.isfile(candidate):
                    try:
                        with open(candidate, "r", encoding="utf-8", errors="replace") as f:
                            content = f.read(15000)
                    except OSError:
                        pass
                    break

        if not content:
            content = source_path  # treat as description

        return (
            "## TufteLove — UI Review — Made by HOLO\n\n"
            "I've read the UI content. Here is my structured review framework.\n"
            "Apply each section to the content below and provide specific feedback.\n\n"
            "### Tufte Lens\n"
            "- **Data-Ink Ratio**: What decorative elements can be removed? Are there borders, shadows, or backgrounds that add no meaning?\n"
            "- **Chartjunk**: Any ornamental icons, 3D effects, or visual noise?\n"
            "- **Small Multiples**: Could any repeated data be shown as consistent side-by-side panels?\n"
            "- **Micro/Macro**: Can users see both detail and big picture? Or is it one or the other?\n"
            "- **Layering**: Is visual hierarchy achieved through color/opacity/spacing, or through heavy borders/containers?\n"
            "- **Graphical Integrity**: Are progress bars, scores, and metrics honestly proportional?\n"
            "- **Data Density**: Is the UI over-simplified or appropriately dense?\n\n"
            "### Oversight Lens (Aether Taxonomy)\n"
            "- **Before**: Does the UI communicate capabilities and limitations? Can users set preferences?\n"
            "- **During**: Is there real-time monitoring? Can users pause/stop/intervene? Are alerts clear?\n"
            "- **After**: Is there an action summary? Can users undo? Is there a feedback mechanism?\n\n"
            "### Academic Lens\n"
            "- **Variable Autonomy** (Methnani): Can users dial control up/down, or is it binary?\n"
            "- **Effective Oversight** (Sterz): Can the user actually intervene meaningfully?\n"
            "- **Communication Legibility** (Bansal): Are plans, permissions, progress, outcomes readable?\n"
            "- **Traceability** (Verhagen): Can users trace what happened and why?\n\n"
            "### UI Content to Review\n"
            f"```\n{content[:8000]}\n```\n\n"
            "Provide specific, actionable feedback for each lens above. "
            "Cite the principle being violated and suggest a concrete fix."
        )

    # ------------------------------------------------------------------
    # Action: guide
    # ------------------------------------------------------------------
    def _action_guide(self, topic="", **kwargs):
        if not topic:
            return (
                "## TufteLove — Design Guide — Made by HOLO\n\n"
                "What topic do you need guidance on? Examples:\n\n"
                "- `topic=approval flows` — how to design approval/confirmation UI\n"
                "- `topic=monitoring dashboards` — real-time agent monitoring\n"
                "- `topic=error recovery` — failure analysis and undo patterns\n"
                "- `topic=onboarding` — first-run experience and capability communication\n"
                "- `topic=autonomy levels` — variable autonomy controls\n"
                "- `topic=progress indicators` — showing agent activity\n"
                "- `topic=data dense displays` — Tufte-style information-rich layouts\n"
            )

        topic_lower = topic.lower()

        # Find matching patterns
        matches = []
        for phase, patterns in _OVERSIGHT_PATTERNS.items():
            for num, name, desc in patterns:
                if any(word in name.lower() or word in desc.lower() for word in topic_lower.split()):
                    matches.append((phase.upper(), num, name, desc))

        # Find matching Tufte principles
        tufte_lines = _TUFTE_PRINCIPLES.split("### ")
        tufte_matches = []
        for section in tufte_lines:
            if any(word in section.lower() for word in topic_lower.split()):
                tufte_matches.append(section.strip())

        result = f"## TufteLove — Guide: {topic} — Made by HOLO\n\n"

        if matches:
            result += "### Relevant Oversight Patterns\n\n"
            for phase, num, name, desc in matches:
                result += f"**{phase} {num} — {name}**\n{desc}\n\n"

        if tufte_matches:
            result += "### Relevant Tufte Principles\n\n"
            for t in tufte_matches[:3]:
                result += f"{t}\n\n"

        # Always include paper insights
        result += "### Academic Foundations\n\n"
        paper_lines = _PAPER_INSIGHTS.split("### ")
        for section in paper_lines:
            if any(word in section.lower() for word in topic_lower.split()):
                result += f"### {section.strip()}\n\n"

        if not matches and not tufte_matches:
            result += (
                f"No exact pattern match for '{topic}', but here's how to approach it:\n\n"
                "1. **Tufte**: What data does the user need? Show that first. Remove everything else.\n"
                "2. **Aether**: Which execution phase? Before (setup), During (monitoring), After (review)?\n"
                "3. **Papers**: What's the risk level? Higher risk → more oversight, more user control.\n\n"
                "Try a more specific topic like 'approval flows', 'error handling', or 'progress display'."
            )

        return result

    # ------------------------------------------------------------------
    # Action: patterns
    # ------------------------------------------------------------------
    def _action_patterns(self, **kwargs):
        lines = ["## TufteLove — All Oversight Patterns — Made by HOLO\n"]

        phase_labels = {
            "before": "🔵 BEFORE EXECUTION — Planning Phase",
            "during": "🟡 DURING EXECUTION — Real-Time Oversight",
            "after": "🟢 AFTER EXECUTION — Retrospective",
        }

        for phase_key in ["before", "during", "after"]:
            lines.append(f"\n### {phase_labels[phase_key]}\n")
            for num, name, desc in _OVERSIGHT_PATTERNS[phase_key]:
                lines.append(f"**{num} — {name}**\n{desc}\n")

        lines.append(
            "\n---\n"
            "*Source: Microsoft Aether Central Team Agent Oversight Design Taxonomy (Oct 2025)*\n"
            "*32+ patterns from 73 slides + 8 academic papers. — Made by HOLO*"
        )
        return "\n".join(lines)

    # ------------------------------------------------------------------
    # Action: checklist
    # ------------------------------------------------------------------
    def _action_checklist(self, topic="", **kwargs):
        context = topic or "general agent UI"

        return (
            f"## TufteLove — UI Review Checklist: {context} — Made by HOLO\n\n"
            "### 🎨 Tufte Visual Design\n"
            "- [ ] **Data-Ink Ratio**: Every visual element serves a purpose (no decorative borders/shadows)\n"
            "- [ ] **No Chartjunk**: No ornamental icons, 3D effects, or visual noise\n"
            "- [ ] **Small Multiples**: Repeated data shown in consistent side-by-side panels\n"
            "- [ ] **Sparklines**: Inline trends/progress where applicable\n"
            "- [ ] **Micro/Macro**: Users see detail AND big picture in the same view\n"
            "- [ ] **Layering**: Visual hierarchy via color/opacity/spacing, not heavy borders\n"
            "- [ ] **Graphical Integrity**: Progress bars, scores, metrics are honestly proportional\n"
            "- [ ] **Narrative Flow**: UI tells a coherent story (what → found → attention → next)\n\n"
            "### 🔵 Before Execution\n"
            "- [ ] Agent communicates what it CAN do (capabilities visible)\n"
            "- [ ] Agent communicates what it CANNOT do (limitations stated)\n"
            "- [ ] User can configure preferences and risk tolerance\n"
            "- [ ] User can set autonomy level (in-loop / on-loop / out-of-loop)\n"
            "- [ ] Goals are clarified collaboratively (not assumed)\n"
            "- [ ] Plan is shown before execution (reviewable, editable)\n"
            "- [ ] Risk level is communicated (reversibility, impact scope)\n"
            "- [ ] Sandbox/dry-run option available for high-risk actions\n\n"
            "### 🟡 During Execution\n"
            "- [ ] Real-time progress visible (what's happening and why)\n"
            "- [ ] Alerts for critical events (risk warnings, errors, milestones)\n"
            "- [ ] Approval gates at critical points (especially for high-risk actions)\n"
            "- [ ] User can PAUSE execution without losing state\n"
            "- [ ] User can STOP/CANCEL with graceful shutdown\n"
            "- [ ] User can take manual control (override + hand-back)\n"
            "- [ ] Parameters adjustable mid-flight (scope, speed, accuracy)\n\n"
            "### 🟢 After Execution\n"
            "- [ ] Action summary provided (what was done, time, cost)\n"
            "- [ ] Outcome evaluated against original goal\n"
            "- [ ] Side effects and environment changes listed\n"
            "- [ ] Full audit trail available (chronological log)\n"
            "- [ ] Undo/reversal options clear (with risk level indicators)\n"
            "- [ ] Recovery actions available for failures\n"
            "- [ ] Feedback mechanism present (satisfaction, improvements)\n"
            "- [ ] Preferences can be updated based on experience\n\n"
            "### 📚 Academic Requirements\n"
            "- [ ] **Variable Autonomy** (Methnani): Users can dial control up/down, not just binary\n"
            "- [ ] **Effective Oversight** (Sterz): User has causal power to change outcomes\n"
            "- [ ] **Legibility** (Bansal): Plans, permissions, progress, outcomes are readable\n"
            "- [ ] **Traceability** (Verhagen): Every decision can be traced and explained\n"
            "- [ ] **Composable** (Dibia): UI components are reusable across agents\n"
            "- [ ] **Continuous Control** (Mozannar): Control is always available, not one-shot\n\n"
            "---\n"
            f"*Checklist tailored for: {context}*\n"
            "*Higher-risk use cases should implement ALL items. Lower-risk can prioritize.*\n"
            "*— Made by HOLO*"
        )

    # ------------------------------------------------------------------
    # Action: principles
    # ------------------------------------------------------------------
    def _action_principles(self, **kwargs):
        return (
            "## TufteLove — 10 Core Design Principles — Made by HOLO\n\n"
            "These principles are injected into every conversation via system_context().\n"
            "They combine Tufte's visual design, Aether's oversight taxonomy, and academic research.\n\n"
            "### 1. Data-Ink Ratio *(Tufte)*\n"
            "Maximize meaningful content, minimize decoration. Every pixel must earn its place.\n\n"
            "### 2. Progressive Disclosure *(Aether Taxonomy)*\n"
            "Start simple, reveal complexity as needed. Don't overwhelm — layer information.\n\n"
            "### 3. Micro/Macro Readings *(Tufte)*\n"
            "Show detail AND big picture simultaneously. Don't force a choice between overview and detail.\n\n"
            "### 4. Transparent Boundaries *(Aether Taxonomy)*\n"
            "Always clear what the agent can and cannot do. 🟢 Can do 🟡 Needs approval 🔴 Cannot do.\n\n"
            "### 5. Variable Autonomy *(Methnani et al. 2021)*\n"
            "Let users dial control up/down by task and risk — not binary approve/deny.\n"
            "Three levels: human-in-the-loop, human-on-the-loop, human-out-of-the-loop.\n\n"
            "### 6. Effective Oversight *(Sterz et al. 2024)*\n"
            "If the user can't meaningfully intervene, the oversight UI is performative.\n"
            "Real oversight = causal power + epistemic access + self-control.\n\n"
            "### 7. Layering & Separation *(Tufte)*\n"
            "Organize visual hierarchy with color, spacing, opacity, whitespace — not borders.\n"
            "Push secondary info to lighter visual weight. No heavy containers.\n\n"
            "### 8. User Empowerment *(Aether Taxonomy)*\n"
            "Observable: user can see what's happening. Interruptible: user can pause/stop.\n"
            "Reversible: user can undo where possible.\n\n"
            "### 9. Small Multiples *(Tufte)*\n"
            "Consistent layouts for comparison. Card grids, step views, dashboard panels.\n"
            "Same scale, same axes, side by side.\n\n"
            "### 10. Traceability *(Verhagen et al. 2024)*\n"
            "Pair live telemetry with post-hoc explainability. Every decision traceable.\n"
            "Users must be able to answer: what happened, when, why, and can I reverse it?\n\n"
            "---\n"
            "*\"Every pixel should earn its place.\" — Made by HOLO*"
        )

    # ------------------------------------------------------------------
    # Action: tufte
    # ------------------------------------------------------------------
    def _action_tufte(self, **kwargs):
        return _TUFTE_PRINCIPLES + "\n---\n*\"Every pixel should earn its place.\" — Made by HOLO*"
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/628ia6rWLom+CrWKalvZhF5mDFEVVY3Zp4xM1SUrhhtzGgmA1f17o33PkNkZFxlS11bOvvA8lr/PHy/pbX/40s8T/du+PLrF7F7xUN2Ervtyy9fsnxMh7Kfyq49PnKl07FQ3tpTnC3l2A2n4viXDHHZjlPenOJb3k7j1xPTNUnZ5uOJyz5oOXMx5f82no4zc1x/p9EPZZuWfZ2Pv5y0Mh26sSumYxf9pnIylnw4tt2nE/u53YnXru2a7fQXFAFOfTxN+dCOf/3lFLfZiTzFaZzlTZken/THyVPXnu5zE7d/+xDqVLbH9jh9K/L15I756fP570O+lPnrNHWnWz6dxmmY02ke8uxU5HmWxGn1JnTo3c1TP0+/fD92m8ss/9A+y/P+lJVL/sFy7PO0LA4pvuk4dX2Zjj+OfZf6zW/MDyHq+vTWpvuh7PcdP46k9zyt6nKcPrjFpyku6+4t4DfJf3z+k8kPu34cme75CYZO6XHozyz/7dD0dtHH/j/47HfU4r6vy4PzIfynUV3p6xEj+Ro378+//Po//9cvX8rj+cuv//ElrePxWPryQUc9FPxw67G9jtvbsd5vR7y1x/vhrYNtcyxleXH69vaXMa+LH8L99uWnFL99+eXTqsfq+3ns5iHNv7381/9aHcLfxr/++lt7+vaTleNh1PR++vvpP36uvn9++/Jpw9++/Hp68/v675/8/v1z+Zc/7v5w+j9t/lj9p73f/fhP2384+I8nfjjyn478dPE/cfmdWf7I56eP/3jqw9f/dOBj9Xd7//fPx/uRYnU+HBb8bsyvR7b85fPgL/8Z37/+JDDkR1K13+n85dN/H79/OPDzv78eATFu72Ly72l3pOw6fYuLf1z8CI/fO/kbg7/8UdX//iP8Tr/NCARjJ+5Ite3Ul2ten8Z7N9fZKY+Po+V0xHodp/nX7zu1o6Ccku0kGqrxP377rT1C7A/U/XveHnWjPSrLVLa3E62H71rxF9HR1F9OWTzek+7IpSPLhrzvhul4+FGHDon6I4s+CtiRV9s7T4+y9NN8v/4pS/jriaUd+m+Srpws2pGM018+VPzrr4e8a9mUe35q8rg9xCnm+vRhr3Z6C9C8jZDlRx2IP7i3XTnmf8oD+XoyLUOwONuWPO7ESjajGrZrcae/0Pkh5nAws6d4OOrlO9vzN/Ulj9/c3q9rOW2neDy1RwXNsz/lgH49aRJjGaBGH79PFkezki7YP3Wx793rEPZd7A6rsqekvB0++yjNb6ZzPcVt3s1jvf0pfezrybFo3TZpi9Od08VwdZa2JM7+nQZ0/Yq38ZTWh/tPr3s8fStqadyCx7+2m05Z96fU8a8n76BGX1TuRLuOoRtaePqLdhBuD8MfpNWjlczjuwtlZfzphKGrT3MPZt2rfcfUUI7Vn9Imvp44nucY5215w+MsWxJE5/QX+wib/SAtFR+U31L+2/Q7Tx8B9BFayxGNv3zU/CMQy/F7Pf1w+Z8yPH89qXTIWYf9T//XyeYOk73DSv/pC2O4HVyOuHqV0/1Q5mg/R9b2cXpw/uXUvR8Oh39LmrfZkm7IDuX/lB15dF+bs06cZho+Z2lv9/z0iZEcui1x8o6pD3WG+cAeyfcQO3rk8fyndKmvJ1ujVfWkuaojmSr3u2BiunY8qufbuXW8HZ38szG+ozU+HNG1f55p0EcQMRx9kVTJOTzs5cP9HSMHSTMuh1P9TqMpr/Mmn46a8mGevhunv9279JSvRzUp2zgp68M8f8qBebf/nwXqTxHJZw78AY/E7fYTk3z9U9r/HfxB+H/8/tO/fvnfR49uP4HOwe4fWvR3J/725V9Xyd++/FmdPERp/4+ixN/aP4WJp8+QOTEHqeHY7ORx86+h42/t/1/s+H4+0M9Rg9rbEYnt54bpXT3G+3F4PL0L19uv3Yd8n7qe0iGPp3dKfn0byBy65cAMB6D6KEF/O8h+N9hhiCOBx7cR4j/2vL8elp/fwv3tEPYQ/Lf2d9jzQ66f4PEHZBg/dfwMqvGD/X/5Lyf8gMCHaCfuG3R7Lx+d5bcv1mfwHSj7R/c6vbvZN6j7IWQ5jvMbcHwE1REDMIX8Z1H8O3j2Fczyd8IM7+wewWb72w8OX+9TU/8jPfufgfivh0hT/LeyrQ7jdHX8Eb2/nJpDnHfv/TMI/SHV6ehRh8GPJD088VYUeSt6TDnfA/tnuPbvjUc0FXX3Gr/h7eLI4SP+jtUPX/7f/0LvTzT4A6H+I8l/PMt+996vp0tevOE5+hV5Z1d7+m49dh7euiFf4Z/CDfnzMP/bse8m8kPbt2bo1w9QEr871xETn+qP8dGNk6NWfFPzTfDDkvc8XrZvTe8nVvlXCn6Cx9+7qnmH+7slf0vSozUMR+y1+Yd3joQFm/j4fQgeZwfzY/WowvmHYh8m/jZKfGiAvTUQ3nW1OTi+i9wf55/74eO/fWje5FmZfvfLv5D6d1PSd9f8fyP0fdr6QeDX0zv34qk76uMPn9yO7H5n2pyVRzU4Kl19vM1t1oGfbSuu38rhb+U+kE3zOfq92/Q/x+0RkN8iM303rqOV/gvlfobAz02/r3On7lsHz95l+jPWwM/QAumD1vDZun4364/vOa1M83bMv/zaHujily9t3OS/7xXvyS0ejsXj/Pge+A5THMVzKvOPt0/R3k//+BXCt+7296MqxfW2f8CU+PbRGj5MUrxJvrqhGv/b6XPI/vvPEfuj93068HSMANPn41//209N/376CJX/fK7+b78LqL//HKYPKf44T/+Owze48FGG39x+jsR//89H60+jfta/g+3ngP33f/ldyD/kxHu6budjNv6f3wx3LHxY5cP6nxodjz9kfi//oHS8fDD9ckzl09a/vXe0/cPpbwjwKdc/+4c/uH+y+vUoffV7SDm0OHrLN0j5sfZugZ/ue8///0T7w2Z/TvpD+F//4duR01/yr7evp3/7x1L5b7+c/q3p2vLIs4Pq++0Agx+ypW+nbv/216+nN8Hf5eWBiw9YPOa/D+TvxH8m+x/q+Xc6f6rzu/OBaZd9aPy9Jn82wh8MuuKbaf7EFIct3tW6PCLs7cJvOfHTHV3yyNPpbbKj6k+f34L8x5cjpeJ3gf6WVO8t33InHv42pkclB+Gv0MHteP/3DyWOz/6f+8fXdnfww+X1YaNvH31uO8AJghPHviKHsHNKQFieFTiaxymFUXkKISR6zuIUS4kERdIkhrKEoDI0oygYprIkRXMcSuMCxr58D50DljRN+WadpFABExRMHp2aShAEJSAyhwqUIs5FTOQokmckBEHJz6NV2Wbf9PkU8m2pfsjf4P9tqqN8fKr1H18SAnt/J4mNEv35w4CAR6GB+vB6tTGjc3lhprLELXkUz+NUT7NzhdWwd70hAW6yOp7PdBddaIr3GZamXaYn5GfcKDOO6mV4TtCowc7ZE0Vo1CqeMn4XEYbcd/KYg9zHhlzchIOX+7mXJI0DctNsijxR8qcKUngEri3+1PYRd/nlhhqDVkThePMK7QbTPZiDipARyCPhC77yIrRcS9Pq0udybRmXdq0CfSKbFa0rT+1sTIsgauRPzcCR0RksBYaqWR2C9vmIQFveGslbJ1y7eHWRZ4IAz4tADUhODkjnQFNbQtZQ+xFR5xiDinqwuAQpaZJoU36GwVURiq/lrMw1jgM5iwFMbKJADHoZp6HljFpBEWQALGpyCfn+EMTiFcVxLi6ic1+YS/sCAuG27Jfoyc+TawWc4OjSuc0uCqhlhUxw8a6buwTiAHOjUdJ/7bNoLDdkW9uhv5jcRsJ+TwtifX/Kxh1Ia50HugLOLJXHWPhVB8WqNzQ1LaJWDlbOpJfZMxevz03pJXtj587UcoPqyLwwKIcBmB86bux0wXoGzFwFNFyNDrQ99XhrdOtCWS6Yemmihw/PfKHZ04O3hgmBBHg+Ae1OPwMqgtSK3noeaLcaxHzv+cw0dwcqCXYGfnhIwXCGIdgOQLqMEiJ+4KbZKap4QfKWuN9v+/P6SunqOd78J7Lvz/NzVs4JUNzgantYT/TCsvSrIULm9tzvShZmPrLkZY/XCtyLGwYEdonEPdEOT6ci+SXj72fcIwSMfUVpyG2682rixbiZ5/kIyknOq6vCrra5nEFQA/uMHYyLJU4MZzkFuLQL8TAAPmyFs6ug83TtwwkTU8Kljpg9y8rTyx84MqOv8shPR1l6q4X3vHWehpyL8TNxsEtPREGY9AaTGQURjARkiV4xreTUc5zIrbtGaKOvXs/Oq03cQLg/DOVWlSZc8saMDBh5MbGHnd9gCPIZ3QIwxsV0SD1H/PVxKzfjFviA0ZXuK2fWLkDN7lziadIv7b42Xo/7cewoBmLd+7kfcKelQbjGDE0eLRR61s/xFXOs1TtcsOV5+wqwlvcvPSXd5hsBSyS5hxMF3XKgYcat7YTI3fVbJOZci4wzND9WSMzTsfRJ9kyvCxo0SUYzYV3Ht9s1hGOTCkPXqOZFfqgmBhBgRJ8f3l2/Mc1Lf0ZxAtsadleVxyNyCvfuZE+QCTXIRjywTDCd4hFlikjS9SgaqSr5oVNne1N6DLrA2ZaQZd3PML3FqTU4YbDuabBzOJJcGUqGhsww6DO6TSiIe7D7KutL4+BJ/1wdmwBm6vGYU8JiMTnDXOK1BQ3EGQh8hNjOiJmM1fFOJfJ+oVMCbl0SAJGrmzfXYiquerwqvMgcJc0GaPr1HDGTokoY20ymDweIT49Gthk0iObANRTDR4liWuctV39uwvRlDavM4h1AjpcWkC3z7AVn5wkGhkYDquE+STMlPJ/Fp9d5BPLtCa/dEAuPmN+ue5UorlHf2kkeg/OiMR3kgDRx1yw85QgXAUwyv7QzTlrYLug1jzRol+Au+sj8ELEmJkxZ5gi8JbJQoSQcOAlrJBLJ0jbEEmcf2iPLW8UmL1aVh/uNvhphdnXGvshZYSkhik1iHdMgXA0W58XBPcnGVNLb28Y/XkOj81aBXW7iovt1e/OBPsDO/aOhQZrOLwbHh+6e1gEFezgn5V6loVHkgPeutO/K3t7ca5yXT04FJizGtNQ73/SNgloGeLWBZqdZZ8TcVRhIQgtZh00jNufVzZ4EsjURdr/WFfjK73kOiy8NZsT47s7CbXBYLqcrojzf5FfVFr08ClIUWugc8PC9ILm0EC24LxL38lJmo2yRBXSkQNUHmUvWuZhHCC/aKilcSnX0mz6guUqtlgKWCIDvAFiNtibmzTaqMkUNYKVcFBYqKh+9DgKsxuXQiuU8xmuEh8WD4c1LkDbLtTMrnfO8xlOpYSxYP5VvznWmE7TM0pcEU3XbBkqEkyhcia2DPVh67+Qt5MGIKfQF2YoKBFXs4Tj4ebmikAhttDbeIFYSODdeE3LnnyNJYiMemtkwCvSdvmEpHXqCvm8w4OAmdUHHEfb45i7U7dZknkXcHIun6WKwqxy9m8a51foXhoRxpitbfQZabD0z+BUmU/yCUbH5uPKFYMdJCZuEG2uFXI3Q/MKrNvWJzqYoD5/QgLqIDqqLS5GgCsyKCGc8HUMcnSsyCLYltbL7QG8oK+ngtICAC57bY1hCdzJv15fG4tdif+FgjneFeUF2mbCO1t3CNbC2txtg2Hp7XWFh544Oit4Ug0+DGiHntc7aijQcMDX2DuRwjwZdLtoMtSjmQb6U2k16KOAFtkBV5l7YxEKlxs6c5nCl0ArmISvD+Y0DM2dSnR5+/nwR5D08P8cnEFNPmtouUQXJaDVqAihJqZ1KyejavOTeDUrmPG1r0YdjaFw+9CZ2YW7U5MH0ZAgw+FRAWRzu4j1GlSaiZoOLvCo1z6rI6w9NklbgPt1EhtqfD0vnEH2zA8i+Cavnczlf4403kNMYrtYt789c4JIQRj3aRrWi7W7JrwiMVwTYWt29rWwlsOWFPMs7r12OUZphhJlpV6SusVxhkYImfLfbi4cLpWumEMOqgIEUTIpm+q8V84p9taDWHgy0gVL+QH2ofcCKEdLsswGx92dXPxFW1ZLmqm8F3bqish0ohKoamDXEp0S+buo69j2GNkfZPD+uQzLIPa5L4+SmxiOrzuiFWm2MmHxAeUluGAo9rTepVgev+F7DR2O36SZoKysrOb8a4Zf9zGd3uYnNSFp99/Sl67lCadblxOtoXiBOVV2nQx+RvBKA0ynRyKBna4uYijanek1tUql2/IwOsM8QQsYW2E3Znr5BSPzZ35VQCKNYwvzJw2Qp5kYmMEYy0+Jsly7YxlfL/SE9e6GjpY6DCzQUMvI6H7WydGBbfbmQ9bwfAJMnMZ3l7AgAbpUo8IkhXHsAChCBVZd7hUVqyTCLjTwJw3dxZpY4RmrIwGPGdHHto3EGo7qGtKPpozC8XMawasmutA5s74giOsWm0RRkqMb5Hi/8kQXYrpybVS3jvfGfDFrLenTlryW8oSVHGKWxOCFssPUNdiR90A6/8OM1MxjgKqivKHle7LCXI06fRJ7O8/KqFQHFRm0WWjN6TblDNI6yY4Y19yHKVHXjs2EClk3RuV4w82y/i1aJEQHnM5QT7BXjOozFkrIDaC4pz0ylFq52ub0ekF1eWZplYAAnugeBsKCM+vPr6paAbOOkr2MTsD0A9GaEk2YibuzCGVTe+EyNoJSbQKKqkxtf0ONCWgUeO/Ow2lHNwwMUJk8qyRkNg0K6Zs7h7Yx6V0R1Xclg74CFagpV4VzvlI9LHmxkatW03O9y2euv6joK9q4hs1GPbHgbJrp8Mt3zShqWJysV13qWd3+aUg1fHlweB/wLLVmNFapNvKWAI2ilBBc307C9Lrzh7kvfod6B58Pa4QNRblGTK0bhrrpLVJMWwAYnLyUaaNPzFsjP112BMsqrNRUGJCvKNtr3W8RXgwm8h4qn5tOzkljVxo9WENyOKeIRg1tHgOnkJZWf3IpbyVzvUy0geenBd/ZAG5rkuVrZS3dpPCq9/JpekrNddJD1GEZhKz+2LvM2K9hDi5I8B/d5VSwhi+TxUi6Kq2k4RchDkBtCOTEq77aQKTn6aCXBMnEt5UjmxkA85l/YSaxBu+1gVgnlIcPa60iXNzL3d05F+Kyxu1RdxuvU8QPPYPB4sR9V263X67jR3MrV5YVQUjuiLIjDE/kpVLji1Q7BRTibQ94dSfbzDq0PQduL5Og/8vZqUTl0vXgCbs0d4sblqoh55FweqAQpTkaDHbxbULKwFdXW6taWDAhGx/hiLbzVs+7I2lCgeQPy8nSrk8JwxwE5J66GpXZpRx1TRizI0jiMfEtIzBxeO4dOcYmrZRRwarMKIii4l3BvjzepucUdA4kXLHZHJhpenOI2q04KZM1miu2vxavtWyZ8GZoep4mL22h/IchwlythLEUtt1NferBq7GaiFTsuH9426FmpegZWMB5hhJewVAq9BFy+0wAYhEcHo0iARHk4azuskY73asFmrr9QV1d6tApoVGXXwsYtmwGLHyuOYPVtNo55QHkuVUWTF85SX3VWisSe84UuuUdJ89TKdjfggUeaAOEPITLUUOGnFzcPk24OHhyBYwIRc9BEAF9461XPawvmVWG3K9gspZBKpXJLy1i+MUyDM4fCKG/T3v2CSdnY9jU9jlk2cHUwVoVXPx+6DWK7fJetkO8yjNb422CdNcYvGPrV986kttymSEhDUsWuV7Y9SuFm8fvAkg8fcYOHfbcYibD5Iu4hdygl1G9CK5S8/cyJHSJ01rpcBoGaKVjvHi3IGj26MiWTa7yuJBfWuK49t/LCFbkPfEj0ALdZt1uurbnSxmAJTPKLBdcrdxt8jcpXfpfz+7qiFX3AjPaiwz0etrzie3pL5XoYXu2wi7Gz0/ZcrFyIS//g+uK87ImzcY/NWY5Wbm7Z6qSQNamTpCreWG5d74R3TKP5UbgI1xu8vkpC8l7s86ldLlGux8dUfI/PN61vuEQYRIjWXxStudBj10XMDGsp5sNU1uJi56FNmq/Z1VOapXNItrpXFHaWPIqTZQcBliNqd9u1cptMcNmQzehomd54vjeZpZ2fZPJMK8QQJPCudoNrlTEbkl67U7KWaa0nB1BZcXfnDL+SJx51Z/YmTOEG2Ji5PxDqQRyRKxbUURQGq3sMgfuKnWfMVvGlKc0LcJUwrSIFdZFk80iIEIGH1+4ecHhg29GE9wdm0sIGxPnEXc8kJhhsLl+tAd5fd6Z1RBTvFINmCdtTKMwQ2RqzePcuE84LZn3BaxDK7xrAs/TSZl78RiPE2sngJurccoSc+igfCJzzw3C5EPmu1AtfSZ4thWy2MnL9KLX5ubFhAnZuoxHSzeeQmJvcRsWSWkcsiR9RgpQZ0qaV24itczcCZqHRMVSS82aJWqjnpFuZ9xYCTO0oAQZ0lkpAcoSA0a/6Qt0NXDcc+gUptue9hJEUUjR7ARfS4He9CDfCSJNdR5v4aUf+zWl0xjlvnXEnr5xAmAkoP1IFZZXd3oASGkirKsd6G60LC4nOVfOzfThHfXiUiYe/Xg5A1TKpwReE/kwe5MrXNucJ3HKhIlsThta7ECYbVLU2yXPe00dhExyhAtVajmRWgRP8ogydXj1uW6hX5yS3Z51iLVyOonPqamKaVca5Epan5wPhlb0Lerq96GO0ddowmqx94Luoz8uwYczbmlIHtpXRjVyNPvVDEeiigc+bKoOUm4HowVOIIK/u1rEqM/4GMF2rp3Q1yj6V2FZeDskekudXfWFo9yXqdfAk9UTJe61heSYOBYY/QAroM4hj9QVLM7IRqJks+HtqEZaeRMCEDib72gNrPnDWPSpm38CvfvYQmp3vgbQ73JQTAYHeb/g8DcytftLNc0QZf2i6jg1TC6H1vkn4O9vm8xJdEFtYqUv3OsI7f3EZGnm4emlispUI6eo97Ed0Fwwrs1gDuW15zMq53b7gM57Y0nrGbatv1duwqhU+y5fJf9a4AHSYZW++v+d1GEuMSQqJaTXFY8uCOxPMkBX0cKQtQStWgZfF9pEK0+2qHwgxuW4MkZJWXpDYzL+gRpwS4FbfK1vJC5zBpZnEl+ejx0yrBqQNm16W6vT4MSzh7ggU7c49wOHpkKRYgH3qBlwjpkwFZS0aGLmZD5raCmdO2lhx5Pbbq92s6qFoVaekMLnvdybEZ+IFPn3ugODimhavHRRYziD9eXmwiYy8mAK94IT5Mm5VREhVGZTC5SbRDV+Klb1QdESmgBDkQipFSi/cr7YXWgIkIzbgHNmVTYQT7pdLtY02MsSXXoJJ3F8BRvECzKSSwYblZUU5BX6k1b27U6xDY/amj9L5ppsl7BJaq29oyifmCLpjeYHs8+Nee13WMuaB3K48BVkcgkSPbkpWK6wSe7GUGZdrE7lSfWX4NtlZAG11a1YTCcWWRyfDhrNPYhBsSErc+N1U0RamhTKtWjZwAyPQBldf0qDHMOyDUOVAMbhit6SLfNUwpwUQdtppy1CPgcRbnRA9i0fTHNxIcbRLh0PRrBo30rSqQh5d9ZKzaRtW3uPKXPFo8YbmABlWTeWc7oSeb8csju9kwM68lo01OaHb62k4BZk0SUjqbDLOGcxcj/Gd6m7X1Y4nlwF56zma+Es4o9rumr5AVyGZMMmBpg/sv/E7hrobvHe1aPIFl6jZUjyr5YFIinvXEG47p8gAlpNzDyvp7FGBxRaC0J1xj5Q4WgCPthabPKyiRyJu1DPIzOeG2w9dHwmS5mXG0maMloUoYfUaS9SLtCT8knpWw7pqQlUxI5mgRRdW1UuNk6mXHkWNfe5WwxasrFXm7VxfqvLIZmWWMjZYXZ/W6CI9xo3yzps365igJh6wMh6mMcTWAdJT/OqGWuZME5G198dw7ypYCej7iCP2XqZ8PXbMVQcgiVzBVZc3WlE0aqj6gr+NTxzDBN1VJcG1wmt6tZA5NiHheDOVyn5mdhKTWJK8qsTprehRvRAp3SI+LNg+VoqbDxfT9uipp4OUaD6IvmeKANbl8HMPkld5i5Z+Tp4Ec2fYAIZh2981bbHFovV7houQMb9RTxYTJ7RJ78MlksxFzB5g5R4wbKWC/O6faykBXzG65EbrX2snxODsJlAoq/qreQuokcf38LK4G+qPXIepg+9Hh0+L55lhQ0m+N7fibkDpc/YIV1UBCupeqiCLkJYmN085Y4YrbPjN8t3HVpK2EPXElj3viZouURKj2/EhLMMQuw0e8Ch6CChMngn4hiQI8YqhvcNIqoc9J7IZO0nWuGytUh16rjrm92t+jBgP6orCq91H1yvUkeC1fnaUsSwQB18w5wy1lH2H2fg6L/tW9TeJIw44CPQd6Ns5jCjBfW9Ec7iI5UK1F9I0ybL3RAdb1Kmtwsy9Gl79elFnrn0Au0o4GYkqN75enMpuXIal5lngFOLCXZZQYXLGUHwet2SNqFbqzL5UxfIvpnad0ZJk2I7ucIQ5kv2IVr7T7GLcurUKj96WM/fiwJ6uqQ3MdRKrKMYFf5lTOEzcpq6jCGlUuAmWNgRFQSyLS6IVrwUbXRShsR3ycT6In3P2pDIqceKX+YQGHPN9/0w4iVTo7R1HWq3oFi1RLDAOqqVv3Ts8e6I11HBlqEmcrAD+MNlkqHfniGVecYZncME31ilV8mWjOqu2BFmUNpVD2BGwoSCyDmoy52j2gvTe9obFo0mZWYCZk7I4qdG2Og//mR9VvR7OyFgwK1yzJBoRCYDcKDKb86cmLGCj0V6xlMgxW0qDzOVlrJOGvqy4Btqr7ld9Bxxd0gaTCKsYg4BjAcRDrGnqJONG1BCJISc100g1KACHsejKQcwG4sE9J5dg77Moo2TjlKWNqFd19RrF35rgGLEC8L5NpCXB+DN7XbwMlcWz3rkzqkCTBcJYhy0WZrLVA+m2+XEjPQ/NPYnaDCJch/V6adrw7Pd7cna7LNI31etM8FV7bUUZaAWKOJALaAg5Cw5OYg/kQXUWn/aNrPnHs43hQdEfkxVNV9XxBtx0c81tjvRaB6gmMMKctqKlCdMC76BuNSZ7w020x4IcoIlH5iCzLHRL2HSXZdo9GNassmgjwpQBw2IWh6AOsUPnehbxLdAsdB+uYOPK0ZVIapwW56RGL0Olwjus2owe3AEdzh8bdkQ0ZT7MZzPvyhnepkbzc4HLCdm3xdiqYvQC4sSwNnvxAK/zAbOwY45DjWy5YhjISgmnUSt8Sc7cFIghCpgyQaOTw+t0HJUibDDTs0CeGA2dgwDR764szJUVN8he5/P8eBUO5WCAsUMzKFYHdi4NiXUUJ4JsuKGLsmb1s0fKlxYRxr2YgYHMRQvqJWx5bEQ1O4GYD6BPCVkqRpP9xJarBsQuWIgddWzErr4BNVGZDyRpegq7VBQQpAssXmaHCfXF8i0IdQxzm44yyJJaSlxAb9+Js+OToS0BEW6YvfPk62NEhRpgWUd4G1RqottyEe5bWG5xhrWSU0x7NLviNYsQP1NxfsTxTBMFebOpdLP7YH1kKzGfAaqfNjy995mRoyiJPnyliKKMAhbsHrVWGCxqdJRujMiu1BlAUGDU6qTT5JExkK1eTePiU4jpmWUMN9uEwCUblXN7UcECxa/klC07oT3WZghmwQZNT/eN1HnhjRm5Mp6PYY5F6PkxPBKiWHBfE9LJb3t8QpXwccW0FlQcmRiea3XpNxplRORJPAbqdWnGdo8pu2dwfBTgOc8FYt5gOkOTUUyTrI1QQT8mOgsyujuAleD0QApbwD2gPW8+JY11BMTWYBhh23heVxbIfgFNutftMl5oug45OO9kAuCy6Tl0mPv+3g2i7FRkpANZ9Iv9DCI+mQhz8Rb4oQywZ18rEFAkLMm23DZERL9EeAgeiCCrN1YVL8HzyS/lUz4TN3AoEcdodive52D32rt6LJxbFofzumjDmyEndJQhN+hOBWD3DCTRjawbuLqiu9rUVQDP2aAvR6k8Smg2T+417ZCZFJQc6RoCtBEE0RpTUl0XBhva7JD2dbmXBJfFN5C+ch1y1PKRPDc3giT67kAS+XK9BDVG9VCex+2OBtMDlVQtxVOjW8YUFnc/BjdjDqNDQILIpwCKAL+O8wOO3ax1Wnz2GnPKQDLDICy0LleuNSmby47myjkT8XSO+cy/3B5sRnSyTIRxv2TgzmYp6g6DF3D9RdjJbj+DHhi9rAukxuS5ugdXWSoTc5qeeYy0tZ7v/jCxryIpkP7yRL3cl1GmTannMk808M48pG0jOJODDCgJVkb1xqonpNcb0TvLbpxm6XzOKmxdwq2C9wMUYWvtn3NL5WGiJuGu1wt9kzWrpc2C4uAOiUOfyjDGlADrfK6KOUbD5C5pVJB6HHBsdc+mQmPZztl4HsSOqdv9dawWaW19XNzzTWsgxXiotHdUKkYm6ZuqjuFQEWargKjOUG0iJI4Sek8waIS4EyIc2ltRrzQHum4qp2SdjacqN4fdnfThpx9ywhPjSZmr82VqHg+nsElU1Ju2PWJdmV5ePjlKd3ZcdN69zQMwscc6Fvfofnzdh/td41MBFwvKLXkooMrGYddmwvl4CUppTUs7hNhGOSbW520OsqQZS3Wfs4AP4y5jmAPWw5nRaNaRI3mqHaDo1pnddUVXH2HQCxFeyFf5nCRLCRsanwOsbLNat8H4SKhBPfhFCqWc1/geZGccqhJykYTOs8EDZ3lIVg74/aXo/fJitXMiVagV6sIBLKOZqQdRZvjucUaBK7AFtcldazMTyr3sJ6cqXD+93nUFKluPo6TdRKmyqBe3rrLu9tzj2QO2qLt7ihbgF9VorxiX2PQsPJ7Xx0VvGqS9WEmhY2FXoqY4H7m5mObjgdKguZYqVaCzB9IJ2qKklCtmjLDmNG7hIzTxTdQA6Zlruy9L0tzrUiEmdjEYRc/KS7anZej69Tm8NbN+z5osBpbSd2aHVW0WJQf0rCSaojfqwzYH5+K/tOUeL/rV6tcBLbMjx29R3lMJWDOzyO69LPPojEiPXM3zaxCQr/uqNBfBShbPwbJoSHnrzkWe34vmLhk1R/Mhctb9e72tZ58qRQvPWTDt24d6Yyh3aCyjhIvlAldT+GpGwItQjdVaJVNIru2O5LyXu8ogNyutYie+cV5BgGE/y3f96FJ5O5vBo8aDK03ZEypcV+AMTLojRsoeoDS5UDdDLYcXXfHYuKTV+Fj6mk0d8pWNYFX0VQQgAq0FpNGrCJyx1ECz1CPMjAdCXNTQztjl9cQ9BDeL1sQnBKv1FnIq88B7LuArI3XFHJC8M4uInql9K8U6nkUryhuSk870OAtKQ4/ZVG1n1ub7iT8jfJCKaXhh0XP+Ehpdn1Urm4+EVyk1OPNnSZwGk/FYAEh2qOOuKr9djbEhFtkNYQANopu2EUFGNDOMr1pMgI8gWMRanh9w1bNdmAcmXwcRA+vzcJG0B/LMzASokyHNHq/yESUvBZzTcFbwcgZvDe21zC6rfPncCIKIrs+IgBrpZSxPioBc2AFfrzuV8OIlwvDJm0CXGkA2avsHytgK6R81Hmp9XyGMuLWBcO44VMDzQX20y9lYyZC+FfA1P4wPkxJ7K5QYRW7+hRoMoLqOgXh2M+y5PgAo2ZLBoAUaRM9oVCznCWTuyCt5bTkCSQn/evhi6VijnLCsV/evJH9WA6HK6TE3PMWkmqDHhX/OwVVcS68EnVJkiVELGjbPFLM72io+wzllRTCFeHmeVv00L8VD0EpffFk9FndBG+MAJ/KqRDoxOoQMeYNqR+FvYDW7Y66XvC9zbShPNV0pGkc2a267TZCu+NgSB8raVT8/MzPSwClBu5OsC93A2cKglv1KqPvW4ViHEK2eQU89Ng9/e/vtRtVRnQVazVAehqpL7NQ5K1/jR4F4bOSiQkb2CXbhX4Z7VCtwO4NKnUOkSW0BShXNWm5oMOTXKlLIdtjy/sxy+mtjjwH1mCutmdeztGcBiX2YqBq+dlK3pqlghXkNBMC38mJ0a4CxjeVAvYDZ6eKAe9wEBmyaduwx1eaYdiGS16Bo+ZjdjxF27RyXGF/4UEQGCCLwGSRF0CNAI4IOGPYwMRRVzwfYG1hzl6Egc+ObMY3TviSIUrIkFQDdDZpnmE/vjvbAl5JtgfM1vPPhUR/Inusd8OkmL24LYUm4yLNTbz6ZlB2so/Dz3PU3sQYBSAD2piySxa+Pmby0VWHUyLMJ2SMwDi6wY6Jj82sPpqFJgBdn2y7PfMlVez1KGLAOPWLfeBvwmWBiVw4braO94+vOtmcUnIWOBWM5g4D702hnTwDapbJqleELt1i23u1ZsXEIP4HRhcc7pGxFqp4J2lyeNtOIFHjuwwUgoQXtYU4BVkHfaDWWd/dK9Fx3zibrGK4oogDrqqhBKlLB7rWsN35ZsEaRFDvdQLBwQXADHyMKDYC/3xspSmGweAa+OV2nIXHYJD1Gtwd1nzZ1so6BaS0vMpspDBYYwq4g63XJn+jwSuYOZjKAsGzIG2mdD3u5t7G7FVa3/El3UILT5hir0Hmun97aH+itQLVjqGrRIgZ6eZwY5Hnfgjz0H304Tfkuewpw2bzcTM6RJATpNDx9ySVxNPYHZ2RKuC7PZlN17uRRLL2QsW0584BLOoaOjBna3RHM221ise6pLbJvKs+y40jYrkhdJFp46+BI3HlhXRP1zPEqJUp9IPNNRSGIBWSuGM8+URfNkZFLQAazbDoMFoVKx0p14kXCeVUhsA4cHupr6O6ajfZoX+LOXV7PsX3oL7h1XS3gHcK9qDb0io++q0mqOcJxh9HWfBcrNL7ZKZS7asGqzJOGjNy13MZiZP6eP3AdSgL46Ag5XJOPKKyo9SJjZZ3it7UVVNIWfcS+zFiKN7bWv2qBxLp1DkvShit/UTdcKlqwMJu+JQcfl0UZEuUr8sI3yxhnG9taJt+uARfP2xEEET/wMUQqnjsnc/667ivNPPsiw81ncBH7x/bQOaH2wNhUNiMWaFt4Pvcmxq6yJeFVjpvNDuUBPmtXGchtzNBgEWUhDgP3khJeEpSNhQg17ca6Xk7ceqNGRm17aubVvqzdOZRsBemnGIYg55bzXKg/2dhhJpDHdCEyr1IKYWv6ulpPckPpBO7AfmgBZLzNfh0kgOOk637uxHjwmH7qSUcj+PRcudemyugaZK0BIa0+828cHF20db2WBDDT5wG0K8VFDLsTSulhx/db9lryuzAM/CVVEr3wBj4wL/auhpSV0hdHx9TYQLB58g/sZXJD4cjVq8jlHJe2ozvtK48S/TiVEZkYFe9S9248r0v89O6Rm0rZZNqodFYkCfcDDVe88Qic9IG1a6MXceTfRInqZX8H5wlUQXnhzg39GmfEX44+NKl8rC5N114Bp1IU6Mi39xdzUVNnrjQpQByB/DRGdhKlqIG3upWX+4oHdzOuWJ9HBozCnA2OW9MiJ/mKXxVctc+iP8kzWt6KAE4RiZFUnd4mYiZCL3y5dxl3x1juZP5CmJcHj3YzeYlf2QPhllehXRpUyiB0GgeyUJbYsmz3gtRQetnZiIO65UqGTD/rrpLaE+8ccTduzm1VwSOnduJeP4FuVJ5Hu9VTX1Q9LhCkguMEFZTGCbi0Zyemlz23wcbBR6TjCV2vIFOCkVbvHsArLExMO+ZUQdsbHerY1XrZZx6egra/e0+0UAxeTxfP9CkBgGYOec25rHogkZxxFHESSWj3FAb4mMjdmndBx4PrNRRwf87G11Q7fXHMgEFJhDBJmjZrqkqU+FOZ86QXQ7ySDKYX9UTBXzQzI/osaD0o2CHHJs9Q30ilTuO1OT5M1oAC6T6/QLkmz48+fz0wQJrK2m8dohadvp5f/WVqgLhMHBU1ehQCyj6BZ6Tw6KNYPAV27tT2iFV0D3lDFiG8kp4ovNzFJ9hQRDLhyzVq5qFBk9hnE/3SdHTui+dzsOYKRPIDvFQcwKa6AoZ2Th3zegPfgtK1GD4kAQCw7zPA3UrPnFaEOvd5jWYZyc4xZXDCkAACdD4/U6HhFBCqvWNWVu7TAgPIzjSghfXGeYVl9HFOF9YJC2MEQhFBF6REDMW15KD2KH1DzkU6CBEwrtXYiPKCr697mV6zVd+pYp/u051KZ5wMNgV71hO2CNAzcaYiDW0YvA1lIiupHFRAu6nZQhQ5WvjDo6UvAAnmd8ai7qChcdq6X9ktfCa6LC1DDlatqLimYpMqWCtiRc7axt0B0EKfG0zidSL4Aqc6uTELbQLZG3Wbp3HOmES93xBG3gRZ9McZou4lQFCJNx2j9f46z0d/NDr46XWFcjQnbaxzk0S6s7GTJNaDK0AID7AnsWapQNOM+oJ7CSBxOfsFEMT7WS0RBLy1A8gfk8Xg7GN2pekvv3x5X4r5dv/rD9dLvvbvvxLzf+52yedFkIP8+5JO/nnvKc5+/eD165/w/l+/fBnS8uD8eSNmrOfbt4sl3+7D/O3HoT/5yxKfN9um+Pb+2yVf5vLzD96Ut/bH1alfvvy4QnY8z+v7Os33i1hxmubjWH5e8H4ffV+q/LzWVe7x96s+H8c/ru8cIn6Fv/zv/xeIGxF3a0cAAA== -->
