"""Aggregated entries must be real agents, not shells.

The whole point of putting an upstream skill in an agent.py container is that a
caller can invoke it. A container whose perform() returns a blurb and a link is a
bookmark — it fails the one promise the container makes.

These tests pin that: every aggregated agent is callable, takes parameters, binds
its output to what the caller passed, and still points home to its source. They
also pin the toaster's determinism, because the generator's drift gate is only
meaningful if the same input always toasts to the same bytes.
"""

from __future__ import annotations

import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
TOASTER_PATH = REPO_ROOT / "agents" / "@kody-w" / "skill_toaster_agent.py"
GENERATOR_PATH = REPO_ROOT / "scripts" / "generate_aggregated_agents.py"
AGGREGATED_JSON = REPO_ROOT / "state" / "aggregated.json"


def aggregated_files():
    if not AGGREGATED_JSON.exists():
        return []
    items = json.loads(AGGREGATED_JSON.read_text()).get("items", [])
    paths = []
    for item in items:
        publisher, slug = item["ref"].split("/", 1)
        path = REPO_ROOT / "agents" / publisher / f"{slug}_agent.py"
        if path.is_file():
            paths.append(path)
    return sorted(paths)


AGG_FILES = aggregated_files()


def load_module(path: Path):
    spec = importlib.util.spec_from_file_location(f"_m_{path.stem}", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def agent_of(mod):
    for obj in vars(mod).values():
        if (isinstance(obj, type) and obj.__module__ == mod.__name__
                and hasattr(obj, "perform")):
            return obj()
    raise AssertionError("no agent class found")


@pytest.fixture(scope="module")
def toaster():
    return load_module(TOASTER_PATH)


@pytest.fixture(scope="module")
def generator():
    return load_module(GENERATOR_PATH)


# ── the toaster engine ──────────────────────────────────────────────────────

def test_toaster_exists():
    assert TOASTER_PATH.exists(), "the toaster engine is missing"


def test_every_rule_is_well_formed(toaster):
    rules = toaster.SkillToasterEngine.RULES
    assert rules, "no archetypes defined"
    for aid, rule in rules.items():
        for key in ("verb", "subject_label", "match", "words", "params",
                    "steps", "checks", "deliverable"):
            assert key in rule, f"{aid} missing {key}"
        assert rule["steps"], f"{aid} has no procedure"
        assert rule["checks"], f"{aid} has no acceptance checks"
        assert "subject" in rule["params"], f"{aid} takes no subject"
        assert len(rule["steps"]) >= 3, f"{aid} procedure is too thin to be useful"


def test_analysis_is_deterministic(toaster):
    item = toaster.DEMO_ITEM
    first = toaster.analyze_skill(item)
    for _ in range(5):
        assert toaster.analyze_skill(item) == first, "analysis is not deterministic"


def test_toast_is_deterministic(toaster):
    item = toaster.DEMO_ITEM
    first = json.dumps(toaster.toast_skill(item), sort_keys=True)
    for _ in range(5):
        assert json.dumps(toaster.toast_skill(item), sort_keys=True) == first


def test_container_version_advances_only_when_bytes_change(generator):
    gen = generator.TOAST_GENERATION
    first = f"{1 + gen}.0.0"          # upstream 1.0.0 on a fresh publish
    assert generator.choose_container_version("1.0.0", None, False) == first
    # unchanged bytes keep whatever is published, even from an older generation
    assert generator.choose_container_version("1.0.0", "2.0.1", True) == "2.0.1"
    # changed bytes: a newer generation wins outright...
    assert generator.choose_container_version("1.0.0", "2.0.1", False) == first
    assert generator.choose_container_version("1.1.0", "2.0.9", False) == f"{1 + gen}.1.0"
    # ...and within the current generation the patch advances
    published = generator.latest_container_version(None, f"{1 + gen}.0.9")
    assert published == f"{1 + gen}.0.9"
    assert generator.choose_container_version("1.0.0", published, False) == f"{1 + gen}.0.10"


def test_generated_version_reads_only_the_manifest(generator):
    source = '''"""Untrusted text.
    "version": "99.0.0",
"""
__manifest__ = {
    "name": "@test/example",
    "version": "2.0.0",
}
'''
    assert generator.generated_version(source) == "2.0.0"
    duplicate = source + '\n__manifest__ = {"version": "99.0.0"}\n'
    assert generator.generated_version(duplicate) is None

    injected = 'text"""; __manifest__ = {"version": "99.0.0"}; """'
    safe = generator.doc_fragment(injected)
    compile(f'"""{safe}"""', "<doc-fragment>", "exec")


def test_removed_upstream_entries_are_deprecated_not_deleted(
    generator,
    tmp_path,
    monkeypatch,
):
    source = {
        "id": "demo-source",
        "namespace": "@demo-source",
        "display_name": "Demo Source",
        "publisher": "Demo",
        "home_url": "https://example.com",
        "license": "MIT",
        "license_verified": True,
    }
    active_source = {
        **source,
        "id": "active-source",
        "namespace": "@active-source",
        "display_name": "Active Source",
    }
    stale_item = {
        "ref": "@demo-source/stale",
        "source_id": "demo-source",
        "source_slug": "stale",
        "name": "Stale",
        "description": "An upstream entry that disappears.",
        "kind": "skill",
        "tags": ["analysis"],
        "platforms": [],
        "author": "Demo",
        "version": "1.0.0",
        "url": "https://example.com/stale",
    }
    current_item = {
        **stale_item,
        "ref": "@active-source/current",
        "source_id": "active-source",
        "source_slug": "current",
        "name": "Current",
        "url": "https://example.com/current",
    }
    agents_dir = tmp_path / "agents"
    stale_path = agents_dir / "@demo-source" / "stale_agent.py"
    stale_path.parent.mkdir(parents=True)
    stale_path.write_text(
        generator.render(stale_item, source, version_override="2.0.0"),
        encoding="utf-8",
    )
    aggregate = tmp_path / "aggregated.json"
    aggregate.write_text(json.dumps({
        "sources": [active_source],
        "items": [current_item],
    }), encoding="utf-8")
    registry = tmp_path / "registry.json"
    registry.write_text(json.dumps({
        "agents": [{
            "name": "@demo-source/stale",
            "version": "2.0.0",
        }],
    }), encoding="utf-8")

    monkeypatch.setattr(generator, "AGENTS_DIR", agents_dir)
    monkeypatch.setattr(generator, "AGG_FILE", aggregate)
    monkeypatch.setattr(generator, "REGISTRY_FILE", registry)
    monkeypatch.setattr(
        sys,
        "argv",
        [
            "generate_aggregated_agents.py",
            "--only",
            "demo-source",
        ],
    )
    assert generator.main() == 0
    assert stale_path.is_file()
    manifest = generator.generated_manifest(stale_path.read_text())
    assert manifest["deprecated"] is True
    assert manifest["source"]["upstream_removed"] is True
    assert manifest["version"] == "2.0.1"

    monkeypatch.setattr(
        sys,
        "argv",
        [
            "generate_aggregated_agents.py",
            "--only",
            "demo-source",
            "--check",
        ],
    )
    assert generator.main() == 0


def test_analysis_recognises_shape(toaster):
    """A capability whose tags say 'testing/quality' must not toast to prose."""
    result = toaster.analyze_skill(toaster.DEMO_ITEM)
    assert result["archetype"] in {"review", "analyze", "design"}
    assert result["signals"], "classified with no supporting evidence"


def test_unknown_shape_falls_back_not_crashes(toaster):
    result = toaster.analyze_skill({"name": "zzz", "description": "", "tags": []})
    assert result["archetype"] == "general"
    assert result["confidence"] == 0.0


def test_toaster_operations_all_return_text(toaster):
    agent = toaster.SkillToasterEngine()
    ops = agent.metadata["parameters"]["properties"]["operation"]["enum"]
    for op in ops:
        out = agent.perform(operation=op)
        assert isinstance(out, str) and out.strip(), f"{op} returned nothing"


def test_toaster_runs_standalone():
    proc = subprocess.run([sys.executable, str(TOASTER_PATH)],
                          capture_output=True, text=True, timeout=60)
    assert proc.returncode == 0, proc.stderr
    assert proc.stdout.strip()


def test_a_file_that_only_points_says_so_first(generator, tmp_path):
    """An AI picks a skill by its description. 262 of them promised a job that the file couldn't do."""
    data = json.loads(AGGREGATED_JSON.read_text(encoding="utf-8"))
    sources = {s["id"]: s for s in data["sources"]}
    pointers = [i for i in data["items"] if not i.get("recipe")]
    assert pointers
    for n, item in enumerate(pointers):
        path = tmp_path / f"pointer_{n}_agent.py"
        path.write_text(generator.render(item, sources[item["source_id"]]), encoding="utf-8")
        mod = load_module(path)
        agent = agent_of(mod)
        said = agent.metadata["description"]
        assert said == mod.__manifest__["description"] and said.startswith("Points to ") and "doesn't do it itself" in said
        for op in ("run", "plan", "checklist"):
            first = agent.perform(operation=op).splitlines()[0]
            assert first.startswith("This file doesn't do this job.") and item["url"] in first, item["ref"]
        assert "implements its method" not in agent.perform(operation="describe")


# ── the toasted agents ──────────────────────────────────────────────────────

def test_aggregated_agents_exist():
    assert AGG_FILES, "no aggregated agents found"


@pytest.mark.parametrize("path", AGG_FILES, ids=lambda p: p.stem)
def test_agent_is_callable_not_a_shell(path):
    """Every operation returns real text, and the agent takes parameters."""
    agent = agent_of(load_module(path))
    props = agent.metadata["parameters"]["properties"]

    assert "operation" in props, "no operation parameter — this is a shell"
    ops = props["operation"]["enum"]
    assert len(ops) >= 2, "a single operation is not an interface"
    # shape-toasted agents take a subject; recipe-toasted agents take context
    # (plus whatever inputs the recipe asks for)
    assert "subject" in props or "context" in props, "takes no subject/context — nothing to act on"

    for op in ops:
        out = agent.perform(operation=op)
        assert isinstance(out, str), f"{op} did not return a string"
        assert out.strip(), f"{op} returned an empty string"


@pytest.mark.parametrize("path", AGG_FILES, ids=lambda p: p.stem)
def test_agent_output_is_bound_to_caller_input(path):
    """The output must reflect what the caller asked about, not a fixed blurb."""
    agent = agent_of(load_module(path))
    subject = "the RAR aggregation pipeline"
    out = agent.perform(operation="run", subject=subject)
    assert subject in out, "output ignores the caller's subject"

    other = agent.perform(operation="run", subject="a completely different thing")
    assert out != other, "output does not vary with input — this is a shell"


@pytest.mark.parametrize("path", AGG_FILES, ids=lambda p: p.stem)
def test_agent_does_real_work(path):
    """A procedure and acceptance checks, not a description and a link."""
    agent = agent_of(load_module(path))
    out = agent.perform(operation="run", subject="x")
    assert "Procedure:" in out, "no procedure"
    assert "Acceptance checks:" in out, "no acceptance checks"
    assert "Deliverable:" in out, "no stated deliverable"
    assert len(out.splitlines()) >= 12, "too thin to be a capability"


@pytest.mark.parametrize("path", AGG_FILES, ids=lambda p: p.stem)
def test_agent_still_credits_upstream(path):
    """Toasting must not erase provenance — the source still gets the credit."""
    mod = load_module(path)
    src = mod.__manifest__["source"]
    assert src["aggregated"] is True
    assert src["upstream_url"].startswith("http")

    out = agent_of(mod).perform(operation="describe")
    assert src["upstream_url"] in out, "describe() hides the source"
    assert src["source_name"] in out


@pytest.mark.parametrize("path", AGG_FILES, ids=lambda p: p.stem)
def test_container_version_is_distinct_from_upstream(path):
    """Container immutability requires RAR's version to be its own.

    build_registry.check_version_immutability forbids republishing different
    content under a published version. The container therefore carries its own
    version while recording upstream's verbatim.
    """
    m = load_module(path).__manifest__
    assert re.fullmatch(r"\d+\.\d+\.\d+", m["version"])
    upstream = m["source"]["upstream_version"]
    assert re.fullmatch(r"\d+\.\d+\.\d+", upstream)
    assert int(m["version"].split(".")[0]) > int(upstream.split(".")[0]), (
        "container version must outrank upstream so a toaster change can ship "
        "without violating content immutability")


def test_every_aggregated_item_has_an_agent():
    """Missing containers may be pending, never silently lose admitted state."""
    if not AGGREGATED_JSON.exists():
        pytest.skip("no aggregated snapshot")
    items = json.loads(AGGREGATED_JSON.read_text()).get("items", [])
    expected = {item["ref"] for item in items}
    present = {
        load_module(path).__manifest__["name"]
        for path in AGG_FILES
    }
    missing = expected - present
    if not missing:
        return
    registry = json.loads((REPO_ROOT / "registry.json").read_text())
    admitted = {agent["name"] for agent in registry.get("agents", [])}
    lifecycle = json.loads(
        (REPO_ROOT / "state" / "agent_lifecycle.json").read_text()
    )
    recorded = set((lifecycle.get("agents") or {}))
    assert not (missing & admitted), (
        "an admitted aggregated agent disappeared from disk: "
        + ", ".join(sorted(missing & admitted))
    )
    assert not (missing & recorded), (
        "a lifecycle-recorded aggregated agent disappeared from disk: "
        + ", ".join(sorted(missing & recorded))
    )


def test_extra_generated_agents_are_deprecated_upstream_removals():
    items = json.loads(AGGREGATED_JSON.read_text()).get("items", [])
    expected = {item["ref"] for item in items}
    namespaces = {ref.split("/", 1)[0] for ref in expected}
    for namespace in namespaces:
        for path in (REPO_ROOT / "agents" / namespace).glob("*_agent.py"):
            manifest = generated_manifest_for_test(path)
            name = manifest.get("name")
            if name in expected:
                continue
            source = manifest.get("source") or {}
            assert manifest.get("deprecated") is True, path
            assert source.get("upstream_removed") is True, path


def generated_manifest_for_test(path):
    module = load_module(path)
    return module.__manifest__


def test_generator_reports_no_drift():
    """Regeneration must be byte-stable, or the drift gate means nothing."""
    proc = subprocess.run(
        [sys.executable, "scripts/generate_aggregated_agents.py", "--check"],
        cwd=REPO_ROOT, capture_output=True, text=True, timeout=300)
    items = json.loads(AGGREGATED_JSON.read_text()).get("items", [])
    expected_paths = {
        REPO_ROOT
        / "agents"
        / item["ref"].split("/", 1)[0]
        / f"{item['ref'].split('/', 1)[1]}_agent.py"
        for item in items
    }
    # A pull request can't bring agent files; the aggregate job on main writes them. Until it has run, exactly the
    # files it still has to write may differ: the missing ones, and pointers from before they said that they point.
    waiting = [path for path in expected_paths
               if not path.is_file() or "def _signpost(self)" not in path.read_text(encoding="utf-8")]
    if waiting:
        assert proc.returncode == 1
        assert f"DRIFT: {len(waiting)} aggregated agent(s)" in proc.stderr
    else:
        assert proc.returncode == 0, proc.stdout + proc.stderr
