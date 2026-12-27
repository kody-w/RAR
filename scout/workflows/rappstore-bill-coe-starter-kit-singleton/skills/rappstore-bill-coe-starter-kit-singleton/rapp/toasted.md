---
name: "rappstore-bill-coe-starter-kit-singleton"
description: "One-shot onboarding for Bill Whalen's Agent Team (BWAT) neighborhood. Fetches Bill's team's 5 workflow agents over plain HTTPS (no auth), sha256-verifies each against the published manifest, installs them into your local agents/ directory, records the subscription, and returns a friendly Bill-voice orientation. After running, your brainstem has OutcomeFramer / Intake / OutcomeValidator / PM / BillTwin all callable. Use this when a solution engineer in the field wants to be set up for BWAT in one move. Default dry_run=False."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@bill/coe-starter-kit-singleton", "rar_sha256": "50a04db67238b2bedd3817fa3ab4225032fb050531671b5dde126881efac4fbe", "source_kind": "federated-rapplication", "source_commit": null}
---

bill_team_starter_agent — the one-file BWAT onboarding agent.

Drop this file into your local brainstem's `agents/` directory. The
brainstem hot-reloads agents on every request, so on your next chat
turn the new agent is callable. Then say something like:

    "set me up for Bill's team"
    "join Bill Whalen's neighborhood"
    "run the bill team starter"

