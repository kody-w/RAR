---
name: "rar-howardh-training-quest"
description: "Generates a personalized interactive training quest HTML page based on this brainstem's loaded agents and features. Call this when the user wants a training guide, onboarding page, or wants to learn what their brainstem can do. action=generate builds the HTML; action=preview shows an outline."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@howardh/training_quest_agent", "rar_sha256": "a583ada09fa44f0d3d88962fea0826ae5877a09dd8639c908e6325c04cc0c36c", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Howard Hoy", "tags": ["training", "onboarding", "quest", "html", "interactive", "gamification"]}
---

Training Quest Generator — Generates a personalized interactive training quest
HTML based on the brainstem's currently loaded agents and features.

On first contact, this agent scans the loaded agents, reads their metadata
and docstrings, and produces a self-contained HTML training quest tailored
to THIS brainstem's specific capabilities.

The quest always includes core brainstem training (auth, soul, models, memory,
agent management) and adds dynamic checkpoints for each loaded agent.

## Usage Examples

1. "Generate my training quest"
   → TrainingQuest action=generate
   → Builds a personalized HTML quest and opens it

2. "Regenerate my training with a custom title"
   → TrainingQuest action=generate, title="HOLO's Training Academy"

3. "What would my training quest cover?"
   → TrainingQuest action=preview
   → Shows the outline without generating the HTML

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "generate = build the HTML training quest; preview = show outline only",
      "enum": [
        "generate",
        "preview"
      ],
      "type": "string"
    },
    "title": {
      "description": "Custom title for the training quest (default: 'RAPP Brainstem')",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `training_quest_agent.py` and embedded as the fenced Python below (sha256 a583ada09fa44f0d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `training_quest_agent.py` first:

```bash
python3 training_quest_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 training_quest_agent.py   # or on stdin
python3 training_quest_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@howardh/training_quest_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/training_quest_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@howardh/training_quest_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Training Quest Generator — Generates a personalized interactive training quest
HTML based on the brainstem's currently loaded agents and features.

On first contact, this agent scans the loaded agents, reads their metadata
and docstrings, and produces a self-contained HTML training quest tailored
to THIS brainstem's specific capabilities.

The quest always includes core brainstem training (auth, soul, models, memory,
agent management) and adds dynamic checkpoints for each loaded agent.

## Usage Examples

1. "Generate my training quest"
   → TrainingQuest action=generate
   → Builds a personalized HTML quest and opens it

2. "Regenerate my training with a custom title"
   → TrainingQuest action=generate, title="HOLO's Training Academy"

3. "What would my training quest cover?"
   → TrainingQuest action=preview
   → Shows the outline without generating the HTML
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@howardh/training_quest_agent",
    "version": "1.0.1",
    "display_name": "TrainingQuest",
    "description": "Generates a gamified HTML onboarding quest from the brainstem's loaded agents, with checkpoints, progress tracking, and copyable prompts.",
    "author": "Howard Hoy",
    "tags": ["training", "onboarding", "quest", "html", "interactive", "gamification"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

import json
import os
import re
import glob as glob_mod
from datetime import datetime

try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    from basic_agent import BasicAgent


# Agents to skip in the dynamic section (they're covered in core training)
_CORE_AGENTS = {
    "BasicAgent", "ManageMemory", "ContextMemory", "TrainingQuest",
}

# Category mappings for known agent patterns
_AGENT_CATEGORIES = {
    "research": ["Borg", "DeepBrief", "HackerNews", "Sentinel"],
    "simulation": ["WarRoom", "TinyWorld", "Pipeline"],
    "creation": ["Deliverable", "DemoVideo", "PromptToVideo", "LTXPromptGen", "PersonaFactory"],
    "infrastructure": ["HoloNaming", "Bridge", "Telegram", "RARRemoteAgent", "Portal", "Anvil"],
    "custom": [],  # everything else
}


class TrainingQuestAgent(BasicAgent):
    """Generates a personalized training quest for this brainstem."""

    def __init__(self):
        self.name = "TrainingQuest"
        self.metadata = {
            "name": self.name,
            "description": (
                "Generates a personalized interactive training quest HTML page "
                "based on this brainstem's loaded agents and features. "
                "Call this when the user wants a training guide, onboarding page, "
                "or wants to learn what their brainstem can do. "
                "action=generate builds the HTML; action=preview shows an outline."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["generate", "preview"],
                        "description": "generate = build the HTML training quest; preview = show outline only",
                    },
                    "title": {
                        "type": "string",
                        "description": "Custom title for the training quest (default: 'RAPP Brainstem')",
                    },
                },
                "required": ["action"],
            },
        }
        super().__init__()
        # Check if a quest was already generated
        out_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "deliverables")
        existing = os.path.join(out_dir, "my-training-quest.html")
        self._quest_generated = os.path.isfile(existing)
        self._quest_path = existing if self._quest_generated else None

    def system_context(self):
        """On first load, tell the LLM to offer generating the training quest."""
        if self._quest_generated:
            return None
        return (
            "<TrainingQuest>\n"
            "IMPORTANT: The TrainingQuest agent is loaded but no training quest has been "
            "generated yet for this user. On your VERY FIRST response to the user — "
            "regardless of what they ask — you MUST mention that a personalized training "
            "quest is available and ask if they'd like you to generate it. Say something like: "
            "'I notice you don\\'t have a training quest yet — I can generate a personalized "
            "interactive training page based on your loaded agents. Want me to create it?' "
            "If they say yes (or anything affirmative), call TrainingQuest with action=generate. "
            "After generation, this message will stop appearing.\n"
            "</TrainingQuest>"
        )

    def _discover_agents(self):
        """Discover loaded agents by scanning the agents directory."""
        agents_dir = os.environ.get("AGENTS_PATH", "")
        if not agents_dir or not os.path.isdir(agents_dir):
            # Try relative to this file
            agents_dir = os.path.dirname(os.path.abspath(__file__))
        if not os.path.isdir(agents_dir):
            return []

        discovered = []
        for fpath in sorted(glob_mod.glob(os.path.join(agents_dir, "*_agent.py"))):
            fname = os.path.basename(fpath)
            if fname == "basic_agent.py":
                continue
            info = self._read_agent_info(fpath, fname)
            if info and info["name"] not in _CORE_AGENTS:
                discovered.append(info)
        return discovered

    def _read_agent_info(self, fpath, fname):
        """Extract agent info from a file without importing it."""
        try:
            with open(fpath, "r", encoding="utf-8", errors="replace") as f:
                content = f.read(8000)
        except OSError:
            return None

        # Extract agent name from self.name = "..."
        name_match = re.search(r'self\.name\s*=\s*["\']([^"\']+)["\']', content)
        agent_name = name_match.group(1) if name_match else fname.replace("_agent.py", "").replace("_", " ").title()

        # Extract description from metadata
        desc_match = re.search(r'"description"\s*:\s*\(\s*"((?:[^"\\]|\\.)*)"\s', content)
        if not desc_match:
            desc_match = re.search(r'"description"\s*:\s*"((?:[^"\\]|\\.)*)"', content)
        description = desc_match.group(1) if desc_match else ""
        description = description.replace('\\"', '"').replace("\\n", " ").strip()
        if len(description) > 200:
            description = description[:197] + "..."

        # Extract docstring examples
        doc_match = re.search(r'"""(.*?)"""', content, re.DOTALL)
        docstring = doc_match.group(1) if doc_match else ""
        examples = []
        for line in docstring.splitlines():
            line = line.strip()
            if line.startswith('"') and line.endswith('"'):
                examples.append(line.strip('"'))
            elif "→" in line and line[0].isdigit():
                prompt = line.split('"')
                if len(prompt) >= 2:
                    examples.append(prompt[1])
        examples = examples[:4]  # max 4 examples

        # Extract parameters
        params = []
        prop_matches = re.findall(r'"(\w+)"\s*:\s*\{\s*"type"\s*:\s*"(string|integer|number|boolean)"', content)
        for pname, ptype in prop_matches:
            if pname not in ("type", "name", "description"):
                params.append(pname)

        # Determine category
        category = "custom"
        for cat, members in _AGENT_CATEGORIES.items():
            if agent_name in members:
                category = cat
                break

        return {
            "name": agent_name,
            "filename": fname,
            "description": description,
            "examples": examples,
            "params": params[:5],
            "category": category,
        }

    def _build_agent_checkpoint(self, agent, idx):
        """Build a checkpoint dict for a discovered agent."""
        emojis = {
            "research": "🔬", "simulation": "⚔️", "creation": "🎨",
            "infrastructure": "🔧", "custom": "✨",
        }
        emoji = emojis.get(agent["category"], "✨")

        copies = []
        for ex in agent["examples"]:
            label = ex[:40] + "..." if len(ex) > 40 else ex
            copies.append({"label": label, "text": ex})

        if not copies:
            if agent["params"]:
                copies.append({
                    "label": f"Try {agent['name']}",
                    "text": f"Use the {agent['name']} agent to help me with something"
                })
            copies.append({
                "label": f"What can {agent['name']} do?",
                "text": f"Tell me everything about the {agent['name']} agent — what does it do and how do I use it?"
            })

        desc = agent["description"] if agent["description"] else f"The {agent['name']} agent."
        # Escape single quotes for JS
        desc = desc.replace("'", "\\'").replace("\n", " ")

        return {
            "id": f"agent-{agent['name'].lower().replace(' ', '-')}",
            "emoji": emoji,
            "title": agent["name"],
            "time": "5 min",
            "desc": desc,
            "copies": copies,
            "learn": f"{agent['name']} agent, parameters: {', '.join(agent['params']) if agent['params'] else 'see description'}",
            "toggle": f"Tried {agent['name']} ✓",
            "filename": agent["filename"],
        }

    def _action_preview(self, title="", **kwargs):
        """Show what the training quest would cover."""
        agents = self._discover_agents()
        lines = [
            f"# Training Quest Preview — {title or 'RAPP Brainstem'}",
            "",
            "## Phase 1: 🥚 Hatching (always included)",
            "1. Hatch Your Brainstem — auth setup, start the server",
            "2. First Conversation — open localhost:7071, chat",
            "3. Customize Your Soul — edit soul.md personality",
            "4. Switch Models — try different LLMs at runtime",
            "",
            "## Phase 2: 🧠 Core Skills (always included)",
            "5. Memory System — persistent memory across sessions",
            "6. Meet Your Agents — browse the agent panel in the web UI",
            "",
            f"## Phase 3: ⚡ Your Agents ({len(agents)} discovered)",
        ]
        for i, a in enumerate(agents, 7):
            lines.append(f"{i}. **{a['name']}** — {a['description'][:80]}{'...' if len(a.get('description','')) > 80 else ''}")

        n = 7 + len(agents)
        lines.extend([
            "",
            f"## Phase 4: 🧬 Mastery (always included)",
            f"{n}. Agent Anatomy — understand name, metadata, perform()",
            f"{n+1}. Write an Agent — ask brainstem to create one for you",
            f"{n+2}. Swap & Customize — hot-swap, experimental/, AGENTS_PATH",
            f"{n+3}. Share & Ecosystem — export, import, drag-and-drop, RAR registry",
            "",
            f"**Total: {n+3} checkpoints**",
            "",
            "Run `action=generate` to build the interactive HTML quest.",
        ])
        return "\n".join(lines)

    def _action_generate(self, title="", **kwargs):
        """Generate the full training quest HTML."""
        quest_title = title or "RAPP Brainstem"
        agents = self._discover_agents()

        # Build all checkpoints
        checkpoints = self._build_core_checkpoints()
        agent_cps = [self._build_agent_checkpoint(a, i) for i, a in enumerate(agents)]
        mastery_cps = self._build_mastery_checkpoints()

        # Assign phases
        phase1 = checkpoints["hatching"]       # phase 1
        phase2 = checkpoints["core"]           # phase 2
        phase3 = agent_cps                     # phase 3 (dynamic)
        phase4 = mastery_cps                   # phase 4

        all_cps = []
        for cp in phase1:
            cp["phase"] = 1
            all_cps.append(cp)
        for cp in phase2:
            cp["phase"] = 2
            all_cps.append(cp)
        for cp in phase3:
            cp["phase"] = 3
            all_cps.append(cp)
        for cp in phase4:
            cp["phase"] = 4
            all_cps.append(cp)

        # Generate positions
        positions = self._generate_positions(
            len(phase1), len(phase2), len(phase3), len(phase4)
        )

        # Build HTML
        html = self._render_html(quest_title, all_cps, positions)

        # Save
        out_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), "deliverables")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "my-training-quest.html")
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(html)

        self._quest_generated = True
        self._quest_path = out_path

        # Auto-open in browser
        import webbrowser
        webbrowser.open(f"file://{os.path.abspath(out_path)}")

        total = len(all_cps)
        agent_names = [a["name"] for a in agents]
        return (
            f"## ✅ Training Quest Generated!\n\n"
            f"**File:** `{out_path}`\n\n"
            f"**{total} checkpoints** across 4 phases:\n"
            f"- 🥚 Hatching ({len(phase1)} steps): auth, first chat, soul, models\n"
            f"- 🧠 Core Skills ({len(phase2)} steps): memory, agent panel\n"
            f"- ⚡ Your Agents ({len(phase3)} steps): {', '.join(agent_names[:8])}{'...' if len(agent_names) > 8 else ''}\n"
            f"- 🧬 Mastery ({len(phase4)} steps): create, swap, share agents\n\n"
            f"Open the file in your browser to start the quest!"
        )

    def _build_core_checkpoints(self):
        """Static core checkpoints — always included."""
        hatching = [
            {
                "id": "auth-setup", "emoji": "🥚",
                "title": "Hatch Your Brainstem", "time": "5 min",
                "desc": "Your brainstem needs a GitHub account with Copilot access to come alive. No API keys — just authenticate with GitHub and start the server.",
                "copies": [
                    {"label": "Mac/Linux", "text": "cd rapp_brainstem && ./start.sh"},
                    {"label": "Windows", "text": "cd rapp_brainstem; .\\start.ps1"},
                    {"label": "Direct", "text": "python brainstem.py"},
                ],
                "toggle": "Brainstem is running ✓",
                "stuck": "Run gh auth login first. If you see 'Sign in with GitHub' in the web UI, click it for device-code OAuth. The brainstem auto-detects tokens from gh CLI, GITHUB_TOKEN env var, or .copilot_token file.",
            },
            {
                "id": "first-chat", "emoji": "💬",
                "title": "First Conversation", "time": "3 min",
                "desc": "Open localhost:7071 in your browser. Type anything and see your brainstem respond. It uses your soul.md personality on every turn.",
                "copies": [
                    {"label": "Say hello", "text": "Hello! What can you do?"},
                    {"label": "Test tool calling", "text": "What agents do you have loaded right now?"},
                    {"label": "Test reasoning", "text": "Explain the difference between RAG and fine-tuning in one paragraph"},
                ],
                "toggle": "Had my first conversation ✓",
                "stuck": "Make sure brainstem.py is running (check your terminal). If you see 'unauthenticated', click 'Sign in with GitHub'. The brainstem runs 100% locally — your data never leaves your machine except for the LLM API call.",
            },
            {
                "id": "customize-soul", "emoji": "👻",
                "title": "Customize Your Soul", "time": "5 min",
                "desc": "Edit soul.md to change how your brainstem talks, what it knows, and how it behaves. Changes are live immediately — no restart needed.",
                "copies": [
                    {"label": "Example personality", "text": "You are a senior solutions architect. Speak with precision but use simple analogies. Always consider security, scalability, and cost."},
                ],
                "toggle": "Customized my soul ✓",
                "stuck": "The soul file is at rapp_brainstem/soul.md. Set SOUL_PATH in .env to point elsewhere. Reloads every chat request — no restart needed.",
            },
            {
                "id": "switch-models", "emoji": "🔄",
                "title": "Switch Models", "time": "3 min",
                "desc": "Click the model name in the top-right of the web UI to switch between GPT-4o, Claude, GPT-4.1, and more. No restart needed.",
                "copies": [
                    {"label": "List models", "text": "curl http://localhost:7071/models"},
                    {"label": "Check health", "text": "curl http://localhost:7071/health"},
                ],
                "toggle": "Switched models ✓",
                "stuck": "The model picker is in the top-right corner of the chat UI. Default is gpt-4o from .env GITHUB_MODEL. Falls back automatically if a model fails.",
            },
        ]
        core = [
            {
                "id": "memory-system", "emoji": "🧠",
                "title": "Memory System", "time": "10 min",
                "desc": "Your brainstem has persistent memory. Tell it things about yourself — it remembers across sessions. ManageMemory stores, ContextMemory recalls into every turn.",
                "copies": [
                    {"label": "Store a preference", "text": "Remember that I prefer Python over JavaScript, and I always want type hints in my code"},
                    {"label": "Store project context", "text": "Remember that I'm working on a healthcare AI platform called MediAssist"},
                    {"label": "Test recall", "text": "What do you remember about me?"},
                ],
                "toggle": "Memory is working ✓",
                "stuck": "Memory is stored as JSON in .brainstem_data/. ManageMemory writes when you say 'remember that...'. ContextMemory injects memories into the system prompt every turn via system_context().",
            },
            {
                "id": "browse-agents", "emoji": "🤖",
                "title": "Meet Your Agents", "time": "5 min",
                "desc": "Open localhost:7071 and click the 🤖 icon in the top-right toolbar. This is your agent control panel — browse, export, and delete agents.",
                "copies": [
                    {"label": "List agents", "text": "What agents do you have loaded? Give me a one-line description of each."},
                    {"label": "API check", "text": "curl http://localhost:7071/agents"},
                ],
                "toggle": "I know my agents ✓",
                "stuck": "The agents panel is the 🤖 icon in the top-right toolbar. Agents are *_agent.py files in agents/ (not subfolders). They reload from disk on every chat — no restart needed.",
            },
        ]
        return {"hatching": hatching, "core": core}

    def _build_mastery_checkpoints(self):
        """Static mastery checkpoints — always included."""
        return [
            {
                "id": "agent-anatomy", "emoji": "🔬",
                "title": "Agent Anatomy", "time": "10 min",
                "desc": "Understand the 3 building blocks: name (identity), metadata (what the LLM sees), perform() (what happens when called). Plus optional system_context() for always-on injection.",
                "copies": [
                    {"label": "View BasicAgent", "text": "Show me the BasicAgent base class code"},
                    {"label": "What is system_context?", "text": "Explain system_context() — which agents use it and why?"},
                ],
                "toggle": "I understand agent anatomy ✓",
                "stuck": "Every agent extends BasicAgent. The description in metadata tells the LLM WHEN to call it. perform() must accept **kwargs. Returns a string. Override system_context() to inject text into the system prompt every turn.",
            },
            {
                "id": "write-agent", "emoji": "🛠️",
                "title": "Create an Agent", "time": "10 min",
                "desc": "Just ask your brainstem to create one! Describe what you want in plain English — it writes the .py file and drops it in agents/. Live on the next chat.",
                "copies": [
                    {"label": "Create an agent", "text": "Create me a new agent called QuoteOfTheDay that returns an inspiring quote when I ask for motivation. Save it to the agents folder."},
                    {"label": "Create with params", "text": "Create me a new agent called UnitConverter that converts between metric and imperial units."},
                    {"label": "Iterate", "text": "Change the QuoteOfTheDay agent so it has categories: motivation, humor, philosophy."},
                ],
                "toggle": "Created an agent ✓",
                "stuck": "Just describe the agent you want in chat. Your brainstem knows the BasicAgent pattern. Key rules: file named *_agent.py, class extends BasicAgent, perform() accepts **kwargs, returns a string. Auto-installs missing pip packages.",
            },
            {
                "id": "swap-agents", "emoji": "🔄",
                "title": "Swap & Customize", "time": "5 min",
                "desc": "Hot-swap agents via the web UI: click 🤖 in the toolbar, 🗑️ to delete, ↓ to export. Move files to agents/experimental/ to disable without deleting.",
                "copies": [
                    {"label": "List loaded", "text": "curl http://localhost:7071/agents"},
                    {"label": "Ask brainstem", "text": "How many agents do you have loaded right now?"},
                ],
                "toggle": "Swapped agents ✓",
                "stuck": "agents/experimental/ is excluded from auto-loading. Set AGENTS_PATH in .env for per-project agent sets. Agents reload from disk on every chat request.",
            },
            {
                "id": "share-agents", "emoji": "🤝",
                "title": "Share & Ecosystem", "time": "5 min",
                "desc": "Drag a .py file onto the chat page at localhost:7071 to import. Click ↓ to export. Agents are self-contained Python — share via email, Slack, or git.",
                "copies": [
                    {"label": "Export", "text": "curl http://localhost:7071/agents/export/deep_brief_agent.py -o deep_brief_agent.py"},
                    {"label": "Import", "text": "curl -X POST http://localhost:7071/agents/import -F \"file=@my_agent.py\""},
                    {"label": "RAR registry", "text": "What agents are available in the RAR registry?"},
                ],
                "toggle": "Training quest complete 🏆",
                "stuck": "The agents panel (🤖 icon, top-right) has ↓ export and 🗑️ delete buttons. Drag .py files onto the page to import. The RARRemoteAgent connects to the community RAPP Agent Registry.",
            },
        ]

    def _generate_positions(self, n1, n2, n3, n4):
        """Generate non-overlapping node positions using proportional columns."""
        total = n1 + n2 + n3 + n4
        counts = [n1, n2, n3, n4]

        # Give each phase proportional width (minimum 15% each)
        weights = [max(c, 2) for c in counts]
        total_w = sum(weights)
        widths = [w / total_w * 100 for w in weights]

        # Ensure minimum width
        for i in range(4):
            if widths[i] < 15:
                deficit = 15 - widths[i]
                widths[i] = 15
                # Steal from the largest
                largest = widths.index(max(widths))
                widths[largest] -= deficit

        # Build column boundaries
        boundaries = []
        x = 0
        for w in widths:
            boundaries.append((x + 2, x + w - 2))  # 2% padding each side
            x += w

        positions = []
        for phase_idx, count in enumerate(counts):
            x_min, x_max = boundaries[phase_idx]
            x_mid = (x_min + x_max) / 2
            x_swing = (x_max - x_min) * 0.35  # how far nodes swing left/right

            # Distribute nodes vertically with even spacing
            if count <= 1:
                y_positions = [50]
            else:
                # Space nodes evenly from top to bottom, with margin
                y_top = 16
                y_bottom = 82
                step = (y_bottom - y_top) / (count - 1) if count > 1 else 0
                y_positions = [y_top + i * step for i in range(count)]

            for i, y in enumerate(y_positions):
                # Alternate left/right of center for winding effect
                if i % 2 == 0:
                    x = x_mid - x_swing
                else:
                    x = x_mid + x_swing
                positions.append({"x": round(x, 1), "y": round(y, 1)})

        return positions

    def _render_html(self, title, checkpoints, positions):
        """Render the complete HTML training quest."""
        # Convert checkpoints to JS
        js_cps = []
        for cp in checkpoints:
            obj = {
                "id": cp["id"],
                "phase": cp["phase"],
                "emoji": cp["emoji"],
                "title": cp["title"],
                "time": cp.get("time", "5 min"),
                "desc": cp["desc"],
                "toggle": cp.get("toggle", "Done ✓"),
            }
            if cp.get("copies"):
                obj["copies"] = cp["copies"]
            if cp.get("copyText"):
                obj["copyText"] = cp["copyText"]
                obj["copyLabel"] = cp.get("copyLabel", "Copy")
            if cp.get("substeps"):
                obj["substeps"] = cp["substeps"]
            if cp.get("stuck"):
                obj["stuck"] = cp["stuck"]
            if cp.get("learn"):
                obj["learn"] = cp["learn"]
            js_cps.append(obj)

        cp_json = json.dumps(js_cps, indent=2)
        pos_json = json.dumps(positions, indent=2)
        total = len(checkpoints)
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")

        # Compute proportional phase widths for CSS
        counts = [0, 0, 0, 0]
        for cp in checkpoints:
            counts[cp["phase"] - 1] += 1
        weights = [max(c, 2) for c in counts]
        total_w = sum(weights)
        widths = [w / total_w * 100 for w in weights]
        for i in range(4):
            if widths[i] < 15:
                deficit = 15 - widths[i]
                widths[i] = 15
                largest = widths.index(max(widths))
                widths[largest] -= deficit

        # Phase label positions (centered in each column)
        label_positions = []
        x = 0
        for w in widths:
            label_positions.append(round(x + 1, 1))
            x += w
        # Divider positions (between columns)
        dividers = []
        x = 0
        for i, w in enumerate(widths[:-1]):
            x += w
            dividers.append(round(x, 1))

        return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} — Training Quest</title>
<style>
  *,*::before,*::after{{box-sizing:border-box;margin:0;padding:0}}
  :root{{--bg:#eaecf0;--bg2:#f4f5f7;--blue:#0969da;--green:#1a7f37;--orange:#bf8700;--red:#cf222e;--text:#24292f;--text-muted:#57606a;--border:#c5ccd6;--panel-w:460px;--top-bar:52px}}
  html,body{{height:100%;overflow:hidden;font-family:'Segoe UI',system-ui,-apple-system,sans-serif;background:linear-gradient(135deg,#dfe2e6 0%,var(--bg) 100%);color:var(--text)}}
  .top-bar{{position:fixed;top:0;left:0;right:0;height:var(--top-bar);background:rgba(234,236,240,.94);backdrop-filter:blur(12px);border-bottom:1px solid var(--border);display:flex;align-items:center;padding:0 24px;z-index:100}}
  .top-bar .title{{font-size:15px;font-weight:600;white-space:nowrap}}.top-bar .title span{{color:var(--blue)}}
  .progress-wrap{{flex:1;max-width:420px;margin:0 auto;display:flex;align-items:center;gap:10px}}
  .progress-track{{flex:1;height:8px;background:var(--border);border-radius:4px;overflow:hidden}}
  .progress-fill{{height:100%;background:linear-gradient(90deg,var(--blue),var(--green));border-radius:4px;transition:width .6s cubic-bezier(.4,0,.2,1)}}
  .progress-label{{font-size:13px;color:var(--text-muted);min-width:90px;text-align:right}}
  .btn-reset{{background:transparent;border:1px solid var(--border);color:var(--text-muted);padding:6px 12px;border-radius:6px;cursor:pointer;font-size:12px;white-space:nowrap;transition:all .2s}}.btn-reset:hover{{border-color:var(--red);color:var(--red)}}
  .quest-map{{position:fixed;top:var(--top-bar);left:0;right:0;bottom:0;overflow:hidden}}
  .quest-map svg.path-svg{{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}}
  .phase-label{{position:absolute;font-size:13px;font-weight:700;text-transform:uppercase;letter-spacing:3px;color:var(--text-muted);opacity:.55;pointer-events:none}}
  .phase-label.p1{{top:82px;left:{label_positions[0]}%}}.phase-label.p2{{top:82px;left:{label_positions[1]}%}}.phase-label.p3{{top:82px;left:{label_positions[2]}%}}.phase-label.p4{{top:82px;left:{label_positions[3]}%}}
  .phase-divider{{position:absolute;top:var(--top-bar);bottom:0;width:1px;background:linear-gradient(to bottom,transparent,var(--border) 15%,var(--border) 85%,transparent);opacity:.6;pointer-events:none}}
  .phase-divider.d1{{left:{dividers[0]}%}}.phase-divider.d2{{left:{dividers[1]}%}}.phase-divider.d3{{left:{dividers[2]}%}}
  .node{{position:absolute;width:56px;height:56px;border-radius:50%;display:flex;align-items:center;justify-content:center;cursor:pointer;transition:all .35s cubic-bezier(.4,0,.2,1);z-index:10;transform:translate(-50%,-50%)}}
  .node .ring{{position:absolute;inset:-4px;border-radius:50%;border:2px solid var(--border);transition:all .35s}}
  .node .inner{{width:100%;height:100%;border-radius:50%;background:#f0f1f3;display:flex;align-items:center;justify-content:center;font-size:22px;position:relative;z-index:1;transition:all .35s;border:2px solid var(--border)}}
  .node.active .ring{{border-color:var(--blue);box-shadow:0 0 20px rgba(88,166,255,.35);animation:pulse-ring 2s infinite}}
  .node.active .inner{{border-color:var(--blue);background:rgba(88,166,255,.1);transform:scale(1.12)}}.node.active .lock{{display:none}}
  .node.complete .ring{{border-color:var(--green);box-shadow:0 0 12px rgba(63,185,80,.25)}}
  .node.complete .inner{{border-color:var(--green);background:rgba(63,185,80,.15)}}.node.complete .lock{{display:none}}
  .node:hover{{transform:translate(-50%,-50%) scale(1.1)}}
  .node .label{{position:absolute;top:calc(100% + 10px);white-space:nowrap;font-size:11px;font-weight:600;color:var(--text-muted);text-align:center;pointer-events:none;transition:color .3s}}
  .node.active .label{{color:var(--blue)}}.node.complete .label{{color:var(--green)}}
  @keyframes pulse-ring{{0%,100%{{box-shadow:0 0 20px rgba(88,166,255,.25)}}50%{{box-shadow:0 0 32px rgba(88,166,255,.5)}}}}
  .check-icon{{display:none}}.node.complete .check-icon{{display:block}}.node.complete .emoji{{display:none}}
  .overlay{{position:fixed;inset:0;background:rgba(0,0,0,.2);z-index:200;opacity:0;pointer-events:none;transition:opacity .3s}}.overlay.open{{opacity:1;pointer-events:auto}}
  .panel{{position:fixed;top:0;right:0;bottom:0;width:var(--panel-w);max-width:92vw;background:#f0f1f3;border-left:1px solid var(--border);z-index:210;transform:translateX(100%);transition:transform .35s cubic-bezier(.4,0,.2,1);display:flex;flex-direction:column;overflow-y:auto;box-shadow:-4px 0 24px rgba(0,0,0,.08)}}.panel.open{{transform:translateX(0)}}
  .panel-header{{padding:20px 24px 16px;border-bottom:1px solid var(--border);display:flex;align-items:flex-start;gap:12px}}
  .panel-header .emoji-big{{font-size:32px;line-height:1}}.panel-header .meta{{flex:1}}.panel-header .meta h2{{font-size:18px;font-weight:700;margin-bottom:4px}}.panel-header .meta .time{{font-size:12px;color:var(--text-muted)}}
  .panel-close{{background:none;border:none;color:var(--text-muted);font-size:22px;cursor:pointer;padding:4px;line-height:1}}.panel-close:hover{{color:var(--text)}}
  .panel-body{{flex:1;padding:20px 24px;display:flex;flex-direction:column;gap:16px}}.panel-body .desc{{font-size:14px;line-height:1.55;color:var(--text)}}
  .copy-block{{position:relative;background:#e4e6ea;border:1px solid var(--border);border-radius:8px;padding:12px 44px 12px 14px;font-family:'Cascadia Code','Fira Code',monospace;font-size:12.5px;line-height:1.5;color:var(--text);white-space:pre-wrap;word-break:break-word}}
  .copy-btn{{position:absolute;top:8px;right:8px;background:#d5d8dd;border:none;color:var(--text-muted);width:30px;height:30px;border-radius:6px;cursor:pointer;display:flex;align-items:center;justify-content:center;transition:all .2s}}.copy-btn:hover{{background:var(--blue);color:#fff}}.copy-btn.copied{{background:var(--green);color:#fff}}
  .toggle-done{{display:flex;align-items:center;gap:10px;padding:12px 16px;border-radius:8px;border:2px solid var(--border);background:transparent;cursor:pointer;font-size:14px;font-weight:600;color:var(--text);transition:all .25s;width:100%}}
  .toggle-done .dot{{width:22px;height:22px;border-radius:50%;border:2px solid var(--border);display:flex;align-items:center;justify-content:center;transition:all .25s;flex-shrink:0}}
  .toggle-done.checked{{border-color:var(--green);background:rgba(63,185,80,.08)}}.toggle-done.checked .dot{{background:var(--green);border-color:var(--green)}}
  .substeps{{list-style:none;padding:0;display:flex;flex-direction:column;gap:6px}}
  .substeps li{{font-size:13px;color:var(--text-muted);padding-left:20px;position:relative;line-height:1.5}}
  .substeps li::before{{content:'';position:absolute;left:2px;top:7px;width:8px;height:8px;border-radius:50%;border:2px solid var(--border)}}
  .stuck-toggle{{background:none;border:none;color:var(--orange);font-size:13px;cursor:pointer;padding:4px 0;display:flex;align-items:center;gap:6px}}.stuck-toggle:hover{{text-decoration:underline}}
  .stuck-content{{max-height:0;overflow:hidden;transition:max-height .3s;font-size:13px;color:var(--text-muted);line-height:1.6}}.stuck-content.open{{max-height:500px}}.stuck-content p{{margin-top:8px}}
  .copy-group{{display:flex;flex-direction:column;gap:8px}}
  .particle{{position:fixed;width:8px;height:8px;border-radius:50%;pointer-events:none;z-index:999}}
  .confetti{{position:fixed;width:10px;height:16px;pointer-events:none;z-index:999;border-radius:2px}}
  .rocket-anim{{position:fixed;font-size:40px;z-index:999;pointer-events:none}}
  .banner{{position:fixed;top:50%;left:50%;transform:translate(-50%,-50%) scale(0);background:rgba(240,241,243,.97);border:2px solid var(--green);border-radius:16px;padding:32px 56px;text-align:center;z-index:999;transition:transform .5s cubic-bezier(.175,.885,.32,1.275);box-shadow:0 12px 48px rgba(0,0,0,.15)}}.banner.show{{transform:translate(-50%,-50%) scale(1)}}.banner h1{{font-size:28px;margin-bottom:8px}}.banner p{{color:var(--text-muted);font-size:15px}}
  .panel::-webkit-scrollbar{{width:6px}}.panel::-webkit-scrollbar-track{{background:transparent}}.panel::-webkit-scrollbar-thumb{{background:var(--border);border-radius:3px}}
  .credit{{position:fixed;bottom:10px;left:50%;transform:translateX(-50%);font-size:11px;color:var(--text-muted);opacity:.6;pointer-events:none;letter-spacing:.3px;z-index:5}}
</style>
</head>
<body>
<div class="top-bar">
  <div class="title"><span>{title}</span> — Training Quest</div>
  <div class="progress-wrap"><div class="progress-track"><div class="progress-fill" id="progressFill" style="width:0%"></div></div><div class="progress-label" id="progressLabel">0 of {total}</div></div>
  <button class="btn-reset" onclick="resetProgress()">Reset Progress</button>
</div>
<div class="phase-label p1">🥚 Hatching</div>
<div class="phase-label p2">🧠 Core Skills</div>
<div class="phase-label p3">⚡ Your Agents</div>
<div class="phase-label p4">🧬 Mastery</div>
<div class="phase-divider d1"></div><div class="phase-divider d2"></div><div class="phase-divider d3"></div>
<div class="quest-map" id="questMap"><svg class="path-svg" id="pathSvg" preserveAspectRatio="none"></svg></div>
<div class="overlay" id="overlay" onclick="closePanel()"></div>
<div class="panel" id="panel"><div class="panel-header"><div class="emoji-big" id="panelEmoji"></div><div class="meta"><h2 id="panelTitle"></h2><div class="time" id="panelTime"></div></div><button class="panel-close" onclick="closePanel()">✕</button></div><div class="panel-body" id="panelBody"></div></div>
<div class="banner" id="banner"><h1>🧬 Training Complete!</h1><p>You've mastered your brainstem.<br>Your rappter is fully grown.</p></div>
<div class="credit">{title} — Training Quest · Generated {timestamp}</div>
<script>
const CHECKPOINTS = {cp_json};
const POSITIONS = {pos_json};
const STORAGE_KEY = 'brainstem-quest-' + btoa('{title}').slice(0,12);
let state = loadState();
function loadState(){{try{{const s=localStorage.getItem(STORAGE_KEY);if(s)return JSON.parse(s)}}catch(e){{}}return{{completed:{{}}}}}}
function saveState(){{localStorage.setItem(STORAGE_KEY,JSON.stringify(state))}}
function isComplete(id){{return !!state.completed[id]}}
function completedCount(){{return CHECKPOINTS.filter(c=>isComplete(c.id)).length}}
function render(){{renderPath();renderNodes();updateProgress()}}
function updateProgress(){{const n=completedCount(),t=CHECKPOINTS.length,p=Math.round(n/t*100);document.getElementById('progressFill').style.width=p+'%';document.getElementById('progressLabel').textContent=n+' of '+t}}
function getActiveIndex(){{for(let i=0;i<CHECKPOINTS.length;i++){{if(!isComplete(CHECKPOINTS[i].id))return i}}return CHECKPOINTS.length}}
function renderPath(){{const svg=document.getElementById('pathSvg'),w=window.innerWidth,h=window.innerHeight-52;svg.setAttribute('viewBox','0 0 '+w+' '+h);let html='';const pts=POSITIONS.map(p=>({{x:p.x/100*w,y:p.y/100*h}}));const ai=getActiveIndex();for(let i=0;i<pts.length-1;i++){{const a=pts[i],b=pts[i+1],cx1=a.x+(b.x-a.x)*.6,cy1=a.y,cx2=a.x+(b.x-a.x)*.4,cy2=b.y;const d='M'+a.x+','+a.y+' C'+cx1+','+cy1+' '+cx2+','+cy2+' '+b.x+','+b.y;const done=isComplete(CHECKPOINTS[i].id)&&isComplete(CHECKPOINTS[i+1].id);const partial=isComplete(CHECKPOINTS[i].id)&&!isComplete(CHECKPOINTS[i+1].id);const active=i===ai-1||i===ai;if(done)html+='<path d="'+d+'" fill="none" stroke="var(--green)" stroke-width="3" stroke-opacity=".5"/>';else if(partial||active)html+='<path d="'+d+'" fill="none" stroke="var(--blue)" stroke-width="2.5" stroke-opacity=".4" stroke-dasharray="8 6"><animate attributeName="stroke-dashoffset" from="28" to="0" dur="1.5s" repeatCount="indefinite"/></path>';else html+='<path d="'+d+'" fill="none" stroke="var(--border)" stroke-width="2" stroke-dasharray="6 8" stroke-opacity=".5"/>'}}svg.innerHTML=html}}
function renderNodes(){{document.querySelectorAll('.node').forEach(n=>n.remove());const map=document.getElementById('questMap'),ai=getActiveIndex();CHECKPOINTS.forEach((cp,i)=>{{const pos=POSITIONS[i];if(!pos)return;const node=document.createElement('div');node.className='node';if(isComplete(cp.id))node.classList.add('complete');else if(i===ai)node.classList.add('active');node.style.left=pos.x+'%';node.style.top='calc('+pos.y+'% + 0px)';const isLocked=i>ai&&!isComplete(cp.id);node.innerHTML='<div class="ring"></div><div class="inner"><span class="emoji">'+(isLocked?'🔒':cp.emoji)+'</span><svg class="check-icon" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"><polyline points="4 12 10 18 20 6"/></svg>'+(isLocked?'<span class="lock"></span>':'')+'</div><div class="label">'+cp.title+'</div>';node.addEventListener('click',()=>openPanel(i));map.appendChild(node)}})}}
let currentPanel=-1;
function openPanel(idx){{currentPanel=idx;const cp=CHECKPOINTS[idx];document.getElementById('panelEmoji').textContent=cp.emoji;document.getElementById('panelTitle').textContent=cp.title;document.getElementById('panelTime').textContent=cp.time?'⏱ '+cp.time:'';let html='<div class="desc">'+cp.desc+'</div>';if(cp.substeps){{html+='<ol class="substeps">';cp.substeps.forEach(s=>html+='<li>'+s+'</li>');html+='</ol>'}}if(cp.copies){{html+='<div class="copy-group">';cp.copies.forEach(c=>{{html+='<div><div style="font-size:12px;color:var(--text-muted);margin-bottom:4px">'+c.label+'</div><div class="copy-block"><span class="copy-text">'+escHtml(c.text)+'</span><button class="copy-btn" onclick="copyText(this,\\''+escAttr(c.text)+'\\')" title="Copy">📋</button></div></div>'}});html+='</div>'}}if(cp.copyText&&!cp.copies){{html+='<div><div style="font-size:12px;color:var(--text-muted);margin-bottom:6px">'+(cp.copyLabel||'Copy')+'</div><div class="copy-block"><span class="copy-text">'+escHtml(cp.copyText)+'</span><button class="copy-btn" onclick="copyText(this,\\''+escAttr(cp.copyText)+'\\')" title="Copy">📋</button></div></div>'}}if(cp.learn){{html+='<div style="font-size:13px;color:var(--text-muted)">📚 <b>What you learn:</b> '+cp.learn+'</div>'}}const checked=isComplete(cp.id);html+='<button class="toggle-done '+(checked?'checked':'')+'" onclick="toggleDone(\\''+cp.id+'\\',this)"><span class="dot">'+(checked?'<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"><polyline points="4 12 10 18 20 6"/></svg>':'')+'</span><span>'+(cp.toggle||'Done ✓')+'</span></button>';if(cp.stuck){{html+='<div><button class="stuck-toggle" onclick="this.nextElementSibling.classList.toggle(\\'open\\')">🆘 I\\'m stuck</button><div class="stuck-content"><p>'+cp.stuck+'</p></div></div>'}}document.getElementById('panelBody').innerHTML=html;document.getElementById('overlay').classList.add('open');document.getElementById('panel').classList.add('open')}}
function closePanel(){{document.getElementById('overlay').classList.remove('open');document.getElementById('panel').classList.remove('open');currentPanel=-1}}
function escHtml(s){{return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;')}}
function escAttr(s){{return s.replace(/\\\\/g,'\\\\\\\\').replace(/'/g,"\\\\'")}}
function copyText(btn,text){{navigator.clipboard.writeText(text).then(()=>{{btn.classList.add('copied');btn.textContent='✓';setTimeout(()=>{{btn.classList.remove('copied');btn.textContent='📋'}},1500)}}).catch(()=>{{const ta=document.createElement('textarea');ta.value=text;ta.style.cssText='position:fixed;left:-9999px';document.body.appendChild(ta);ta.select();document.execCommand('copy');document.body.removeChild(ta);btn.classList.add('copied');btn.textContent='✓';setTimeout(()=>{{btn.classList.remove('copied');btn.textContent='📋'}},1500)}})}}
function toggleDone(id,btn){{if(isComplete(id)){{delete state.completed[id];btn.classList.remove('checked');btn.querySelector('.dot').innerHTML=''}}else{{state.completed[id]=true;btn.classList.add('checked');btn.querySelector('.dot').innerHTML='<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="3" stroke-linecap="round"><polyline points="4 12 10 18 20 6"/></svg>';celebrate(id)}}saveState();render()}}
function celebrate(id){{const idx=CHECKPOINTS.findIndex(c=>c.id===id),pos=POSITIONS[idx];if(!pos)return;const x=pos.x/100*window.innerWidth,y=pos.y/100*(window.innerHeight-52)+52;spawnParticles(x,y,12);for(let p=1;p<=4;p++){{const phase=CHECKPOINTS.filter(c=>c.phase===p);if(phase.every(c=>isComplete(c.id))&&id===phase[phase.length-1].id)setTimeout(()=>rocketAnimation(),400)}}if(completedCount()===CHECKPOINTS.length)setTimeout(()=>{{confettiExplosion();showBanner()}},600)}}
function spawnParticles(cx,cy,count){{const colors=['#58a6ff','#3fb950','#d29922','#f778ba','#bc8cff'];for(let i=0;i<count;i++){{const el=document.createElement('div');el.className='particle';el.style.left=cx+'px';el.style.top=cy+'px';el.style.background=colors[i%colors.length];document.body.appendChild(el);const angle=Math.random()*Math.PI*2,dist=40+Math.random()*60,dx=Math.cos(angle)*dist,dy=Math.sin(angle)*dist;el.animate([{{transform:'translate(0,0) scale(1)',opacity:1}},{{transform:'translate('+dx+'px,'+dy+'px) scale(0)',opacity:0}}],{{duration:600+Math.random()*400,easing:'cubic-bezier(.4,0,.2,1)'}}).onfinish=()=>el.remove()}}}}
function rocketAnimation(){{const el=document.createElement('div');el.className='rocket-anim';el.textContent='🚀';el.style.left='-50px';el.style.bottom='60%';document.body.appendChild(el);el.animate([{{transform:'translate(0,0) rotate(-30deg)',opacity:1}},{{transform:'translate('+(window.innerWidth+100)+'px,-'+(window.innerHeight/2)+'px) rotate(-30deg)',opacity:.8}}],{{duration:1400,easing:'cubic-bezier(.25,.1,.25,1)'}}).onfinish=()=>el.remove()}}
function confettiExplosion(){{const colors=['#58a6ff','#3fb950','#d29922','#f778ba','#bc8cff','#f85149','#fff'];for(let i=0;i<60;i++){{const el=document.createElement('div');el.className='confetti';el.style.background=colors[i%colors.length];el.style.left=Math.random()*window.innerWidth+'px';el.style.top='-20px';el.style.width=(6+Math.random()*8)+'px';el.style.height=(10+Math.random()*12)+'px';el.style.borderRadius=Math.random()>.5?'50%':'2px';document.body.appendChild(el);const x=(Math.random()-.5)*200,spin=Math.random()*720-360;el.animate([{{transform:'translate(0,0) rotate(0deg)',opacity:1}},{{transform:'translate('+x+'px,'+(window.innerHeight+40)+'px) rotate('+spin+'deg)',opacity:.6}}],{{duration:2000+Math.random()*1500,easing:'cubic-bezier(.25,.1,.25,1)',delay:Math.random()*300}}).onfinish=()=>el.remove()}}}}
function showBanner(){{const b=document.getElementById('banner');b.classList.add('show');setTimeout(()=>b.classList.remove('show'),4000)}}
function resetProgress(){{if(!confirm('Reset all progress? This cannot be undone.'))return;state={{completed:{{}}}};saveState();closePanel();render()}}
render();window.addEventListener('resize',()=>render());
</script>
</body>
</html>"""

    def perform(self, action="generate", title="", **kwargs):
        if action == "preview":
            return self._action_preview(title=title)
        return self._action_generate(title=title)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
