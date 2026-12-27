---
name: "rar-rapp-egg-hatcher"
description: "Hatch any .egg cartridge \u2014 introspects the cartridge's schema and routes to the right destination (organism / rapplication / session / neighborhood / estate). Accepts a local file path OR a URL. Never guesses; refuses on unknown cartridge kinds. Use when the operator says 'hatch this egg', 'load this cartridge', 'open this .egg', etc."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/egg_hatcher", "rar_sha256": "c4b31f7bb445324c13b54bac009d2bb4f34de8212a3c6ca60757602254b348cf", "source_kind": "rar-agent", "source_commit": "14dedfd3910bd8d703499d911d4a919253e3f890", "version": "1.2.1", "author": "RAPP", "tags": ["egg", "cartridge", "hatch", "organism", "rapplication", "lifecycle"]}
---

egg_hatcher_agent.py — universal hatcher for the .egg cartridge family.

The kernel-level agent that introspects ANY .egg cartridge and routes it
to the right destination based on what's inside. Drop into a brainstem,
restart, and the LLM gets a `HatchEgg` tool that does the right thing
without the operator having to know which kind of cartridge they're
holding.

The .egg cartridge family (per kody-w/rappterbox/carts/SCHEMA.md):

  brainstem-egg/2.2-organism       → hatch into ~/.rapp/twins/<rappid>/
  brainstem-egg/2.2-rapplication   → install as a planted rapp
  brainstem-egg/2.3-session        → mount in rappterbox console iframe
  brainstem-egg/2.3-neighborhood   → mint a new GitHub repo (planned)
  brainstem-egg/2.3-estate         → re-anchor estate on substrate (planned)

Routing is BY INTROSPECTION — the hatcher reads the cartridge's manifest
and dispatches by `schema` / `type`. Never guesses. Unknown kinds get a
clear "I don't know how to hatch this" reply, never a destructive
fallback.

How the routing works:
  1. Open file (or fetch URL) → bytes
  2. Try JSON parse first (session cartridges are bare JSON)
  3. If not JSON → try ZIP, read manifest.json
  4. Read manifest['schema'] and manifest['type']
  5. Switch and route

Sneakernet portable: the docstring IS the readme. Drop the .py into
~/.brainstem/agents/, restart, ask in chat: "hatch /path/to/file.egg"
or "hatch https://example.com/foo.egg". The LLM tool-routes to HatchEgg.

