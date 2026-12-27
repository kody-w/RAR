#!/usr/bin/env python3
"""Build the additive Microsoft Scout projection of public RAR capabilities.

Canonical RAR agent bytes remain untouched. This script projects them into:

  scout/skills/<namespaced-skill>/SKILL.md  (Toasted, reversible)
  scout/skills/<namespaced-skill>/<agent>.py (byte-exact source)
  scout/skills/<namespaced-skill>/scripts/run_agent.py
  scout/skills/<namespaced-skill>/rapp/agent.lock.json
  scout/*.json                               (factory/rapplication workflows)

Scout's GitHub importer treats every root JSON file as an automation and scans
only the skills/ subdirectory for skills. Metadata therefore lives under
scout/meta/, never at the import root.
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import importlib.util
import json
import os
import re
import shlex
import shutil
import stat
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "scout"
CONFIG_PATH = ROOT / "scout.config.json"
REGISTRY_PATH = ROOT / "registry.json"
FEDERATION_PATH = ROOT / "state" / "federation.json"
AGGREGATED_PATH = ROOT / "state" / "aggregated.json"
LIFECYCLE_PATH = ROOT / "state" / "agent_lifecycle.json"
RUNNER_SOURCE = ROOT / "scripts" / "scout_run_agent.py"
FOUNDATION_AGENT = ROOT / "rapp_skill_agent.py"
FOUNDATION_SKILL = ROOT / "rapp_skills.md"
LEGACY_FOUNDATION_SKILL = ROOT / "rapp_skill.md"

TOASTER_COMMIT = "d54ba8484b5c5dae6406d2090c03115d12985446"
TOASTER_URL = (
    "https://raw.githubusercontent.com/kody-w/rapp-toaster/"
    f"{TOASTER_COMMIT}/scripts/toast.py"
)
TOASTER_SHA256 = (
    "d340043178aa4160f76a179b8b1086971e09207b212aff2ab2c0752b69173e17"
)
INSTALLER_COMMIT = "5fbde1776a72715935c3d597a9ddfce28a04032b"
INSTALLER_BASE = (
    "https://raw.githubusercontent.com/kody-w/rapp-installer/"
    f"{INSTALLER_COMMIT}"
)
INSTALLERS = {
    "install.sh": (
        f"{INSTALLER_BASE}/install.sh",
        "cc586dd1752520d05fbff99a637eef308bb7051ffae457b7d037aa0574341794",
    ),
    "install.ps1": (
        f"{INSTALLER_BASE}/install.ps1",
        "747a5a8b2e6a41292a4b8b1a719fea588bdd21c523e3a3edb474dd651a8a2fda",
    ),
    "install.cmd": (
        f"{INSTALLER_BASE}/install.cmd",
        "9d4695f8ef7401d8098f2f0ed3bafddd916098d73892f0310f19c7729b514940",
    ),
}

WORKFLOW_SCHEMA = "rar-scout-workflow/1.0"
LOCK_SCHEMA = "rapp-agent-lock/1.0"
DEFAULT_TIMESTAMP = "2000-01-01T00:00:00.000Z"
MAX_BUNDLE_SKILLS = 8
MAX_BUNDLE_BYTES = 2_000_000
RAW_BASE = "https://raw.githubusercontent.com/kody-w/RAR/main/scout"
TREE_BASE = "https://github.com/kody-w/RAR/tree/main/scout"
DEFAULT_SCHEDULE = {
    "kind": "single",
    "naturalLanguage": "every weekday at 9am",
    "days": [1, 2, 3, 4, 5],
    "time": {"hour": 9, "minute": 0},
    "hour": 9,
    "minute": 0,
}


def _download(request, tries=5):
    """Fetch a file. A busy server (429, 5xx) or a dropped line gets another chance, after 2, 4, 8 and 16 seconds.

    Until 26 December 2026 one 503 among dozens of files ended the whole run. What arrives is still checked against its fingerprint."""
    for again in range(tries):
        try:
            with urllib.request.urlopen(request, timeout=30) as answer:
                return answer.read()
        except urllib.error.URLError as error:
            refused = getattr(error, "code", None)
            if again == tries - 1 or (refused and refused != 429 and refused < 500):
                raise
            time.sleep(2 ** (again + 1))


def _json(value):
    return json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n"


def _sha256(data):
    return hashlib.sha256(data).hexdigest()


def _lf(data):
    return data.replace(b"\r\n", b"\n")


def _kebab(value):
    return re.sub(r"[^a-z0-9]+", "-", str(value).lower()).strip("-")


def _safe_virtual_filename(path):
    name = path.name.removesuffix(".card").removesuffix(".stub")
    if not name.endswith(".py"):
        name += ".py"
    stem = name[:-3]
    if not stem.endswith("_agent"):
        stem += "_agent"
    return stem + ".py"


def _scout_skill_name(identity, prefix="rar"):
    owner, slug = identity.lstrip("@").split("/", 1)
    slug = slug.removesuffix("_agent")
    return f"{prefix}-{_kebab(owner)}-{_kebab(slug)}"


def _stable_workflow_id(identity):
    return _sha256(("rar-scout-workflow/1\n" + identity).encode("utf-8"))[:16]


def _iso_utc(value):
    if not value:
        return DEFAULT_TIMESTAMP
    text = str(value).strip()
    try:
        parsed = datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError:
        return DEFAULT_TIMESTAMP
    parsed = parsed.astimezone(timezone.utc)
    return parsed.strftime("%Y-%m-%dT%H:%M:%S.") + f"{parsed.microsecond // 1000:03d}Z"


def _load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def _load_literal(path, name):
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for node in tree.body:
        if (
            isinstance(node, ast.Assign)
            and len(node.targets) == 1
            and isinstance(node.targets[0], ast.Name)
            and node.targets[0].id == name
        ):
            return ast.literal_eval(node.value)
    raise RuntimeError(f"{path}: missing literal {name}")


def _load_toaster():
    configured = os.environ.get("RAPP_TOASTER_PATH")
    if configured:
        source = Path(configured).expanduser().resolve()
        data = source.read_bytes()
    else:
        request = urllib.request.Request(
            TOASTER_URL,
            headers={"User-Agent": "rar-scout-export/1.0"},
        )
        try:
            data = _download(request)
        except urllib.error.URLError as error:
            raise RuntimeError(f"could not fetch pinned RAPP Toaster: {error}") from error
        temporary = tempfile.NamedTemporaryFile(
            "wb",
            prefix="rapp-toaster-",
            suffix=".py",
            delete=False,
        )
        with temporary:
            temporary.write(data)
        source = Path(temporary.name)

    actual = _sha256(data)
    if actual != TOASTER_SHA256:
        raise RuntimeError(
            "pinned RAPP Toaster failed SHA-256 verification "
            f"(expected {TOASTER_SHA256}, got {actual})"
        )

    spec = importlib.util.spec_from_file_location("_rar_scout_toaster", source)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"could not load RAPP Toaster from {source}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _installer_bytes(filename):
    url, expected = INSTALLERS[filename]
    configured = os.environ.get("RAPP_INSTALLER_DIR")
    if configured:
        data = (Path(configured).expanduser().resolve() / filename).read_bytes()
    else:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "rar-scout-export/1.0"},
        )
        try:
            data = _download(request)
        except urllib.error.URLError as error:
            raise RuntimeError(
                f"could not fetch pinned {filename}: {error}"
            ) from error
    actual = _sha256(data)
    if actual != expected:
        raise RuntimeError(
            f"{filename}: installer hash mismatch {actual} != {expected}"
        )
    return data


def _source_manifest(data):
    tree = ast.parse(data.decode("utf-8"), filename="<agent>")
    for node in tree.body:
        if (
            isinstance(node, ast.Assign)
            and any(
                isinstance(target, ast.Name) and target.id == "__manifest__"
                for target in node.targets
            )
        ):
            value = ast.literal_eval(node.value)
            return value if isinstance(value, dict) else {}
    return {}


def _resolve_registry_source(entry, source_path):
    """Return bytes matching the registry's notarized hash, never drifted bytes."""
    expected = entry.get("_sha256")
    if not expected:
        raise RuntimeError(f"{entry.get('name')}: registry has no _sha256")
    current = source_path.read_bytes()
    current_matches = _sha256(_lf(current)) == expected
    relative = source_path.relative_to(ROOT).as_posix()
    history = subprocess.run(
        ["git", "log", "--format=%H", "--", relative],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    if history.returncode != 0:
        raise RuntimeError(
            f"{entry.get('name')}: could not inspect git history for {relative}"
        )
    for commit in history.stdout.splitlines():
        shown = subprocess.run(
            ["git", "show", f"{commit}:{relative}"],
            cwd=ROOT,
            capture_output=True,
            timeout=60,
            check=False,
        )
        if shown.returncode == 0 and _sha256(_lf(shown.stdout)) == expected:
            return shown.stdout, commit
    if current_matches:
        return current, "working-tree"
    raise RuntimeError(
        f"{entry.get('name')}: no git blob matches notarized hash {expected}"
    )


def _normalized_identifier(value):
    return re.sub(r"[^a-z0-9]+", "", str(value).lower())


class _Unreadable(ValueError):
    """This value only exists once the agent runs."""


def _read(node, env):
    """What a node of the agent's source says, without running it: list(KINDS), "a, " + X and f"up to {MAX}" too."""
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.Name) and node.id in env:
        return env[node.id]
    if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.attr in env:
        return env[node.attr]
    if isinstance(node, (ast.List, ast.Tuple, ast.Set)):
        return [_read(item, env) for item in node.elts]
    if isinstance(node, ast.Dict):
        found = {}
        for key, value in zip(node.keys, node.values):
            try:
                found.update(_read(value, env) if key is None else {_read(key, env): _read(value, env)})
            except _Unreadable:
                pass
        return found
    if isinstance(node, ast.JoinedStr):
        return "".join(str(_read(part.value if isinstance(part, ast.FormattedValue) else part, env)) for part in node.values)
    try:
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
            return _read(node.left, env) + _read(node.right, env)
        if isinstance(node, ast.Subscript):
            return _read(node.value, env)[_read(node.slice, env)]
        if isinstance(node, ast.Call) and len(node.args) == 1 and not node.keywords:
            if isinstance(node.func, ast.Name) and node.func.id in ("list", "tuple", "sorted"):
                return (sorted if node.func.id == "sorted" else list)(_read(node.args[0], env))
            if isinstance(node.func, ast.Attribute) and node.func.attr == "join":
                return _read(node.func.value, env).join(_read(node.args[0], env))
    except (AttributeError, IndexError, KeyError, TypeError) as error:
        raise _Unreadable(str(error)) from error
    raise _Unreadable(type(node).__name__)


