---
name: "rar-kody-w-rappter-engine"
description: "Provides a base class for rules-as-data content engines \u2014 subclass it, override tick(), and run it as a CLI or brainstem tool."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/rappter_engine_agent", "rar_sha256": "21b6691e55f6bdd2694dff09a07f289ad2a550de400b6696dc94a2cc3ecdb7f1", "source_kind": "rar-agent", "source_commit": "565ea37a66c8874ea892042e3ab6bb122811815d", "version": "1.0.2", "author": "Kody Wildfeuer", "tags": ["engine", "framework", "content", "automation", "rules-as-data", "heartbeat"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@kody-w/rappter_engine_agent`. The original RAPP
agent is preserved byte-for-byte in `rappter_engine_agent.py` and in the RCI capsule.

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

Rappter Engine Agent — Base agent for building data-driven content engines.

Subclass RappterEngine, define your RULES as data, override tick(), and
you have an autonomous content engine that works as a CLI and as a
Brainstem-harnessable agent.

Every engine in the Rappter ecosystem (Zoo Heartbeat, Economy Engine,
Interaction Engine, Academy Engine, Rappterpedia Engine) follows this
pattern. This agent extracts the shared machinery so you can build
your own engine in minutes.

== QUICK START ==

    import random
    from rappter_engine_agent import RappterEngine  # this file, saved under that name next to yours

    class MyEngine(RappterEngine):
        ENGINE_NAME = "My Engine"
        RULES = {
            "post": {
                "weight": 5,
                "templates": ["Hello from {author} in {world}!"],
            },
        }

        def tick(self, state, ctx):
            rule_name, rule = self.pick_weighted(self.RULES)
            text = self.fill(random.choice(rule["templates"]), ctx)
            state.setdefault("items", []).append({"type": rule_name, "text": text})
            return [f"Generated: {text[:60]}"]

    if __name__ == "__main__":
        MyEngine().run()