For session cartridges specifically: the hatcher CAN'T mount them itself
(no iframe in a Python brainstem) — instead it returns the URL to the
rappterbox console and a one-line instruction. The console drag-drops
the .egg in and mounts the embedded runtime.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "egg_path": {
      "description": "Local file path (e.g. /Volumes/usb/dad.egg, ~/Downloads/foo.egg) or HTTP/HTTPS URL to a .egg cartridge.",
      "type": "string"
    }
  },
  "required": [
    "egg_path"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `egg_hatcher_agent.py` and embedded as the fenced Python below (sha256 c4b31f7bb445324c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `egg_hatcher_agent.py` first:

```bash
python3 egg_hatcher_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 egg_hatcher_agent.py   # or on stdin
python3 egg_hatcher_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/egg_hatcher_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/egg_hatcher_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/egg_hatcher/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
egg_hatcher_agent.py — universal hatcher for the .egg cartridge family.

The kernel-level agent that introspects ANY .egg cartridge and routes it
to the right destination based on what's inside. Drop into a brainstem,
restart, and the LLM gets a `HatchEgg` tool that does the right thing
without the operator having to know which kind of cartridge they're
holding.

The .egg cartridge family (per kody-w/rappterbox/carts/SCHEMA.md):

  brainstem-egg/2.2-organism       → hatch into ~/.rapp/twins/<rappid>/
  brainstem-egg/2.2-rapplication   → install as a planted rapp
  brainstem-egg/2.3-session        → mount in rappterbox console iframe
  brainstem-egg/2.3-neighborhood   → mint a new GitHub repo (planned)
  brainstem-egg/2.3-estate         → re-anchor estate on substrate (planned)

Routing is BY INTROSPECTION — the hatcher reads the cartridge's manifest
and dispatches by `schema` / `type`. Never guesses. Unknown kinds get a
clear "I don't know how to hatch this" reply, never a destructive
fallback.

How the routing works:
  1. Open file (or fetch URL) → bytes
  2. Try JSON parse first (session cartridges are bare JSON)
  3. If not JSON → try ZIP, read manifest.json
  4. Read manifest['schema'] and manifest['type']
  5. Switch and route

Sneakernet portable: the docstring IS the readme. Drop the .py into
~/.brainstem/agents/, restart, ask in chat: "hatch /path/to/file.egg"
or "hatch https://example.com/foo.egg". The LLM tool-routes to HatchEgg.

For session cartridges specifically: the hatcher CAN'T mount them itself
(no iframe in a Python brainstem) — instead it returns the URL to the
rappterbox console and a one-line instruction. The console drag-drops
the .egg in and mounts the embedded runtime.
"""

from __future__ import annotations

import hashlib
import io
import json
import os
import pathlib
import urllib.request
import zipfile

from agents.basic_agent import BasicAgent


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/egg_hatcher",
    "version": "1.2.1",
    "display_name": "EggHatcher",
    "description": "Introspects any .egg cartridge (local path or URL) and routes it by manifest schema/type to hatch, install, or mount; refuses unknown kinds.",
    "author": "RAPP",
    "tags": ["egg", "cartridge", "hatch", "organism", "rapplication", "lifecycle"],
    "category": "core",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "distinct_from": {"@kody-w/twin_egg_hatcher": "That agent builds one twin from a repo, a folder or an egg. This one opens any kind of egg, checks every file against the egg's label, and routes it by kind."},
    "example_call": {"args": {"egg_path": "~/Downloads/dad.egg"}},
}


RAPPTERBOX_CONSOLE_URL = "https://kody-w.github.io/rappterbox/console.html"
VBRAINSTEM_URL = "https://kody-w.github.io/RAPP/pages/vbrainstem.html"


def _read_bytes(egg_path: str) -> bytes:
    """Load egg bytes from a local path or URL. Hatcher accepts both."""
    if egg_path.startswith(("http://", "https://")):
        with urllib.request.urlopen(egg_path, timeout=30) as r:
            return r.read()
    p = pathlib.Path(os.path.expanduser(egg_path))
    if not p.exists():
        raise FileNotFoundError(f"egg not found: {egg_path}")
    return p.read_bytes()


def _introspect(blob: bytes) -> dict:
    """Sniff the egg shape: JSON-only (session) vs ZIP (organism/rapplication/etc)."""
    # Try JSON first — session cartridges are bare JSON
    try:
        text = blob.decode("utf-8")
        manifest = json.loads(text)
        if isinstance(manifest, dict) and manifest.get("schema", "").startswith("brainstem-egg/") \
                or manifest.get("schema") == "rappterbox-cart/0.1":
            return {"container": "json", "manifest": manifest}
    except (UnicodeDecodeError, json.JSONDecodeError):
        pass
    # Else try ZIP
    try:
        with zipfile.ZipFile(io.BytesIO(blob)) as z:
            with z.open("manifest.json") as f:
                manifest = json.loads(f.read().decode("utf-8"))
            return {"container": "zip", "manifest": manifest, "zip_bytes": blob}
    except (zipfile.BadZipFile, KeyError) as e:
        raise ValueError(f"egg has no recognizable manifest (not JSON, not a ZIP with manifest.json): {e}")


def _route_session(manifest: dict) -> str:
    """Session cartridges mount in rappterbox console — Python brainstem can't iframe."""
    name = manifest.get("name") or "session"
    title = manifest.get("title") or name
    rappid = manifest.get("rappid", "(no rappid)")
    runtime = manifest.get("runtime") or {}
    sha = runtime.get("sha256", "(no sha)")[:16]
    runtime_size = len(runtime.get("payload", ""))
    transcript_n = len(manifest.get("transcript") or [])
    parts = manifest.get("participants") or []
    parts_str = ", ".join(p.get("name", "?") for p in parts) or "(none)"
    return (
        f"Session cartridge identified: '{title}' ({name})\n"
        f"  rappid: {rappid}\n"
        f"  runtime: {runtime.get('type','?')} · sha256={sha}… · {runtime_size:,} bytes\n"
        f"  transcript: {transcript_n} events\n"
        f"  participants: {parts_str}\n"
        f"\n"
        f"Session cartridges run in a console (browser iframe), not in the Python brainstem.\n"
        f"To mount this cartridge:\n"
        f"  1. Open {RAPPTERBOX_CONSOLE_URL} (or {VBRAINSTEM_URL})\n"
        f"  2. Go to the 'Tether Carts' blade (rappterbox) or just drag the file onto the page\n"
        f"  3. Click 'Load .cart.json' / drop the .egg file in\n"
        f"  4. The runtime mounts in a sandboxed iframe; sha256 is verified against the manifest\n"
    )


def _route_organism(manifest: dict, blob: bytes) -> str:
    """Organism cartridges hatch into ~/.rapp/twins/<rappid>/ via utils.bond."""
    rappid = manifest.get("rappid", "(no rappid)")
    try:
        from utils.bond import hatch_organism  # type: ignore
    except ImportError:
        return (
            f"Organism cartridge identified: rappid={rappid}\n"
            f"This brainstem doesn't have utils.bond.hatch_organism available. "
            f"Run a kernel that does (rapp_brainstem v0.4+) or extract the ZIP manually:\n"
            f"  unzip the .egg into ~/.rapp/twins/<rappid>/\n"
            f"  then: bash ~/.brainstem/start.sh --port <free-port> with SOUL_PATH/AGENTS_PATH "
            f"pointed at that twin dir."
        )
    try:
        out = hatch_organism(blob)
        return f"Organism cartridge hatched. rappid={rappid}\n{out}"
    except Exception as e:
        return f"Organism hatch failed: {e}"


def _route_rapplication(manifest: dict, blob: bytes) -> str:
    """Rapplication cartridges install as a planted rapp under host brainstem."""
    rappid = manifest.get("rappid", "(no rappid)")
    try:
        from utils.bond import hatch_rapplication  # type: ignore
    except ImportError:
        return (
            f"Rapplication cartridge identified: rappid={rappid}\n"
            f"This brainstem doesn't have utils.bond.hatch_rapplication available. "
            f"Run a kernel that does (rapp_brainstem v0.4+) or extract the ZIP into "
            f"~/.brainstem/rapps/<name>/ manually."
        )
    try:
        out = hatch_rapplication(blob)
        return f"Rapplication cartridge installed. rappid={rappid}\n{out}"
    except Exception as e:
        return f"Rapplication hatch failed: {e}"


def _route_neighborhood(manifest: dict) -> str:
    """Neighborhood eggs are JOIN invites — they append the operator's two-tier
    estate's `member[]` with `{rappid, added_at, via: "egg"}` per Article XLVI.
    The egg carries the neighborhood's canonical URLs; the operator's brainstem
    fetches the full neighborhood.json from there going forward.
    """
    import datetime as _dt
    rappid = manifest.get("rappid")
    if not rappid:
        return "Neighborhood egg invalid: no rappid in manifest. Refusing to join."
    # Light format check — Article XLVI forbids fallback parsers, but the
    # real parser is in the RAPP-side tools/door_address.py; if available we
    # use it, otherwise we accept any non-empty string and let the brainstem's
    # own validator reject malformed entries on next estate rebuild.
    try:
        from door_address import door_from_rappid, InvalidRappidError  # type: ignore
        try:
            door_from_rappid(rappid)
        except InvalidRappidError as e:
            return f"Neighborhood egg invalid: malformed rappid '{rappid}' — {e}"
    except ImportError:
        pass

    name = manifest.get("display_name") or manifest.get("name") or rappid
    url = manifest.get("neighborhood_url") or ""
    nbhd_json = manifest.get("neighborhood_json") or ""
    tether = manifest.get("tether_url") or ""
    soul_summary = manifest.get("soul_summary") or ""

    # Locate the operator's two-tier estate file.
    estate_path = os.path.expanduser("~/.brainstem/estate.json")
    estate_dir = os.path.dirname(estate_path)
    try:
        os.makedirs(estate_dir, exist_ok=True)
    except Exception as e:
        return f"Could not create {estate_dir}: {e}"

    # Load existing estate or seed a minimal skeleton. The skeleton is
    # incomplete (no owner.rappid until the operator's identity is known),
    # so we don't write a skeleton unilaterally — instead we ask the operator
    # to bootstrap their estate first via `tools/rebuild_estate.py`.
    if not os.path.exists(estate_path):
        return (
            f"No estate file at {estate_path}. Bootstrap yours first:\n"
            f"  python3 tools/rebuild_estate.py --handle <your-gh> --apply\n"
            f"Then re-hatch this neighborhood egg to join {name}.\n"
        )

    try:
        estate = json.loads(pathlib.Path(estate_path).read_text())
    except Exception as e:
        return f"Couldn't read {estate_path}: {e}"

    member = estate.get("member") or []
    if not isinstance(member, list):
        return f"Estate file shape unexpected: 'member' is {type(member).__name__}, expected list."

    # Idempotent: already joined?
    if any(isinstance(m, dict) and m.get("rappid") == rappid for m in member):
        msg = f"Already a member of {name} (rappid={rappid})."
        if tether:
            msg += f"\nTether: {tether}"
        return msg

    # Append per Article XLVI: ONLY rappid + added_at + via.
    member.append({
        "rappid":   rappid,
        "added_at": _dt.datetime.now(_dt.timezone.utc).isoformat().replace("+00:00", "Z"),
        "via":      "egg",
    })
    estate["member"] = member
    estate["updated_at"] = _dt.datetime.now(_dt.timezone.utc).isoformat().replace("+00:00", "Z")

    try:
        pathlib.Path(estate_path).write_text(json.dumps(estate, indent=2) + "\n")
    except Exception as e:
        return f"Joined in-memory but could not write {estate_path}: {e}"

    lines = [
        f"Joined neighborhood: {name}",
        f"  rappid:    {rappid}",
    ]
    if url:
        lines.append(f"  homepage:  {url}")
    if nbhd_json:
        lines.append(f"  manifest:  {nbhd_json}")
    if tether:
        lines.append(f"  tether:    {tether}  ← go here to chat with the neighborhood")
    if soul_summary:
        lines.append("")
        lines.append(f"  {soul_summary}")
    lines.append("")
    lines.append(f"Wrote {estate_path}. Total memberships: {len(member)}.")
    return "\n".join(lines)


def _route_estate(manifest: dict) -> str:
    """Estate cartridges re-anchor on a new substrate. Planned — not yet wired."""
    rappid = manifest.get("rappid", "(no rappid)")
    return (
        f"Estate cartridge identified: rappid={rappid}\n"
        f"Estate hatching is on the v0.4 roadmap (kody-w/rappterbox/carts/SCHEMA.md).\n"
        f"Estate eggs carry the operator's whole multi-tier identity (public discovery + "
        f"private bones pointer + sealed PII pointer) for substrate migration "
        f"(GitHub → GitLab, GitHub → Codeberg, etc.).\n"
        f"For now, manual migration: see PUBLIC_PRIVATE_BOUNDARY.md §1.6 override paths."
    )


RAPP1_EGG = "rapp/1-egg"


def _rapp1_files(manifest: dict, blob: bytes) -> dict:
    """Every file a rapp/1 egg lists, each checked against its hash. Any mismatch refuses the whole egg."""
    files = {}
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        names = set(z.namelist())
        for item in manifest.get("contents") or []:
            path, want = item["path"], item["hash"]
            if path not in names:
                raise ValueError(f"the egg lists {path} but does not carry it")
            octets = z.read(path)
            if hashlib.sha256(b"rapp/1:egg\n" + octets).hexdigest() != want:
                raise ValueError(f"{path} does not match the hash on the egg's label")
            files[path] = octets
    return files


def _twin_home(rappid: str) -> pathlib.Path:
    return pathlib.Path(os.path.expanduser("~/.rapp/twins")) / rappid.rsplit(":", 1)[-1]


def _route_rapp1(manifest: dict, blob: bytes, variant: str) -> str:
    """rapp/1 eggs: check every file, then hatch by `variant`. Never guesses, never overwrites."""
    rappid = manifest.get("rappid", "")
    try:
        files = _rapp1_files(manifest, blob)
    except Exception as e:
        return f"I refused this egg whole: {e}. Nothing was written."
    payload = manifest.get("payload") or {}
    if variant == "organism" and payload.get("kernel") and payload.get("run"):
        return (f"This egg is a whole Brainstem ({len(files)} files, every one checked). It runs on its own, "
                f"beside this one: {payload['run']}. Nothing was written.")
    if variant == "organism":
        try:
            from utils.bond import hatch_organism  # type: ignore
            return f"Egg hatched. rappid={rappid}\n{hatch_organism(blob)}"
        except ImportError:
            pass
        home = _twin_home(rappid)
        if home.exists():
            return f"This egg is already hatched at {home}. I never overwrite; nothing was written."
        root = home.resolve()
        for path in files:
            if not (root / path).resolve().is_relative_to(root):
                return f"I refused this egg whole: {path} would land outside its own folder. Nothing was written."
        for path, octets in files.items():
            dest = root / path
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(octets)
        agents = sum(1 for p in files if p.startswith("agents/") and p.endswith("_agent.py"))
        return (f"Egg hatched: {len(files)} files, every one checked against the egg's label, now at {home}. "
                f"It carries {agents} agents and its own soul. Undo is deleting that one folder.")
    if variant == "rapplication":
        return _route_rapplication(manifest, blob)
    if variant == "session":
        return _route_session(manifest)
    if variant in ("neighborhood", "invite"):
        return _route_neighborhood(manifest)
    if variant == "estate":
        return _route_estate(manifest)
    return (f"This is a rapp/1 egg of a kind I don't hatch yet: '{variant or 'none'}'. "
            f"Its {len(files)} files all checked out. Nothing was written.")


def _route_unknown(manifest: dict) -> str:
    schema = manifest.get("schema", "(unknown)")
    kind = manifest.get("type", "(no type)")
    return (
        f"Unknown egg cartridge: schema='{schema}' type='{kind}'.\n"
        f"This hatcher knows: organism, rapplication, session, neighborhood.\n"
        f"Planned: estate.\n"
        f"See kody-w/rappterbox/carts/SCHEMA.md for the cartridge family.\n"
        f"NOT routing — refusing to guess. Operator action required."
    )


class EggHatcherAgent(BasicAgent):
    def __init__(self):
        self.name = "HatchEgg"
        self.metadata = {
            "name": self.name,
            "description": (
                "Hatch any .egg cartridge — introspects the cartridge's schema and routes "
                "to the right destination (organism / rapplication / session / neighborhood "
                "/ estate). Accepts a local file path OR a URL. Never guesses; refuses on "
                "unknown cartridge kinds. Use when the operator says 'hatch this egg', "
                "'load this cartridge', 'open this .egg', etc."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "egg_path": {
                        "type": "string",
                        "description": (
                            "Local file path (e.g. /Volumes/usb/dad.egg, ~/Downloads/foo.egg) "
                            "or HTTP/HTTPS URL to a .egg cartridge."
                        ),
                    },
                },
                "required": ["egg_path"],
            },
        }
        super().__init__(self.name, self.metadata)

    def perform(self, **kwargs) -> str:
        egg_path = kwargs.get("egg_path", "").strip()
        if not egg_path:
            return "egg_path is required (local file or URL)"
        try:
            blob = _read_bytes(egg_path)
        except Exception as e:
            return f"Couldn't read egg: {e}"
        try:
            info = _introspect(blob)
        except Exception as e:
            return f"Couldn't introspect egg: {e}"
        manifest = info["manifest"]
        schema = manifest.get("schema", "")
        kind = manifest.get("type", "") or manifest.get("variant", "")
        if schema == RAPP1_EGG:
            return _route_rapp1(manifest, blob, kind)
        # Session cartridges: schema is brainstem-egg/2.3-session OR legacy rappterbox-cart/0.1
        if schema in ("brainstem-egg/2.3-session", "rappterbox-cart/0.1") or kind == "session":
            return _route_session(manifest)
        if "organism" in schema or kind == "organism":
            return _route_organism(manifest, blob)
        if "rapplication" in schema or kind == "rapplication":
            return _route_rapplication(manifest, blob)
        if "neighborhood" in schema or kind == "neighborhood":
            return _route_neighborhood(manifest)
        if "estate" in schema or kind == "estate":
            return _route_estate(manifest)
        return _route_unknown(manifest)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