def _parameters_in_source(tree, class_name):
    """An agent's parameters where the Toaster could not read them: 33 of 459 skills never said what they take."""
    env = {}
    entry = next((n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == class_name), None)
    for node in [*tree.body, *(entry.body if entry else [])]:
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            try:
                env[node.targets[0].id] = _read(node.value, env)
            except _Unreadable:
                pass
    for scope in filter(None, (entry, tree)):
        for node in ast.walk(scope):
            if not isinstance(node, ast.Dict):
                continue
            for key, value in zip(node.keys, node.values):
                if isinstance(key, ast.Constant) and key.value == "parameters" and isinstance(value, ast.Dict):
                    found = _read(value, env)
                    if isinstance(found.get("properties"), dict) and found["properties"]:
                        return found
    return None


def _public_agent_contract(toaster, raw, manifest):
    """Select the public entrypoint in converged agents with inlined personas."""
    text = raw.decode("utf-8")
    tree = ast.parse(text, filename="<agent>")
    env = {}
    for node in tree.body:
        if (
            isinstance(node, ast.Assign)
            and len(node.targets) == 1
            and isinstance(node.targets[0], ast.Name)
        ):
            try:
                env[node.targets[0].id] = toaster._eval_node(node.value, env)
            except toaster._Unevaluable:
                pass

    candidates = []
    for node in tree.body:
        if not isinstance(node, ast.ClassDef):
            continue
        if node.name == "BasicAgent" or node.name.startswith("_"):
            continue
        perform = next(
            (
                member
                for member in node.body
                if isinstance(member, ast.FunctionDef)
                and member.name == "perform"
            ),
            None,
        )
        if perform is not None:
            candidates.append((node, perform))
    if not candidates:
        return None

    manifest_slug = str(manifest.get("name") or "").split("/", 1)[-1]
    manifest_slug = manifest_slug.removesuffix("_agent")
    display = str(manifest.get("display_name") or "").split("(", 1)[0]
    desired = {
        _normalized_identifier(manifest_slug),
        _normalized_identifier(display),
    }

    scored = []
    for index, (node, perform) in enumerate(candidates):
        self_env = dict(env)
        for member in node.body:
            if (
                isinstance(member, ast.Assign)
                and len(member.targets) == 1
                and isinstance(member.targets[0], ast.Name)
            ):
                try:
                    self_env[member.targets[0].id] = toaster._eval_node(
                        member.value,
                        self_env,
                    )
                except toaster._Unevaluable:
                    pass
            if isinstance(member, ast.FunctionDef) and member.name == "__init__":
                for statement in ast.walk(member):
                    if (
                        isinstance(statement, ast.Assign)
                        and len(statement.targets) == 1
                        and isinstance(statement.targets[0], ast.Attribute)
                        and isinstance(statement.targets[0].value, ast.Name)
                        and statement.targets[0].value.id == "self"
                    ):
                        try:
                            self_env[statement.targets[0].attr] = toaster._eval_node(
                                statement.value,
                                self_env,
                            )
                        except toaster._Unevaluable:
                            pass
        runtime_name = self_env.get("name")
        metadata = self_env.get("metadata")
        metadata = metadata if isinstance(metadata, dict) else {}
        names = {
            _normalized_identifier(node.name.removesuffix("Agent")),
            _normalized_identifier(runtime_name),
            _normalized_identifier(metadata.get("name")),
        }
        score = 100 if desired & names else 0
        score += index
        scored.append((score, node, perform, runtime_name, metadata))

    _, node, perform, runtime_name, metadata = max(
        scored,
        key=lambda item: item[0],
    )
    parameters = metadata.get("parameters")
    if not isinstance(parameters, dict) or not parameters.get("properties"):
        parameters = (
            _parameters_in_source(tree, node.name)
            or parameters
            or {"type": "object", "properties": {}, "required": []}
        )
    return {
        "name": (
            runtime_name
            if isinstance(runtime_name, str) and runtime_name
            else node.name.removesuffix("Agent")
        ),
        "description": (
            metadata.get("description")
            or manifest.get("description")
            or ""
        ),
        "parameters": parameters,
        "class_name": node.name,
        "perform": ast.get_source_segment(text, perform),
    }


