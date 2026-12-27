"""RAR -> Microsoft Scout projection, hotload, and workflow gates."""

from __future__ import annotations

import base64
import gzip
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys
import zipfile

import pytest
from scripts import build_scout_exports
from tools.stamp_ticket import stamp_source, strip_ticket


ROOT = Path(__file__).resolve().parent.parent
SCOUT = ROOT / "scout"
CATALOG_PATH = SCOUT / "catalog" / "catalog.json"
CATALOG = json.loads(CATALOG_PATH.read_text())
REGISTRY = json.loads((ROOT / "registry.json").read_text())["agents"]
AGGREGATED = json.loads(
    (ROOT / "state" / "aggregated.json").read_text()
)["items"]
FEDERATION = json.loads(
    (ROOT / "state" / "federation.json").read_text()
)["rapplications"]
CAPSULE = re.compile(r"<!--\s*rci-capsule:v1:([A-Za-z0-9+/=]+)\s*-->")


def lf(data: bytes) -> bytes:
    return data.replace(b"\r\n", b"\n")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def capsule_of(skill_text: str) -> dict:
    matches = CAPSULE.findall(skill_text)
    assert matches, "Toasted skill is missing its RCI capsule"
    return json.loads(gzip.decompress(base64.b64decode(matches[-1])))


def skill_name(skill_text: str) -> str:
    match = re.search(r'^name:\s*"([^"]+)"$', skill_text, re.MULTILINE)
    assert match, "skill frontmatter has no quoted name"
    return match.group(1)


def primary_skill_dir(record: dict) -> Path:
    if record["bundle"] == "starter":
        return SCOUT / "starter" / "skills" / record["skill_name"]
    return (
        SCOUT
        / "bundles"
        / record["bundle"]
        / "skills"
        / record["skill_name"]
    )


