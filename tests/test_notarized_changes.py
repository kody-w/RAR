import hashlib
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import check_notarized_changes as check


SOURCE = b'''__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@test/example_agent",
    "version": "1.0.0",
    "display_name": "Example",
    "description": "Example.",
    "author": "Test",
    "tags": [],
    "category": "general",
}
'''

SKILL = json.dumps(
    {
        "schema": "rar-skill/1.0",
        "artifact_type": "skill",
        "name": "@test/example-skill",
        "version": "1.0.0",
    },
    sort_keys=True,
).encode()


def evidence(tmp_path: Path, *, action: str, status: str):
    digest = check.canonical_sha256(SOURCE)
    revision = "a" * 64
    receipts = tmp_path / "receipts"
    receipts.mkdir()
    (receipts / f"{revision}.json").write_text(json.dumps({
        "revision_id": revision,
        "action": action,
        "agent": "@test/example_agent",
        "artifact": {"digest": digest},
    }))
    lifecycle = {
        "agents": {
            "@test/example_agent": {
                "status": status,
                "sha256": digest,
                "latest_receipt": f"rar_{revision}",
            }
        }
    }
    return lifecycle, receipts


def test_active_change_requires_matching_receipt(tmp_path):
    lifecycle, receipts = evidence(
        tmp_path,
        action="agent.update",
        status="active",
    )
    errors = check.validate_agent_change(
        status="M",
        path="agents/@test/example_agent.py",
        current_content=SOURCE,
        previous_content=SOURCE,
        lifecycle=lifecycle,
        receipts_dir=receipts,
    )
    assert errors == []


def test_direct_change_without_lifecycle_fails(tmp_path):
    errors = check.validate_agent_change(
        status="M",
        path="agents/@test/example_agent.py",
        current_content=SOURCE,
        previous_content=SOURCE,
        lifecycle={"agents": {}},
        receipts_dir=tmp_path,
    )
    assert any("without lifecycle evidence" in error for error in errors)


def test_delete_requires_tombstone_receipt(tmp_path):
    lifecycle, receipts = evidence(
        tmp_path,
        action="agent.delete",
        status="deleted",
    )
    errors = check.validate_agent_change(
        status="D",
        path="agents/@test/example_agent.py",
        current_content=None,
        previous_content=SOURCE,
        lifecycle=lifecycle,
        receipts_dir=receipts,
    )
    assert errors == []


def test_digest_tampering_fails(tmp_path):
    lifecycle, receipts = evidence(
        tmp_path,
        action="agent.update",
        status="active",
    )
    errors = check.validate_agent_change(
        status="M",
        path="agents/@test/example_agent.py",
        current_content=SOURCE + b"# tampered\n",
        previous_content=SOURCE,
        lifecycle=lifecycle,
        receipts_dir=receipts,
    )
    assert any("digest" in error for error in errors)


def skill_evidence(tmp_path: Path):
    digest = hashlib.sha256(SKILL).hexdigest()
    revision = "b" * 64
    receipts = tmp_path / "skill-receipts"
    receipts.mkdir()
    path = "skills/@test/example-skill/manifest.json"
    (receipts / f"{revision}.json").write_text(json.dumps({
        "schema": "rar-skill-receipt/1.0",
        "id": f"rar_skill_{revision}",
        "action": "skill.create",
        "skill": "@test/example-skill",
        "canonical_path": path,
        "artifact": {"digest": digest},
    }))
    lifecycle = {
        "skills": {
            "@test/example-skill": {
                "status": "active",
                "canonical_path": path,
                "sha256": digest,
                "latest_receipt": f"rar_skill_{revision}",
            }
        }
    }
    return lifecycle, receipts, path


def test_skill_change_requires_matching_front_door_receipt(tmp_path):
    lifecycle, receipts, path = skill_evidence(tmp_path)
    assert check.validate_skill_change(
        status="A",
        path=path,
        current_content=SKILL,
        lifecycle=lifecycle,
        receipts_dir=receipts,
    ) == []


def test_direct_skill_change_without_lifecycle_fails(tmp_path):
    errors = check.validate_skill_change(
        status="A",
        path="skills/@test/example-skill/manifest.json",
        current_content=SKILL,
        lifecycle={"skills": {}},
        receipts_dir=tmp_path,
    )
    assert any("without skill lifecycle evidence" in error for error in errors)


def test_skill_manifest_deletion_is_never_a_supported_mutation(tmp_path):
    errors = check.validate_skill_change(
        status="D",
        path="skills/@test/example-skill/manifest.json",
        current_content=None,
        lifecycle={"skills": {}},
        receipts_dir=tmp_path,
    )
    assert any("cannot be deleted" in error for error in errors)


