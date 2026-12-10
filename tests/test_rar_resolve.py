"""The resolving rule and the entry check (scripts/rar_resolve.py)."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import rar_resolve as rr  # noqa: E402


def _agent(name, version="1.0.0", display=None, **extra):
    a = {"name": name, "version": version, "display_name": display or name.split("/")[-1],
         "description": "Does one thing.", "platforms": ["rapp-brainstem"], "requires_env": []}
    a.update(extra)
    return a


def _world(tmp_path):
    root = tmp_path
    agents = [
        _agent("@a/tidy", "2.1.0", "Tidy"),
        _agent("@a/notes"),
        _agent("@b/notes"),
        _agent("@b/new_home", supersedes=["@b/old_home"]),
    ]
    for a in agents:
        f = root / "api" / "v1" / "agent" / f"{rr.agent_id(a['name'])}.py"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text("x")
    rec = root / "state" / "receipts"
    rec.mkdir(parents=True)
    for i, (ver, digest) in enumerate((("1.0.0", "1" * 64), ("2.0.0", "2" * 64), ("2.1.0", "3" * 64))):
        (rec / f"{i}.json").write_text(json.dumps({"agent": "@a/tidy", "version": ver, "status": "notarized",
                                                    "artifact": {"digest": digest}}))
        v = root / "versions" / "@a" / "tidy" / f"{digest[:12]}.py"
        v.parent.mkdir(parents=True, exist_ok=True)
        v.write_text(ver)
    reg = {"agents": agents, "superseded": {}, "lifecycle": {"tombstones": []}}
    return reg, rr.build_index(reg, root)


def test_plain_name(tmp_path):
    _, idx = _world(tmp_path)
    r = rr.resolve(idx, "@a/tidy")
    assert r == {"ok": True, "file": "api/v1/agent/a__tidy.py", "name": "@a/tidy", "note": None}
    assert rr.resolve(idx, "Tidy")["file"] == "api/v1/agent/a__tidy.py"


def test_version(tmp_path):
    _, idx = _world(tmp_path)
    assert rr.resolve(idx, "@a/tidy @v1")["file"] == "versions/@a/tidy/111111111111.py"
    r = rr.resolve(idx, "@a/tidy @v2")
    assert r["file"] == "versions/@a/tidy/333333333333.py" and r["version"] == "2.1.0"
    assert rr.resolve(idx, "tidy @v2.0.0")["file"] == "versions/@a/tidy/222222222222.py"
    assert rr.resolve(idx, "@a/tidy @v9")["reason"] == "version_not_found"


def test_alias(tmp_path):
    _, idx = _world(tmp_path)
    r = rr.resolve(idx, "@b/old_home")
    assert r["ok"] and r["file"] == "api/v1/agent/b__new_home.py"
    assert r["note"] == "this is now @b/new_home"


def test_unknown_name(tmp_path):
    _, idx = _world(tmp_path)
    assert rr.resolve(idx, "@z/nothing") == {"ok": False, "reason": "not_found", "query": "@z/nothing"}


def test_ambiguous_name_refused(tmp_path):
    _, idx = _world(tmp_path)
    r = rr.resolve(idx, "notes")
    assert r["ok"] is False and r["reason"] == "ambiguous"
    assert r["candidates"] == ["@a/notes", "@b/notes"]


def test_check_lists_missing_fields_and_ratchets(tmp_path):
    reg, idx = _world(tmp_path)
    reg["agents"].append({"name": "@c/bare", "version": "1.0.0", "description": "x"})
    idx = rr.build_index(reg, tmp_path)
    res = rr.check_entries(reg, idx)
    assert "missing platforms" in res["entries"]["@c/bare"]
    assert "no api/v1/agent file" in res["entries"]["@c/bare"]
    assert res["entries"]["@a/tidy"] == []
    assert rr.ratchet(res, {"entries": {"@c/bare": res["entries"]["@c/bare"]}}) == []
    assert rr.ratchet(res, {"entries": {}}) == ["@c/bare: missing platforms", "@c/bare: no api/v1/agent file"]


def test_shared_fields_are_listed_not_filled():
    f = rr.entry_fields({"name": "@x/y", "version": "1.0.0", "description": "One line.",
                         "requires_env": ["KEY"], "_capabilities": ["exec"]})
    assert f["platforms"] is None and f["missing"] == ["platforms"]
    assert f["safety_notes"] == ["needs the setting KEY", "runs code it builds at run time"]
    assert f["status"] == "current"