Operations:
  - run_tick:     Execute one engine tick and return results
  - run_burst:    Execute multiple ticks
  - get_state:    Return current engine state as JSON
  - list_rules:   Show all registered rules
  - describe:     Describe the engine and its capabilities

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "count": {
      "description": "Number of ticks for burst mode",
      "type": "integer"
    },
    "operation": {
      "description": "Engine operation",
      "enum": [
        "run_tick",
        "run_burst",
        "get_state",
        "list_rules",
        "describe"
      ],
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rappter_engine_agent.py` and embedded as the fenced Python below (sha256 21b6691e55f6bdd2…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rappter_engine_agent.py` first:

```bash
python3 rappter_engine_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 rappter_engine_agent.py   # or on stdin
python3 rappter_engine_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/rappter_engine_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/rappter_engine_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/rappter_engine_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Rappter Engine Agent — Base agent for building data-driven content engines.

Subclass RappterEngine, define your RULES as data, override tick(), and
you have an autonomous content engine that works as a CLI and as a
Brainstem-harnessable agent.

Every engine in the Rappter ecosystem (Zoo Heartbeat, Economy Engine,
Interaction Engine, Academy Engine, Rappterpedia Engine) follows this
pattern. This agent extracts the shared machinery so you can build
your own engine in minutes.

== QUICK START ==

    import random
    from rappter_engine_agent import RappterEngine  # this file, saved under that name next to yours

    class MyEngine(RappterEngine):
        ENGINE_NAME = "My Engine"
        RULES = {
            "post": {
                "weight": 5,
                "templates": ["Hello from {author} in {world}!"],
            },
        }

        def tick(self, state, ctx):
            rule_name, rule = self.pick_weighted(self.RULES)
            text = self.fill(random.choice(rule["templates"]), ctx)
            state.setdefault("items", []).append({"type": rule_name, "text": text})
            return [f"Generated: {text[:60]}"]

    if __name__ == "__main__":
        MyEngine().run()

Operations:
  - run_tick:     Execute one engine tick and return results
  - run_burst:    Execute multiple ticks
  - get_state:    Return current engine state as JSON
  - list_rules:   Show all registered rules
  - describe:     Describe the engine and its capabilities
"""

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/rappter_engine_agent",
    "version": "1.0.2",
    "display_name": "RappterEngine",
    "description": "Provides a base class for rules-as-data content engines \u2014 subclass it, override tick(), and run it as a CLI or brainstem tool.",
    "author": "Kody Wildfeuer",
    "tags": ["engine", "framework", "content", "automation", "rules-as-data", "heartbeat"],
    "category": "devtools",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════

import json
import random
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    class BasicAgent:
        def __init__(self, name, metadata):
            self.name = name
            self.metadata = metadata


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# RAPPTER ENGINE — the base class
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class RappterEngine(BasicAgent):
    """
    Base class for all Rappter content engines.

    Subclass this and override:
      - ENGINE_NAME: str — display name for your engine
      - RULES: dict — your rules-as-data (weighted rule sets)
      - STATE_FILE: Path — where to persist state (default: engine_state.json)
      - tick(state, ctx) -> list[str] — one generation cycle, returns log lines

    Optional overrides:
      - build_context(state) -> dict — build template context for this tick
      - on_start(state) — called before first tick
      - on_finish(state, all_results) — called after all ticks
      - export(state) -> dict — custom export format
    """

    # ── Override these in your subclass ──────────────────
    ENGINE_NAME = "Rappter Engine"
    RULES = {}  # Your rules-as-data dicts
    STATE_FILE = Path("engine_state.json")
    COMMIT_PATHS = ["."]  # Paths to git add
    GIT_DIR = Path(".")   # Repo root for git operations

    def __init__(self):
        self.name = __manifest__["display_name"]
        if type(self) is not RappterEngine:  # an engine of your own answers to its own name
            self.name = type(self).__name__
        self.metadata = {
            "name": self.name,
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "operation": {
                        "type": "string",
                        "description": "Engine operation",
                        "enum": ["run_tick", "run_burst", "get_state",
                                 "list_rules", "describe"],
                    },
                    "count": {
                        "type": "integer",
                        "description": "Number of ticks for burst mode",
                    },
                },
                "required": ["operation"],
            },
        }
        super().__init__(self.name, self.metadata)
        self._state = None

    # ── Core Utilities (shared by all engines) ───────────

    @staticmethod
    def now_iso():
        """Current UTC timestamp in ISO format."""
        return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    @staticmethod
    def uid():
        """Generate a short unique ID."""
        return (
            datetime.now(timezone.utc).strftime("%s")
            + "-"
            + f"{random.randint(1000,9999)}"
        )

    @staticmethod
    def pick_weighted(rules):
        """
        Weighted random selection from a rules dict.
        Each rule must have a 'weight' key.
        Returns (rule_name, rule_dict).
        """
        names = list(rules.keys())
        if not names:
            return None, {}
        weights = [rules[n].get("weight", 1) for n in names]
        chosen = random.choices(names, weights=weights, k=1)[0]
        return chosen, rules[chosen]

    @staticmethod
    def fill(template, ctx):
        """
        Fill a template string with context variables.
        Missing keys are left as-is (no crash).
        """
        try:
            return template.format(**ctx)
        except (KeyError, IndexError):
            return template

    @staticmethod
    def load_json(path):
        """Load a JSON file, return empty dict if missing."""
        path = Path(path)
        if not path.exists():
            return {}
        with open(path) as f:
            return json.load(f)

    @staticmethod
    def save_json(path, data):
        """Save data to a JSON file with pretty-printing."""
        path = Path(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w") as f:
            json.dump(data, f, indent=2)

    def pick_from_pool(self, pool, used_key, state):
        """
        Pick an item from a pool, preferring unused items.
        Tracks used items in state[used_key].
        """
        used = state.get(used_key, [])
        unused = [x for x in pool if x not in used]
        if not unused:
            unused = pool  # Wrap around
        choice = random.choice(unused)
        state.setdefault(used_key, []).append(choice)
        return choice

    def fill_from_rule(self, rule, key, ctx):
        """
        Pick a random template from rule[key] and fill it with context.
        """
        templates = rule.get(key, [])
        if not templates:
            return ""
        return self.fill(random.choice(templates), ctx)

    # ── State Management ─────────────────────────────────

    def init_state(self):
        """Load or initialize engine state."""
        if self.STATE_FILE.exists():
            return self.load_json(self.STATE_FILE)
        return {"tick_count": 0, "created": self.now_iso()}

    def save_state(self, state):
        """Persist engine state to disk."""
        self.save_json(self.STATE_FILE, state)

    # ── Lifecycle Hooks (override in subclass) ───────────

    def build_context(self, state):
        """
        Build template context dict for this tick.
        Override to add domain-specific variables.
        """
        return {"tick": state.get("tick_count", 0)}

    def on_start(self, state):
        """Called before the first tick. Override for setup."""
        pass

    def on_finish(self, state, all_results):
        """Called after all ticks. Override for cleanup/export."""
        pass

    def tick(self, state, ctx):
        """
        Execute one generation cycle.
        MUST be overridden by subclass.

        Args:
            state: Mutable state dict (persisted between ticks)
            ctx: Template context dict from build_context()

        Returns:
            list[str]: Log lines describing what was generated
        """
        raise NotImplementedError("Subclass must implement tick()")

    def export(self, state):
        """
        Export engine state for web consumption.
        Override for custom export format.
        """
        return {
            "engine": self.ENGINE_NAME,
            "version": "1.0",
            "exported": self.now_iso(),
            "tick_count": state.get("tick_count", 0),
            "state": state,
        }

    # ── Execution ────────────────────────────────────────

    def run_ticks(self, count=1, dry_run=False):
        """
        Execute one or more ticks.
        Returns (state, all_results).
        """
        state = self.init_state()
        self.on_start(state)
        all_results = []

        for _ in range(count):
            state["tick_count"] = state.get("tick_count", 0) + 1
            ctx = self.build_context(state)
            results = self.tick(state, ctx)
            all_results.extend(results)

        self.on_finish(state, all_results)

        if not dry_run:
            self.save_state(state)

        return state, all_results

    def git_commit(self, results, no_push=False):
        """Commit state changes and optionally push."""
        msg = (
            f"{self.ENGINE_NAME} heartbeat: +{len(results)} items\n\n"
            + "\n".join(results[:50])  # Cap commit message length
        )
        for path in self.COMMIT_PATHS:
            subprocess.run(["git", "add", str(path)], cwd=str(self.GIT_DIR))
        subprocess.run(["git", "commit", "-m", msg], cwd=str(self.GIT_DIR))
        if not no_push:
            subprocess.run(["git", "push"], cwd=str(self.GIT_DIR))

    # ── CLI ──────────────────────────────────────────────

    def run(self, args=None):
        """
        Run the engine from CLI.

        Flags:
          --dry-run    Don't persist state or commit
          --no-push    Persist state but skip git push
          --burst N    Run N ticks (default 1)
          --seed       Alias for --burst 10
          --export     Write export JSON after running
        """
        if args is None:
            args = sys.argv[1:]

        dry_run = "--dry-run" in args
        no_push = "--no-push" in args or dry_run
        do_export = "--export" in args

        burst = 1
        if "--seed" in args:
            burst = 10
        for i, arg in enumerate(args):
            if arg == "--burst" and i + 1 < len(args):
                burst = int(args[i + 1])

        print(f"{'=' * 60}")
        print(f"  {self.ENGINE_NAME}")
        print(f"  {'DRY RUN' if dry_run else 'LIVE'} | burst={burst}")
        print(f"{'=' * 60}")

        state, results = self.run_ticks(count=burst, dry_run=dry_run)

        for r in results:
            print(f"  {r}")

        print(f"\n{'=' * 60}")
        print(f"  Generated: {len(results)} items across {burst} ticks")
        print(f"{'=' * 60}")

        if do_export and not dry_run:
            export_data = self.export(state)
            export_path = self.STATE_FILE.parent / f"{self.STATE_FILE.stem}_export.json"
            self.save_json(export_path, export_data)
            print(f"\n  Exported to {export_path}")

        if not dry_run and not no_push:
            print("\n  Committing...")
            self.git_commit(results, no_push=no_push)
            print("  Done!")
        elif not dry_run and no_push:
            print("\n  State saved (--no-push: skipping git)")

        return state, results

    # ── Agent Harness (perform interface) ────────────────

    def perform(self, **kwargs):
        """BasicAgent-compatible perform() for Brainstem harness."""
        operation = kwargs.get("operation", "describe")
        handlers = {
            "run_tick": self._op_run_tick,
            "run_burst": self._op_run_burst,
            "get_state": self._op_get_state,
            "list_rules": self._op_list_rules,
            "describe": self._op_describe,
        }
        handler = handlers.get(operation)
        if not handler:
            return f"Unknown operation: {operation}. Available: {', '.join(handlers.keys())}"
        return handler(kwargs)

    def _op_run_tick(self, params):
        state, results = self.run_ticks(count=1, dry_run=True)
        return f"Tick {state.get('tick_count', 0)} complete:\n\n" + "\n".join(results)

    def _op_run_burst(self, params):
        count = int(params.get("count", 5))
        state, results = self.run_ticks(count=count, dry_run=True)
        return (
            f"Burst complete: {count} ticks, {len(results)} items generated.\n\n"
            + "\n".join(results[:30])
        )

    def _op_get_state(self, params):
        state = self.init_state()
        return json.dumps(state, indent=2)

    def _op_list_rules(self, params):
        if not self.RULES:
            return "No rules defined. Override RULES in your subclass."
        lines = []
        for name, rule in self.RULES.items():
            weight = rule.get("weight", 1)
            template_count = len(rule.get("templates", []))
            lines.append(f"  {name} (weight={weight}, {template_count} templates)")
        return f"{self.ENGINE_NAME} Rules:\n\n" + "\n".join(lines)

    def _op_describe(self, params):
        return (
            f"{self.ENGINE_NAME}\n"
            f"{'=' * len(self.ENGINE_NAME)}\n\n"
            f"A data-driven content engine built on the Rappter Engine SDK.\n\n"
            f"Rules: {len(self.RULES)}\n"
            f"State file: {self.STATE_FILE}\n\n"
            f"Available operations:\n"
            f"  - run_tick: Execute one generation tick\n"
            f"  - run_burst: Execute multiple ticks (pass count=N)\n"
            f"  - get_state: Return current engine state\n"
            f"  - list_rules: Show all registered rules\n"
            f"  - describe: This message\n\n"
            f"CLI usage:\n"
            f"  python {Path(__file__).name}                 # Single tick\n"
            f"  python {Path(__file__).name} --burst 10      # 10 ticks\n"
            f"  python {Path(__file__).name} --dry-run       # No persistence\n"
            f"  python {Path(__file__).name} --seed          # 10 ticks (alias)\n"
            f"  python {Path(__file__).name} --export        # Write export JSON\n"
        )


# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# EXAMPLE: Minimal engine (also serves as a test)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

class _ExampleEngine(RappterEngine):
    """
    Minimal example engine for testing and demonstration.
    Generates 'hello world' style content from rules.
    """
    ENGINE_NAME = "Example Engine"
    STATE_FILE = Path("/tmp/example_engine_state.json")
    RULES = {
        "greeting": {
            "weight": 5,
            "templates": [
                "Hello from tick {tick}!",
                "Engine says hi at tick {tick}.",
                "Greetings, world. This is tick {tick}.",
            ],
        },
        "observation": {
            "weight": 3,
            "templates": [
                "Tick {tick}: Everything is running smoothly.",
                "Tick {tick}: The engine hums along.",
                "Tick {tick}: Another cycle, another frame.",
            ],
        },
        "fact": {
            "weight": 2,
            "templates": [
                "Did you know? Rules are data, not code.",
                "Fun fact: Adding new behaviors = adding a dict entry.",
                "The Rappter Engine SDK powers all content engines.",
            ],
        },
    }

    def tick(self, state, ctx):
        results = []
        for _ in range(random.randint(1, 3)):
            rule_name, rule = self.pick_weighted(self.RULES)
            text = self.fill_from_rule(rule, "templates", ctx)
            state.setdefault("items", []).append({
                "type": rule_name, "text": text, "tick": ctx["tick"],
            })
            results.append(f"[{rule_name}] {text}")
        return results


# ── Standalone execution ─────────────────────────────
if __name__ == "__main__":
    engine = _ExampleEngine()
    print(engine.perform(operation="describe"))
    print()
    print(engine.perform(operation="run_tick"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