def _host_dependencies(source, manifest):
    """What only the program around the agent could bring. The runner brings a Brainstem's store, and no more."""
    brought = {"azure_file_storage", "dynamics_storage", "storage_factory"}
    wanted = {
        f"utils.{name}"
        for name in re.findall(r"^\s*(?:from|import)\s+utils\.(\w+)", source, re.MULTILINE)
        if name not in brought
    }
    wanted.update(f"env:{name}" for name in manifest.get("requires_env", []) if name)
    return sorted(wanted)


def _python_modules(source):
    """What the agent imports that neither Python nor the runner brings. Only the runner knows whether it is there."""
    brought = {"agents", "basic_agent", "utils", "openrappter", "pyodide", "js", "__future__"}
    wanted = set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            wanted.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and not node.level and node.module:
            wanted.add(node.module.split(".")[0])
    return sorted(wanted - brought - set(sys.stdlib_module_names))


def _programs(source):
    """Programs the agent starts by name, but for those that every computer has."""
    everywhere = {"bash", "caffeinate", "codesign", "curl", "ditto", "hdiutil", "open", "pac.cmd", "powershell", "ps",
                  "python3", "screencapture", "ssh", "sysctl", "tar", "taskkill"}
    found = set()
    for node in ast.walk(ast.parse(source)):
        if not isinstance(node, ast.Call) or not node.args:
            continue
        called = node.func.attr if isinstance(node.func, ast.Attribute) else getattr(node.func, "id", "")
        first = node.args[0]
        if called in ("run", "Popen", "call", "check_call", "check_output") and isinstance(first, ast.List) and first.elts:
            first = first.elts[0]
        elif called != "which":
            continue
        if isinstance(first, ast.Constant) and isinstance(first.value, str) and "/" not in first.value:
            found.add(first.value)
    return sorted(found - everywhere)


def _model_settings(source):
    """The settings an agent looks at to find an AI model. Without one of them it has nobody to ask."""
    return [
        name
        for name in ("RAPP_BRAINSTEM_URL", "OPENAI_API_KEY", "AZURE_OPENAI_ENDPOINT", "ANTHROPIC_API_KEY")
        if re.search(rf"[\"']{name}[\"']", source)
    ]


def _example(schema, *given):
    """Arguments to try it with: the first given ones that it takes, or what it can't do without, in < >."""
    fields = schema.get("properties") or {}
    required = schema.get("required") or []
    for arguments in given:
        if arguments and set(required) <= set(arguments) and (not fields or set(arguments) <= set(fields)):
            return arguments
    example = {}
    for name in required:
        field = fields.get(name) if isinstance(fields.get(name), dict) else {}
        kind = field.get("type")
        example[name] = (
            field["enum"][0] if field.get("enum")
            else field["default"] if "default" in field
            else {"integer": 1, "number": 1, "boolean": True, "array": [], "object": {}}.get(kind, f"<{name.replace('_', ' ')}>")
        )
    return example


