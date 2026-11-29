"""Soft graduation: the decision rule, and that staging stacks become countable."""
import importlib.util
import json
import sys
import zipfile
from datetime import date
from pathlib import Path

import build_registry

ROOT = Path(__file__).resolve().parent.parent


def _load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / "scripts" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


grad = _load("graduate_staging")
stage = _load("stage_release_assets")
fetch = _load("fetch_download_counts")

TODAY = date(2026, 12, 29)
OLD = date(2026, 11, 1)     # 58 days before TODAY
NEW = date(2026, 12, 20)    # 9 days before TODAY
STAGING = {"name": "s", "maturity": "staging", "files": {}}


def test_graduates_at_two_pulls():
    action, reason = grad.decide(STAGING, 2, NEW, TODAY)
    assert action == "graduate"
    assert reason == "pulled 2 times from the staging release"


def test_stays_at_one_pull():
    assert grad.decide(STAGING, 1, NEW, TODAY)[0] == "stay"


def test_retires_at_thirty_days_with_no_pull():
    action, reason = grad.decide(STAGING, 0, date(2026, 11, 29), TODAY)
    assert action == "retire"
    assert reason == "30 days in staging with no pull"
    assert grad.decide(STAGING, 0, date(2026, 11, 30), TODAY)[0] == "stay"


def test_never_retires_something_with_one_pull():
    assert grad.decide(STAGING, 1, OLD, TODAY)[0] == "stay"


def test_uncounted_is_not_zero():
    assert grad.decide(STAGING, None, OLD, TODAY)[0] == "stay"


def test_never_touches_a_non_staging_stack():
    prod = {"name": "p", "maturity": "production",
            "graduated": {"since": "2026-11-01", "reason": "x"}}
    assert grad.decide(prod, 9, OLD, TODAY)[0] == "stay"
    assert grad.decide({"name": "n"}, 0, OLD, TODAY)[0] == "stay"


def test_never_touches_a_retired_stack():
    retired = {"name": "r", "maturity": "staging", "status": "retired",
               "retired": {"since": "2026-11-01", "reason": "x", "replacement": None}}
    assert grad.decide(retired, 5, OLD, TODAY)[0] == "stay"
    assert grad.decide(retired, 0, OLD, TODAY)[0] == "stay"


def test_applied_records_pass_the_registry_validator():
    g = grad.apply(STAGING, "graduate", "pulled 2 times from the staging release", TODAY)
    r = grad.apply(STAGING, "retire", "30 days in staging with no pull", TODAY)
    build_registry.validate_stack_pack_status({"g": g, "r": r})
    assert STAGING["maturity"] == "staging"  # apply never mutates its input


def test_staging_stacks_zip_under_a_name_that_cannot_collide(tmp_path):
    stacks = tmp_path / "stacks"
    for name, maturity in (("a", "staging"), ("b", "production")):
        (stacks / name).mkdir(parents=True)
        (stacks / name / "pack.json").write_text(json.dumps({"maturity": maturity}))
        (stacks / name / "x_agent.py").write_text("print(1)\n")
    out = tmp_path / "out"
    out.mkdir()
    seen = {"rar_kody_x_agent.py": "@kody/x_agent"}
    assert stage.stage_stacks(out, seen, stacks) == {"a": "rar-stack-a.zip"}
    first = (out / "rar-stack-a.zip").read_bytes()
    assert zipfile.ZipFile(out / "rar-stack-a.zip").namelist() == ["a/pack.json", "a/x_agent.py"]
    stage.stage_stacks(out, {}, stacks)
    assert (out / "rar-stack-a.zip").read_bytes() == first  # deterministic
    assert stage.stage_stacks(out, {"rar-stack-a.zip": "@x/y"}, stacks) is None


def test_harvest_sums_stack_pulls_across_releases_in_the_existing_shape():
    releases = [
        {"assets": [{"name": "rar-stack-brain.zip", "download_count": 1},
                    {"name": "rar_a_b.py", "download_count": 3}]},
        {"assets": [{"name": "rar-stack-brain.zip", "download_count": 2}]},
    ]
    snap = fetch.build_snapshot(releases, {"rar_a_b.py": "@a/b"},
                                {"rar-stack-brain.zip": "brain"})
    assert snap["schema"] == "rar-downloads/1.0"
    assert snap["agents"] == {"@a/b": {"downloads": 3, "asset": "rar_a_b.py"}}
    assert snap["stacks"] == {"brain": {"downloads": 3, "asset": "rar-stack-brain.zip"}}
    assert snap["totals"]["downloads"] == 6
    assert snap["totals"]["attributed_downloads"] == 3
    assert snap["totals"]["stack_downloads"] == 3
    assert snap["totals"]["unattributed_downloads"] == 0
