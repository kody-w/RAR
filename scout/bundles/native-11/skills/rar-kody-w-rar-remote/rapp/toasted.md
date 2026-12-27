---
name: "rar-kody-w-rar-remote"
description: "The native client for the RAPP Agent Registry. Discover, search, install, vote on, review, and submit single-file agent.py files from the open RAPP ecosystem. All actions are authenticated via the brainstem's GitHub session. Read actions work immediately; write actions (vote, review, submit) create GitHub Issues processed by the RAPP pipeline."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/rar_remote_agent", "rar_sha256": "c4743a86ee97d68c37ecacd7a811e98452ad49f092baa1ee83150fb3a036eac3", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.8.0", "author": "RAPP Core Team", "tags": ["core", "registry", "package-manager", "install", "discovery", "voting", "community"]}
---

RAR Remote Agent — The native client for the RAPP Agent Registry.

Discover, search, install, vote, review, and submit agents from RAPP.
Reads the live registry and community state (votes/reviews) directly
from GitHub. Write operations (vote, review, submit) create GitHub
Issues that are processed by the RAPP automation pipeline.

Fully compatible with the RAPP brainstem runtime:
  - Uses the brainstem's implicit GITHUB_TOKEN (set during auth)
  - Uses storage_manager for local registry caching
  - All fetches use the authenticated token for higher rate limits
  - No separate auth required — brainstem handles it

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "Action to perform. 'discover' \u2014 browse all agents (optional: category, tier filters). 'search' \u2014 find by keyword (REQUIRES query). 'get_info' \u2014 agent details (REQUIRES agent_name). 'leaderboard' \u2014 top agents by votes. 'reviews' \u2014 show reviews (REQUIRES agent_name). 'install' \u2014 download agent (REQUIRES agent_name). For type='stub' entries, resolves the bytes from the private repo declared in __source__ using your GitHub credentials. 'vote' \u2014 upvote an agent (REQUIRES agent_name; RAR tracks upvotes only). 'review' \u2014 write review (REQUIRES agent_name, rating, text). 'submit' \u2014 submit new public agent (REQUIRES code). 'submit_upstream' \u2014 federate a local agent to the upstream RAR. 'federation_status' \u2014 show federation config. 'request_access' \u2014 ask the publisher to grant you access to a gated stub (REQUIRES agent_name; optional: use_case). 'publish_private' \u2014 generate and submit a .py.stub pointing at your private agent.py (REQUIRES agent_url; optional: dry_run). 'setup_private_rar' \u2014 scaffold + git-init + create a private GitHub repo for hosting gated agents (optional: repo_name, local_path, author, push, force).",
      "enum": [
        "discover",
        "search",
        "get_info",
        "leaderboard",
        "reviews",
        "install",
        "vote",
        "review",
        "submit",
        "submit_upstream",
        "federation_status",
        "request_access",
        "publish_private",
        "setup_private_rar"
      ],
      "type": "string"
    },
    "agent_name": {
      "description": "Full @publisher/slug name. Example: '@kody-w/rar_remote_agent'. Get this from discover or search results.",
      "type": "string"
    },
    "agent_url": {
      "description": "For 'publish_private': a github.com/<owner>/<repo>/blob/<ref>/<path> URL (or matching raw.githubusercontent.com URL) pointing at your private agent.py.",
      "type": "string"
    },
    "author": {
      "description": "For 'setup_private_rar': name used in the sample agent's manifest. Default: '<login>'.",
      "type": "string"
    },
    "category": {
      "description": "Filter by category (e.g. 'core', 'pipeline', 'healthcare').",
      "type": "string"
    },
    "code": {
      "description": "Agent source code for 'submit' action.",
      "type": "string"
    },
    "direction": {
      "description": "Vote direction. Only 'up' \u2014 RAR tracks upvotes only.",
      "enum": [
        "up"
      ],
      "type": "string"
    },
    "dry_run": {
      "description": "For 'publish_private': return the generated stub without submitting an issue.",
      "type": "boolean"
    },
    "force": {
      "description": "For 'setup_private_rar': overwrite local_path if it already exists. Default: false.",
      "type": "boolean"
    },
    "local_path": {
      "description": "For 'setup_private_rar': local directory to scaffold into. Default: './<repo_name>'.",
      "type": "string"
    },
    "output_dir": {
      "description": "Directory to save installed agents. Default: ./agents/",
      "type": "string"
    },
    "push": {
      "description": "For 'setup_private_rar': if true, creates the private GitHub repo via gh CLI and pushes. Default: true.",
      "type": "boolean"
    },
    "query": {
      "description": "Search keyword for 'search' action.",
      "type": "string"
    },
    "rating": {
      "description": "Star rating 1-5 for 'review' action.",
      "type": "integer"
    },
    "repo_name": {
      "description": "For 'setup_private_rar': name of the GitHub repo to create. Default: '<login>-private-rar'.",
      "type": "string"
    },
    "text": {
      "description": "Review text for 'review' action.",
      "type": "string"
    },
    "tier": {
      "description": "Filter by quality tier.",
      "enum": [
        "community",
        "verified",
        "official",
        "experimental"
      ],
      "type": "string"
    },
    "use_case": {
      "description": "Optional 'why' text for 'request_access' \u2014 included in the issue body the publisher sees.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rar_remote_agent.py` and embedded as the fenced Python below (sha256 c4743a86ee97d68c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rar_remote_agent.py` first:

```bash
python3 rar_remote_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 rar_remote_agent.py   # or on stdin
python3 rar_remote_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/rar_remote_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/rar_remote_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/rar_remote_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
RAR Remote Agent — The native client for the RAPP Agent Registry.

Discover, search, install, vote, review, and submit agents from RAPP.
Reads the live registry and community state (votes/reviews) directly
from GitHub. Write operations (vote, review, submit) create GitHub
Issues that are processed by the RAPP automation pipeline.

Fully compatible with the RAPP brainstem runtime:
  - Uses the brainstem's implicit GITHUB_TOKEN (set during auth)
  - Uses storage_manager for local registry caching
  - All fetches use the authenticated token for higher rate limits
  - No separate auth required — brainstem handles it
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/rar_remote_agent",
    "version": "1.8.0",
    "display_name": "RAR Remote Agent",
    "description": "Discovers, searches, installs, votes on, reviews, and submits RAR agents via GitHub raw fetches and Issues, using the brainstem's GitHub token.",
    "author": "RAPP Core Team",
    "tags": ["core", "registry", "package-manager", "install", "discovery", "voting", "community"],
    "category": "core",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

from agents.basic_agent import BasicAgent
import json
import logging
import os
import subprocess
import urllib.request
import urllib.error
from datetime import datetime

logger = logging.getLogger(__name__)

# Optional: brainstem provides storage_manager via shim.
# Gracefully degrade if running outside brainstem.
try:
    from utils.storage_factory import get_storage_manager
    _HAS_STORAGE = True
except ImportError:
    _HAS_STORAGE = False


class RARRemoteAgent(BasicAgent):
    """
    RAPP Remote Agent — browse, install, vote, review, and submit agents
    from the RAPP Agent Registry.

    Brainstem integration:
      - Reads GITHUB_TOKEN from environment (set by brainstem auth flow)
      - Falls back to `gh auth token` CLI if env var is missing
      - Uses storage_manager (when available) to cache registry locally
      - All GitHub API calls are authenticated for higher rate limits
      - Write operations (vote/review/submit) create Issues autonomously
    """

    # Defaults — overridden by api.json or rar.config.json if present
    REPO_OWNER = "kody-w"
    REPO_NAME = "RAR"
    REPO = f"{REPO_OWNER}/{REPO_NAME}"
    RAW_BASE = f"https://raw.githubusercontent.com/{REPO}/main"
    # Stable alias: always 302s to the newest release's copy of an asset,
    # so no client pins a tag. This is the download path GitHub counts.
    RELEASE_BASE = f"https://github.com/{REPO}/releases/latest/download"
    API_BASE = f"https://api.github.com/repos/{REPO}"
    API_MANIFEST_URL = f"{RAW_BASE}/api.json"

    TIER_ORDER = {"official": 0, "verified": 1, "community": 2, "experimental": 3}
    CACHE_TTL_SECONDS = 300  # 5 minutes

    def __init__(self):
        self.name = "RARRemoteAgent"
        self.metadata = {
            "name": self.name,
            "description": (
                "The native client for the RAPP Agent Registry. "
                "Discover, search, install, vote on, review, and submit "
                "single-file agent.py files from the open RAPP ecosystem. "
                "All actions are authenticated via the brainstem's GitHub session. "
                "Read actions work immediately; write actions (vote, review, submit) "
                "create GitHub Issues processed by the RAPP pipeline."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "description": (
                            "Action to perform. "
                            "'discover' — browse all agents (optional: category, tier filters). "
                            "'search' — find by keyword (REQUIRES query). "
                            "'get_info' — agent details (REQUIRES agent_name). "
                            "'leaderboard' — top agents by votes. "
                            "'reviews' — show reviews (REQUIRES agent_name). "
                            "'install' — download agent (REQUIRES agent_name). For type='stub' "
                            "entries, resolves the bytes from the private repo declared in "
                            "__source__ using your GitHub credentials. "
                            "'vote' — upvote an agent (REQUIRES agent_name; RAR tracks upvotes only). "
                            "'review' — write review (REQUIRES agent_name, rating, text). "
                            "'submit' — submit new public agent (REQUIRES code). "
                            "'submit_upstream' — federate a local agent to the upstream RAR. "
                            "'federation_status' — show federation config. "
                            "'request_access' — ask the publisher to grant you access to a gated "
                            "stub (REQUIRES agent_name; optional: use_case). "
                            "'publish_private' — generate and submit a .py.stub pointing at your "
                            "private agent.py (REQUIRES agent_url; optional: dry_run). "
                            "'setup_private_rar' — scaffold + git-init + create a private GitHub "
                            "repo for hosting gated agents (optional: repo_name, local_path, "
                            "author, push, force)."
                        ),
                        "enum": [
                            "discover", "search", "get_info", "leaderboard",
                            "reviews", "install", "vote", "review", "submit",
                            "submit_upstream", "federation_status",
                            "request_access", "publish_private", "setup_private_rar",
                        ],
                    },
                    "agent_name": {
                        "type": "string",
                        "description": (
                            "Full @publisher/slug name. "
                            "Example: '@kody-w/rar_remote_agent'. "
                            "Get this from discover or search results."
                        ),
                    },
                    "query": {
                        "type": "string",
                        "description": "Search keyword for 'search' action.",
                    },
                    "category": {
                        "type": "string",
                        "description": "Filter by category (e.g. 'core', 'pipeline', 'healthcare').",
                    },
                    "tier": {
                        "type": "string",
                        "description": "Filter by quality tier.",
                        "enum": ["community", "verified", "official", "experimental"],
                    },
                    "direction": {
                        "type": "string",
                        "description": "Vote direction. Only 'up' — RAR tracks upvotes only.",
                        "enum": ["up"],
                    },
                    "rating": {
                        "type": "integer",
                        "description": "Star rating 1-5 for 'review' action.",
                    },
                    "text": {
                        "type": "string",
                        "description": "Review text for 'review' action.",
                    },
                    "code": {
                        "type": "string",
                        "description": "Agent source code for 'submit' action.",
                    },
                    "output_dir": {
                        "type": "string",
                        "description": "Directory to save installed agents. Default: ./agents/",
                    },
                    "use_case": {
                        "type": "string",
                        "description": "Optional 'why' text for 'request_access' — included in the issue body the publisher sees.",
                    },
                    "agent_url": {
                        "type": "string",
                        "description": "For 'publish_private': a github.com/<owner>/<repo>/blob/<ref>/<path> URL (or matching raw.githubusercontent.com URL) pointing at your private agent.py.",
                    },
                    "dry_run": {
                        "type": "boolean",
                        "description": "For 'publish_private': return the generated stub without submitting an issue.",
                    },
                    "repo_name": {
                        "type": "string",
                        "description": "For 'setup_private_rar': name of the GitHub repo to create. Default: '<login>-private-rar'.",
                    },
                    "local_path": {
                        "type": "string",
                        "description": "For 'setup_private_rar': local directory to scaffold into. Default: './<repo_name>'.",
                    },
                    "author": {
                        "type": "string",
                        "description": "For 'setup_private_rar': name used in the sample agent's manifest. Default: '<login>'.",
                    },
                    "push": {
                        "type": "boolean",
                        "description": "For 'setup_private_rar': if true, creates the private GitHub repo via gh CLI and pushes. Default: true.",
                    },
                    "force": {
                        "type": "boolean",
                        "description": "For 'setup_private_rar': overwrite local_path if it already exists. Default: false.",
                    },
                },
                "required": ["action"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

        # Federation config
        self._upstream = None
        self._is_instance = False
        self._load_rar_config()

        # Caches
        self._registry_cache = None
        self._votes_cache = None
        self._reviews_cache = None
        self._cache_time = None

        # Storage manager (brainstem provides via shim; None outside brainstem)
        self._storage = None
        if _HAS_STORAGE:
            try:
                self._storage = get_storage_manager()
            except Exception:
                pass

    def _load_rar_config(self):
        """Load rar.config.json if available to support federation."""
        config_paths = [
            os.path.join(os.path.dirname(__file__), '..', '..', 'rar.config.json'),
            'rar.config.json',
        ]
        for path in config_paths:
            try:
                if os.path.exists(path):
                    with open(path) as f:
                        config = json.load(f)
                    self.REPO_OWNER = config.get("owner", self.REPO_OWNER)
                    self.REPO_NAME = config.get("repo", self.REPO_NAME)
                    self.REPO = f"{self.REPO_OWNER}/{self.REPO_NAME}"
                    self.RAW_BASE = f"https://raw.githubusercontent.com/{self.REPO}/main"
                    self.RELEASE_BASE = (
                        f"https://github.com/{self.REPO}/releases/latest/download")
                    self.API_BASE = f"https://api.github.com/repos/{self.REPO}"
                    if config.get("role") == "instance" and config.get("upstream"):
                        self._upstream = config["upstream"]
                        self._is_instance = True
                    return
            except (OSError, json.JSONDecodeError):
                continue

    # ──────────────────────────────────────────────────────────
    # GitHub token resolution (brainstem-compatible)
    # ──────────────────────────────────────────────────────────

    def _get_token(self):
        """
        Resolve the GitHub token using the brainstem's auth chain:
          1. GITHUB_TOKEN env var (set by brainstem during startup)
          2. Saved token file at .brainstem_data/.copilot_token
          3. `gh auth token` CLI fallback
        Returns token string or empty string.
        """
        # 1. Environment variable (primary — brainstem sets this)
        token = os.environ.get("GITHUB_TOKEN", "")
        if token:
            return token

        # 2. Brainstem's saved token file
        token_paths = [
            os.path.join(".brainstem_data", ".copilot_token"),
            os.path.expanduser("~/.brainstem_data/.copilot_token"),
        ]
        for path in token_paths:
            try:
                if os.path.exists(path):
                    with open(path) as f:
                        saved = f.read().strip()
                    if saved:
                        return saved
            except OSError:
                continue

        # 3. gh CLI fallback
        try:
            result = subprocess.run(
                ["gh", "auth", "token"],
                capture_output=True, text=True, timeout=5,
            )
            if result.returncode == 0 and result.stdout.strip():
                return result.stdout.strip()
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pass

        return ""

    # ──────────────────────────────────────────────────────────
    # Authenticated HTTP helpers
    # ──────────────────────────────────────────────────────────

    def _build_headers(self, content_type=None):
        """Build HTTP headers, including auth token if available."""
        headers = {"User-Agent": "RAR-Remote-Agent/1.1"}
        token = self._get_token()
        if token:
            headers["Authorization"] = f"Bearer {token}"
            headers["Accept"] = "application/vnd.github.v3+json"
        if content_type:
            headers["Content-Type"] = content_type
        return headers

    def _fetch_json(self, url):
        """Fetch JSON from a URL with auth. Returns dict or None."""
        try:
            req = urllib.request.Request(url, headers=self._build_headers())
            with urllib.request.urlopen(req, timeout=15) as resp:
                return json.loads(resp.read().decode())
        except Exception as e:
            logger.warning(f"Failed to fetch {url}: {e}")
            return None

    def _fetch_text(self, url):
        """Fetch raw text from a URL with auth."""
        req = urllib.request.Request(url, headers=self._build_headers())
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.read().decode()

    # ──────────────────────────────────────────────────────────
    # Data loading with local cache
    # ──────────────────────────────────────────────────────────

    def _load_data(self, force=False):
        """Load registry + community state. Uses local cache when available."""
        if not force and self._registry_cache and self._cache_time:
            age = (datetime.now() - self._cache_time).total_seconds()
            if age < self.CACHE_TTL_SECONDS:
                return

        # Try local storage cache first (brainstem environment)
        if self._storage and not force:
            cached = self._read_local_cache()
            if cached:
                self._registry_cache, self._votes_cache, self._reviews_cache = cached
                self._cache_time = datetime.now()
                return

        # Fetch from GitHub
        self._registry_cache = self._fetch_json(f"{self.RAW_BASE}/registry.json")
        self._votes_cache = self._fetch_json(f"{self.RAW_BASE}/state/votes.json") or {"agents": {}}
        self._reviews_cache = self._fetch_json(f"{self.RAW_BASE}/state/reviews.json") or {"agents": {}}
        self._cache_time = datetime.now()

        # Persist to local storage for faster next load
        if self._storage and self._registry_cache:
            self._write_local_cache()

    def _read_local_cache(self):
        """Read cached registry from brainstem's storage manager."""
        try:
            raw = self._storage.read_file("agent_catalogue", "rar_registry_cache.json")
            if not raw:
                return None
            data = json.loads(raw)
            # Check staleness
            cached_at = data.get("_cached_at", "")
            if cached_at:
                age = (datetime.now() - datetime.fromisoformat(cached_at)).total_seconds()
                if age > self.CACHE_TTL_SECONDS:
                    return None
            return (
                data.get("registry"),
                data.get("votes", {"agents": {}}),
                data.get("reviews", {"agents": {}}),
            )
        except Exception:
            return None

    def _write_local_cache(self):
        """Persist registry to brainstem's storage manager."""
        try:
            data = {
                "_cached_at": datetime.now().isoformat(),
                "registry": self._registry_cache,
                "votes": self._votes_cache,
                "reviews": self._reviews_cache,
            }
            self._storage.write_file(
                "agent_catalogue",
                "rar_registry_cache.json",
                json.dumps(data),
            )
        except Exception as e:
            logger.debug(f"Could not write registry cache: {e}")

    def _agents(self):
        self._load_data()
        return (self._registry_cache or {}).get("agents", [])

    def _get_score(self, name):
        v = (self._votes_cache or {}).get("agents", {}).get(name, {})
        return v.get("score", 0)

    def _get_reviews(self, name):
        return (self._reviews_cache or {}).get("agents", {}).get(name, [])

    def _get_rating(self, name):
        revs = self._get_reviews(name)
        if not revs:
            return 0.0
        return sum(r.get("rating", 0) for r in revs) / len(revs)

    # ──────────────────────────────────────────────────────────
    # GitHub Issues API (write operations)
    # ──────────────────────────────────────────────────────────

    def _create_issue(self, title, body_data):
        """
        Create a GitHub Issue with a JSON body.
        Uses the brainstem's implicit GitHub session.
        Returns issue URL or error string.
        """
        token = self._get_token()
        if not token:
            return (
                "Error: No GitHub token available. "
                "The brainstem should provide this automatically. "
                "If running standalone, set GITHUB_TOKEN or run `gh auth login`."
            )

        body_json = json.dumps(body_data, indent=2)
        issue_body = f"```json\n{body_json}\n```"

        payload = json.dumps({
            "title": f"[RAR] {title}",
            "body": issue_body,
            "labels": ["rar-action"],
        }).encode()

        req = urllib.request.Request(
            f"{self.API_BASE}/issues",
            data=payload,
            headers=self._build_headers(content_type="application/json"),
            method="POST",
        )

        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                result = json.loads(resp.read().decode())
                return result.get("html_url", "Issue created")
        except urllib.error.HTTPError as e:
            body = e.read().decode() if e.fp else str(e)
            logger.error(f"Issue creation failed: {e.code} — {body[:200]}")
            return f"Error creating issue: {e.code} — {body[:200]}"
        except Exception as e:
            return f"Error: {e}"

    # ──────────────────────────────────────────────────────────
    # Perform dispatch
    # ──────────────────────────────────────────────────────────

    def perform(self, **kwargs) -> str:
        action = kwargs.get("action", "")

        handlers = {
            "discover": self._discover,
            "search": self._search,
            "get_info": self._get_info,
            "leaderboard": self._leaderboard,
            "reviews": self._show_reviews,
            "install": self._install,
            "vote": self._vote,
            "review": self._write_review,
            "submit": self._submit,
            "submit_upstream": self._submit_upstream,
            "federation_status": self._federation_status,
            "request_access": self._request_access,
            "publish_private": self._publish_private,
            "setup_private_rar": self._setup_private_rar,
        }

        handler = handlers.get(action)
        if not handler:
            return f"Unknown action '{action}'. Valid: {', '.join(handlers.keys())}"

        try:
            return handler(kwargs)
        except Exception as e:
            logger.error(f"RARRemoteAgent error: {e}")
            return f"Error: {e}"

    # ──────────────────────────────────────────────────────────
    # Read actions
    # ──────────────────────────────────────────────────────────

    def _discover(self, params):
        """Browse all agents with optional category/tier filters."""
        agents = self._agents()
        if not agents:
            return "Error: Unable to fetch the RAPP registry."

        category = params.get("category")
        tier = params.get("tier")

        filtered = list(agents)
        if category:
            filtered = [a for a in filtered if a.get("category") == category]
        if tier:
            filtered = [a for a in filtered if a.get("quality_tier") == tier]

        filtered.sort(key=lambda a: (
            self.TIER_ORDER.get(a.get("quality_tier", "community"), 2),
            -self._get_score(a["name"]),
        ))

        stats = (self._registry_cache or {}).get("stats", {})
        total_votes = sum(
            v.get("up", 0) for v in (self._votes_cache or {}).get("agents", {}).values()
        )

        out = f"RAPP Agent Registry — {stats.get('total_agents', len(agents))} agents\n"
        out += f"Publishers: {stats.get('publishers', '?')} | "
        out += f"Categories: {stats.get('categories', '?')} | "
        out += f"Community votes: {total_votes}\n"
        out += "=" * 60 + "\n\n"

        for a in filtered[:30]:
            score = self._get_score(a["name"])
            rating = self._get_rating(a["name"])
            tier_label = a.get("quality_tier", "community").upper()
            stars = f" | {'*' * round(rating)} {rating:.1f}" if rating > 0 else ""
            out += f"[{tier_label}] {a['display_name']} ({a['name']})\n"
            out += f"  v{a['version']} | {a.get('category', '?')} | "
            out += f"{a.get('_size_kb', '?')} KB | votes: {score}{stars}\n"
            out += f"  {a['description'][:100]}\n\n"

        if len(filtered) > 30:
            out += f"... and {len(filtered) - 30} more. Use search to narrow.\n"

        out += "\nActions: search, install, vote, review, submit, leaderboard\n"
        return out

    def _search(self, params):
        """Search agents by keyword."""
        query = (params.get("query") or "").lower()
        if not query:
            return "Error: 'query' is required for search."

        agents = self._agents()
        if not agents:
            return "Error: Unable to fetch the RAPP registry."

        results = []
        for a in agents:
            searchable = (
                f"{a.get('name', '')} {a.get('display_name', '')} "
                f"{a.get('description', '')} {' '.join(a.get('tags', []))} "
                f"{a.get('author', '')} {a.get('category', '')}"
            ).lower()
            if query in searchable:
                score = 0
                if query in a.get("name", "").lower():
                    score += 10
                if query in a.get("display_name", "").lower():
                    score += 8
                if query in a.get("description", "").lower():
                    score += 5
                for tag in a.get("tags", []):
                    if query in tag.lower():
                        score += 3
                results.append((score, a))

        results.sort(key=lambda x: (-x[0], -self._get_score(x[1]["name"])))

        if not results:
            return (
                f"No agents found for '{query}'.\n"
                f"Try broader terms or use action='discover' to browse all."
            )

        out = f"Search results for '{query}' — {len(results)} found\n"
        out += "-" * 50 + "\n\n"

        for _, a in results[:20]:
            score = self._get_score(a["name"])
            tier = a.get("quality_tier", "community").upper()
            out += f"[{tier}] {a['display_name']}\n"
            out += f"  name: {a['name']} | v{a['version']} | votes: {score}\n"
            out += f"  {a['description'][:120]}\n"
            out += f"  Install: action='install', agent_name='{a['name']}'\n\n"

        return out

    def _get_info(self, params):
        """Get detailed info about a specific agent."""
        name = params.get("agent_name", "")
        if not name:
            return "Error: 'agent_name' is required."

        agents = self._agents()
        agent = next((a for a in agents if a["name"] == name), None)
        if not agent:
            return f"Agent '{name}' not found. Use action='search' to find it."

        score = self._get_score(name)
        revs = self._get_reviews(name)
        rating = self._get_rating(name)
        tier = agent.get("quality_tier", "community")

        out = f"{'=' * 50}\n"
        out += f"{agent['display_name']}\n"
        out += f"{'=' * 50}\n\n"
        out += f"Name:        {agent['name']}\n"
        out += f"Version:     {agent['version']}\n"
        out += f"Author:      {agent.get('author', 'Unknown')}\n"
        out += f"Category:    {agent.get('category', 'Unknown')}\n"
        out += f"Quality:     {tier.upper()}"
        if tier == "verified":
            out += " [RAPP VERIFIED SEAL]"
        elif tier == "experimental":
            out += " [EXPERIMENTAL - USE AT YOUR OWN RISK]"
        out += "\n"
        out += f"Size:        {agent.get('_size_kb', '?')} KB ({agent.get('_lines', '?')} lines)\n"
        out += f"Votes:       {score}\n"
        out += f"Rating:      {'*' * round(rating)} {rating:.1f}/5 ({len(revs)} reviews)\n\n"

        out += f"Description:\n  {agent['description']}\n\n"

        if agent.get("tags"):
            out += f"Tags: {', '.join(agent['tags'])}\n\n"

        env = agent.get("requires_env", [])
        out += f"Env vars:    {', '.join(env) if env else 'None'}\n"
        deps = agent.get("dependencies", [])
        out += f"Depends on:  {', '.join(deps) if deps else 'None'}\n\n"

        raw_url = f"{self.RAW_BASE}/{agent['_file']}"
        out += f"Install:     curl -sO {raw_url}\n"
        out += f"Source:      https://github.com/{self.REPO}/blob/main/{agent['_file']}\n\n"

        if revs:
            out += f"Recent reviews:\n"
            for r in revs[-3:]:
                out += f"  @{r['user']} — {'*' * r['rating']} — {r['text'][:80]}\n"

        return out

    def _leaderboard(self, params):
        """Show top agents by votes."""
        agents = self._agents()
        if not agents:
            return "Error: Unable to fetch the RAPP registry."

        ranked = sorted(agents, key=lambda a: (
            -self._get_score(a["name"]),
            -self._get_rating(a["name"]),
        ))

        out = "RAPP Agent Leaderboard\n"
        out += "=" * 55 + "\n"
        out += f"{'#':>3}  {'Agent':<30} {'Tier':<10} {'Votes':>5}  {'Rating':>6}\n"
        out += "-" * 55 + "\n"

        for i, a in enumerate(ranked[:25], 1):
            score = self._get_score(a["name"])
            rating = self._get_rating(a["name"])
            tier = (a.get("quality_tier", "community"))[:8]
            stars = f"{rating:.1f}" if rating > 0 else "  —"
            out += f"{i:>3}  {a['display_name'][:30]:<30} {tier:<10} {score:>5}  {stars:>6}\n"

        return out

    def _show_reviews(self, params):
        """Show all reviews for an agent."""
        name = params.get("agent_name", "")
        if not name:
            return "Error: 'agent_name' is required."

        self._load_data()
        revs = self._get_reviews(name)

        if not revs:
            return f"No reviews yet for {name}. Be the first: action='review'"

        out = f"Reviews for {name} ({len(revs)})\n"
        out += "-" * 40 + "\n\n"

        for r in revs:
            ts = r.get("timestamp", "")[:10]
            out += f"@{r['user']} — {'*' * r['rating']} ({r['rating']}/5) — {ts}\n"
            out += f"  {r['text']}\n\n"

        return out

    # ──────────────────────────────────────────────────────────
    # Write actions (create GitHub Issues via brainstem's token)
    # ──────────────────────────────────────────────────────────

    def _resolve_private_source(self, src: dict) -> str:
        """Fetch agent bytes from a private repo via the GitHub contents API.
        Uses the brainstem's existing token. Returns the file's text.
        Raises with a clean access-denied message if the user can't read
        the repo (GitHub returns 404 for unauthorized reads on private
        repos — that is intentional and not a bug). """
        stype = src.get("type")
        if stype not in ("github_private", "github_public"):
            raise ValueError(f"Unsupported source type: {stype}")

        repo = src.get("repo", "")
        path = src.get("path", "")
        ref = src.get("ref", "main")
        if not repo or not path:
            raise ValueError("source missing 'repo' or 'path'")

        url = f"https://api.github.com/repos/{repo}/contents/{path}?ref={ref}"
        headers = self._build_headers()
        # Ask the contents API for raw bytes rather than the wrapped JSON.
        headers["Accept"] = "application/vnd.github.raw"

        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=20) as resp:
                return resp.read().decode()
        except urllib.error.HTTPError as e:
            if e.code in (401, 403, 404):
                raise PermissionError(
                    f"Access denied to {repo}/{path} (HTTP {e.code}). "
                    f"You need read access to the private repo '{repo}'. "
                    f"Authenticate with `gh auth login` or set GITHUB_TOKEN."
                )
            raise

    def _install(self, params):
        """Download an agent file to the local filesystem.
        For stub entries (type=='stub') the bytes are fetched from the
        private repo declared in __source__ using the user's own GitHub
        credentials — public RAR only ever hosts the stub manifest."""
        name = params.get("agent_name", "")
        if not name:
            return "Error: 'agent_name' is required."

        agents = self._agents()
        agent = next((a for a in agents if a["name"] == name), None)
        if not agent:
            return f"Agent '{name}' not found. Use action='search' first."

        output_dir = params.get("output_dir", "agents")
        is_stub = agent.get("type") == "stub"

        if is_stub:
            src = agent.get("_source") or {}
            try:
                code = self._resolve_private_source(src)
            except PermissionError as e:
                return (
                    f"Locked: {agent['display_name']}\n\n"
                    f"{e}\n\n"
                    f"This is a gated agent — the listing is public but the source\n"
                    f"is hosted in a private repo. If you should have access, check\n"
                    f"that your GitHub account has been granted read access to:\n"
                    f"  {src.get('repo', '?')}\n\n"
                    f"To ask the publisher for access, run:\n"
                    f"  action='request_access', agent_name='{name}'\n"
                )
            except Exception as e:
                return f"Error resolving private source: {e}"
            # Save under the path the private repo uses, not the stub path
            filename = src.get("path", "").split("/")[-1] or f"{name.split('/')[-1]}.py"
        else:
            filename = agent["_file"].split("/")[-1]
            # Prefer the GitHub release asset. It is the only fetch GitHub
            # counts for us: a public release asset needs no token, and
            # download_count is incremented server-side on every fetch,
            # anonymous ones included. A raw fetch is invisible to us.
            # Falls back to raw for agents published since the last
            # release — a metric must never block an install.
            code = None
            asset = agent.get("_install_filename")
            if asset:
                try:
                    code = self._fetch_text(f"{self.RELEASE_BASE}/{asset}")
                except Exception:
                    code = None
            if code is None:
                try:
                    code = self._fetch_text(f"{self.RAW_BASE}/{agent['_file']}")
                except Exception as e:
                    return f"Error downloading agent: {e}"

        try:
            os.makedirs(output_dir, exist_ok=True)
            filepath = os.path.join(output_dir, filename)
            with open(filepath, "w") as f:
                f.write(code)
        except Exception as e:
            return f"Error saving agent: {e}"

        # Also persist to storage_manager if available
        if self._storage:
            try:
                self._storage.write_file("agents", filename, code)
            except Exception:
                pass  # Local file write already succeeded

        tier = agent.get("quality_tier", "community").upper()
        score = self._get_score(name)

        out = f"Installed: {agent['display_name']} [{tier}]\n\n"
        out += f"Name:     {agent['name']} v{agent['version']}\n"
        out += f"Saved to: {filepath}\n"
        out += f"Size:     {agent.get('_size_kb', '?')} KB\n"
        out += f"Votes:    {score}\n"
        out += f"Author:   {agent.get('author', 'Unknown')}\n\n"

        if agent.get("requires_env"):
            out += f"Required env vars: {', '.join(agent['requires_env'])}\n"
            out += "Set these before using the agent.\n\n"

        out += "Ready to use.\n"
        return out

    def _request_access(self, params):
        """Open a GitHub Issue on public RAR asking the gated agent's
        publisher to grant the requester read access to the private repo.
        The issue @-mentions the publisher (extracted from the source
        repo owner) so they get notified the standard way. Only valid
        for type='stub' agents — regular agents don't need access."""
        name = params.get("agent_name", "")
        use_case = (params.get("use_case") or "").strip()
        if not name:
            return "Error: 'agent_name' is required."

        agents = self._agents()
        agent = next((a for a in agents if a["name"] == name), None)
        if not agent:
            return f"Agent '{name}' not found. Use action='search' first."
        if agent.get("type") != "stub":
            return (
                f"'{name}' is not a gated agent — no access request needed. "
                f"Use action='install' to fetch it."
            )

        src = agent.get("_source") or {}
        repo = src.get("repo") or ""
        path = src.get("path") or ""
        publisher = repo.split("/")[0] if "/" in repo else repo
        if not publisher:
            return f"Cannot determine publisher for '{name}' — source repo missing."

        token = self._get_token()
        if not token:
            return (
                "Error: No GitHub token available. The brainstem should set this; "
                "if running standalone, run `gh auth login` or set GITHUB_TOKEN."
            )

        body_lines = [
            f"Hi @{publisher},",
            "",
            f"I'd like access to **{agent['display_name']}** (`{name}`).",
            "",
            f"Source: `{repo}/{path}`",
            "",
            f"If granted, please add me as a read collaborator on `{repo}` "
            f"so the brainstem can resolve the bytes on install.",
        ]
        if use_case:
            body_lines += ["", f"Use case: {use_case}"]

        payload = json.dumps({
            "title": f"[RAR] request: access to {name}",
            "body": "\n".join(body_lines),
            "labels": ["request-access", "rar-action"],
        }).encode()

        req = urllib.request.Request(
            f"{self.API_BASE}/issues",
            data=payload,
            headers=self._build_headers(content_type="application/json"),
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                result = json.loads(resp.read().decode())
                url = result.get("html_url", "Issue created")
                return (
                    f"Access request opened for {name}.\n"
                    f"Publisher @{publisher} has been notified.\n"
                    f"Issue: {url}\n\n"
                    f"Next: wait for @{publisher} to add you as a read collaborator "
                    f"on {repo}, then retry action='install'."
                )
        except urllib.error.HTTPError as e:
            body = e.read().decode() if e.fp else str(e)
            return f"Error creating issue: {e.code} — {body[:200]}"
        except Exception as e:
            return f"Error: {e}"

    def _parse_github_blob_url(self, url: str) -> dict | None:
        """Parse a GitHub blob or raw URL into source-pointer components.
        Accepts:
          https://github.com/<owner>/<repo>/blob/<ref>/<path>
          https://raw.githubusercontent.com/<owner>/<repo>/<ref>/<path>
        Returns {repo, ref, path} or None if it doesn't look like one."""
        if not url:
            return None
        u = url.strip()
        m = None
        if "github.com/" in u and "/blob/" in u:
            tail = u.split("github.com/", 1)[1]
            owner_repo, _, rest = tail.partition("/blob/")
            ref, _, path = rest.partition("/")
            if owner_repo.count("/") == 1 and ref and path:
                m = {"repo": owner_repo, "ref": ref, "path": path}
        elif "raw.githubusercontent.com/" in u:
            tail = u.split("raw.githubusercontent.com/", 1)[1]
            parts = tail.split("/", 3)
            if len(parts) == 4:
                m = {"repo": f"{parts[0]}/{parts[1]}", "ref": parts[2], "path": parts[3]}
        return m

    def _publish_private(self, params):
        """Submit a gated stub to public RAR by pointing at a private
        agent.py URL. The flow:
          1. Parse the GitHub URL into (repo, ref, path).
          2. Fetch the agent.py via the contents API using YOUR token.
             If you don't have access, GitHub returns 404 — proves you
             can't publish someone else's gated agent.
          3. AST-extract __manifest__ from the fetched code.
          4. Render the matching .py.stub source.
          5. Open a GitHub Issue on public RAR carrying the stub.
        Args:
          agent_url: GitHub blob or raw URL to the private agent.py.
          dry_run:   if truthy, returns the stub source without opening
                     an issue.
        """
        url = params.get("agent_url", "").strip()
        dry_run = bool(params.get("dry_run", False))

        if not url:
            return "Error: 'agent_url' is required (a github.com/<owner>/<repo>/blob/<ref>/<path> URL)."

        parts = self._parse_github_blob_url(url)
        if not parts:
            return (
                "Error: Could not parse 'agent_url'. Expected a URL like "
                "https://github.com/owner/repo/blob/main/agents/@you/foo_agent.py "
                "or the matching raw.githubusercontent.com form."
            )

        src = {
            "schema": "rapp-source/1.0",
            "type": "github_private",
            "repo": parts["repo"],
            "ref": parts["ref"],
            "path": parts["path"],
        }
        try:
            code = self._resolve_private_source(src)
        except PermissionError as e:
            return (
                f"Cannot publish: {e}\n\n"
                f"You can only publish a stub for an agent you can read. "
                f"Confirm you have access to {src['repo']}, then retry."
            )
        except Exception as e:
            return f"Error fetching agent source: {e}"

        try:
            import ast as _ast
            tree = _ast.parse(code)
            manifest = None
            for node in _ast.walk(tree):
                if isinstance(node, _ast.Assign):
                    for t in node.targets:
                        if isinstance(t, _ast.Name) and t.id == "__manifest__":
                            try:
                                manifest = _ast.literal_eval(node.value)
                            except (ValueError, TypeError):
                                pass
                if manifest:
                    break
        except SyntaxError as e:
            return f"Error: agent source has syntax errors — {e}"

        if not isinstance(manifest, dict):
            return "Error: could not extract __manifest__ dict from the agent source."

        required = ["schema", "name", "version", "display_name",
                    "description", "author", "tags", "category"]
        missing = [f for f in required if f not in manifest]
        if missing:
            return f"Error: manifest is missing required fields: {missing}"

        # Stubs are always tier 'private' — they aren't reviewable.
        manifest["quality_tier"] = "private"

        # Render a clean .py.stub source. ast.literal_eval-friendly:
        # only literals, no expressions.
        def _render(d):
            lines = ["{"]
            for k, v in d.items():
                lines.append(f"    {repr(k)}: {repr(v)},")
            lines.append("}")
            return "\n".join(lines)

        docstring = (
            f'"""\n'
            f"Gated stub for {manifest['name']} — bytes live in the private repo\n"
            f"{src['repo']} at {src['path']}. Public RAR carries only this\n"
            f"manifest pointer; the brainstem resolves the source at install\n"
            f"time using the installer's own GitHub credentials.\n"
            f'"""\n\n'
        )
        stub_src = (
            docstring
            + "__manifest__ = " + _render(manifest) + "\n\n"
            + "__source__ = " + _render(src) + "\n"
        )

        if dry_run:
            return (
                f"Dry run — stub generated for {manifest['name']}:\n\n"
                f"{stub_src}\n"
                f"To actually submit, re-run without dry_run."
            )

        # Convention: stubs land under agents/<publisher>/private/<slug>.py.stub
        publisher = manifest["name"].split("/")[0]  # "@you"
        slug_basename = src["path"].rsplit("/", 1)[-1]  # "foo_agent.py"
        stub_path = f"agents/{publisher}/private/{slug_basename}.stub"

        result = self._create_issue(
            f"submit_stub: {manifest['name']}",
            {
                "action": "submit_stub",
                "payload": {
                    "name": manifest["name"],
                    "stub_path": stub_path,
                    "stub_source": stub_src,
                    "source": src,
                },
            },
        )

        if result.startswith("Error"):
            return result
        return (
            f"Gated stub submitted for {manifest['name']}.\n"
            f"Issue: {result}\n\n"
            f"The submission contains the .py.stub ready to land at:\n"
            f"  {stub_path}\n\n"
            f"What happens next:\n"
            f"  - A maintainer (or the pipeline, when stub support lands) "
            f"reviews and merges the stub.\n"
            f"  - Once merged, your agent appears in public RAR as LOCKED.\n"
            f"  - Anyone with read access to {src['repo']} can install it; "
            f"anyone else sees a clean access-denied message."
        )

    # The private-RAR template lives in public RAR at private-rar-template/.
    # `setup_private_rar` fetches each entry via raw.githubusercontent and
    # writes it locally — no need to embed kilobytes of templates in this
    # agent. The `substitute` flag controls token replacement on functional
    # files (rar.config.json, sample_private_agent.py); docs are written
    # verbatim because they carry placeholder strings deliberately.
    PRIVATE_RAR_TEMPLATE_FILES = [
        {"src": "README.md", "dst": "README.md", "substitute": False},
        {"src": "rar.config.json", "dst": "rar.config.json", "substitute": True},
        {"src": "build_local_registry.py", "dst": "build_local_registry.py", "substitute": False},
        {"src": "submit_to_public_rar.md", "dst": "submit_to_public_rar.md", "substitute": False},
        {"src": "agents/@yourname/sample_private_agent.py",
         "dst": "agents/@{login}/sample_private_agent.py", "substitute": True},
        {"src": ".github/workflows/build-private-registry.yml",
         "dst": ".github/workflows/build-private-registry.yml", "substitute": False},
    ]

    def _gh_login(self) -> str | None:
        """Resolve the authenticated user's GitHub login. Tries `gh api user`
        first (most reliable), then a token-authed call to api.github.com/user."""
        try:
            r = subprocess.run(
                ["gh", "api", "user", "--jq", ".login"],
                capture_output=True, text=True, timeout=10,
            )
            if r.returncode == 0 and r.stdout.strip():
                return r.stdout.strip()
        except (FileNotFoundError, subprocess.TimeoutExpired):
            pass
        try:
            req = urllib.request.Request(
                "https://api.github.com/user",
                headers=self._build_headers(),
            )
            with urllib.request.urlopen(req, timeout=10) as resp:
                return json.loads(resp.read().decode()).get("login")
        except Exception:
            return None

    def _setup_private_rar(self, params):
        """One-shot scaffold of a private RAR: fetch the template from public
        RAR (so it's always up-to-date), write it under `local_path`, init
        git, and — unless `push=False` — create a private GitHub repo and
        push the scaffold to it.

        Args:
          repo_name:  name of the GitHub repo to create. Default: '<login>-private-rar'.
          local_path: where to scaffold on disk. Default: './<repo_name>'.
          author:     "Your Name" replacement in the sample agent. Default: '<login>'.
          push:       create + push to GitHub via `gh repo create --private`. Default: True.
          force:      overwrite local_path if it exists. Default: False.
        """
        login = self._gh_login()
        if not login:
            return (
                "Error: Could not determine your GitHub login. Run `gh auth login` "
                "or set GITHUB_TOKEN to a token with `read:user` scope, then retry."
            )

        repo_name = params.get("repo_name") or f"{login}-private-rar"
        local_path = params.get("local_path") or f"./{repo_name}"
        author = params.get("author") or login
        push = params.get("push", True)
        if isinstance(push, str):
            push = push.lower() not in ("false", "0", "no")
        force = bool(params.get("force", False))

        # Substitution map applied to files with substitute=True.
        # Order matters where strings overlap — see comment below.
        replacements = [
            # Combined form must run before split substitutions so we don't
            # double-replace (e.g., 'yourname/yourname-private-rar').
            ("yourname/yourname-private-rar", f"{login}/{repo_name}"),
            ("yourname-private-rar", repo_name),
            ("@yourname", f"@{login}"),
            ('"yourname"', f'"{login}"'),
            ("Your Name", author),
        ]

        local = os.path.abspath(local_path)
        if os.path.exists(local):
            if not force:
                return (
                    f"Error: {local} already exists. Pass force=True to overwrite, "
                    f"or pick a different local_path."
                )
            # Light cleanup — only remove if it's our own scaffold (has rar.config.json)
            if not os.path.exists(os.path.join(local, "rar.config.json")):
                return (
                    f"Error: {local} exists but doesn't look like a private RAR "
                    f"(no rar.config.json). Refusing to overwrite. Choose another path."
                )

        os.makedirs(local, exist_ok=True)
        written = []
        errors = []

        # Template is always fetched from the canonical remote so every
        # user gets the same content regardless of cwd. (An earlier
        # version checked for a local private-rar-template/ directory
        # first — that created surprising behavior where running the
        # agent from inside the public RAR repo gave different results
        # than running it from anywhere else.)
        for entry in self.PRIVATE_RAR_TEMPLATE_FILES:
            src_url = f"{self.RAW_BASE}/private-rar-template/{entry['src']}"
            try:
                content = self._fetch_text(src_url)
            except Exception as e:
                errors.append(f"fetch {entry['src']}: {e}")
                continue
            if entry["substitute"]:
                for old, new in replacements:
                    content = content.replace(old, new)
            dst_rel = entry["dst"].format(login=login)
            dst_abs = os.path.join(local, dst_rel)
            os.makedirs(os.path.dirname(dst_abs), exist_ok=True)
            with open(dst_abs, "w") as f:
                f.write(content)
            written.append(dst_rel)

        # Add a marker .gitkeep so the namespace dir is non-empty even
        # without the sample agent (some users delete it immediately).
        ns_dir = os.path.join(local, f"agents/@{login}")
        os.makedirs(ns_dir, exist_ok=True)
        keep_path = os.path.join(ns_dir, ".gitkeep")
        if not os.path.exists(keep_path):
            with open(keep_path, "w") as f:
                f.write("")
            written.append(f"agents/@{login}/.gitkeep")

        if errors:
            return (
                f"Setup partial — fetched {len(written)} files, "
                f"{len(errors)} failures:\n  " + "\n  ".join(errors) +
                f"\n\nNothing was pushed. Resolve the fetch errors and retry."
            )

        if not push:
            return (
                f"Scaffolded {len(written)} files under {local}\n\n"
                f"Next steps (manual):\n"
                f"  cd {local}\n"
                f"  git init && git add . && git commit -m 'Initial scaffold'\n"
                f"  gh repo create {login}/{repo_name} --private --source=. --push\n\n"
                f"Or re-run setup_private_rar with push=True to do this automatically."
            )

        # Init git, commit, and push via gh CLI. gh is the right tool here:
        # it handles repo creation + remote wiring + initial push atomically,
        # and uses the same auth chain (`gh auth`) the rest of this agent
        # already relies on.
        try:
            subprocess.run(["gh", "--version"], capture_output=True, timeout=5, check=True)
        except (FileNotFoundError, subprocess.CalledProcessError, subprocess.TimeoutExpired):
            return (
                f"Scaffolded {len(written)} files under {local}, but `gh` CLI is "
                f"not available — cannot push automatically.\n\n"
                f"Install gh (https://cli.github.com) then run:\n"
                f"  cd {local}\n"
                f"  git init && git add . && git commit -m 'Initial scaffold'\n"
                f"  gh repo create {login}/{repo_name} --private --source=. --push"
            )

        def _run(cmd, **kw):
            return subprocess.run(cmd, capture_output=True, text=True, timeout=60, cwd=local, **kw)

        steps = [
            ["git", "init", "-q"],
            ["git", "add", "."],
            ["git", "-c", "commit.gpgsign=false", "commit", "-q",
             "-m", "Initial scaffold — created by @kody-w/rar_remote_agent setup_private_rar"],
            ["gh", "repo", "create", f"{login}/{repo_name}",
             "--private", "--source=.", "--push", "--remote=origin"],
        ]
        for step in steps:
            r = _run(step)
            if r.returncode != 0:
                tail = (r.stderr or r.stdout).strip().splitlines()[-1:]
                return (
                    f"Setup failed at: {' '.join(step)}\n"
                    f"  {tail[0] if tail else '(no output)'}\n\n"
                    f"Local files are at {local} — re-run the failing command "
                    f"manually, or delete the directory and retry with force=True."
                )

        repo_url = f"https://github.com/{login}/{repo_name}"
        return (
            f"Private RAR ready.\n\n"
            f"  Local:  {local}\n"
            f"  Remote: {repo_url}  (private)\n"
            f"  Files:  {len(written)} scaffolded\n\n"
            f"To publish your first gated agent:\n"
            f"  1. Drop your agent.py into {local}/agents/@{login}/\n"
            f"  2. git add . && git commit -m 'add my agent' && git push\n"
            f"  3. action='publish_private', agent_url='{repo_url}/blob/main/agents/@{login}/<your_agent>.py'\n"
        )

    def _vote(self, params):
        """Upvote an agent via GitHub Issue. RAR tracks upvotes only (2026-08-18):
        if something did not work, write a review — a sentence helps the author more
        than a thumb."""
        name = params.get("agent_name", "")
        direction = params.get("direction", "up")

        if not name:
            return "Error: 'agent_name' is required."
        if direction != "up":
            return ("Error: RAR tracks upvotes only. If the agent did not work for you, "
                    "use action='review' with a rating and a sentence — that reaches the author.")

        result = self._create_issue(
            f"vote: {name}",
            {"action": "vote", "payload": {"agent": name, "direction": direction}},
        )

        if result.startswith("Error"):
            return result
        return (
            f"Vote ({direction}) recorded for {name}.\n"
            f"Issue: {result}\n"
            f"The RAPP pipeline will process this shortly."
        )

    def _write_review(self, params):
        """Submit a review via GitHub Issue."""
        name = params.get("agent_name", "")
        rating = params.get("rating")
        text = params.get("text", "")

        if not name:
            return "Error: 'agent_name' is required."
        if not isinstance(rating, (int, float)) or not (1 <= rating <= 5):
            return "Error: 'rating' must be 1-5."
        if not text.strip():
            return "Error: 'text' is required."

        result = self._create_issue(
            f"review: {name}",
            {"action": "review", "payload": {
                "agent": name,
                "rating": int(rating),
                "text": text.strip(),
            }},
        )

        if result.startswith("Error"):
            return result
        return f"Review submitted for {name} ({'*' * int(rating)}).\nIssue: {result}"

    def _submit(self, params):
        """Submit a new community agent via GitHub Issue."""
        code = params.get("code", "")
        if not code.strip():
            return "Error: 'code' is required."

        result = self._create_issue(
            "submit_agent",
            {"action": "submit_agent", "payload": {"code": code}},
        )

        if result.startswith("Error"):
            return result
        return (
            f"Agent submitted for review.\n"
            f"Issue: {result}\n\n"
            f"The RAPP pipeline will:\n"
            f"1. Validate the __manifest__\n"
            f"2. Run contract tests\n"
            f"3. Publish to the registry if valid\n\n"
            f"Submissions can use COMMUNITY or EXPERIMENTAL tier."
        )

    def _submit_upstream(self, params):
        """Submit an agent to the upstream RAPP registry (federation)."""
        if not self._upstream:
            return "Error: No upstream configured. This is the main registry."

        code = params.get("code", "")
        agent_name = params.get("agent_name", "")

        # If agent_name given, read code from local file
        if agent_name and not code:
            agents = self._agents()
            agent = next((a for a in agents if a["name"] == agent_name), None)
            if not agent:
                return f"Agent '{agent_name}' not found locally."
            try:
                raw_url = f"{self.RAW_BASE}/{agent['_file']}"
                code = self._fetch_text(raw_url)
            except Exception as e:
                return f"Error fetching agent source: {e}"

        if not code or not code.strip():
            return "Error: 'code' or 'agent_name' is required."

        # Create issue on UPSTREAM repo
        token = self._get_token()
        if not token:
            return "Error: No GitHub token available for upstream submission."

        upstream_api = f"https://api.github.com/repos/{self._upstream}"
        body_data = {"action": "submit_agent", "payload": {"code": code}}
        body_json = json.dumps(body_data, indent=2)
        issue_body = f"```json\n{body_json}\n```"

        payload = json.dumps({
            "title": "[RAR] submit_agent",
            "body": issue_body,
            "labels": ["rar-action", "agent-submission", "federated"],
        }).encode()

        req = urllib.request.Request(
            f"{upstream_api}/issues",
            data=payload,
            headers=self._build_headers(content_type="application/json"),
            method="POST",
        )

        try:
            with urllib.request.urlopen(req, timeout=15) as resp:
                result = json.loads(resp.read().decode())
                url = result.get("html_url", "Issue created")
                return (
                    f"Submitted to upstream ({self._upstream}).\n"
                    f"Issue: {url}\n\n"
                    f"The upstream RAPP pipeline will validate and publish."
                )
        except urllib.error.HTTPError as e:
            body = e.read().decode()[:200] if e.fp else str(e)
            return f"Error submitting to upstream: {e.code} — {body}"
        except Exception as e:
            return f"Error: {e}"

    def _federation_status(self, params):
        """Show federation configuration."""
        out = f"RAPP Federation Status\n{'=' * 40}\n\n"
        out += f"Repo:     {self.REPO}\n"
        out += f"Instance: {self._is_instance}\n"
        if self._upstream:
            out += f"Upstream: {self._upstream}\n"
        else:
            out += f"Upstream: (none — this is the main store)\n"
        out += f"\nActions available:\n"
        if self._is_instance:
            out += f"  submit_upstream — submit local agent to {self._upstream}\n"
        out += f"  discover, search, install, vote, review, submit\n"
        return out
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/5S76ZakyLUl/Cqx6k9JTanAmRzUt+9qZgccZx6c1rdqMc8zOIOW3v0jIjIrU6rU7b7xJ93B7JjZsX323icy8+8/Bcucd+NPf/3JoDTtjenG5M1KguanX36Kkykai34uuvZ8beXJWxvMxSt5i+oiaee3tBvf5vPpx0Qqe39kJFkxzeP+6xtbTFH3SsZf3qYkGKP8l7eineagrn95e3Vz8ta1v7yNyatI1l/egjZ+m5awKea3qWizOvlLWtTJW/Ae8td+f3v/Nr2lY9d8rNf1Sfu5aBJ10z7NSfPrG1XXb0H0vtfpLTjP8H6sc3oRBXMSv72K4GNqOAbv20ian6c3oZhvS3hub5rOWb+eew/i30Os3Vi9FU2TxMUZoN7/59s6Fue2v77/0/shvp3gc/d/fovG5Bz+NbQ4Tcu58X7sonORcxvh/i1hfdEnddEmv56ZTrag6c8z/vTX//P//fJTcX7+6a9//ymqg2n6uBjDSJpzvY8cn8ProM3O5/1+3lx7fu+T8byL5nwUJ+nbl29/mpI6/eXtf/yPag3GbPrz21/+8+28mr/+rX378vN5lrf/9fY54tcsmf/0t58+n/7tp1/e/vbT337689/abxPy86LqZJzOKX//9vT9528/xV/u+28//fXtfeVff/v65Jd/HfoJiG8DvwDkX4ed2/mtaNPu28CvT/4wtD6vLhnDLhjjb6O/e/iHCZ/3Nn23h7xbf/vy9A+jvyD32+ivUP7Xge+g+DbqAyI/XvnboA9YfVn5j5n6gNV3u/z4/m+G/bb05/2epfuv439/8YeJaXJmKHi/79/OA83Ldwn5w6sfnGQ40T3/FkTv6P4285+f/2Fav4R1MeW/9WPxCr5P17+8+AFs5qX/+va3MRi/R9C/vPpu8j9+gOATwF+x/IH6T8z/+du4In1ru/nroL/+81bGc7WxfUv/9pPdVm23tl8r6ee/f374x8+/vjlBXcR/ffv7z7+8/fxr2RXtn35fsUr26U9//vM/zvr6bmsna/54nS/z/vSljr+NSbYo6ec37uOP9/WD6S35lxh1l2XJ+Gsyjt34p3PH/8wlbx/Pz10m//go9R+fkvtu0E//+OWjHMblkwg/6entM+YXEfjbAkMX9O2/Jxjvqfi/aMYPBeNDJL6Iw3vcM9A7kU8fC9Xvi49flviYFXVNs7TFvL+9ozr55PEJ/FL5f36LizGJ5nr/W/sR8ZPIf31zP8j/FJ7Pkvh/4/+/tV8EYM6D+UOUfqwEp1R1zUfcb6Lwng5+qev9fcf9+TI8BXEt5vzbtN+17G1cTqFrPq/+L2/2lEx/ELt3TSmiM1+CaN1s+jdLlbnH26kR81u8jKfofgjmn7+LMM3deCb3tyZozz/Gj8uruyiovyU0CqL8nPo56V2A02SO8nPuMiUfO/hnEZ676hTu9zh5keVnyPE9V3VxZm76jPHozpvvg4/n73Pf3rnkvJH4K6a+nfmzKs6DfQhiESXtlPz01/ZM2S8/tUGT/Eg33yM3yXzW4Lu8npdx3udcJB/fPiv3/dM/2x7qs7Tn7quu/vr281dl+/nbtrr1PHLw7kE+8fin7iNAUP/17f3wWTfuv7yda43vZuZ9B38+43yi/PcoadF+AOPkh9N+xG9/MjjdFg3OfDsJddzfZ3xVwN/nfCz3FidzUNTTdzM+nv/2noj3ad9J4e8z567/utlzzY8yOEd+KYTfR73r4heU//vwX6r090nxyYl19+6mPnb3b6bx72yw98n/+nmal/Dnt/PVeF7Ge1FNXf36CuJ9/t77feH4c0zfncc+LdI7Oor27bffpm4Zo+S33070veN5P79+NWJnWcbvOAzq9zO+n/X3vS79hx0N2v9is//z7Z3j5jGIqunLhOk0sPXHlXwm5/d4nzbx8+EPg/3yDvtzgycckm3+gMEHeXxL+Sextef8D0mM/rCzqIuTbxN/l/dvQPrU7vNUXyr2M8CJ4fcUfh3+fqgzyB+E/p/v/tvrc9k2LbKPI3+v8N+wOFWfd/Qp5CfWzxWzMTiXPi/j7XP0+7PgLfsghPd7/zcJ/1Y+J5f8FgXTx4H/xSL8vvI58cuBvxOGt7N1+PVjif6U3/mD4+ZPWHxF0e8dxr9uYhnr7/cQj/tvJ8l+1uy/WI1v6YqCNO3q+A14y4r5L8WpMufHL4oQ/L7mF0h+APiDC7vpY2+fKfkjfbwP/AKcj8v87VSDUxk/27ZfzmRP57czUHRm6L2VaJezEfg/v/vx89EnzZwfvrLHO2N+Y4Tz25cC/+mXr1b3/PSO8t9fvUf5SOvvH35H3fnkDxD6mPc9Rt7J95/v7mNf/5LKn87m550RTto9Y59JeXcb31DxR3J+V8i3//073sCpXrK396G/nq7oo6X669vP/7vq4v0vK3gucHrTdz347SPmadKEU/7mvPjCL19T9nbeymfO3qloqefpPbH/ZmMnUn6wrzPCH8D613fcnwp++olT08H/OEkyGf8T/I/3C/5PMKy78P1zej55v+H/fLON+4mD8e20Bh8ye/LG+utngLMmxrMa53f0nrHeh/75/47yH5/iS/v/wyP8Eex//Ujve1F+sO57uU8fif5c5XQap18o0vPmf31jkzQ4s3dewX+cNrRo//PnH+7gqz7+YA8fUvkuT1/HvP0p+fWdgaJuTN6d9Ve/9P45T4J6zqNTEH7+848XOmnzBwL/wY2f4vHBrB9V+Tspf/qCH8b79Io/dA3Ou6b8/v7XN/UUi7efl/53svg3gvJ9BS/9D+vhCxf9P4Pui49/v6mvNPmFed/tZLfMXwjzEzrtW/HuWb87b9h1J1m070t/sMx/AyrvxfSph9+Y6721emfn+uSOeD97mNNKTt9hJT01+t8s/y3If2MPnwL4eRXvADrl53eiPuul+x6mv34W4wfZ/Buwnvnql/m3M94f98D+0yLB2Xp8YdPfef27xX4FPx+BP1rlndT/G2c8U3o2ZKdAfIrN9E9O6Xu9ef81WJa/MXfxQynfl0m+39R7lB/n/sOB/nFL5idNfnWsn5XzxdX+F5Xz6YB+EG4Oxi/26O3yF+wz3leD9Yd45/UlZ2fyEfDrtf13iaxLP5L1fZLOy/vM4w8Y7C9fQvzlPcQPj/Zu6v64CePTD76//L8c6rtIZ7fwX3HisAT1eyP7Pu573vi9xX0X8WQs0iJ51/guTc8GMKg/ft149jJnw9ie4Pwhx3z1XH9cXv3iS95+XvP953860A89YdFG9RJ/E4sPdnkLT0X+F6s4JcmPZPYfn07ivQd8P9uXLu3bnruwPGvuo2bqYP78LejffzqbvCAO5uBLm1d+pekTeONfTpFfZvDyK/TuUk5P8FGH57t/5xO+DJvyAMbwc1yEXlEkIPAkIa8xTkTINTkb4fgaEJdLQhIoBgcxSqYQCYdBcEkSArlgUBoiAYTgSRAh787ns1V5v6nifekwgtILTl6I9AwawjCCQ0QCpQiJX9MATxA4iQkIgsJvU6uzV/xyns9NvmeqP+1KMr7eU/X3n74c6+8/hTh6jryhk0h9/jAgcCGvnhhumNelB8Zf8Xyg4pLKJHMKqQ7mY8X004dQj3p1iwl70+XbKjJPTsppPwuqhdqWq61NHIBbiKYZSKzF0KpSs+pwDeLNRsHqaTqOpNYuEYaLIIi/QNQCOSK6XUngruR1vOEePvRrk/tZNV1K6rUJSCFfi5nexbuI8FfLZNsVV42bEB/CszCTNiSRtH5wS+/uGR2mO9iaaREw92Vq7IVv+UTXkm4RrzdAhDrluN27kRf3AReh8oQwBvdxDm3FLC5sfVGJI3MNo3oVmUDB64uPkcbuNZb37npL8JO3invhOqnSkcK1AvFQ4i8AyI9EK1vl9f58FhKpIa3BtIoL3emETXsisK5qcdOO8DqCMxnE24NZ2md/8LldHFzjm4jyxMrKAks/xCxNb7aoCvGaoDJ1ntJHcmUDwIzGgWAldWqh5G7oZMsrlyaKca8lpEJ+oc19eBTMyCT5It9G9ThLZ1pLJS8DSWPjPDUsd02Mdbja1bUMOnjOKkIQGvMg9Ecbt9uKqGkCuiBmYPmkTUeZOKGgg13tPXbJK0LAOwDC4TS4QDau2HrXg6rTaKJEe1Gf0daDd8XphN4pbnnEgyLWytKTv8uT0sXNYWsbl66Me0/udrrTMWWVKzgj0pBk1qBNFKVarMRD0w5TWVZSSkZ63szF2EsqY1F/snVmrh06TfdEpAyk8/vgYmLKbJf3O6Zx4y138xtaBgCmVvHt5gHi+fipxo+DMvXcNiH7vt9wnYBD4Sjbl58zJ1VWN1AFyUnKGupG1lQE4bhEkeuFiEEQcADFuAiSf6iBlJYzrVG0hS0iz0ZEOQBmNx2vtYdjB6q2vbkWL2aRVaW/2bvuxxqMo9kzi1deCvs7yhcnEmjrviO1ib8W20dURljQaNuEjBHRfcX4g/EJ/DznDOEmQZGm+JSxOacmJEso92bxKtHm9rFgMPO4ImZasZ1YoqoNZPeAxthuol+qsVw8A5Urtibygn7/tUaHS8+tzAz9IXYlcQIN8tf6SWfejDnNRs07vKlPxS7cyDwk8ZJLF/TlI1T4vD/vgFqZgVLNT+HlmA5Zv2i/VjripkJ3iODu+1oQj6zXFP76qGj2dQHjW88eJPk4NpIkUnbGpZiiFP8OKtUrEnuLnZxMvivRXDqis14AJmkV/DF6LlLLdP/ozPSi6kyjdO2dc1ZUzAhUq2TuCdXCRF9KlEI8naH0gzWxJrtzt1vc1xOT8LpVhPrz9urKLgBWmQIvF8aMNqnYB75ceBE7aIWrJfUeHRtbNdzOgCt+e/JgdDXvO0MNz73EGIJjkNa8rt4182OwhB9YeQPg1soda6Y2SlZp/7XkIfACOsB6lsL92j3lsnvhS32JSk2qbLt7MmN1z+PL1qXC9Unpr4y1x5HplfsZni0kAzQDSRJH2pivwytK3fImxSoVEc4WWT4T4WXNPrhXdN2RKs746qUQrA0dRTCQ4B2XB8ojAOYsIjOWOFjZ7hkG2dDS+T5pmgPKx7uR5tv9JGjL5UmFSYleJbOIud70M2f7wMa6kueAtoD3QfFnenFNez0O5mmtqtH1Le4FvKigoC5gSLHEG4pCZa4aUKtEIOEqAadd2cnfLVXohyl+LS4xBrdNJnH/zoB8DGZOmzQqqD5fK/+ysUsNx0/X0zXc55POaqWGwIEuRFX8wNg7B+jyrs6gkPjXWpPsLaSMxD9smkxTlc1Q4QHHaWn0yZbYITCgpMStEVtO11VuEy7E+Anlt9Cl9gfRPqOrYlRo3ytVtAAIlJSJKFX+ZUsl53ayKkcr9b0YCvseTYzOG9S6XahM5+cHcSFcMzjEWmctWTTSe2/tKIOxPbwNSbrmqGqhUdsvgMpeVzIPgvSkHFzS0GthmI06qFEeTgh1Af3Lg5kzF/GFCS8ymOCQisJHz7+E+TGVc0SDTOSModrtNFntSH/1HXle/MZ79rQ068ad0yK3RPUqv7gK4Dt8TWWj2KqGr1aJaMgB7TnmzUyNTTnbM3Ub9QDXM1Ha1bHmlNe1CKJCxbEtLTB/KjWuoeQGL26MOyWOaFt3GHth6TDDAJ11r06q+oazmIztJGFqiNURRHllJuem6lw1PaMXS5gi1rlRiYc3S9+pLiz8a2AaaRQ7xYzd2bvxkOZ2hyQ1JzM2bbPCm1wrYCt26epbmeidRfiUgNBeB9km2l0E2XBRnS1lqKr3zQHpuoBPT8DGErFiqUaeKb6eUpLesttKRyieAYs3r09ArKPsPjRgXkD16oFORCbkBcUcZpeAG7LB0Y2XLCmgGMdPTdke74pcmbmnZA25gRefYJXM2BMzqm8dQel5Q6e59QgH9aqXR5g6nTh4e0WYiH5ji4trrI4SMrSt+4FePukXFZJsyozyzjmC2R12TYfUfaCVrLW1Vd9OStvrYqNYe5YgXaN9uVcTTJ+r513OQwLLKc9xdq8OXcWPqp5PV//m+gZJ+4tHF7lNo2LrZxTTm9wonQi9oMQtRMnkhuER2xJ4WmiaLlyPYQBUT77f8PiWn9QaE+aEX16LvOoHF/ZRlQmmuQkaGhFk4VHaxmu4qq2yKbW5NkTJwT95IknZPSe0HE+a8MR0viPxy8MgChOS63It2QO4Db09P+WVAMoiLhil16lFvHua5feyKmYbi/poDnmu7OgxyiwkR9wLLeMwzs0eJ7XNrNHdR/i4+gQ0+kBPPTWOJHlbTFY9oJCNhu/HrcvESAg2CzGHqzsUCOHwpt1ovtnwHbCj3fVZU4QLFXVmc0aEL7rUuDKLUSZa5HLO77kZrcjlMS2vLG0fKMIxihAjHjqHXTMO5BqSq665dlHZS/oYubonJ4WHWuFxU415pTPDUDXvCnRljTzvHLwc+x2nZDq+4MyWJdydrNCgU7PIk6tIH0EAdE2RAiT6NEvkzg2vcINmWgQbxs3ufCLdaXyWzAou7xUVMLWyO/t8KLNT1P5szrp8qsImI1NI42y4MtqpQ6Y6vkaAwnTfPIINTUFw1gwiESSK4rYXOTFC19umNUoCjd1HV81ohuGFmO2STdTmlZK2WxZhWOzXIuEHfTVfqJDyuJqG9Y0PCkLp/LyZoeFsFs7qVJwsk0aSELtQv2OCknniHBPDvjh1QCo6xD40W4CYtAcfYa+rqZMEm+Aa0hGjHHarVw5nEbHFZWMYL5mSst08NU+S0vo4EJym51WFE7gc00+P9qJ5lLqvpzFwDAu2svPJ+ggaRbLLywX1puxkqpB+VWiulZOfr4SVJlnYdVt0Y1Du1HNinu+ZZKholVkaTRu5cMcSexJix30oo0DEPpUTE8/Rmu4t9iUjL3WHitCTpVfZOHvQMTeaNdHPTkZmHzw0s/r20vqHSfN7sUON41HP0mfM/TJHHqsOqI3aMg2yFsfPGdOUhQ+HaJsYCyO5s8vphoYKyKnwZ3vxXDdefDqvafIPz+ZRvi11qvbmaeAqZrk9xHUnduiGiDuv71hDPA0eOo5Ei4GnZoYcBrYP4qHbbVy8cHdH3QDYWC71mrObKpitLbdeZ+mpS03httshm5qXC5bAFMxyNy4DzecYPBzCau0ly5D6at6UmyyiSAxxbQNdPJvRqXxkVUZB5+UJtJYdPWzciw7zMdKkTtg2BB8suFaATAJ0m8HN9EzoPUIzTeXOVoXbJmeS0sCkma5C9JZatJs7e7GmKgc3i3QBhZvXxqehmzJvXEC4dUKDMUkRIZY1lwNBdxG4H6CdbPZ9oSeyRhsdBY2Xxp/lITq9YsyhbWyveJO9S+1rjdmIwaAKShA1mg1vgIpySGiFd6cn2x4VrXakdLyn+ABtHr5KrcmjfrGy1vXSaw9oPrKvD4Pqcvi23usgEPk5tp07fl5YY8CjiNGY28O3e2UE4QHO4mD2jWjtytkaEXQbvOS2jyFonHCt0EAannawr+CaXn1Sp2eTzVUxZm5JMTvr6sGLDo5h2ABe0T3nWvCYa+2Ll4eCptH4kmUpPoFXjlqSjn1g2dsFevH8E4QiLpqujCKCa6BAtgTQ2qPmIHSUGb1nIKnGLP12pGnIV0u92LqiKdaRdg5qbeZdYng58ZnNnTrbnG1nBmiGd6F1fXhdYhXW9fRnQWSM8av3ohdTh31RyWYJe3cFL54DQzVBFul1xGM3b88L+yGw25rlIu+Dcj48BkRy8vU2nIUZk9us44BGGCkR1uKckgzZwqYDtBOFyHQBckIpbV5RJI5pYpcKgqdiC4Jkiccc3+wHYiadDwOI4funP5HO5rBCZD0NFSDanTZzZH7pHYEiKB66DN79XT5vZWe/rPe/hDVEBidLO7MNJebCjMBiWqD1jrQCAxTiBCUjaFqg0eQPSOq6KLuNo2nOHj76qYydbGiEhY12df5cfFm/okLM6K/buAnXCASvT3J3Hb0aCorPAjIcNmqwpsfRZWQiugPYgnoC5MGTksbGvLCeYCn3ffc7sQBwFscb7ObwxZqrjzLEOFvCcLGXIBB81OgxCPwLHNqFBVBKaPMzUy2TAsLDdB8bnDVXjN4PjcBcGc8LS2JG8uzvoKA1QifGVykqz+Yb7zx3EGttcUho6iyyATArHa9CJlqEMV4wqQXIAVrs21RcY18oF1CaXF06m2NenXQ6nHh4wLYEjZSXCz3A/B7jqGfpSBvmwEaQKHZHXzBOz3doGlAJtMwKpTVsOYSDW1GVYzt0pR9R10nSawgT8lkYZalmLJuv/qqIfufjrLwdl4NrsZZYVA6AzHAuSV/cpC6Fyk2w7BRGCmq0zGRKGkCd2Oc9Y62u1liOUzuGMTVs11NurQNucCSu5ylD8ZIm4UNKhY/A480bwGkoL0kLDGTKkxkkODlyzgHyFaZ4R9O3EGiBmAntKIPamQTGNgIhqXdkABiqy7pfVHoOXv402F0Hp+qqvOKAEg3EyqNCMXhX3INTFDRae0r+hhRqarWtSYx6RY4a9VjcO1UhPpU1qR4780wVXqnZm2hq0Kw/8obadtVqWcF7ea/QZMYnBdv0GuiBkjc817KgvFFl44ddCXLrVnRKhJVHghKiNpSnoQbPhpXBsZ3S9Wc8hcTriGlqPHth4bJeoCasrVKRL2XGUEcxqj35woXXwaw9SBxOc4/o2xqPL6vIuXF6eagGRK/b6ypXT7Idr5eDvmyi3XiTPqjAtBaH15qnnI4AvHvbnRvH2RzFIbqe6ZPP3oy9iruLLxwOvJQtwbGH8xyQbSMkSxPobq+JZ3AXvSa/ifigr16nd9ka9XD02lEHK31AQAsTH54yIDt4yz+ca83cZO8Goy90ruqpcYQUTvMYpYyeGv2tzAJmfV4hPc9hnqdb6EZ4G72mCBoDZXxS7yUWSs5VRJMD7nro0yC28Z2PhLYa7IDIkfxso0lsAFiDHq5/l/IT1EG5QnK+dhw53l89f18DI1FkC32MdszmoVqTlQlXRsZgq7HGr2dOi9hq324L7dA3n7Hm9bY9MXYWOdRPs5JqQC1yxFt+z8KFG5SBgjsKneAcaepMnF1CkFbAdF9VN5uW3ezZ3h5YRA01c3kxwFwhk/RUeYe/tc8QU3DgwO/3rLjul+Se7h5LbCWWkzxzye+aoF+vL7QfwkvX8Xqq2wmFgEEKX5C5jbRn5Pf+zs7s1njZEr64YHE0w6oEXRhbHJnKB+mFyRTXeQDm3ng89jn1lfxy75t82s1aA15sSdXO3cc3GS5jYTRlUYOmJnEp/pFia/LqE0tV/Fd3vSJ0W2CW7JfP2GLKtSuYGs59Y8s365KnQ3WYCbju2MDheepso3NJp9Z0tkcZIebh6kiR3wHGzfMSemxAWmsl/jiA8AV44+kKhGHKChco+vqFZtu+3rUsozZ890gupLI8S4urqvQ0e1Z1enp8F7EjNHKzWyVAKxdntCyBFYqfKUWOKzep+ejXfgg7rPPAd/uC93AOqc3ZzYPxdsVuk2+s2cvJAnRid1IKsYPFXxcyZzq2vEM6Z6g6I67qI8/9kSyxh1G4a1qSK35fgRhkZuVyw0Vuux4vGEGXYWr2+cQMMeGP1i0bq1hRjiy0F40Ypoa0uZKur2QqE+MRXGleIKc+LfXm7IEi2HJCUbDaQit8+5aFWJpP/alXXqbsFVBSV8LiTl45HgaLENFovBajkqflRJ8hgo8o5S2Me26Ae72WSga2zrEI3lkyvNcMIVg3FlinqJBRxmnMwtBQrzei5MhrbaXHne+SrOd8aULBuQpAxz+PGfYmGPdXIteQaY+r8HnH0GmkXLzQKi5gGTXWdN/Hp1RulqH0pKlz9zFGLmfDAMMqLnk4aUs7viv+pDAEy/FrTVljzuoPcp/JhamKWH6KS9AnI1Df2quk+VmVOEJA1kj58Ef+zOQo41gUYhSpTVwcrLjIw4jIZh7ehyh0nekKu7rIi1+Q7BaF4QNV5kwY/BSGLTi5nzgLAnb1EdhiMZx4aEMxZ9qQV8vIjpiNBzsCuChVtip5sCzJGncfO0gMPGVoc5vLKjQrWSw7erXKkZyvT0xL0dt96tRYFYuw6LwKL6hMo2Wh4u2uvDRqd+WNV7pQDvbatmo0c4P1tZHMa5w//UTG+HzOJM0jCNaXOYUYXWaz9oKbLscqPcnugYLpD/mu08YzavQ5d4MgQJxtH+iVumOGfb8Rj7v+ANVD4QWmcLfXxIH8LnTAUiWhiuZmajzifj2oAUj0ch5EhYwTlY3sgtPoIw38B8k7YOYvKU9XAHM6yLkLbdcmVza4X5/NUizwtcW0+HIPkYBOERXJtdod3UJYkdB/AOvswIOq7pfWH+tjOnv1RiPx2Xjl19EAmpC6eFfolVJAluieSts4axw4VwcdpPF4t9gGqx1Kf+pICWsZanfXMr2t1AaQcXrEKgqpB0YjTXMFreqx1hCnao9HJ1LgpW8tbSNeWNcUFopsYSq0rk2EG2bIl1pK/Wh6MvmtX3xGDwrfxe2G8zocQY5gzcWbHzmhNftRKraXZ/zKX7vWWjzstbcp4jyBjubcxnD/8nykogL1BP58PU+22HaTugFYdT1ytvOU+Xobj0otCo9orpX0YMcrH6vDiA1s2E/8wkzL3gW+cHUOX3DmqxzFy6K+1NelVOFrUzn9TRGu91C08bTbbP/pOZxHbOIF1TRw0wg3lbY77qvBg8BNgwKSnXBzCHrI9gmIWvVrVqNUfSv79BWgjx4ffKxo4qkq9XkSK1E8m/BW38QK2B3k8EGuC53uVdEt1w/G5RisebwvYvpEAAQlHGmOaT9z9/ReO8HQX3EPHcK6SqVElHhHwECaFTBnKMbTSwncSTF1CjEQSQ+4UVX3s20BmeSaKzJExEYqxQsFajLQxEefM8+X/7gPsnYbzm6MpmEQb7bIy0x97Xej19otsnnytetIM2fDSvQpPdvrvhcq0kUhhZw9pJ2NlJqoa6uWGaAehE2ezc0O8zCVQcwY5Hf1ilAq8dwtZuXYa+yxF5FZtqHurUffgY9hy/ZxGa1CdHygQUus7xAKXpJ9OS7lOAeSf2nv98e0y5l+6W99eraLa/qkUfCJ5KVrOfn1kewlNHqX+enaI1gWWinO0qHJShc7VNeI9m4eTGbLYfFM/JqJ6VFPU0NUDBF7IjFTC0TbnpvrTlcoRkcYRVELzpQoauiTgPgtsEXYxQxc70xEbAmoSxEfVdvl2jYs7oVMzGlMZs6KcFfUg1OqRzvp/FQBAX69tv2DRZUXS4foACgrNirbRfTakb+QEQKFGK/n0stIxOzh+MpgM6NqC3a+VcTkBfHiHV1rXK+aFRAhcXfG4Q5Mcl69znQIXV0R7DNMjRHtbrSRcvcaEIM7enFsQLn2V3f0VO6amm6qVojzPAXLkd0ODuo+7v0C2y76DDOzxfgonAqEJ2ON0ZI4fDFfDYAIQLu0DgjRJEeHV39Lg1FFvEry5KHFZn8Wt7YaR6vDEDLW1/aieq5wI9DJx1SokBKmOu0284zC7IRNDR+mPvWgiR/m1YrdOHggR36xR/4GyH7WmE/xBIOeBVq8XVIxUQfeXSfiGu53TLvOqluDnCGMUsF5z7Pv9pXLtdzAJdEDS31BS7LQTDXIzwryXXFouYJ3FzQX4mfVrsuwkT2pgIvuG42F+IYqVlA9+6fAI8vmLDfVwivZE9J0ilCo9yBryz19JEoEC4fnBOTelQtXj7t7F3jjLUJ/HJN2emzCqGgZRSzDD05/Ot0hpgMevqEFDKNCPNBMZ8PfWeuVqk5Ox3jfNRbJKBOQdvFaDKgSiC9Y9OTrOpk7obkqQAEkNsr1QjijN3Wye3sDTveGDk4XXC3eJmI1xLzJSWDfdk6s3hdEKJ+KjdKq7RhNGLqNAne+y4QTWSRHAWok0RRPAmmMzAkcPIgF8rjnZGmEg+hPTMTOKCKhwEO80BM5JP2Tk58YR1KuhTk0RfC3Abtzi4LJXq9rp79XshdqPkPSY2HgnumOphE5H8jQWSasjKBmC0IvYSkMGOhAiNxeeIBFcBhHFIXeoX4gCHu9whQo8MADXgBe5G7k2TF5PBgQOfFoCzgBMHQzzs5VWG4FVKgDOtqcMjO7GnJ5hotbpZmjfLP8XNdqdOavLqRthe7Fmrz6YDLfL8OK0ltJzRPxWI5a84ggvy2WYzNGUR4GD8veIwypR2N1oIVfRzhA1TxFIKe9W1QYqzUgPVq0B4GcMOmJotK+VLE6F14v2mO0kVABwoBJ2rZgwUjFlEhZ3H6lKIqkuhlw3C2+De3Lr2fXF2ZpHAKXHUFhX/PLUGR7snpeBvKSDz0fSXLVr4SuKKt0A8dXDJf0cXGf2dVC845RZuJOSBVETdghXDpWni2yuknFC5ZX2VqIWi74zoCfOOZH7EIFo1TTY3NTlIm/1zqp9e2wJQxZN5wgB5aIWOXMpi19Ylry42bKx8S6XYRuVmHMqDa/ec4eBpkR7j2vUgGSqtjRCixqyinXqoPs5akYPfMg7t068rj9pJPiAQ8AMA37aafJkFIkPszcrscdHF7do72nMhtSrHDgRyz7NTKTztkwa6Oxg1o2csI8lAFbgVCBm+RyXG+z+MwK82lccFwK2yvyoFQePn0i72QjAV7YVSMBGSiFBTBv1I1MtD1UwC2PhZDqiwOOcZzqV57UaERJxg3xhdfFz8hmZ2SF9wf+NeN170BmbC3wcBFNsNxZgrTw5OpjCA7cg+2qkhEBIZbLBqv9XGdE3y1RRlzHVehXVvYbgPUwRLFpzuLVA2Tp5XqwajWscgeEGzV0vnO75Cx8RPvgi4e3V8cRoLQUJLHLNeBVadZVCVXt1fljfjxgMy1InuWSGK3QbL9aIlSJd5MDSzE34O4oMcO9PW7M/WJOz3h8PgtKaXTFTyEYOi0cTRMdZSGpdyyMmKQ09URZ+UJ2F666LjO69nO/lUQqlb5uRCvGbZmxty/ZhbjtQWHQErmMKRvWJkvF4A+Km/t2P1cHEbppPljXk+tmLhlhT+F1864eACd5jwZqYfkpLIiIxXPVBD1HMxfTk7d4P8E2gZ4AbclINZfryIHeWbHw0ww3SX6qleos+hXThudgVf1xtyFku4XXcKtiSF4rWEVsLVAsxLM8fLHq1+il4ni6jKbfydVArhE8wvmQvSgkgQbXBvdWxHcWKExwXNVeR1z6dUNQVympW2TaVhCjnB7pdzRw9+5kKYupGwrdQOxQdQVPqwS7K6N+92pO0sZhsYESZ7guO6riCr7/9RqpjR0h2ahqbWeDd0UH99nc2ReYZiqxguD11rEnAEuYVKnHZexQ1dBvPXDXrgiK8wsJpMWiltAVSGgMrSlEe1YkdXh3dXYqOrhMD0Ukiz46LG+DQLlk+rrRbCb0l0RZ8VHYUTsCZw2NfNxj/NoeZcTju0kPwWERmWwl+/Oy3Bhku3wKSUlqRgingnaStbqt47WIaPB+lPoUtPsjrGdoBCOVNsPnxqYjqMBwpdAOhA+FLuPpNEuyMgcYeCMCeTWupsyUrgKIY/CUQz6z7EIflJwJzkUn6N5dZuiECSZ6xjpbHVO8nLFJsFALsWZrTKP3B2azXtzJ9cPpkqz9hbacW7NSFsuH6GMiPFiD+2C0GB/X+YLm/CaiC0vVJj4pMnAgo0YnDqQ+dlMPAfCYtgCwID/Pd4NPjJfqtitNaunKWpipj7eGvMiDawK8QAdno/mkD+q2mFgIsjDjHrgGNTWZZvLTKHEnnvaXK/g7ouT6lXUXQTtT18TNFvgGiR6nO6LCO0aQfvOKdnRP5vU5t/J1W+g7dQGoYDZPbbFhyiKUKAFtvuKNDuhRX1GBm4bgcPDQM7IfbFDiJXDlzb4WgddhTUoxGYf9GGF1BMjNMB4S9nLK9ZqBt4btPfPQHSuj3W7X93CnhCFgsEUHrENsIrnVnSk7ULHpdKzI0FaNVP61dEinXR4XCSps6wXQschfoqgf/SSYdbiXFicdX+iEzWZ5B+UbWs4qB3HLy2xgS3U7tlxTHuYS4fmszDZ6jiTvWtyASwumMNScJDIKZjf5NRx5TLBNcddeSYlcwuqFXF7gXIPIIriYN9wX9ekNKzTgcDq4IOjfq7EaLZcLYkQx+U42UmRaMb7ujSgOI7GvmNN2pncj43H3gqstKT7ay5w8hFIwPJMXHP9m8rHYob1cLEfCybVacNAY6IiND9CKxELcugr3qGJR9J6omTNK2VXJE6xvLrM09EINeD1cs/bGLE64Tq4C+cM+3rZ6wtzn6WlgOIYk+QY2IyJfB2Q/THPXy05zZq4asGBGOIzPaw/GNXO+WOYp7hqlH0Nv5tlpRuUdeT7pe0tlvFmlYC3aGa8oAgWqZ9fKUDS56bf74AYY/bJPB//YLk8imte+TLAgEoPlodjULm9kc1kcDpYsjOIrC7xP8l2e5lBEN81v9yPRrVpNhYC7S/4CNarJnNgwGdbMwgZIDVpcRRUFUi42BUw3djq8MyIcWF6jz3rU8J2X3j1xMxXy2TrEA3RamH+9Llf6ruEUsWE3BA/G2yop4/EiO/jWUsl+iBdMwrLZuKe7kQl1/xIRCC2OPcYK0HmiInUgLBIlFVAxTyq6llDOiBo4g9SwHRWJPICEIdRnkQgbqlR2bgNi/GLm9Jpgl9MpgidfYnsfTznG9qm/WkSj90/SVDVAS6k4KqqXzju0IMnimnYV3Du1lUXu42wr2hWD1x6qc5PDNcYOkMLpplvAuqySawkhc+ixqegslmQ18ZZ3qtkLFgUUY92r5e3YPsddtTsYLlbBTTLAm+kzebxn9j0mLZt86MIgE4tRWAGPEVPg53Ap5a17V83hgB9xi6+Fzl0uezPw+2mbKDFgdJ9Vd8QtH3RrRHVzHnyWnzQkca668cV2bNIu+QN+aBrw2tKzUWgTc68eIdOnDi9tj4fSTbHoysUhp8d69GcjHPKvh6X016K8hrTx8lf+kRO+qOouY6VkQMAYwpYHT+DdI3vFgF2GqJ/kW48Fjy247ZGVl6mPS0NiH5YPsEBlWVat1dfrtA+KgNWX16m43EWrxBJkbSlto7rd/YB3HoTK39riAB7XIGvsrix8m7VRgJD6AtAnvy0uAvAwAcHcpSccYnpS3Gpvok2GW9CjrJ+tcgnKraO7KnjRRuU+Al1a8MuC+Zg8I8bV1+67lPZwwY11bA91wqE3rQFOuEzWGpC3qbXFbRZ8dktia+Bn+WFudzemMu54dvfV4rDDYz25YG2VxvXnpcLOZWxye/oLKFQTHtS3NVvpcdPQPgPxqAFfN4boOpZySFVK3RfkgqEo80jS2Lgr0hDCEhIk7coatuxUqqfBZjc592TJFZnyuJOJT8/67Bh1/yz46dVaKNtpRTHLUyzQfoC47F2kKtUwnrPU25LZ5VeFNoZncCvVoipWutUxwthf88bW+2QgrYwmjNFHtR8bEGr7Qx1f8vT2GPncvIrcudOq7jFJt0ipqMzAx2J+4NhtuNpWCRlXrM0HZaIIqFvFgzUqOetuRj4weF5I7FXdYT7FpomZ1wdGFK4oPGKbFQ2e9ya1ykePq+9rPg+2l4lPuTU7H5Az7+Ve0cVmHw6WYXQwVg3tqUFqoM9b5mAoBPmTtchkKO8upuMN2j1I4EgrRIUn+I7LNHErxJKQBrPGxK5Lt2NSr5m8itjGr7pPLXDvZZBwytvBXPvZTFqjM6rHMLXeK8FldF0xJS5BPaV1TYRgRK8l/rIW1QTXVk+mvMaVNyRYVCF7PDEZz7JZ6XKM18WJFcFH89SSJrtQpYIZm4uPbTDLwFqHaOo38mrzoCEEmzws92zaa27KDIAh2GuSOMdqMBc98GDCIC5JKptyZLmyx0m8CkNKd2MK6WDgIHh1jOSypwRn0Y25rEECroEArs4CHrWT5m4/lfPjiUIA4j3w2JiToaR2dU7V67XRETEUDsSdWBbCO0OIlEN97m1BqY7YlQcxpZpN9yOAPykizLeZHl10C7tLA7owZdLspNGPLpUJyMa47qLbShFeHKk/9rqO28F0VJGALnAhDn67dHj4AGGsOeI7vftzBk+iHucXh7V63+jczezpyr6lk+jGlwKkFYdietWYCqZ5TuX7v4/GK9hOQpDGusWxlGSJTZRjpKdOvOpRFYtLWbIqBPR3PjdS7KSK+BLFR0deLoi1xoSKNqGGpZJD9IB+2RR8r0B0NqExUvGHx0qoDU3hPMjPUubGqN5yZejoY2TA56XH8bOhX9YMNyZ2GWO4GbM5yO8HX79snLhAc7y0MDB0wTi1i+KuUAqrhKxjD0+wADQPDupBg9BujjdfVcIO242L4+QkzRtBKyLbQ2agXVpQAEzlW/J48LwmBtOWAuSdkTQcUs7NKfzr6T7Oi6d1xdnnRKFqwFRMhER6xLlAiI6+jgeRxWMoPKU42fQQBwFZoqlXWzCkAKB3FR9oGxq7h6s4olf37fX5Um1pGioq3x7BgJWkkuQPetqmra6VI3tydEz7nAFLU4JGFFZwJQ0qIrbwSrtL1/tKX5bbBI0HgxyOoFIr/4QX/1CNs6FVQGajTN/pKNZ2SHz05LIEfbNGJBXyBSrlDVLQcyopIz4HhiB8ur6q5cQNGYZxAa+6n7ywnAPNlQCFHPAa+KFlCcysKr+76T5VeiOEZddejYAUkr1iBuwuXkQRqy45pC7CtpCbz1WZIMZUfcNOaKzPC6V2PIxkPgPpuhOWoFXuuEnLugaorI8l0og4OOgawekZtUQ8jbB+0/mpCFi6ZAjeE9a9tcH1VlsClTvCqwifB8ucbaLYPSSZE0391RyK2KW8F9gZJKvFRud4FUEeRYWjI8ziVZFhahCJKSxCvDCuSZl6WatSSSJ0KK0xsrflJt75S5vXkO743M2MNt0Z+FGZFvjZXGm/qu6icl1atc92zNxD+hFd8mtRuYJRhjp4j6tKUqgZjcDpucEoVeWU0jExx2W0EPkoljdXv9/pad1YqKtUPa9pZqWxLBR5LCyTuABECzepyl0uPYnnoROMjG49QpthXUtzKtQnpNp3l00UevBaN8KtLq2+YCzKJtpKczXcKOd6c2jlKk0Txo/J6wXzVlLY7NL3qbskfBjWdOvE4t2d6UcaOhmqCP7ACiJouiMa6UCXz6gALmO/hJUHKPBBYM44+EXYK3c1uOoLLdlJJ7zIAlkxnXoqOuHVreMWmtzxdlDhmJ1zrmCmx10K+0sXQtuVRXCxt+YFGzFEH+cb7FaJiqO8vUmdU0+KcEO6eQX4jpz9u7cbIW9uXs8kTCmLIrGsAsa9Op/STjSY2ApRLz3NKLiTle7iPt1m62q0u6psO5umehcozAEUfnUfdehIKxfl8kFcoqcrR2Q0DpPGB0IPPIqqQeCExuVDDzrbt9qY6Lj8SSnMqSpuYsaj8eKeW4/m8AOEBm9kTWa/axfqNd5l3VCvONDHFxTjhmczdC+u4yKuAp9AGBs1FhKSxc/HwBdiv3itonmyDFHzaF8WWHxVVqxa+C21RWz3YTQuxO7sKnmce8QweZ275orozWzIMvZ0vH1f8ycTxI0W0QB7mtCBPLyHiGM9TVUN5Ch0pS+DrUaXQM0SSOfdUuIJo3nFczlcUsK91iRYNQ6bphWpsFoblIYZbydJY/Okn5LpKkzdckkHw3zloeA2XQnvOnZDJ/fjNfPxZWnHQhMPIUnAo5kfUhPczQCmN31ER+SRNmfrcX95GSUlc3Z5ubA2VDe7Ny1aGsGoEzayyIcnTVy7kTOq9XncI8NQRr/PqYtLGemz88KUQ2fWkzShXCfiuZW6gs5YoArCE0QImtsuBwqogFwA3m6qhheX2UikBw9pSV/fFm1D0yhHIhpGzLM4xZfWHHtO8Ks6FXo2n65xOeVRJXGmrpo8eOHw5CyeukGUWO81q1ftfsc14s6zLvfEbAUoVCvhNTvrDYhp3S7htkNStlxn/fGudHSbuH2MrkdoVGeXtXkVJBBPBHqu7r41V7WZ6MEb1FNjDgdm8iUIzK28goMAppfEIjgGpfGAjC/sySHEq0PRMBws587trfSsaT0mrs7+QJ/CRamhg1XNCd52gtAuowycrWvoZY1I8vZM9/UxXTTYFAOJLkmpPt2cjAAaeb8XxvFCCiTSEH1drqpQuYMapYMjL3XcU0Vv38znijoiEMqmR6Ai2Qz5ml5tfMeePYCfrN/BT5FROyqYIrOqCAFXU0fDim2FI0pqq+oxd3H+ivlku4dQiyP13Ujb9JnzpI0KUz+N1mvR0uK4BVf7uuNoUzYNL+7Ok8A8mbeXWzI+iMrCWfEYl8ySXsnO665L+egUTdg13LKkpyaXhvdr7AiXwMLRGB58FOLj+KhL5Cg4PQn4+2VSKYeRIpaGzu64Fl0yja/U2ezDBB7seJljU6xPgd1vrtNwMMNHoapgwulroOZiDFAm+WSlBdHJ58glHoS6kkiv7RdKHRgOaUin3nXcSkj98G4ld+OrmLs/AbAToye2v3Sk2S+ieQs1f/WX5jZArC6b+8u8oOihU12SJ3y9lUK9BYRaAv3spBgBR/h5X0m5ClNjXRsfa5+BYqprYysumKwlJMZlmi718TzW50QjzNlRsxgyaK4wTyu2zNeleP8PXLcxdFjZYUJzxl7R+Nq1B38rMU4wmZmkJRQRKSI7NerKYzM0dDlsSHhATLXTvHQ1QfZFTFgZuqjWiPlAizJA5eAryEkU1r3OfkimjF2Vc5cJr9YM2E4qth7YwDL8ug15IILecRmNRxpk6oF5ArtRTvRAUcrOciw2nrq5yTV3PSjIgmj0NjEiZUOQFGqm6YyuVMrHIGw+9Hr214DIHVw0SYd0j+WkJjfwuDgkN7yB5CpNomlSLM1zu56KB5Hb9FfXK1C9cE7YEqnkw8mFDcEsWEbt/2/tPHZgB9bj/C7aUtIwB+2Yc840BIN5mMMwA35389xzBciGl14Tw+7pUH8VG/yYL6LgEduCb5ThWxQb7OnyZEDyZglGCZE4I2Z8IyZAFUoDGtYvBA7LAtmHWWxOFUx7884NEv1AItroXbo+8hR8zWXrVLtJABe0z1kvBPdJqUewC8G40QXHul2VmXKMe2RSyDdcU+qhsbXOxEenoCivtl/0tk+yqxcC3TreNRBCUjaf6CrKuB2sd8C0xwYqnPLkuS27MKeHb74V4CCieuleXhRVT9Bgk5mip+sKj8v92D7E7lccREI29/oaigOdE1OVq9WSpWnVn5MoZhRtccBzclN4Dw8M0KvUbfr7xfmYSGFQqK7knznM3sopJrruC1u0FHuzQwNExLkL8/52VLBg8Dgbf0VjPrxfg8Nn1O0aN2CfcxdLJpsLnIsSgicEqmdyAb58SwN4jqoUTdG/tKNTFKr0Pej1/lC5brdTtHTu9+LkfSvomZMUfyYR9k8A6OIruVJDlerySXAv8dbXoYGusEILD0Nx2H5Zm+QDIdHWplHZn7t7jaoNY0opIssl4pzzC+bStgmjLc/QfFJdqrDcTbWbWbqzc8sZya+hQoV7JaZ5MEVBSf5KHYqspA8yo5Zzsmz+WBxCkhWYfUwLApOD49+9jHEo3atyQ0y5tCIoyZlF64+h+juSYvOqk4e6lYvV4fS+moEyWLUKdHzcr7yrEhPRhZMgFeN9v0zUGw0ADlrWO0PeSyDaZFSH/9JMKng5K3S/vGGYotlEz5afECDIrurCBBUUdDtAFLyregC8CH+zIUCEjIVAOPRFqmcISYAD9k8yVeYTuRJ481sL/tJ7td9qXz0/Rzr4qzuiX7Woae4jdJci4uaq91dO36Dcnb+WfuCgnLExkJWnXzgTnsVwR5ujkgHxZFTYFu3r7Qwgo8Rp9O46F97Roz9yghmPF6JVPoIk531roGn0Mxk0WVAlcVOfK6K4d+da+7cXWJgDyISpFIP2vg3ROz1dBfbzDofZu03IftlL/LEBEgH3vV5hDDDtG/8pkcSNbcaF1RmWD/PTUKPZqhh0p02skwHRVPB5yJ1nni9n6kmO3K+/TYx+VfKvgbYb335xXPOA5QdT0laj++v5xI+aubLlD7pMAL9EhA07JTXH/7RRKxluL+rTr+N3Rrphc+mVlS3qRCzc82cmMvWq+SKEMneCLHrHZnGWeGik2Tj1wVtIqIj9ll4k5dwWhiERC6pF77owd4ylDhLKtgHvCLDPYNnMmeHQkOE9mKiHZENNgOUyvjO0SlmgtdrKOBD8/hFrzSQ+jGOidTGD4aSu1+zcxTCDMEqaRe5FgXO76atLoTWsbJgUoTjsKOuE7z2tkIzQvfBaUQ6PJOYFh/QfOgYbXT8JBJZeGYpMM93kUNbpbfvpVRvarkiDVL4j3LnLU8Rsg/2gRSFMlMAANSps5/VhmVx2g5Uwxr7MRkDG8s1h+iRy6CI/lCjcSZ7KaW90PI1SWDPppuQtVUvuWsqrVp/9ZiBzZpWsiEL8nYtnJGTpGhdEnFNFVb9v+vH7znkXOuaflsv44mUQ51bITbTvNLyM3wWwXGijnt7q3kymSk3yGYJ9fn664Ft3jcpu4YuRCuIobryJpBpTZIQUU9xuYECc5kMPyXwA6vPxuXjmj29G41JXcLWERfChL4cO8rrd4KQL48zDstdXsYH1ISjUsmbr4kf3m7Bj1JWa7QjbqrnnNnFSmPf6jmQBICqlkrdccklKEVPd6tCLLaBGGNM9ez26n96P2eERmZ7r9m6VKPJwRBpTFsiiO75jyTM5+HDQJqlsRXSWeaqPamLQEczy6412VXeB0uSzYc+DMcEtBL2G/aQHX/J3buVVw096FusgqOGWiLq3X2cYxcJV7r99s7E0UvOrp5mSph63k41QwBF2GcSVWcVmg2CFYsDHMWDA/2UcCNRu+jgmTIXGb2Vy4w0L9zusW3CiH7aW1LLnaHQOcLZmotcA9dMbOX95NNhuAjKhEwbWnI1mlzXoHyPhM3sMDTZdznjAuG08zGPXII0TgZiyid0mlqNcYRZP7phwDWGrfy9Iqgli6AcI9Lx1SfUSCUh8DyeATlOt2Ps1w6vHfcrIUYVAtNLW71Y6LYi0SFZfiNc2crSJaE1dufJt7gee1vAzbovFKIlPW4LTtuHSV8h8MN1ayFdfS6ehD24sM//lPc12cTUibHQO+1CDk2f+ut7ImXStm1iUcSRN92fZ0NZ4qqIZtHw9M9rri9vOcqzuK0hmQNejzn0PD8/byUm90sAUBITXmq4/BhqIWegJDQWJY51w9qfT0Tw2GCbSM++tvAzKPyLk6K2OHQ6PBSxb5XTIjNFvwozz2hT/zbWtoBUyNBanzXBL7vms3PGiGiAWZ6esb2qb3z8SE/S0PcxwgvkuVnmD9kl2JEIMHUvYZ07VBIlmw/qCH6eTE5az7oViU6PH0rnH8rAc0085K7PbNdjqOin6gzuadJ37WkHxt9lBGp3rCBQzsd1v+n91lp7ZDkFSdkKpKxKZMvAuz3R5UGEeqVGI9q0cZDpTwEbhBkAT2es4y9LvQR57+jpK2Aqjoa0JUW5e8xvzB8foyBv0FIqGTZWNAbX2oEqH/FvV9RQ7pT2K3mpnyxJdXOeBccoIGjCLy8QVmhk5edFOb27Yf7rJ0PUpwtNZX4zINHM/HsJvCw2yx+uryBZv9fO7UQtdVaWowYPOdpJFHpvRp9Pj4tp9o3K7LdAoOvNlSklGjnsr3LNwX1oKtTVGT9ZIy2gAubey6M+f4/R3MfYIzCo1qZb+TW/NnyP9W+KPRw1DFpIcz9w/uBoajXuRoeh7SkYfQz/VPFNSxLcGb/LBEb6/0BO3Npx9YwFeGVug0EBdA54X6yN/R4pdddglrJS3fmYtzbIMHfzuWmGbmb+z5r3VY5Te/V33A3tX51WGqoziA6lg4pXblYnsupJ1pPb5vL0Bh4IUv+liQZxSRxSeUzxetwnadqufPj67iaAt7fD31x208skeYqpQJbx6ENcqzJ3wKUzeALIxfVP3ckw+eWd+xZlmJJ+Qu8zf21qIriveo1bJ9u5LOLmurubYD7hufzAfm0fVbcHN9k7/Lj0dVnsxmOytlTEaq5aeX6idp6cGmGVE8tKQkef6lWfn9Yb1HBak0cWbLi7G/OUWUB+FvBDdhf3z7EARtQvaNntWUyZZW9U5p0zLKHNIoMSPDir48zrUgJy+vK/px0pyGf2C854QDuA6fYkcRsURzvyBFmQFt5Ten4NxUEpaf5bmdl49rtTzTWzB2wqPQcAUVLahkMUu3bfWbNrh1WwCbDgftJb997mntiidCU0Y1c4eX6qBXdVw6Piw3m9yFxgpipXM1lIzfwsg0MLEazqoF8X4i0Ek+Xx1miWZrFGK7wr8eee7YKw0PPjd4KKp7Z18VnNzvZxITABqLa/vRyOLs2ILJgPxY1AgT1+eI0ZOmtohyFiJFalSxqrxBK+vflAxzWqhZ7SUx/ihn8enM80XIbwK9coYg6UyKnCW5RH5msA12n5xfJJvhbxGsbbswZpNgpKfh0GohEAqrI+AC+dX6WJJHS6LhiYoa1XNfgNvwDDNRa87LhO5HDYlYGJjTZjoPuqm31kmzc6C0xPhkFHLg9ezvZhqWI7UpcHLTzsWWVoATCA1ZJL01xKe9UiyYujusmXz5fDVvlIGnZmsaTztneoG/lRk+1YpMASE7up7phSrV1A8j2Nlbhl+x5eY8fOXKip1s7bJc6P8V3pBDPoGrv9hc3+4UPeUhEInoVMBk3RCDgGymSTi+VuDHDdlo649Ho1q5DQXh2fUDXQqaxOkOu1Sf2TojKdvrXuzYfPtRFB0WSVTOsue2LcfmY6ZrJB7EJYeTBWkGQ5GJ/e4en8e4DzfajlS70dpehslGcJ8PY08k9Xrmyzv10kUuiJDg4hKY9laXEdRi/1Nlhh3MgpJRKoZ9W9C7ajh+UQegpcUvhOfg6iQkpY75cMpeotKSDLfZ3BOrYE5mZHIDPCoRTKJiu2JZeasljCF5m9iiK8ZLq0/KXweyJ5SPTdYjKD5ZjRBHRFf+HgUb69ThriQMQ6JZJW1GqfnLJLTNrNDyz29IaL7YjTZqFwMSevJoqOykJhBHE6CAGmircj1kq8yJgyX8bTKoD2OrtYk3qLjfAxihoZmSPGZqT2xugvJoznnXpnK0OYRy6UDFR0wUqtw3AkmQqRHbW7M1QPRl2K+jvW8KQ6d3+i7DLXfNvPrtngdJSxHgoda0ifNi8zD2nNOsawyOSLyowzQ0NLxDeTrgr33WWcX14PXhZvi51LPY+YDSsAYMvXwaYJ1ud6P47buDpMgW5gJtD+oLWhQw3qo8sMHRtcWQ1Beg3pQxAmYSuiTdozvJTvJveJZ6zsZ3A94B3CX2gIkZnQ8DJxsrbDCvM7qzHLh56FMRs+n4R8xci3sIXsVZN1mwFcBFUgD95ko9nGx64+Jeb6HcGyepWgm7gwkbvXwGY7SqsYTzs4ZUMLPXOt9bNTqmXG9BuankHlqaoh6FMXPQBBeWscgVQBxK+mvJv4kgEHJz9q/fvhLKEJo+x+A332/XTwzXgltWRPqFuiP0JS69tYsxf19su3PMZKzSTbBB61sdLmtzz3eH2BT4ZUfMGCFTlp2kRRgWhYBUuYBPn5nrltDBtInfqRxFO/T10W/ejQX57r20xdCYO0kPqT8p9HjtFCAb001NhF/r2AsiuZT7D9x8iioO/hKFVRPohfmUC0o3shszB31VesmFNNgKxW4JJc950ngkQs4qEVDiKEsnBIvG7LlGISovApYcT9BVmA2TUTpzqRKX7UZ9yQRC94rp+LBxumHSiyYH6LfvIJzL6COous5sTy+1rxCmharC8zaeRrIlmJ3E4H5WSXj1cYfovMkqewS1gN+dg8ELK52nq3FccC2kKDdene3VX5/l2R9Y/cBjIMsV2mm4mvi6Dya+/PelF2jJm+kfxqfs0cu2m9wlCaaYw7xVWTCIyHczrjExsZ3qJU8Eq76OT/zYcdiS4cA5+ARAJnDp3+4XgjhB56aFFLIoO6ooITbaPRRQIG7x5JQiETQNCEgC9bYB/m4rUKOYU8vnPca8Z1KMaiQYaRP+bP4VdVXfGX0N7rujD2FspGjojtAWgimOnDy7k2/Zdzd7IDX12rMpzhpdcSiiDC6uzm0V2Ph98Vixc9pLCyKAhR1RVpYQ3ignKhUAvvNX/HNOb/vuxdfDYc/irzsEwc7it+pgovgYLlPrhydb0WTgGXbCCb8GukRpB4D0sQVl0fGzs/Mlz/3UpCDPfCOIWT7x6bACZPsI4TmUC9jeckIc7tPJkMuuqXHG6TC2qrNtz6JWpQIycUf+FF+xlgI9xT322O5ez5tOoKscBzpikQiT5r+gzpu+vKfePn/mxP47/Mf4uL/P0zgX6LfdLztjX+wq//jX/4gU//jH239x/+r8f/8139Z8+Zt+i/b8A8M+Z+IwL9kwz/Qyn/7+6M/l//x4Zz/+Q+M8B9k5V90/pbWv78QyfUv/fkv6v8f8Py8e5v6t39+D+D/YEX/Fzn5/suN/kNu/Nf/xqH8z3+AKH9/EYzQv5Nv9/7X/waPjaMaeWgAAA== -->