def _notes(identity):
    """What people wrote down about a skill: what it does in plain words, what it needs, what to try first."""
    global _NOTES
    if _NOTES is None:
        asks = json.loads((ROOT / "state" / "asks.json").read_text(encoding="utf-8"))
        _NOTES = (asks.get("cards") or {}, asks.get("skills") or {})
    cards, skills = _NOTES
    return {**{key: value for key, value in cards.get(identity, {}).items() if key in ("say", "needs")}, **skills.get(identity, {})}


_NOTES = None


def _skill_page(toasted, identity, linked_name, version, manifest, schema, words, example):
    """The SKILL.md an AI reads each time it uses the skill: what it does, what it needs, how to run it.

    The Toaster's own page carries the whole agent twice, as code and as a capsule. Half of those pages were longer
    than 29,000 characters, and an AI that had never seen RAR was cut off in the middle of how to run it. That page
    is still in the folder, as rapp/toasted.md."""
    home = manifest.get("source") or {}
    home = home if home.get("aggregated") else {}
    notes = _notes(identity)
    say = " ".join(str(notes.get("say") or manifest.get("description") or "").split())
    line = json.dumps(example, ensure_ascii=False)
    fill_in = " Put the real thing in place of the words in `< >`." if re.search(r"<[^<>]+>", line) else ""
    parts = [f"# {str(manifest.get('display_name') or linked_name.removesuffix('.py')).strip()}", say]
    if home:
        parts.append(
            f"**This skill lives in {home['source_name']}: <{home['upstream_url']}>. Take it from there.** This folder is "
            "RAR's signpost to it, with a short checklist of RAR's own for this kind of work."
        )
    facts = [f"- **{label}:** {notes[label.lower()]}" for label in ("Needs", "Sends", "Keeps") if notes.get(label.lower())]
    if facts:
        parts.append("\n".join(facts))
    parts.append(f"""## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py {shlex.quote(line)}
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.{fill_in}

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `{linked_name}`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.""")
    if (schema or {}).get("properties"):
        parts.append("## What it takes\n\n```json\n" + json.dumps(schema, indent=2, sort_keys=True, ensure_ascii=False) + "\n```")
    words = str(words or "").strip()
    if words and not home and " ".join(words.split()) != say:
        parts.append("## From its maker\n\n" + words)
    parts.append(f"""## In this folder

`{linked_name}` is `{identity}` {version} from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.""")
    return toasted[: toasted.index("\n---\n", 4) + 5] + "\n" + "\n\n".join(parts) + "\n"


def _write_skill_bundle(
    destination,
    toaster,
    runner_template,
    *,
    identity,
    raw,
    virtual_filename,
    expected_sha256,
    scout_name,
    source_kind,
    source_commit=None,
    channel="native",
):
    normalized = _lf(raw)
    actual = _sha256(normalized)
    if expected_sha256 and actual != expected_sha256:
        raise RuntimeError(
            f"{identity}: source hash mismatch {actual} != {expected_sha256}"
        )

    rci = toaster.read_agent(raw, virtual_filename)
    restored = toaster.restore(rci, "agent")
    if restored != raw:
        raise RuntimeError(f"{identity}: Toaster did not preserve source bytes")
    manifest = _source_manifest(raw)
    public_contract = _public_agent_contract(toaster, raw, manifest)
    if public_contract:
        rci["name"] = public_contract["name"]
        rci["description"] = public_contract["description"]
        rci["parameters"] = public_contract["parameters"]
        rci["impl"] = {
            **(rci.get("impl") or {}),
            "class": public_contract["class_name"],
            "perform": public_contract["perform"],
        }

    example_call = manifest.get("example_call")
    example_args = (
        example_call.get("args") or {}
        if isinstance(example_call, dict)
        else {}
    )
    rci["slug"] = scout_name
    platform = dict(rci.get("platform") or {})
    metadata = dict(platform.get("metadata") or {})
    metadata.update({
        "projection": "rar-scout/1.0",
        "rar_agent": identity,
        "rar_sha256": actual,
        "source_kind": source_kind,
        "source_commit": source_commit,
    })
    platform["metadata"] = metadata
    rci["platform"] = platform
    toasted = toaster.write_skill(rci)
    schema = rci.get("parameters") or {"type": "object", "properties": {}}
    version = str(manifest.get("version") or rci.get("version") or "0.0.0")
    skill_bytes = _skill_page(
        toasted.decode("utf-8"),
        identity,
        virtual_filename,
        version,
        manifest,
        schema,
        rci.get("instructions"),
        _example(schema, _notes(identity).get("try"), example_args),
    ).encode("utf-8")
    skill_dir = destination / "skills" / scout_name
    lock_dir = skill_dir / "rapp"
    lock_dir.mkdir(parents=True)
    (skill_dir / "SKILL.md").write_bytes(skill_bytes)
    (skill_dir / virtual_filename).write_bytes(raw)
    (lock_dir / "toasted.md").write_bytes(toasted)

    source_text = raw.decode("utf-8")
    lock = {
        "schema": LOCK_SCHEMA,
        "agent": identity,
        "version": version,
        "agent_file": virtual_filename,
        "agent_sha256": actual,
        "digest_algorithm": "sha256-lf-v1",
        "manifest": manifest,
        "tool_schema": schema,
        "host_dependencies": _host_dependencies(source_text, manifest),
        "python_modules": _python_modules(source_text),
        "programs": _programs(source_text),
        "model_settings": _model_settings(source_text),
        "runtime_name": rci.get("name"),
        "entry_class": (
            public_contract["class_name"]
            if public_contract
            else (rci.get("impl") or {}).get("class")
        ),
    }
    (lock_dir / "agent.lock.json").write_text(
        _json(lock),
        encoding="utf-8",
        newline="\n",
    )
    scripts_dir = skill_dir / "scripts"
    scripts_dir.mkdir()
    runner = scripts_dir / "run_agent.py"
    runner.write_text(runner_template, encoding="utf-8", newline="\n")
    runner.chmod(runner.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)

    return {
        "identity": identity,
        "skill_name": scout_name,
        "source_kind": source_kind,
        "source_commit": source_commit,
        "source_sha256": actual,
        "skill_sha256": _sha256(skill_bytes),
        "linked_agent": virtual_filename,
        "requires_env": manifest.get("requires_env", []),
        "description": rci.get("description") or "",
        "parameters": rci.get("parameters") or {},
        "example_args": example_args,
        "version": version,
        "channel": channel,
        "_skill_dir": str(skill_dir),
    }