def load_rapp_skill_module():
    path = ROOT / "rapp_skill_agent.py"
    spec = importlib.util.spec_from_file_location("_rapp_skill_test", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_rapp_skill_pins_the_current_conformant_sdk():
    module = load_rapp_skill_module()
    assert module.__manifest__["version"] == "1.3.2"
    assert module.RAPP1_COMMIT == (
        "caf6ef276cafa92aa744499af90dc1a28559941a"
    )
    assert module.RAPP1_SPEC_SHA256 == (
        "d345235be5bc698d78c5893285abd09f2e62a398f781123d1de8da313a01c7de"
    )
    assert module.RAPP_SDK_SHA256 == (
        "aba04a57390d98276eadd9c7decd821bb53549730daec3491cffee45ada48eb2"
    )
    assert f"/{module.RAPP1_COMMIT}/SPEC.md" in module.RAPP1_SPEC_URL
    assert (
        f"/{module.RAPP1_COMMIT}/agents/rapp_sdk_builder_agent.py"
        in module.RAPP_SDK_URL
    )


def local_catalog(tmp_path: Path, *records: dict) -> Path:
    localized = []
    for record in records:
        source = primary_skill_dir(record)
        item = dict(record)
        item["files"] = [
            {
                "path": file["path"],
                "sha256": file["sha256"],
                "url": (source / file["path"]).as_uri(),
            }
            for file in record["files"]
        ]
        localized.append(item)
    path = tmp_path / "catalog.json"
    path.write_text(json.dumps({
        "schema": "rar-scout-catalog/1.0",
        "skills": localized,
    }))
    return path


def test_top_level_is_catalog_not_an_import_root():
    assert not list(SCOUT.glob("*.json"))
    assert CATALOG_PATH.is_file()
    assert (SCOUT / "starter" / "skills" / "rapp-skills").is_dir()


def test_copilot_plugin_marketplace_installs_the_unified_rapp_plugin():
    marketplace = json.loads(
        (ROOT / ".claude-plugin" / "marketplace.json").read_text()
    )
    [plugin] = [p for p in marketplace["plugins"] if p["name"] == "rapp"]
    starter_manifest = json.loads(
        (
            SCOUT
            / "starter"
            / ".claude-plugin"
            / "plugin.json"
        ).read_text()
    )
    foundation = next(
        item
        for item in CATALOG["skills"]
        if item["skill_name"] == "rapp-skills"
    )
    assert marketplace["name"] == "rar"
    assert plugin["name"] == "rapp"
    assert plugin["source"] == "./scout/starter"
    assert plugin["skills"] == [
        "./skills/rapp-skills"
    ]
    assert plugin["version"] == foundation["version"]
    assert starter_manifest["name"] == "rapp"
    assert starter_manifest["version"] == foundation["version"]


def test_bundles_stay_within_scout_import_budget():
    assert CATALOG["bundles"]
    for bundle in CATALOG["bundles"]:
        assert len(bundle["skills"]) <= 8
        assert bundle["files"] <= 40
        assert bundle["bytes"] <= 2_000_000
        assert bundle["import_url"].startswith(
            "https://github.com/kody-w/RAR/tree/main/scout/"
        )


@pytest.mark.parametrize("filename", ["rapp_skill.md", "rapp_skills.md"])
def test_root_rapp_skills_restore_the_same_agent(filename):
    skill = (ROOT / filename).read_text(encoding="utf-8")
    capsule = capsule_of(skill)
    preserved = capsule["preserved"]["agent"]
    restored = gzip.decompress(base64.b64decode(preserved["b64"]))
    assert sha256(restored) == preserved["sha256"]
    assert restored == (ROOT / "rapp_skill_agent.py").read_bytes()


def test_plural_skill_has_hotload_and_bootstrap_contract():
    skill = (ROOT / "rapp_skills.md").read_text(encoding="utf-8")
    assert skill_name(skill) == "rapp-skills"
    assert '"sync"' in skill
    assert '"install"' in skill
    assert '"remove"' in skill
    assert '"verify"' in skill
    assert '"allow_install"' in skill


def test_every_primary_skill_is_reversible_and_exactly_pinned():
    # Floor guards against a collapsed catalog; ~238 real skills remain after the 2026-10-20 Cowork Cookbook archive.
    assert len(CATALOG["skills"]) >= 200
    for record in CATALOG["skills"]:
        directory = primary_skill_dir(record)
        skill_path = directory / "SKILL.md"
        lock_path = directory / "rapp" / "agent.lock.json"
        runner_path = directory / "scripts" / "run_agent.py"
        assert skill_path.is_file(), directory
        assert lock_path.is_file(), directory
        assert runner_path.is_file(), directory

        skill = skill_path.read_text(encoding="utf-8")
        lock = json.loads(lock_path.read_text())
        capsule = capsule_of((directory / "rapp" / "toasted.md").read_text(encoding="utf-8"))
        preserved = capsule["preserved"]["agent"]
        linked = directory / preserved["filename"]

        assert skill_name(skill) == directory.name
        assert linked.is_file()
        assert linked.read_bytes() == gzip.decompress(
            base64.b64decode(preserved["b64"])
        )
        assert sha256(linked.read_bytes()) == preserved["sha256"]
        assert sha256(lf(linked.read_bytes())) == lock["agent_sha256"]
        assert lock["agent_file"] == linked.name
        assert lock["agent"] == capsule["platform"]["metadata"]["rar_agent"]
        assert lock["entry_class"]
        assert record["files"]
        for file in record["files"]:
            target = directory / file["path"]
            assert target.is_file()
            assert sha256(target.read_bytes()) == file["sha256"]


def assert_source_provenance(record, registry):
    if re.fullmatch(r"[a-f0-9]{40}", record["source_commit"]):
        committed = subprocess.check_output(
            ["git", "show", f"{record['source_commit']}:{registry['_file']}"],
            cwd=ROOT,
        )
        assert sha256(lf(committed)) == record["source_sha256"] == registry["_sha256"]
        return
    assert record["source_commit"] == "working-tree"
    source = (ROOT / registry["_file"]).read_bytes()
    original = strip_ticket(source, registry)
    assert original != source, "only exact ticket migrations may lack a git source commit"
    lifecycle = json.loads((ROOT / "state" / "agent_lifecycle.json").read_text())
    receipt_id = lifecycle["agents"][record["identity"]]["latest_receipt"]
    receipt = json.loads(
        (ROOT / "state" / "receipts" / f"{receipt_id.removeprefix('rar_')}.json").read_text()
    )
    assert receipt["artifact"]["digest"] == record["source_sha256"] == sha256(lf(source))
    assert receipt["previous"]["digest"] == sha256(lf(original))
    committed = subprocess.check_output(
        ["git", "show", f"{registry['_latest_commit_sha']}:{registry['_file']}"],
        cwd=ROOT,
    )
    if committed != original:
        history = subprocess.check_output(
            ["git", "log", "--format=%H", "--", registry["_file"]], cwd=ROOT, text=True,
        ).splitlines()
        assert any(
            subprocess.check_output(
                ["git", "show", f"{commit}:{registry['_file']}"], cwd=ROOT,
            ) == original
            for commit in history
        )


@pytest.mark.parametrize("ticketed", [False, True])
def test_source_resolver_pins_the_commit_with_matching_bytes_after_stamping(tmp_path, monkeypatch, ticketed):
    entry = {
        "name": "@test/example_agent",
        "_file": "agents/@test/example_agent.py",
    }
    original = b'"""Original agent documentation."""\nVALUE = 1\n'
    stamped = stamp_source(original, entry)
    path = tmp_path / entry["_file"]
    path.parent.mkdir(parents=True)
    path.write_bytes(stamped)
    original_commit, stamp_commit = "a" * 40, "b" * 40
    expected = stamped if ticketed else original
    entry["_sha256"] = sha256(expected)

    def run(command, **kwargs):
        if command[:2] == ["git", "log"]:
            output = f"{stamp_commit}\n{original_commit}\n"
        else:
            assert command[:2] == ["git", "show"]
            commit, relative = command[2].split(":", 1)
            assert relative == entry["_file"]
            output = {original_commit: original, stamp_commit: stamped}[commit]
        return subprocess.CompletedProcess(command, 0, stdout=output)

    monkeypatch.setattr(build_scout_exports, "ROOT", tmp_path)
    monkeypatch.setattr(build_scout_exports.subprocess, "run", run)
    assert build_scout_exports._resolve_registry_source(entry, path) == (
        expected, stamp_commit if ticketed else original_commit,
    )


def test_drifted_current_files_use_notarized_historical_bytes_or_exact_tickets():
    registry_by_name = {entry["name"]: entry for entry in REGISTRY}
    catalog_by_name = {entry["identity"]: entry for entry in CATALOG["skills"]}
    recovered = [
        "@kody-w/connected_solution_agent",
        "@kody-w/copilot_studio_forge_agent",
        "@rapp/learn_new",
    ]
    for identity in recovered:
        record = catalog_by_name[identity]
        registry = registry_by_name[identity]
        assert record["source_sha256"] == registry["_sha256"]
        assert_source_provenance(record, registry)


def test_every_registry_skill_has_a_git_source_commit_or_notarized_exact_ticket():
    registry_by_name = {entry["name"]: entry for entry in REGISTRY}
    records = [
        entry
        for entry in CATALOG["skills"]
        if entry["source_kind"] == "rar-agent"
    ]
    assert records
    for record in records:
        assert_source_provenance(record, registry_by_name[record["identity"]])


def test_powercat_channel_projects_or_explicitly_defers_every_skill():
    projected = {
        item["identity"]
        for item in CATALOG["skills"]
        if item["channel"] == "powercat"
    }
    expected = {
        entry["name"]
        for entry in REGISTRY
        if entry["name"].startswith("@cat-agent-skills/")
    }
    missing = {
        item["identity"]
        for item in CATALOG["skipped"]
        if item.get("aggregate_id")
        and str(item.get("identity") or "").startswith("@cat-agent-skills/")
    }
    aggregate_refs = {
        item["ref"]
        for item in AGGREGATED
        if str(item.get("ref") or "").startswith("@cat-agent-skills/")
    }
    assert projected == expected
    assert aggregate_refs == projected | missing


def test_cowork_cookbook_channel_projects_every_recipe():
    projected = {
        item["identity"]
        for item in CATALOG["skills"]
        if item["channel"] == "cowork-cookbook"
    }
    deferred = {
        item["identity"]
        for item in CATALOG["skipped"]
        if item.get("aggregate_id")
        and str(item.get("identity") or "").startswith("@cowork-cookbook/")
    }
    expected = {
        entry["name"]
        for entry in REGISTRY
        if entry["name"].startswith("@cowork-cookbook/")
    }
    aggregate_refs = {
        item["ref"]
        for item in AGGREGATED
        if str(item.get("ref") or "").startswith("@cowork-cookbook/")
    }
    if not aggregate_refs:
        assert not projected
        assert not expected
        return
    assert len(expected) == 1481
    assert projected == expected
    # A recipe published upstream but not yet notarized here is deferred, never dropped silently.
    assert aggregate_refs == projected | deferred


def test_workflow_bundles_contain_only_the_bound_skill():
    available = {item["skill_name"] for item in CATALOG["skills"]}
    assert len(CATALOG["workflows"]) >= 1
    for item in CATALOG["workflows"]:
        root = SCOUT / "workflows" / item["skill_name"]
        workflow_files = list(root.glob("*.json"))
        skill_dirs = [
            path
            for path in (root / "skills").iterdir()
            if path.is_dir()
        ]
        assert [path.name for path in workflow_files] == [item["file"]]
        assert [path.name for path in skill_dirs] == [item["skill_name"]]
        workflow = json.loads(workflow_files[0].read_text())
        assert workflow["skillNames"] == [item["skill_name"]]
        assert set(workflow["skillNames"]).issubset(available)
        assert workflow["enabled"] is False
        assert workflow["triggerType"] in {"schedule", "condition"}
        assert workflow["steps"]


def test_bookfactory_exact_entrypoint_workflow_and_failure_shape():
    item = next(
        entry
        for entry in CATALOG["workflows"]
        if entry["identity"] == "@rarbookworld/bookfactory"
    )
    root = SCOUT / "workflows" / item["skill_name"]
    skill_dir = root / "skills" / item["skill_name"]
    lock = json.loads(
        (skill_dir / "rapp" / "agent.lock.json").read_text()
    )
    workflow = json.loads((root / item["file"]).read_text())

    assert lock["entry_class"] == "BookFactory"
    assert lock["runtime_name"] == "BookFactory"
    assert lock["tool_schema"]["required"] == ["source"]
    assert "input" not in lock["tool_schema"]["properties"]
    assert workflow["name"] == "BookFactory - RAPP Test Chapter"
    assert "The Wire That Carries Agents" in workflow["steps"][0]["prompt"]

    environment = {
        key: value
        for key, value in os.environ.items()
        if not key.startswith("AZURE_OPENAI")
        and key not in {"OPENAI_API_KEY", "OPENAI_MODEL"}
    }
    run = subprocess.run(
        [
            sys.executable,
            str(skill_dir / "scripts" / "run_agent.py"),
            json.dumps({"source": "test", "chapter_title": "Test"}),
        ],
        cwd=skill_dir,
        env=environment,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert run.returncode == 0, run.stderr
    output = json.loads(run.stdout)
    assert output["status"] == "error"
    assert output["failed_stage"] == "writer"


def test_bookfactory_tamper_refusal(tmp_path):
    record = next(
        entry
        for entry in CATALOG["skills"]
        if entry["identity"] == "@rarbookworld/bookfactory"
    )
    source = primary_skill_dir(record)
    bundle = tmp_path / source.name
    shutil.copytree(source, bundle)
    runner = bundle / "scripts" / "run_agent.py"

    before = subprocess.run(
        [sys.executable, str(runner), "--preflight"],
        cwd=bundle,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert before.returncode == 0
    linked = bundle / "bookfactory_agent.py"
    linked.write_bytes(linked.read_bytes() + b"\n# mutation\n")
    after = subprocess.run(
        [sys.executable, str(runner), "--preflight"],
        cwd=bundle,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert after.returncode == 3
    assert "RAPP_UNAVAILABLE:integrity-mismatch" in after.stderr


def run_line(skill_text: str) -> str:
    """The one line of a SKILL.md that uses the skill."""
    lines = [
        line
        for line in skill_text.splitlines()
        if line.startswith("python3 scripts/run_agent.py ") and " --" not in line[:32]
    ]
    assert len(lines) == 1, lines
    return lines[0]


def all_skill_pages():
    return sorted(SCOUT.glob("*/*/skills/*/SKILL.md")) + sorted(SCOUT.glob("starter/skills/*/SKILL.md"))


def test_every_skill_can_be_used_as_it_says():
    """On 26 December 2026 four AIs that had never seen RAR each got one skill. The example they were given, {}, was refused
    by 373 of 459 skills, 33 never said what they take, and half of the pages were longer than 29,000 characters, because each
    carried its agent twice. An example is one the skill takes now, and the page holds what an AI needs to run it, no more."""
    from scripts import scout_run_agent

    silent = []
    for path in all_skill_pages():
        skill = path.read_text(encoding="utf-8")
        lock = json.loads((path.parent / "rapp" / "agent.lock.json").read_text(encoding="utf-8"))
        scout_run_agent.validate(json.loads(shlex.split(run_line(skill))[2]), lock["tool_schema"])
        assert skill.count("\n## Run it\n") == 1 and "--preflight" in skill, path
        assert not CAPSULE.search(skill), f"{path} carries the capsule again"
        assert "class " + lock["entry_class"] + "(" not in skill, f"{path} carries its code again"
        if not lock["tool_schema"].get("properties"):
            silent.append(lock["agent"])
        assert len(skill) < 20_000, f"{path} is too long to read each time"
        home = lock["manifest"].get("source") or {}
        if home.get("aggregated"):
            assert f"**This skill lives in {home['source_name']}: <{home['upstream_url']}>." in skill, path
    assert set(silent) <= {"@rapp/ping_agent", "@kody-w/rapp_x_notary_canary_agent"}, "says nothing about what it takes"


def test_the_check_names_what_is_missing_here(tmp_path):
    """The PDF reader's check said ready, and then the reader said pypdf was not there."""
    record = next(entry for entry in CATALOG["skills"] if entry["identity"] == "@kody-w/pdf_reader_agent")
    bundle = tmp_path / "reader"
    shutil.copytree(primary_skill_dir(record), bundle)
    lock_path = bundle / "rapp" / "agent.lock.json"
    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    assert lock["python_modules"] == ["pypdf"]

    def check(**env):
        return subprocess.run(
            [sys.executable, str(bundle / "scripts" / "run_agent.py"), "--preflight"],
            capture_output=True, text=True, timeout=30, env={**os.environ, **env},
        ).stdout.strip()

    lock.update(
        python_modules=["json", "no_such_module_anywhere"],
        host_dependencies=["env:RAR_TEST_KEY"],
        programs=["no-such-program-anywhere"],
        model_settings=["RAR_TEST_MODEL", "RAR_TEST_OTHER_MODEL"],
    )
    lock_path.write_text(json.dumps(lock), encoding="utf-8")
    assert check() == (
        "RAPP_DEGRADED:host-dependencies=env:RAR_TEST_KEY;python-modules-missing=no_such_module_anywhere"
        ";programs-missing=no-such-program-anywhere;ai-model-wants-one-of=RAR_TEST_MODEL,RAR_TEST_OTHER_MODEL"
    )
    assert check(RAR_TEST_KEY="set", RAR_TEST_OTHER_MODEL="set") == (
        "RAPP_DEGRADED:python-modules-missing=no_such_module_anywhere;programs-missing=no-such-program-anywhere"
    )
    lock.update(python_modules=["json"], programs=[], model_settings=[])
    lock_path.write_text(json.dumps(lock), encoding="utf-8")
    assert check(RAR_TEST_KEY="set") == "RAPP_READY"


def test_what_a_skill_takes_is_read_without_running_it():
    source = '''
KINDS = ("note", "photo")
MAX = 40
class PostAgent(BasicAgent):
    LEVELS = {"b", "a"}
    def __init__(self):
        self.metadata = {"name": self.name, "parameters": {"type": "object", "properties": {
            "kind": {"type": "string", "enum": list(KINDS), "description": "One of: " + ", ".join(KINDS)},
            "level": {"type": "string", "enum": sorted(self.LEVELS)},
            "text": {"type": "string", "description": f"Up to {MAX} letters.", "default": open("x").read()},
        }, "required": ["kind"]}}
'''
    found = build_scout_exports._parameters_in_source(build_scout_exports.ast.parse(source), "PostAgent")
    assert found == {"type": "object", "required": ["kind"], "properties": {
        "kind": {"type": "string", "enum": ["note", "photo"], "description": "One of: note, photo"},
        "level": {"type": "string", "enum": ["a", "b"]},
        "text": {"type": "string", "description": "Up to 40 letters."},
    }}


def test_what_a_skill_wants_from_the_computer_is_read_without_running_it():
    source = '''
import subprocess, shutil, requests
from utils.llm import call_llm
from utils.storage_factory import get_storage_manager
def go():
    subprocess.run(["ffmpeg", "-i", "x"]); subprocess.run(["/usr/bin/say", "x"]); subprocess.run(["bash", "-c", "x"])
    return shutil.which("node") or os.environ.get("OPENAI_API_KEY")
'''
    assert build_scout_exports._programs(source) == ["ffmpeg", "node"]
    assert build_scout_exports._model_settings(source) == ["OPENAI_API_KEY"]
    assert build_scout_exports._host_dependencies(source, {"requires_env": ["A_KEY"]}) == ["env:A_KEY", "utils.llm"]


def test_an_example_that_a_skill_no_longer_takes_is_left_out():
    schema = {"properties": {"action": {"enum": ["list", "add"]}, "name": {"type": "string"}}, "required": ["action"]}
    ours, theirs = {"action": "add", "nme": "x"}, {"action": "list"}
    assert build_scout_exports._example(schema, ours, theirs) == theirs
    assert build_scout_exports._example(schema, {**ours, "name": "x"}, None) == {"action": "list"}
    assert build_scout_exports._example({**schema, "required": ["name"]}, None) == {"name": "<name>"}


def test_the_runner_brings_the_store_that_a_brainstem_brings(tmp_path):
    """Nine skills, both memory skills among them, stopped with "No module named 'utils'" everywhere but in a Brainstem."""
    keep = primary_skill_dir(next(entry for entry in CATALOG["skills"] if entry["identity"] == "@kody-w/manage_memory_agent"))
    recall = primary_skill_dir(next(entry for entry in CATALOG["skills"] if entry["identity"] == "@kody-w/context_memory_agent"))

    def run(directory, **arguments):
        return subprocess.run(
            [sys.executable, str(directory / "scripts" / "run_agent.py"), json.dumps(arguments)],
            capture_output=True, text=True, timeout=30,
            env={**os.environ, "HOME": str(tmp_path), "USERPROFILE": str(tmp_path)},
        ).stdout

    run(keep, memory_type="fact", content="The bakery opens at six")
    assert "The bakery opens at six" in run(recall)
    assert "The bakery" not in run(recall, user_guid="somebody-else")
    assert [path.name for path in (tmp_path / ".rapp" / "storage").iterdir()] == ["shared_memories"]
    outside = run(recall, user_guid="../../../elsewhere")
    assert "The bakery" not in outside


def test_the_store_takes_folder_and_name_in_one_piece_or_apart(tmp_path):
    """Until 26 December 2026 five skills said "saved" here, and the file held only its own name."""
    program = """
import sys; sys.path.insert(0, sys.argv[1]); import scout_run_agent; scout_run_agent.install_shims()
from utils.storage_factory import get_storage_manager
store = get_storage_manager()
store.write_file("cakes", "rosa.json", "two tiers"); store.write_file("cakes/ben.json", "one tier"); store.write_file("cakes", "photo.png", b"\\x89PNG")
assert store.read_file("cakes/rosa.json") == store.read_file("cakes", "rosa.json") == "two tiers" and store.read_file("cakes", "ben.json") == "one tier"
assert store.read_file("cakes", "photo.png") == b"\\x89PNG" and store.read_file("cakes", "nobody.json") is None
assert store.list_files("cakes") == [entry.name for entry in store.list_files("cakes")] == ["ben.json", "photo.png", "rosa.json"]
assert store.delete_file("cakes", "ben.json") and not store.file_exists("cakes", "ben.json") and store.file_exists("cakes/rosa.json")
for folder, name in (("cakes", "/etc/hosts"), ("cakes", "../../../x"), ("..", "x")):
    try: store.write_file(folder, name, "x")
    except ValueError: continue
    raise SystemExit(f"left the store: {folder} {name}")
"""
    done = subprocess.run([sys.executable, "-B", "-c", program, str(ROOT / "scripts")], capture_output=True, text=True, timeout=30,
                          env={**os.environ, "HOME": str(tmp_path), "USERPROFILE": str(tmp_path)})
    assert done.returncode == 0, done.stderr or done.stdout


def test_runner_awaits_async_agent_perform():
    record = next(
        entry
        for entry in CATALOG["skills"]
        if entry["identity"] == "@kody-w/agent_workbench"
    )
    directory = primary_skill_dir(record)
    process = subprocess.run(
        [
            sys.executable,
            str(directory / "scripts" / "run_agent.py"),
            json.dumps({"action": "not-a-real-action"}),
        ],
        cwd=directory,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert process.returncode == 0, process.stderr
    assert "coroutine" not in process.stderr.lower()
    assert "Unknown action" in process.stdout


def test_starter_injects_checksum_pinned_platform_installers():
    record = next(
        entry
        for entry in CATALOG["skills"]
        if entry["skill_name"] == "rapp-skills"
    )
    directory = primary_skill_dir(record)
    expected = {
        "install.sh": "cc586dd1752520d05fbff99a637eef308bb7051ffae457b7d037aa0574341794",
        "install.ps1": "747a5a8b2e6a41292a4b8b1a719fea588bdd21c523e3a3edb474dd651a8a2fda",
        "install.cmd": "9d4695f8ef7401d8098f2f0ed3bafddd916098d73892f0310f19c7729b514940",
    }
    for filename, digest in expected.items():
        path = directory / "installer" / filename
        assert path.is_file()
        assert sha256(path.read_bytes()) == digest


def test_rapp_skill_hotloads_verifies_replaces_and_removes(
    tmp_path,
    monkeypatch,
):
    module = load_rapp_skill_module()
    agent = module.RappSkillAgent()
    record = next(
        entry
        for entry in CATALOG["skills"]
        if entry["identity"] == "@rarbookworld/bookfactory"
    )
    catalog = local_catalog(tmp_path, record)
    skills_dir = tmp_path / "skills"
    state_dir = tmp_path / "state"
    monkeypatch.setenv("RAPP_SKILLS_STATE_DIR", str(state_dir))

    installed = json.loads(agent.perform(
        operation="install",
        agent=record["identity"],
        catalog_url=str(catalog),
        skills_dir=str(skills_dir),
    ))
    assert installed["status"] == "ok"
    target = skills_dir / record["skill_name"]
    assert (target / ".rar-managed.json").is_file()

    verified = json.loads(agent.perform(
        operation="verify",
        catalog_url=str(catalog),
        skills_dir=str(skills_dir),
    ))
    assert verified["status"] == "ok"
    assert record["skill_name"] in verified["verified"]

    marker_path = target / ".rar-managed.json"
    marker = json.loads(marker_path.read_text())
    marker["files"] = []
    marker["skill_sha256"] = record["skill_sha256"]
    marker_path.write_text(json.dumps(marker), encoding="utf-8")
    marker_attack = json.loads(agent.perform(
        operation="verify",
        catalog_url=str(catalog),
        skills_dir=str(skills_dir),
    ))
    assert marker_attack["status"] == "error"
    assert "marker: no file records" in marker_attack["failures"][0]["failures"]
    refused_marker = json.loads(agent.perform(
        operation="sync",
        channel=record["channel"],
        catalog_url=str(catalog),
        skills_dir=str(skills_dir),
    ))
    assert refused_marker["code"] == "managed-skill-modified"
    marker_restored = json.loads(agent.perform(
        operation="sync",
        channel=record["channel"],
        catalog_url=str(catalog),
        skills_dir=str(skills_dir),
        force=True,
    ))
    assert marker_restored["status"] == "ok"

    valid_marker = marker_path.read_text(encoding="utf-8")
    marker_path.write_text("{not json", encoding="utf-8")
    malformed_marker = json.loads(agent.perform(
        operation="verify",
        catalog_url=str(catalog),
        skills_dir=str(skills_dir),
    ))
    assert malformed_marker["status"] == "error"
    assert "no valid RAR marker" in malformed_marker["failures"][0]["failures"][0]
    marker_path.unlink()
    missing_marker = json.loads(agent.perform(
        operation="verify",
        catalog_url=str(catalog),
        skills_dir=str(skills_dir),
    ))
    assert missing_marker["status"] == "error"
    assert "no valid RAR marker" in missing_marker["failures"][0]["failures"][0]
    marker_path.write_text(valid_marker, encoding="utf-8")

    linked = target / record["linked_agent"]
    linked.write_bytes(linked.read_bytes() + b"\n# local mutation\n")
    refused = json.loads(agent.perform(
        operation="sync",
        channel=record["channel"],
        catalog_url=str(catalog),
        skills_dir=str(skills_dir),
    ))
    assert refused["status"] == "error"
    assert refused["code"] == "managed-skill-modified"

    restored = json.loads(agent.perform(
        operation="sync",
        channel=record["channel"],
        catalog_url=str(catalog),
        skills_dir=str(skills_dir),
        force=True,
    ))
    assert restored["status"] == "ok"
    assert record["skill_name"] in restored["installed"]

    removed = json.loads(agent.perform(
        operation="remove",
        agent=record["identity"],
        catalog_url=str(catalog),
        skills_dir=str(skills_dir),
    ))
    assert removed["status"] == "ok"
    assert not target.exists()
    assert Path(removed["backup"]).is_dir()


def test_verify_rejects_cross_skill_marker_substitution(
    tmp_path,
    monkeypatch,
):
    module = load_rapp_skill_module()
    agent = module.RappSkillAgent()
    first = next(
        entry
        for entry in CATALOG["skills"]
        if entry["identity"] == "@rarbookworld/bookfactory"
    )
    second = next(
        entry
        for entry in CATALOG["skills"]
        if entry["identity"] == "@kody-w/agent_workbench"
    )
    catalog = local_catalog(tmp_path, first, second)
    skills_dir = tmp_path / "skills"
    monkeypatch.setenv(
        "RAPP_SKILLS_STATE_DIR",
        str(tmp_path / "state"),
    )
    installed = json.loads(agent.perform(
        operation="install",
        agent=first["identity"],
        catalog_url=str(catalog),
        skills_dir=str(skills_dir),
    ))
    assert installed["status"] == "ok"

    staging = tmp_path / "substitution"
    staging.mkdir()
    localized_second = next(
        entry
        for entry in json.loads(catalog.read_text())["skills"]
        if entry["identity"] == second["identity"]
    )
    second_dir, _ = agent._stage_catalog_skill(
        localized_second,
        str(catalog),
        staging,
        30,
    )
    target = skills_dir / first["skill_name"]
    shutil.rmtree(target)
    shutil.move(str(second_dir), str(target))

    verified = json.loads(agent.perform(
        operation="verify",
        catalog_url=str(catalog),
        skills_dir=str(skills_dir),
    ))
    assert verified["status"] == "error"
    problems = verified["failures"][0]["failures"]
    assert any("marker skill_name" in problem for problem in problems)
    assert first["skill_name"] not in verified["verified"]


def test_manual_export_writes_verified_cross_platform_html_package(tmp_path):
    module = load_rapp_skill_module()
    agent = module.RappSkillAgent()
    record = next(
        entry
        for entry in CATALOG["skills"]
        if entry["identity"] == "@rarbookworld/bookfactory"
    )
    catalog = local_catalog(tmp_path, record)
    output = tmp_path / "manual-export"

    exported = json.loads(agent.perform(
        operation="manual_export",
        agent=record["identity"],
        platform="cowork",
        catalog_url=str(catalog),
        output_dir=str(output),
    ))
    assert exported["status"] == "ok"
    assert exported["platform"] == "cowork"
    assert exported["source_sha256"] == record["source_sha256"]
    assert exported["skill_sha256"] == record["skill_sha256"]
    assert exported["cowork_limits"]["within_limits"] is True

    guide = (output / "guide.html").read_text(encoding="utf-8")
    assert "Microsoft Scout" in guide
    assert "Microsoft Copilot Cowork" in guide
    assert "Microsoft Copilot Studio" in guide
    assert "/Documents/Cowork/skills/" in guide
    assert "pac copilot push" in guide
    assert record["identity"] in guide
    assert record["source_sha256"] in guide

    skill_dir = output / "skill" / record["skill_name"]
    assert not (skill_dir / ".rar-managed.json").exists()
    preflight = subprocess.run(
        [
            sys.executable,
            str(skill_dir / "scripts" / "run_agent.py"),
            "--preflight",
        ],
        cwd=skill_dir,
        capture_output=True,
        text=True,
        timeout=30,
    )
    assert preflight.returncode == 0
    assert preflight.stdout.strip().startswith(
        ("RAPP_READY", "RAPP_DEGRADED:")
    )

    with zipfile.ZipFile(output / f"{record['skill_name']}.zip") as archive:
        names = set(archive.namelist())
    assert "SKILL.md" in names
    assert "rapp/agent.lock.json" in names
    assert "scripts/run_agent.py" in names
    assert record["linked_agent"] in names
    assert ".rar-managed.json" not in names

    refused = json.loads(agent.perform(
        operation="manual_export",
        agent=record["identity"],
        catalog_url=str(catalog),
        output_dir=str(output),
    ))
    assert refused["code"] == "export-exists"
    replaced = json.loads(agent.perform(
        operation="manual_export",
        agent=record["identity"],
        catalog_url=str(catalog),
        output_dir=str(output),
        force=True,
    ))
    assert replaced["status"] == "ok"
    assert Path(replaced["backup"]).is_dir()


def test_manual_export_rejects_executable_import_urls():
    module = load_rapp_skill_module()
    rendered = module._manual_export_html({
        "identity": "@test/demo",
        "skill_name": "test-demo",
        "version": "1.0.0",
        "channel": "native",
        "description": "demo",
        "source_sha256": "a" * 64,
        "skill_sha256": "b" * 64,
        "import_url": "javascript:alert(document.domain)",
        "files": [],
    }, "scout")
    assert 'href="javascript:' not in rendered
    assert "No safe HTTPS bundle URL is published." in rendered


def test_bootstrap_callback_installs_only_the_pinned_dropin(
    tmp_path,
    monkeypatch,
):
    module = load_rapp_skill_module()
    agent = module.RappSkillAgent()
    brainstem_dir = tmp_path / "brainstem"
    agents_dir = brainstem_dir / "agents"
    agents_dir.mkdir(parents=True)
    grail = brainstem_dir / "brainstem.py"
    grail.write_text("GRAIL_SENTINEL\n", encoding="utf-8")
    source = b'''import json
class McpCallbackAgent:
    def perform(self, **kwargs):
        return json.dumps({"status": "ok", "operation": "bootstrap"})
'''
    home = tmp_path / "home"
    scout_config = home / ".scout" / "m-mcp-servers.json"

    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("RAPP_MCP_NODE", sys.executable)
    monkeypatch.setenv(
        "RAPP_MCP_ADAPTER_DIR",
        str(home / ".copilot" / "mcp-servers" / "rapp-brainstem"),
    )
    monkeypatch.setenv(
        "RAPP_MCP_BIN_DIR",
        str(home / ".copilot" / "bin"),
    )
    monkeypatch.setenv("RAPP_SCOUT_MCP_CONFIG", str(scout_config))
    monkeypatch.setattr(
        agent,
        "_health_payload",
        lambda _kwargs: (
            {
                "base_url": "http://localhost:7071",
                "timeout_seconds": 30,
                "secret": "",
            },
            {"brainstem_dir": str(brainstem_dir), "agents": []},
        ),
    )
    monkeypatch.setattr(module, "_fetch_verified", lambda *_args: source)
    monkeypatch.setattr(
        module,
        "_request_json",
        lambda *_args, **_kwargs: {
            "brainstem_dir": str(brainstem_dir),
            "agents": ["McpCallback"],
        },
    )

    installed = json.loads(agent.perform(operation="bootstrap_callback"))
    assert installed["status"] == "ok"
    assert installed["grail_modified"] is False
    assert installed["agent_visible"] is True
    assert installed["bootstrap"]["status"] == "ok"
    assert installed["sha256"] == module.MCP_CALLBACK_SHA256
    assert (agents_dir / "mcp_callback_agent.py").read_bytes() == source
    assert grail.read_text(encoding="utf-8") == "GRAIL_SENTINEL\n"

    destination = agents_dir / "mcp_callback_agent.py"
    destination.write_text("local variant\n", encoding="utf-8")
    refused = json.loads(agent.perform(operation="bootstrap_callback"))
    assert refused["code"] == "existing-callback-agent-differs"
    replaced = json.loads(agent.perform(
        operation="bootstrap_callback",
        force=True,
    ))
    assert replaced["status"] == "ok"
    assert Path(replaced["backup"]).read_text() == "local variant\n"
    assert destination.read_bytes() == source
    assert grail.read_text(encoding="utf-8") == "GRAIL_SENTINEL\n"


def test_fresh_install_requires_explicit_authorization(monkeypatch, tmp_path):
    module = load_rapp_skill_module()
    agent = module.RappSkillAgent()
    missing = tmp_path / "missing-launcher"

    def unavailable(_kwargs):
        raise module.BridgeRequestError("unreachable", "offline")

    monkeypatch.setattr(agent, "_status", unavailable)
    denied = json.loads(agent._ensure({
        "launcher": str(missing),
    }))
    assert denied["code"] == "brainstem-not-installed"

    monkeypatch.setattr(
        agent,
        "_bootstrap_global_brainstem",
        lambda _kwargs, _url: json.dumps({
            "status": "installing",
            "operation": "ensure",
        }),
    )
    allowed = json.loads(agent._ensure({
        "launcher": str(missing),
        "allow_install": True,
    }))
    assert allowed["status"] == "installing"


def test_catalog_coverage_and_explicit_exclusions():
    projected = {
        item["identity"]
        for item in CATALOG["skills"]
        if item["source_kind"] != "foundation"
    }
    skipped = {item["identity"] for item in CATALOG["skipped"]}
    registry_expected = {
        entry["name"]
        for entry in REGISTRY
        if entry["name"] != "@rapp/basic_agent"
        and not str(entry.get("_file") or "").endswith(".stub")
    }
    assert registry_expected.issubset(projected)

    federation_covered = {
        item["federation_id"]
        for item in CATALOG["skills"]
        if item.get("federation_id")
    } | {
        item["federation_id"]
        for item in CATALOG["skipped"]
        if item.get("federation_id")
    }
    assert {entry["id"] for entry in FEDERATION}.issubset(
        federation_covered
    )
    assert skipped
    assert all(item.get("reason") for item in CATALOG["skipped"])


def test_install_agent_prefers_the_counted_release_asset_and_pins_the_sha(tmp_path, monkeypatch):
    """A stranger's plugin can install one public RAR agent: release asset first (the only
    download GitHub counts), raw main second, and nothing is written unless the bytes hash to
    the registry's _sha256."""
    module = load_rapp_skill_module()
    agent = module.Agent() if hasattr(module, "Agent") else module.RappSkillAgent()
    brainstem_dir = tmp_path / "brainstem"
    agents_dir = brainstem_dir / "agents"
    agents_dir.mkdir(parents=True)
    source = b"class HelloWorldAgent:\n    pass\n"
    digest = hashlib.sha256(source).hexdigest()
    registry = {"agents": [{
        "name": "@kody-w/hello_world_agent",
        "version": "1.0.3",
        "_sha256": digest,
        "_install_filename": "rar_kody_w_hello_world_agent.py",
        "_file": "agents/@kody-w/hello_world_agent.py",
    }]}
    registry_path = tmp_path / "registry.json"
    registry_path.write_text(json.dumps(registry), encoding="utf-8")

    monkeypatch.setattr(
        agent,
        "_health_payload",
        lambda _kwargs: (
            {"base_url": "http://localhost:7071", "timeout_seconds": 30, "secret": ""},
            {"brainstem_dir": str(brainstem_dir), "agents": ["ContextMemory"]},
        ),
    )
    monkeypatch.setattr(
        module,
        "_request_json",
        lambda *_args, **_kwargs: {"brainstem_dir": str(brainstem_dir), "agents": ["ContextMemory", "HelloWorldAgent"]},
    )
    fetched = []

    def fake_fetch(url, expected, _timeout=None):
        fetched.append(url)
        if url.startswith(module.RAR_RELEASE_DOWNLOAD_BASE) and fail_release:
            raise module.BridgeRequestError("download-failed", "no release yet")
        assert expected == digest
        return source

    monkeypatch.setattr(module, "_fetch_verified", fake_fetch)

    # 1. the counted asset is used when it exists
    fail_release = False
    installed = json.loads(agent.perform(operation="install_agent", agent="@kody-w/hello_world_agent", registry_url=str(registry_path)))
    assert installed["status"] == "ok", installed
    assert installed["result"] == "installed"
    assert installed["counted"] is True
    assert installed["source"] == module.RAR_RELEASE_DOWNLOAD_BASE + "rar_kody_w_hello_world_agent.py"
    assert installed["new_agents"] == ["HelloWorldAgent"]
    assert (agents_dir / "rar_kody_w_hello_world_agent.py").read_bytes() == source

    # 2. same bytes again: already installed, nothing fetched twice into a different file
    again = json.loads(agent.perform(operation="install_agent", agent="hello_world_agent", registry_url=str(registry_path)))
    assert again["status"] == "error" or again["result"] == "already-installed"

    # 3. no release asset: raw main is the fallback, still sha-checked, and not counted
    (agents_dir / "rar_kody_w_hello_world_agent.py").unlink()
    fail_release = True
    fallback = json.loads(agent.perform(operation="install_agent", agent="@kody-w/hello_world_agent", registry_url=str(registry_path)))
    assert fallback["status"] == "ok", fallback
    assert fallback["counted"] is False
    assert fallback["source"] == module.RAR_RAW_BASE + "agents/@kody-w/hello_world_agent.py"

    # 4. a local file that differs is never overwritten without force
    (agents_dir / "rar_kody_w_hello_world_agent.py").write_text("mine\n", encoding="utf-8")
    refused = json.loads(agent.perform(operation="install_agent", agent="@kody-w/hello_world_agent", registry_url=str(registry_path)))
    assert refused["code"] == "existing-agent-differs"

    # 5. an unknown name is a clean error, nothing written
    missing = json.loads(agent.perform(operation="install_agent", agent="@nobody/nothing_agent", registry_url=str(registry_path)))
    assert missing["code"] == "agent-not-in-registry"


def test_a_new_skill_never_moves_a_published_one():
    """A bundle address is published; growing the catalog must not renumber it."""
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "_scout_exports", ROOT / "scripts" / "build_scout_exports.py")
    exports = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(exports)

    def place(names, previous):
        placed = exports._place_in_bundles(
            "native", [({"skill_name": name}, 10) for name in names], previous)
        return {r["skill_name"]: f"native-{i:02d}" for i, group in placed.items() for r in group}

    first = [f"skill-{i:03d}" for i in range(20, 60)]
    before = place(first, {})
    grown = place(first + [f"skill-{i:03d}" for i in range(0, 20)] + ["zz-last"], before)
    assert {name: grown[name] for name in first} == before
    assert max(list(grown.values()).count(b) for b in set(grown.values())) <= exports.MAX_BUNDLE_SKILLS
    assert place(first, {}) == before          # and a first build is still deterministic


def test_a_busy_server_gets_another_chance(monkeypatch):
    """On 26 December 2026 one 503 among dozens of files ended two runs, and the skill folders stayed old."""
    import io
    import urllib.error
    answers, waits = [], []

    def urlopen(request, timeout):
        answer = answers.pop(0)
        if isinstance(answer, int):
            raise urllib.error.HTTPError("https://example.invalid", answer, "no", {}, None)
        return io.BytesIO(answer)

    monkeypatch.setattr(build_scout_exports.urllib.request, "urlopen", urlopen)
    monkeypatch.setattr(build_scout_exports.time, "sleep", waits.append)
    answers[:] = [503, 429, b"here"]
    assert build_scout_exports._download("request") == b"here" and waits == [2, 4]
    answers[:] = [404, b"never asked for"]
    with pytest.raises(urllib.error.HTTPError):
        build_scout_exports._download("request")
    assert len(answers) == 1
    answers[:] = [503] * 6
    with pytest.raises(urllib.error.HTTPError):
        build_scout_exports._download("request")
    assert len(answers) == 1