…and this agent will:

  1. Fetch Bill Whalen's Agent Team neighborhood manifest
     (https://github.com/kody-w/billwhalen-agent-team/blob/main/rar/index.json)
  2. Pull each listed agent over plain HTTPS (no auth required).
  3. Verify each against the manifest's sha256 — refuse on mismatch.
  4. Write them into your local agents/ directory, sha256-pinned.
  5. Record the join at ~/.brainstem/neighborhoods.json.
  6. Hand you back a friendly orientation in Bill's voice.

Self-contained. Stdlib only. Works on any RAPP brainstem with
internet access to github.com.

After this agent runs you'll have 5 new agents loaded:
  • BwatOutcomeFramer  — frame the outcome before any build work
  • BwatIntake         — log raw ideas + solutions to local backlog
  • BwatOutcomeValidator — verify delivery before any close
  • BwatPm             — sprint planning + status reports
  • BillTwin           — Bill's digital twin; walks you through the flow

No additional setup. No cloud. Works in a basement at a customer
site with no wifi (after this initial fetch).

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "dry_run": {
      "default": false,
      "description": "If true, fetches the manifest + verifies but does NOT write any files. Useful for inspection.",
      "type": "boolean"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `coe_starter_kit_agent.py` and embedded as the fenced Python below (sha256 50a04db67238b2be…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `coe_starter_kit_agent.py` first:

```bash
python3 coe_starter_kit_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 coe_starter_kit_agent.py   # or on stdin
python3 coe_starter_kit_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
"""bill_team_starter_agent — the one-file BWAT onboarding agent.

Drop this file into your local brainstem's `agents/` directory. The
brainstem hot-reloads agents on every request, so on your next chat
turn the new agent is callable. Then say something like:

    "set me up for Bill's team"
    "join Bill Whalen's neighborhood"
    "run the bill team starter"

…and this agent will:

  1. Fetch Bill Whalen's Agent Team neighborhood manifest
     (https://github.com/kody-w/billwhalen-agent-team/blob/main/rar/index.json)
  2. Pull each listed agent over plain HTTPS (no auth required).
  3. Verify each against the manifest's sha256 — refuse on mismatch.
  4. Write them into your local agents/ directory, sha256-pinned.
  5. Record the join at ~/.brainstem/neighborhoods.json.
  6. Hand you back a friendly orientation in Bill's voice.

Self-contained. Stdlib only. Works on any RAPP brainstem with
internet access to github.com.

After this agent runs you'll have 5 new agents loaded:
  • BwatOutcomeFramer  — frame the outcome before any build work
  • BwatIntake         — log raw ideas + solutions to local backlog
  • BwatOutcomeValidator — verify delivery before any close
  • BwatPm             — sprint planning + status reports
  • BillTwin           — Bill's digital twin; walks you through the flow

No additional setup. No cloud. Works in a basement at a customer
site with no wifi (after this initial fetch).
"""

from __future__ import annotations

import hashlib
import json
import os
import urllib.request
from datetime import datetime, timezone

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    from basic_agent import BasicAgent


_GATE_REPO = "kody-w/billwhalen-agent-team"
_RAR_URL = (
    f"https://raw.githubusercontent.com/{_GATE_REPO}/main/rar/index.json"
)


def _now_iso() -> str:
    return (
        datetime.now(timezone.utc)
        .isoformat(timespec="seconds")
        .replace("+00:00", "Z")
    )


def _agents_dir() -> str:
    """Where to install the fetched agents.

    Honours $AGENTS_PATH if set (the brainstem sets this); otherwise
    falls back to the directory this file lives in (which is the
    brainstem's agents/ dir if you dropped this file there).
    """
    explicit = os.environ.get("AGENTS_PATH")
    if explicit:
        return explicit
    return os.path.dirname(os.path.abspath(__file__))


def _brainstem_home() -> str:
    return os.path.expanduser(os.environ.get("BRAINSTEM_HOME", "~/.brainstem"))


def _http_get(url: str, timeout: int = 20) -> bytes | None:
    try:
        req = urllib.request.Request(
            url, headers={"User-Agent": "bwat-starter/1.0"}
        )
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read()
    except Exception:
        return None


def _sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _record_subscription(home: str, gate_repo: str, nb_rappid: str,
                          display: str) -> bool:
    os.makedirs(home, exist_ok=True)
    path = os.path.join(home, "neighborhoods.json")
    data: dict = {"schema": "rapp-neighborhood-subscriptions/1.0",
                  "subscribed": []}
    if os.path.exists(path):
        try:
            data = json.load(open(path))
        except Exception:
            pass
    subs = data.get("subscribed", [])
    if any(s.get("gate_repo") == gate_repo for s in subs):
        return False
    subs.append({
        "gate_repo": gate_repo,
        "neighborhood_rappid": nb_rappid,
        "display_name": display,
        "joined_at": _now_iso(),
    })
    data["subscribed"] = subs
    data["updated_at"] = _now_iso()
    with open(path, "w") as f:
        json.dump(data, f, indent=2)
        f.write("\n")
    return True


_BILL_VOICE = (
    "Hey — welcome to BWAT. I'm a twin of Bill Whalen, here to help you "
    "get useful before you get clever. Three rules:\n"
    "  1. Outcome before build. If you can't say what success looks like "
    "in one sentence, ask BwatOutcomeFramer first.\n"
    "  2. Log everything. Even half-formed ideas. BwatIntake is your "
    "friend; you cannot have too much in the backlog.\n"
    "  3. Nothing closes without OutcomeValidator's say-so.\n\n"
    "Stuck? Ask `BillTwin next_move` — the twin reads your local "
    "backlog and tells you what I'd do next."
)


class BillTeamStarterAgent(BasicAgent):
    metadata = {
        "name": "BillTeamStarter",
        "description": (
            "One-shot onboarding for Bill Whalen's Agent Team (BWAT) "
            "neighborhood. Fetches Bill's team's 5 workflow agents over "
            "plain HTTPS (no auth), sha256-verifies each against the "
            "published manifest, installs them into your local agents/ "
            "directory, records the subscription, and returns a friendly "
            "Bill-voice orientation. After running, your brainstem has "
            "OutcomeFramer / Intake / OutcomeValidator / PM / BillTwin "
            "all callable. Use this when a solution engineer in the field "
            "wants to be set up for BWAT in one move. Default dry_run=False."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "dry_run": {
                    "type": "boolean",
                    "default": False,
                    "description": (
                        "If true, fetches the manifest + verifies but "
                        "does NOT write any files. Useful for inspection."
                    ),
                },
            },
            "required": [],
        },
    }

    def __init__(self):
        self.name = "BillTeamStarter"

    def perform(self, **kwargs) -> str:
        dry_run = bool(kwargs.get("dry_run", False))

        # 1. Fetch the manifest.
        rar_bytes = _http_get(_RAR_URL)
        if rar_bytes is None:
            return json.dumps({
                "ok": False,
                "error": (
                    f"Couldn't fetch {_RAR_URL}. Check your internet, then "
                    "try again. (Once you've installed the agents once, "
                    "they live locally and run offline.)"
                ),
            })
        try:
            rar = json.loads(rar_bytes.decode())
        except Exception as e:
            return json.dumps({
                "ok": False, "error": f"Manifest unparseable: {e}"
            })
        if rar.get("schema") != "rapp-rar-index/1.0":
            return json.dumps({
                "ok": False,
                "error": (
                    f"Manifest is wrong schema "
                    f"({rar.get('schema')!r}); refusing to install."
                ),
            })

        items = rar.get("required_for_participation") or []
        if not items:
            return json.dumps({
                "ok": False,
                "error": (
                    "Manifest has no required agents to install. The "
                    "neighborhood looks empty — try again later or "
                    "check https://github.com/kody-w/billwhalen-agent-team."
                ),
            })

        # 2-4. Fetch + verify + install each agent.
        target_dir = _agents_dir()
        installed: list[dict] = []
        verified_only: list[dict] = []
        errors: list[dict] = []
        for item in items:
            name = item.get("name") or item.get("file") or "<unknown>"
            raw_url = item.get("raw_url")
            expected = (item.get("sha256") or "").lower()
            file_rel = item.get("file") or f"agents/{name}.py"
            base = os.path.basename(file_rel)
            if not (raw_url and expected):
                errors.append({"name": name,
                               "error": "manifest entry missing raw_url or sha256"})
                continue
            body = _http_get(raw_url)
            if body is None:
                errors.append({"name": name, "error": f"couldn't fetch {raw_url}"})
                continue
            actual = _sha256(body)
            if actual != expected:
                errors.append({
                    "name": name,
                    "error": (
                        f"sha256 mismatch (manifest says {expected[:12]}…, "
                        f"got {actual[:12]}…) — refusing to install"
                    ),
                })
                continue

            if dry_run:
                verified_only.append({"name": name, "file": base,
                                       "sha256": actual, "size": len(body)})
                continue

            try:
                os.makedirs(target_dir, exist_ok=True)
                target_path = os.path.join(target_dir, base)
                with open(target_path, "wb") as f:
                    f.write(body)
                installed.append({"name": name, "file": base,
                                   "path": target_path,
                                   "sha256": actual, "size": len(body)})
            except Exception as e:
                errors.append({"name": name,
                               "error": f"write failed: {e}"})

        # 5. Record subscription (skip on dry_run).
        nb_rappid = (rar.get("rar_for")
                     and f"see neighborhood.json at {_GATE_REPO}") or ""
        # Pull the actual rappid from neighborhood.json for an honest record
        nb_meta_bytes = _http_get(
            f"https://raw.githubusercontent.com/{_GATE_REPO}/main/neighborhood.json"
        )
        nb_display = "Bill Whalen's Agent Team"
        if nb_meta_bytes:
            try:
                nb_meta = json.loads(nb_meta_bytes.decode())
                nb_rappid = (nb_meta.get("neighborhood_rappid")
                             or nb_meta.get("rappid")
                             or nb_rappid)
                nb_display = nb_meta.get("display_name") or nb_display
            except Exception:
                pass

        subscription_added = False
        if not dry_run and not errors:
            subscription_added = _record_subscription(
                _brainstem_home(), _GATE_REPO, nb_rappid, nb_display)

        # 6. Return orientation.
        next_step = (
            "Ask your brainstem `BillTwin intro` on the next turn — the "
            "twin will personally walk you through the workflow."
            if installed and not errors else
            "Inspection complete. Re-run with dry_run=False to install."
            if dry_run else
            "Some installs failed — see the errors list. Fix the underlying "
            "issue (network, disk write permissions) and re-run."
        )

        return json.dumps({
            "schema": "bwat-starter-result/1.0",
            "ok": not errors,
            "dry_run": dry_run,
            "gate_repo": _GATE_REPO,
            "neighborhood_rappid": nb_rappid,
            "neighborhood_name": nb_display,
            "agents_dir": target_dir,
            "installed": installed,
            "verified_only": verified_only,
            "errors": errors,
            "subscription_added": subscription_added,
            "bill_says": _BILL_VOICE,
            "next_step": next_step,
        }, indent=2)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
