---
name: "rar-kody-w-rappter-engine"
description: "Provides a base class for rules-as-data content engines \u2014 subclass it, override tick(), and run it as a CLI or brainstem tool."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/rappter_engine_agent", "rar_sha256": "21b6691e55f6bdd2694dff09a07f289ad2a550de400b6696dc94a2cc3ecdb7f1", "source_kind": "rar-agent", "source_commit": "565ea37a66c8874ea892042e3ab6bb122811815d", "version": "1.0.2", "author": "Kody Wildfeuer", "tags": ["engine", "framework", "content", "automation", "rules-as-data", "heartbeat"]}
---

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