def test_worktree_mode_checks_uncommitted_stub_bytes(tmp_path, monkeypatch, capsys):
    lifecycle, receipts = evidence(tmp_path, action="agent.update", status="active")
    (tmp_path / "state").mkdir()
    (tmp_path / "state" / "agent_lifecycle.json").write_text(json.dumps(lifecycle))
    receipts.rename(tmp_path / "state" / "receipts")
    path = "agents/@test/example_agent.py.stub"
    artifact = tmp_path / path
    artifact.parent.mkdir(parents=True)
    artifact.write_bytes(SOURCE)
    calls = []

    def git(root, *args):
        calls.append(args)
        assert "HEAD" not in args[3:], "working-tree changes must not stop at HEAD"
        return f"M\t{path}\n" if args[-1] == "agents/" else ""

    monkeypatch.setattr(check, "_git", git)
    monkeypatch.setattr(check, "_previous_content", lambda *args: SOURCE)
    monkeypatch.setattr(sys, "argv", [
        "check_notarized_changes.py", "--base", "HEAD",
        "--repo-root", str(tmp_path), "--worktree",
    ])
    assert check.main() == 0
    assert "OK 1 changed agent artifact(s)" in capsys.readouterr().out
    assert calls
    artifact.write_bytes(SOURCE + b"# tampered\n")
    assert check.main() == 1
    assert "digest does not match" in capsys.readouterr().out


def _registry(**changes):
    registry = {
        "generated_at": "2026-12-01",
        "agents": [{"name": "@a/one", "_sha256": "11", "_added_at": "x"}, {"name": "@a/two", "_sha256": "22"}],
        "lifecycle": {"deleted": 0},
        "stack_packs": [{"name": "deck", "version": "1"}],
    }
    return json.dumps({**registry, **changes}).encode()


def test_a_pull_request_may_bring_the_line_of_its_own_pack():
    after = _registry(
        generated_at="2026-12-02",
        stack_packs=[{"name": "deck", "version": "2"}],
        agents=[{"name": "@a/two", "_sha256": "22"}, {"name": "@a/one", "_sha256": "11", "_added_at": "y"}],
    )
    assert check.registry_change_errors(_registry(), after) == []


def test_a_pull_request_may_not_change_what_the_notary_wrote():
    one, two = {"name": "@a/one", "_sha256": "11"}, {"name": "@a/two", "_sha256": "22"}
    def errors(**changes):
        return check.registry_change_errors(_registry(), _registry(**changes))
    assert errors(agents=[{**one, "_sha256": "99"}, two]) == ["registry.json: the entry of @a/one was changed"]
    assert errors(agents=[one]) == ["registry.json: the entry of @a/two was changed"]
    assert errors(agents=[one, two, {"name": "@b/new"}]) == ["registry.json: the entry of @b/new was changed"]
    assert errors(agents=[{**one, "_sha256": "99"}, one, two]) == ["registry.json: an agent is listed twice"]
    assert errors(lifecycle={"deleted": 1}) == ["registry.json: lifecycle was changed"]
    assert errors(raw_base="https://example.com") == ["registry.json: raw_base was changed"]
    assert check.registry_change_errors(_registry(), None)
    assert check.registry_change_errors(_registry(), b"[]")


def test_the_pull_request_check_as_a_command(tmp_path):
    import subprocess
    def git(*args):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=tmp_path, check=True, capture_output=True)
    def run():
        git("add", "-A"); git("commit", "-qm", "change")
        r = subprocess.run([sys.executable, str(REPO_ROOT / "scripts" / "check_notarized_changes.py"), "--repo-root", str(tmp_path), "--base", "HEAD^1", "--pull-request"], capture_output=True, text=True)
        return r.returncode, r.stdout
    git("init", "-q")
    (tmp_path / "registry.json").write_bytes(_registry()); git("add", "-A"); git("commit", "-qm", "main")
    (tmp_path / "registry.json").write_bytes(_registry(stack_packs=[]))
    assert run()[0] == 0
    (tmp_path / "registry.json").write_bytes(_registry(stack_packs=[], lifecycle={}))
    code, said = run(); assert code == 1 and "lifecycle" in said
    (tmp_path / "agents" / "@a").mkdir(parents=True); (tmp_path / "agents" / "@a" / "one_agent.py").write_text("x = 1\n")
    code, said = run(); assert code == 1 and "agents/@a/one_agent.py" in said