def _is_workflow_capability(entry):
    tags = {_kebab(tag) for tag in entry.get("tags", [])}
    stem = Path(entry.get("_file") or "").name.lower()
    name = str(entry.get("name") or "").lower()
    return (
        "rapplication" in tags
        or "factory" in stem
        or "factory" in name
        or any("factory" in tag for tag in tags)
    )


def _skill_channel(identity):
    if identity.startswith("@cat-agent-skills/"):
        return "powercat"
    if identity.startswith("@cowork-cookbook/"):
        return "cowork-cookbook"
    return "native"


def _workflow_prompt(record, example_args):
    args_text = json.dumps(example_args or {}, indent=2, sort_keys=True)
    return (
        f"Use the imported Scout skill `{record['skill_name']}`. "
        f"It is the reversible Toasted projection of `{record['identity']}`.\n\n"
        "Run its checksum-verified `scripts/run_agent.py`; do not recreate or "
        "paraphrase the Python behavior. Use these starting arguments:\n\n"
        f"```json\n{args_text}\n```\n\n"
        "If a value is still a placeholder or a required input is missing, "
        "stop and report the exact missing field instead of inventing data. "
        "Return only the canonical agent result."
    )


def _workflow_json(record, source_entry, lifecycle, override=None):
    override = override or {}
    identity = record["identity"]
    lifecycle_entry = lifecycle.get(identity) or {}
    created_at = _iso_utc(
        source_entry.get("_added_at")
        or source_entry.get("added_at")
        or lifecycle_entry.get("created_at")
    )
    updated_at = _iso_utc(
        lifecycle_entry.get("updated_at")
        or source_entry.get("_added_at")
        or source_entry.get("added_at")
    )
    example_args = override.get("example_args", record.get("example_args") or {})
    display = (
        override.get("name")
        or source_entry.get("display_name")
        or source_entry.get("name")
        or identity
    )
    return {
        "schedule": DEFAULT_SCHEDULE,
        "id": _stable_workflow_id(identity),
        "name": str(display),
        "description": (
            f"Disabled Scout workflow projected from {identity} "
            f"({record['version']}). Edit inputs or schedule before enabling."
        ),
        "steps": [{
            "id": "1",
            "label": f"Run {record['skill_name']}",
            "prompt": _workflow_prompt(record, example_args),
        }],
        "enabled": False,
        "createdAt": created_at,
        "updatedAt": updated_at,
        "triggerType": "schedule",
        "lastExecutedAt": None,
        "skillNames": [record["skill_name"]],
        "teamsNotify": "auto",
    }


def _render_root_foundation(toaster):
    raw = FOUNDATION_AGENT.read_bytes()
    legacy_rci = toaster.read_agent(raw, FOUNDATION_AGENT.name)
    legacy_skill = toaster.write_skill(legacy_rci)
    if toaster.restore(legacy_rci, "agent") != raw:
        raise RuntimeError("rapp_skill.md did not preserve rapp_skill_agent.py")

    plural_rci = toaster.read_agent(raw, FOUNDATION_AGENT.name)
    plural_rci["slug"] = "rapp-skills"
    platform = dict(plural_rci.get("platform") or {})
    metadata = dict(platform.get("metadata") or {})
    metadata.update({
        "projection": "rapp-capability-interchange/1.0",
        "canonical_agent": FOUNDATION_AGENT.name,
    })
    platform["metadata"] = metadata
    plural_rci["platform"] = platform
    plural_skill = toaster.write_skill(plural_rci)
    if toaster.restore(plural_rci, "agent") != raw:
        raise RuntimeError("rapp_skills.md did not preserve rapp_skill_agent.py")
    return legacy_skill, plural_skill


def _federated_unfetchable_reason(entry):
    """A store entry without a singleton address (e.g. a newer store schema) is
    skipped with a reason instead of failing the whole daily refresh."""
    if not str(entry.get("singleton_url") or "").strip():
        if str(entry.get("application_schema") or "").startswith("rapp-application/2"):
            return "complete application: installs as a whole package (egg), not a single-file skill"
        return "federated rapplication has no singleton_url to fetch"
    return None


def _fetch_federated(entry):
    request = urllib.request.Request(
        entry["singleton_url"],
        headers={"User-Agent": "rar-scout-export/1.0"},
    )
    try:
        raw = _download(request)
    except urllib.error.URLError as error:
        raise RuntimeError(f"{entry['id']}: fetch failed: {error}") from error
    actual = _sha256(_lf(raw))
    expected = entry.get("singleton_sha256")
    if actual != expected:
        raise RuntimeError(
            f"{entry['id']}: singleton hash mismatch {actual} != {expected}"
        )
    return raw


def _compare_trees(expected, actual):
    expected_files = {
        path.relative_to(expected): path
        for path in expected.rglob("*")
        if path.is_file()
    }
    actual_files = {
        path.relative_to(actual): path
        for path in actual.rglob("*")
        if path.is_file()
    } if actual.exists() else {}
    differences = []
    for relative in sorted(set(expected_files) | set(actual_files)):
        if relative not in expected_files:
            differences.append(f"extra: {relative}")
        elif relative not in actual_files:
            differences.append(f"missing: {relative}")
        elif expected_files[relative].read_bytes() != actual_files[relative].read_bytes():
            differences.append(f"changed: {relative}")
    return differences


