#!/usr/bin/env python3
"""Checksum-pinned runner copied into every generated RAR Scout skill."""

from __future__ import annotations

import asyncio
import hashlib
import importlib.util
import inspect
import json
import os
import platform
import shutil
import sys
import types
from pathlib import Path


sys.dont_write_bytecode = True

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
LOCK_PATH = ROOT / "rapp" / "agent.lock.json"


def fail(code, message):
    print(message, file=sys.stderr)
    raise SystemExit(code)


def load_lock():
    try:
        lock = json.loads(LOCK_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        fail(6, f"RAPP_UNAVAILABLE:bundle-unreadable ({error})")
    required = {
        "agent",
        "agent_file",
        "agent_sha256",
        "entry_class",
        "tool_schema",
    }
    missing = sorted(required - set(lock))
    if missing:
        fail(6, "RAPP_UNAVAILABLE:lock-missing-" + ",".join(missing))
    return lock


def agent_path(lock):
    relative = Path(str(lock["agent_file"]))
    candidate = (ROOT / relative).resolve()
    if (
        relative.is_absolute()
        or ".." in relative.parts
        or ROOT != candidate
        and ROOT not in candidate.parents
    ):
        fail(6, "RAPP_UNAVAILABLE:agent-path-escapes-bundle")
    if not candidate.is_file():
        fail(6, "RAPP_UNAVAILABLE:agent-missing")
    return candidate


def verify(lock, path):
    actual = hashlib.sha256(
        path.read_bytes().replace(b"\r\n", b"\n")
    ).hexdigest()
    expected = str(lock["agent_sha256"])
    if actual != expected:
        fail(
            3,
            "RAPP_UNAVAILABLE:integrity-mismatch "
            f"expected={expected[:12]} actual={actual[:12]}",
        )


def install_shims():
    class BasicAgent:
        def __init__(self, name=None, metadata=None):
            if name is not None:
                self.name = name
            if metadata is not None:
                self.metadata = metadata

        def perform(self, **kwargs):
            return "Not implemented."

        def system_context(self):
            return None

        def to_tool(self):
            return {
                "type": "function",
                "function": {
                    "name": self.name,
                    "description": self.metadata.get("description", ""),
                    "parameters": self.metadata.get("parameters", {}),
                },
            }

    class Name(str):
        """A file name in the store. A Brainstem on Azure lists objects with a .name, so this has one as well."""

        name = property(str)

    class Storage:
        """The store that a Brainstem gives its agents, kept in ~/.rapp/storage on this computer.

        A Brainstem on your own computer takes "folder/name" in one piece, one on Azure takes folder and name apart.
        Both ways work here: a skill that used the second one said "saved" and had lost what it was given."""

        def __init__(self, share_name=None, **_):
            self.base = (Path.home() / ".rapp" / "storage").resolve()
            if str(share_name or "").strip():
                self.base /= "share-" + hashlib.sha256(str(share_name).strip().lower().encode()).hexdigest()[:16]
            self.set_memory_context()

        def set_memory_context(self, user_guid=None):
            whole = user_guid in (None, "", "c0p110t0-aaaa-bbbb-cccc-123456789abc")
            self.current_guid = None if whole else str(user_guid)
            self.memory_file = "shared_memories/memory.json" if whole else f"memory/{user_guid}/user_memory.json"
            self.path(self.memory_file)
            return True

        def path(self, name=None, inside=None):
            found = (self.base / str(name or self.memory_file) / str(inside or "")).resolve()
            if self.base != found and self.base not in found.parents:
                raise ValueError(f"outside the store: {name}")
            return found

        def read_file(self, file_path, name=None):
            found = self.path(file_path, name)
            if not found.is_file():
                return None
            kept = found.read_bytes()
            try:
                return kept.decode("utf-8")
            except UnicodeDecodeError:
                return kept   # a picture or a PDF

        def write_file(self, file_path, content, *more):
            name, content = (content, more[0]) if more else (None, content)
            found = self.path(file_path, name)
            found.parent.mkdir(parents=True, exist_ok=True)
            found.write_bytes(content if isinstance(content, bytes) else str(content).encode("utf-8"))
            return True

        def read_json(self, file_path=None):
            try:
                return json.loads(self.read_file(file_path) or "{}")
            except ValueError:
                return {}

        def write_json(self, data, file_path=None):
            return self.write_file(file_path, json.dumps(data, indent=2, default=str))

        def update_json(self, update_fn, file_path=None):
            data = update_fn(json.loads(self.read_file(file_path) or "{}"))
            self.write_json(data, file_path)
            return data

        def list_files(self, directory="", *_):
            found = self.path(directory or ".")
            return [Name(name) for name in sorted(entry.name for entry in found.iterdir())] if found.is_dir() else []

        def ensure_directory_exists(self, directory, *_):
            self.path(directory).mkdir(parents=True, exist_ok=True)
            return True

        def delete_file(self, file_path, name=None):
            found = self.path(file_path, name)
            return found.is_file() and found.unlink() is None

        def file_exists(self, file_path, name=None):
            return self.path(file_path, name).exists()

    utils = types.ModuleType("utils")
    utils.__path__ = []
    sys.modules.setdefault("utils", utils)
    for name, attribute, value in (
        ("azure_file_storage", "AzureFileStorageManager", Storage),
        ("dynamics_storage", "DynamicsStorageManager", Storage),
        ("storage_factory", "get_storage_manager", Storage),
    ):
        module = types.ModuleType("utils." + name)
        setattr(module, attribute, value)
        setattr(utils, name, module)
        sys.modules.setdefault("utils." + name, module)

    package = types.ModuleType("agents")
    package.__path__ = []
    module = types.ModuleType("agents.basic_agent")
    module.BasicAgent = BasicAgent
    flat = types.ModuleType("basic_agent")
    flat.BasicAgent = BasicAgent
    sys.modules.setdefault("agents", package)
    sys.modules.setdefault("agents.basic_agent", module)
    sys.modules.setdefault("basic_agent", flat)


def load_agent(lock, path):
    install_shims()
    spec = importlib.util.spec_from_file_location(
        "rar_scout_carried_agent",
        path,
    )
    if spec is None or spec.loader is None:
        fail(6, "RAPP_UNAVAILABLE:agent-loader-missing")
    module = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(module)
    except ModuleNotFoundError as error:
        fail(
            4,
            f"RAPP_UNAVAILABLE:host-dependency-missing ({error.name})",
        )
    except Exception as error:
        python = platform.python_version()
        hint = f"; this is Python {python}, a newer one may help" if isinstance(error, (SyntaxError, TypeError)) else ""
        fail(5, f"RAPP_UNAVAILABLE:agent-import-failed ({error}{hint})")

    class_name = str(lock["entry_class"])
    agent_class = getattr(module, class_name, None)
    if (
        not isinstance(agent_class, type)
        or agent_class.__module__ != module.__name__
        or not hasattr(agent_class, "perform")
    ):
        fail(
            6,
            f"RAPP_UNAVAILABLE:entry-class-missing ({class_name})",
        )
    try:
        agent = agent_class()
    except Exception as error:
        fail(5, f"RAPP_UNAVAILABLE:agent-init-failed ({error})")

    expected_runtime_name = lock.get("runtime_name")
    if (
        expected_runtime_name
        and getattr(agent, "name", None) != expected_runtime_name
    ):
        fail(
            6,
            "RAPP_UNAVAILABLE:runtime-name-mismatch "
            f"expected={expected_runtime_name!r} "
            f"actual={getattr(agent, 'name', None)!r}",
        )
    return agent


def validate(arguments, schema):
    if not isinstance(arguments, dict):
        fail(2, "arguments must be one JSON object")
    properties = schema.get("properties") or {}
    if properties:
        unknown = sorted(set(arguments) - set(properties))
        if unknown:
            fail(2, "unknown argument(s): " + ", ".join(unknown))
    missing = [
        name
        for name in schema.get("required") or []
        if name not in arguments
    ]
    if missing:
        fail(2, "missing required argument(s): " + ", ".join(missing))


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    lock = load_lock()
    path = agent_path(lock)
    verify(lock, path)

    if "--preflight" in argv:
        dependencies = [
            name
            for name in lock.get("host_dependencies") or []
            if not (name.startswith("env:") and os.environ.get(name[4:]))
        ]
        modules = [
            name
            for name in lock.get("python_modules") or []
            if importlib.util.find_spec(name) is None
        ]
        programs = [name for name in lock.get("programs") or [] if not shutil.which(name)]
        model = lock.get("model_settings") or []
        missing = [
            label + "=" + ",".join(names)
            for label, names in (
                ("host-dependencies", dependencies),
                ("python-modules-missing", modules),
                ("programs-missing", programs),
                ("ai-model-wants-one-of", [] if any(map(os.environ.get, model)) else model),
            )
            if names
        ]
        print("RAPP_DEGRADED:" + ";".join(missing) if missing else "RAPP_READY")
        return 0
    if "--tool" in argv:
        print(json.dumps({
            "type": "function",
            "function": {
                "name": lock.get("runtime_name") or lock["entry_class"],
                "description": (
                    lock.get("manifest", {}).get("description") or ""
                ),
                "parameters": lock.get("tool_schema") or {},
            },
        }, indent=2))
        return 0

    raw = argv[0] if argv else (sys.stdin.read().strip() or "{}")
    try:
        arguments = json.loads(raw)
    except ValueError as error:
        fail(2, f"arguments are not valid JSON ({error})")
    validate(arguments, lock.get("tool_schema") or {})
    agent = load_agent(lock, path)
    try:
        result = agent.perform(**arguments)
        if inspect.isawaitable(result):
            result = asyncio.run(result)
    except Exception as error:
        fail(5, f"agent raised ({error})")
    print(result if isinstance(result, str) else json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