def _directory_size(path):
    return sum(item.stat().st_size for item in path.rglob("*") if item.is_file())


def _copy_skill(record, destination):
    source = Path(record["_skill_dir"])
    target = destination / "skills" / record["skill_name"]
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(source, target)
    return target


def _catalog_files(skill_dir, scout_relative):
    files = []
    for path in sorted(item for item in skill_dir.rglob("*") if item.is_file()):
        relative = path.relative_to(skill_dir).as_posix()
        published = f"{scout_relative}/{relative}"
        files.append({
            "path": relative,
            "sha256": _sha256(path.read_bytes()),
            "url": f"{RAW_BASE}/{published}",
        })
    return files


def _previous_bundle_assignment():
    """Which bundle each skill sits in today, from the published catalog (empty on a first build)."""
    try:
        catalog = json.loads(
            (OUTPUT / "catalog" / "catalog.json").read_text(encoding="utf-8")
        )
        return {
            skill["skill_name"]: skill["bundle"]
            for skill in catalog.get("skills", [])
            if isinstance(skill.get("bundle"), str)
        }
    except (OSError, ValueError, KeyError, TypeError):
        return {}


def _place_in_bundles(channel, sized_records, previous):
    """Bundle number -> records. A skill keeps its bundle; new ones fill free places, then new bundles."""
    placed = {}
    sizes = {}
    waiting = []
    for record, size in sorted(
        sized_records,
        key=lambda item: item[0]["skill_name"],
    ):
        home = previous.get(record["skill_name"], "")
        match = re.fullmatch(re.escape(channel) + r"-(\d+)", home)
        index = int(match.group(1)) if match else 0
        if (
            index
            and len(placed.get(index, [])) < MAX_BUNDLE_SKILLS
            and sizes.get(index, 0) + size <= MAX_BUNDLE_BYTES
        ):
            placed.setdefault(index, []).append(record)
            sizes[index] = sizes.get(index, 0) + size
        else:
            waiting.append((record, size))
    index = 1
    for record, size in waiting:
        while (
            len(placed.get(index, [])) >= MAX_BUNDLE_SKILLS
            or (index in placed and sizes[index] + size > MAX_BUNDLE_BYTES)
        ):
            index += 1
        placed.setdefault(index, []).append(record)
        sizes[index] = sizes.get(index, 0) + size
    return placed


def _publish_skill_bundles(staging, records):
    bundles = []
    foundation = next(
        record for record in records if record["channel"] == "starter"
    )
    starter = staging / "starter"
    foundation_dir = _copy_skill(foundation, starter)
    installer_dir = foundation_dir / "installer"
    installer_dir.mkdir()
    for filename in sorted(INSTALLERS):
        path = installer_dir / filename
        path.write_bytes(_installer_bytes(filename))
        if filename.endswith(".sh"):
            path.chmod(0o755)
    foundation_relative = (
        f"starter/skills/{foundation['skill_name']}"
    )
    foundation["bundle"] = "starter"
    foundation["import_url"] = f"{TREE_BASE}/starter"
    foundation["files"] = _catalog_files(
        foundation_dir,
        foundation_relative,
    )
    bundles.append({
        "id": "starter",
        "channel": "starter",
        "import_url": f"{TREE_BASE}/starter",
        "skills": [foundation["skill_name"]],
        "files": len(foundation["files"]),
        "bytes": _directory_size(foundation_dir),
    })
    (starter / "README.md").write_text(
        "# RAPP Scout starter\n\n"
        "Import this directory in Microsoft Scout to install the Toasted "
        "`rapp-skills` manager and Brainstem bridge.\n",
        encoding="utf-8",
        newline="\n",
    )
    plugin_dir = starter / ".claude-plugin"
    plugin_dir.mkdir()
    (plugin_dir / "plugin.json").write_text(
        _json({
            "name": "rapp",
            "version": foundation["version"],
            "description": (
                "RAR catalog, reversible Toasted skills, manual exports, and "
                "a pinned local RAPP Brainstem bootstrap for Scout and "
                "GitHub Copilot CLI."
            ),
            "author": {
                "name": "RAPP Agent Registry",
                "url": "https://github.com/kody-w/RAR",
            },
            "homepage": "https://kody-w.github.io/RAR/",
            "repository": "https://github.com/kody-w/RAR",
            "license": "MIT",
            "keywords": [
                "rapp",
                "rar",
                "brainstem",
                "scout",
                "copilot-cli",
                "agent-skills",
            ],
        }),
        encoding="utf-8",
        newline="\n",
    )

    by_channel = {}
    for record in records:
        if record["channel"] == "starter":
            continue
        by_channel.setdefault(record["channel"], []).append(record)

    previous = _previous_bundle_assignment()
    for channel in sorted(by_channel):
        # A bundle's address is published (people import it by URL), so a skill keeps the
        # bundle it already has. New skills take the free places, then new bundles at the
        # end. Packing alphabetically from scratch moved 202 of 247 skills when 150 were added.
        placed = _place_in_bundles(
            channel,
            [
                (record, _directory_size(Path(record["_skill_dir"])))
                for record in by_channel[channel]
            ],
            previous,
        )

        for index in sorted(placed):
            group = sorted(placed[index], key=lambda item: item["skill_name"])
            bundle_id = f"{channel}-{index:02d}"
            root = staging / "bundles" / bundle_id
            total_bytes = 0
            total_files = 0
            for record in group:
                copied = _copy_skill(record, root)
                relative = (
                    f"bundles/{bundle_id}/skills/"
                    f"{record['skill_name']}"
                )
                record["bundle"] = bundle_id
                record["import_url"] = (
                    f"{TREE_BASE}/bundles/{bundle_id}"
                )
                record["files"] = _catalog_files(copied, relative)
                total_bytes += _directory_size(copied)
                total_files += len(record["files"])
            (root / "README.md").write_text(
                f"# RAR Scout bundle: {bundle_id}\n\n"
                f"Channel: `{channel}`. Skills: {len(group)}. "
                "Import this directory in Microsoft Scout.\n",
                encoding="utf-8",
                newline="\n",
            )
            bundles.append({
                "id": bundle_id,
                "channel": channel,
                "import_url": f"{TREE_BASE}/bundles/{bundle_id}",
                "skills": [
                    record["skill_name"] for record in group
                ],
                "files": total_files,
                "bytes": total_bytes,
            })
    return bundles


def _publish_workflow_bundles(staging, pending_workflows):
    published = []
    for record, workflow in sorted(
        pending_workflows,
        key=lambda item: item[0]["skill_name"],
    ):
        bundle_id = record["skill_name"]
        root = staging / "workflows" / bundle_id
        root.mkdir(parents=True)
        filename = f"workflow--{bundle_id}.json"
        (root / filename).write_text(
            _json(workflow),
            encoding="utf-8",
            newline="\n",
        )
        _copy_skill(record, root)
        (root / "README.md").write_text(
            f"# Scout workflow: {workflow['name']}\n\n"
            "This import directory contains exactly one disabled workflow "
            "and its one reversible Toasted companion skill.\n",
            encoding="utf-8",
            newline="\n",
        )
        published.append({
            "identity": record["identity"],
            "file": filename,
            "id": workflow["id"],
            "skill_name": record["skill_name"],
            "import_url": f"{TREE_BASE}/workflows/{bundle_id}",
        })
    return published


def build(check=False):
    config = _load_json(CONFIG_PATH)
    registry = _load_json(REGISTRY_PATH).get("agents", [])
    federation = _load_json(FEDERATION_PATH).get("rapplications", [])
    aggregated = _load_json(AGGREGATED_PATH).get("items", [])
    lifecycle = _load_json(LIFECYCLE_PATH)
    toaster = _load_toaster()
    runner_template = RUNNER_SOURCE.read_text(encoding="utf-8")
    overrides = config.get("workflow_overrides") or {}

    with tempfile.TemporaryDirectory(prefix=".scout-build-", dir=ROOT) as temp:
        staging = Path(temp) / "scout"
        pool = Path(temp) / "pool"
        (pool / "skills").mkdir(parents=True)
        records = []
        pending_workflows = []
        skipped = []

        legacy_foundation_skill, foundation_skill = _render_root_foundation(
            toaster
        )
        foundation = _write_skill_bundle(
            pool,
            toaster,
            runner_template,
            identity="@kody-w/rapp_skill_agent",
            raw=FOUNDATION_AGENT.read_bytes(),
            virtual_filename=FOUNDATION_AGENT.name,
            expected_sha256=_sha256(_lf(FOUNDATION_AGENT.read_bytes())),
            scout_name="rapp-skills",
            source_kind="foundation",
            source_commit=None,
            channel="starter",
        )
        records.append(foundation)

        if config.get("include_registry_agents", True):
            for entry in sorted(registry, key=lambda item: item.get("name", "")):
                identity = entry.get("name")
                source_path = ROOT / str(entry.get("_file") or "")
                if identity == "@rapp/basic_agent":
                    skipped.append({
                        "identity": identity,
                        "reason": "infrastructure base class, not a callable agent",
                    })
                    continue
                if source_path.name.endswith(".stub"):
                    skipped.append({
                        "identity": identity,
                        "reason": "gated stub has no public executable bytes",
                    })
                    continue
                if not identity or not source_path.is_file():
                    raise RuntimeError(f"registry source missing: {identity} {source_path}")
                raw, source_commit = _resolve_registry_source(entry, source_path)
                record = _write_skill_bundle(
                    pool,
                    toaster,
                    runner_template,
                    identity=identity,
                    raw=raw,
                    virtual_filename=_safe_virtual_filename(source_path),
                    expected_sha256=entry.get("_sha256"),
                    scout_name=_scout_skill_name(identity),
                    source_kind="rar-agent",
                    source_commit=source_commit,
                    channel=_skill_channel(identity),
                )
                records.append(record)
                if _is_workflow_capability(entry):
                    workflow = _workflow_json(
                        record,
                        entry,
                        lifecycle,
                        overrides.get(identity),
                    )
                    pending_workflows.append((record, workflow))

            registry_names = {
                entry.get("name") for entry in registry
            }
            for item in aggregated:
                reference = str(item.get("ref") or "").strip()
                if (
                    reference.startswith("@cat-agent-skills/")
                    and reference not in registry_names
                ):
                    skipped.append({
                        "identity": reference,
                        "aggregate_id": item.get("source_slug"),
                        "reason": (
                            "aggregated PowerCAT entry has no notarized RAR "
                            "container agent to Toast reversibly"
                        ),
                    })
                elif (
                    reference.startswith("@cowork-cookbook/")
                    and reference not in registry_names
                ):
                    skipped.append({
                        "identity": reference,
                        "aggregate_id": item.get("source_slug"),
                        "reason": (
                            "aggregated Cowork Cookbook recipe is not notarized "
                            "in RAR yet"
                        ),
                    })

        if config.get("include_federated_rapplications", True):
            excluded_federation = config.get("exclude_federation") or {}
            for entry in sorted(federation, key=lambda item: item.get("id", "")):
                identity = str(entry.get("manifest_name") or "").strip()
                if entry.get("id") in excluded_federation:
                    skipped.append({
                        "identity": identity or entry.get("id"),
                        "federation_id": entry.get("id"),
                        "reason": excluded_federation[entry["id"]],
                    })
                    continue
                if entry.get("access") != "public":
                    skipped.append({
                        "identity": identity or entry.get("id"),
                        "federation_id": entry.get("id"),
                        "reason": "federated rapplication is not public",
                    })
                    continue
                unfetchable = _federated_unfetchable_reason(entry)
                if unfetchable:
                    skipped.append({
                        "identity": identity or entry.get("id"),
                        "federation_id": entry.get("id"),
                        "reason": unfetchable,
                    })
                    continue
                raw = _fetch_federated(entry)
                source_manifest = _source_manifest(raw)
                identity = identity or str(
                    source_manifest.get("name") or ""
                ).strip()
                if not identity.startswith("@") or "/" not in identity:
                    identity = f"@rapp-store/{_kebab(entry.get('id') or 'rapplication')}"
                record = _write_skill_bundle(
                    pool,
                    toaster,
                    runner_template,
                    identity=identity,
                    raw=raw,
                    virtual_filename=_safe_virtual_filename(
                        Path(urllib.parse.urlsplit(entry["singleton_url"]).path)
                    ),
                    expected_sha256=entry.get("singleton_sha256"),
                    scout_name=_scout_skill_name(identity, prefix="rappstore"),
                    source_kind="federated-rapplication",
                    source_commit=None,
                    channel="rapplications",
                )
                record["federation_id"] = entry.get("id")
                records.append(record)
                source_entry = {
                    "name": entry.get("name"),
                    "display_name": entry.get("name"),
                    "version": entry.get("version"),
                    "tags": entry.get("tags") or ["rapplication"],
                }
                workflow = _workflow_json(
                    record,
                    source_entry,
                    lifecycle,
                    overrides.get(identity),
                )
                pending_workflows.append((record, workflow))

        skill_names = [record["skill_name"] for record in records]
        if len(skill_names) != len(set(skill_names)):
            raise RuntimeError("generated Scout skill names are not unique")
        bundles = _publish_skill_bundles(staging, records)
        workflows = _publish_workflow_bundles(
            staging,
            pending_workflows,
        )
        workflow_ids = [workflow["id"] for workflow in workflows]
        if len(workflow_ids) != len(set(workflow_ids)):
            raise RuntimeError("generated Scout workflow IDs are not unique")

        public_records = []
        for record in records:
            public_records.append({
                key: value
                for key, value in record.items()
                if not key.startswith("_")
            })

        catalog = staging / "catalog"
        catalog.mkdir()
        (catalog / "catalog.json").write_text(
            _json({
                "schema": "rar-scout-catalog/1.0",
                "toaster": {
                    "commit": TOASTER_COMMIT,
                    "sha256": TOASTER_SHA256,
                },
                "skills": sorted(
                    public_records,
                    key=lambda item: item["skill_name"],
                ),
                "bundles": sorted(
                    bundles,
                    key=lambda item: item["id"],
                ),
                "workflows": sorted(workflows, key=lambda item: item["file"]),
                "skipped": sorted(
                    skipped,
                    key=lambda item: str(item.get("identity") or ""),
                ),
            }),
            encoding="utf-8",
            newline="\n",
        )
        (catalog / "README.md").write_text(
            "# RAR Scout catalog\n\n"
            "The machine catalog is `catalog.json`. Each `import_url` points "
            "to a bounded Scout-compatible directory.\n",
            encoding="utf-8",
            newline="\n",
        )
        (staging / "README.md").write_text(
            "# RAR skills and workflows for Microsoft Scout\n\n"
            "Copilot plugin install:\n\n"
            "```text\n"
            "copilot plugin marketplace add kody-w/RAR\n"
            "copilot plugin install rapp@rar\n"
            "```\n\n"
            "Start with the Toasted RAPP skill manager:\n\n"
            "```text\n"
            "https://github.com/kody-w/RAR/tree/main/scout/starter\n"
            "```\n\n"
            "The manager hotloads verified skills into `~/.copilot/skills`, "
            "which Microsoft Scout can read in place. Bounded GitHub-import "
            "shards live under `bundles/`; each factory or rapplication "
            "workflow has an isolated directory under `workflows/` containing "
            "only that workflow and its companion skill. See "
            "`catalog/catalog.json` for every import URL.\n\n"
            f"Generated: {len(records)} reversible Toasted skill(s), "
            f"{len(bundles)} bounded skill bundle(s), and {len(workflows)} "
            "disabled workflow template(s). Canonical RAR agent bytes remain "
            "under `agents/`; `scout/` is removable compatibility output.\n",
            encoding="utf-8",
            newline="\n",
        )

        if check:
            differences = _compare_trees(staging, OUTPUT)
            root_expected = foundation_skill
            if not FOUNDATION_SKILL.exists():
                differences.append("missing: rapp_skills.md")
            elif FOUNDATION_SKILL.read_bytes() != root_expected:
                differences.append("changed: rapp_skills.md")
            if not LEGACY_FOUNDATION_SKILL.exists():
                differences.append("missing: rapp_skill.md")
            elif LEGACY_FOUNDATION_SKILL.read_bytes() != legacy_foundation_skill:
                differences.append("changed: rapp_skill.md")
            if differences:
                print("Scout export drift:")
                for difference in differences[:100]:
                    print("  " + difference)
                if len(differences) > 100:
                    print(f"  ... {len(differences) - 100} more")
                return 1
            print(
                f"Scout export is current: {len(records)} skills, "
                f"{len(workflows)} workflows, {len(skipped)} skipped"
            )
            return 0

        if OUTPUT.exists():
            shutil.rmtree(OUTPUT)
        shutil.copytree(staging, OUTPUT)
        FOUNDATION_SKILL.write_bytes(foundation_skill)
        LEGACY_FOUNDATION_SKILL.write_bytes(legacy_foundation_skill)
        print(
            f"Built Scout export: {len(records)} skills, "
            f"{len(workflows)} workflows, {len(skipped)} skipped"
        )
        return 0


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--check",
        action="store_true",
        help="compare generated output without modifying scout/",
    )
    args = parser.parse_args(argv)
    return build(check=args.check)


if __name__ == "__main__":
    raise SystemExit(main())
