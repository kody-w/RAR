"""Shared deterministic builder timestamps and append-only static frames."""

import hashlib
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


@lru_cache(maxsize=1)
def commit_timestamp() -> str:
    if "SOURCE_DATE_EPOCH" in os.environ:
        epoch = int(os.environ["SOURCE_DATE_EPOCH"])
    else:
        result = subprocess.run(
            ["git", "log", "-1", "--format=%ct"], cwd=ROOT,
            capture_output=True, text=True, check=True,
        )
        epoch = int(result.stdout.strip())
    return datetime.fromtimestamp(
        epoch, timezone.utc
    ).strftime("%Y-%m-%dT%H:%M:%SZ")


def json_bytes(payload: dict, rows: bool = False) -> bytes:
    """rows: one row a line. An AI that reads only the beginning of a long file then sees more of them."""
    if not rows:
        return (json.dumps(payload, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    line = lambda value: json.dumps(value, ensure_ascii=False)
    parts = []
    for key, value in payload.items():
        if isinstance(value, list) and value and isinstance(value[0], dict):
            body = "[\n" + ",\n".join(map(line, value)) + "\n]"
        elif isinstance(value, dict) and value:
            body = "{\n" + ",\n".join(f"{line(k)}: {line(v)}" for k, v in value.items()) + "\n}"
        else:
            body = line(value)
        parts.append(f"{line(key)}: {body}")
    return ("{\n" + ",\n".join(parts) + "\n}\n").encode("utf-8")


def stable_document(path: Path, payload: dict) -> dict:
    """Keep the original input-derived timestamp when content is unchanged."""
    if not path.exists():
        return payload
    previous = json.loads(path.read_text(encoding="utf-8"))
    timestamps = {"generated", "generated_at"}
    if (
        {k: v for k, v in previous.items() if k not in timestamps}
        == {k: v for k, v in payload.items() if k not in timestamps}
    ):
        payload = dict(payload)
        for key in timestamps & previous.keys() & payload.keys():
            timestamp = datetime.fromisoformat(previous[key].replace("Z", "+00:00"))
            payload[key] = timestamp.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return payload


def write_json(path: Path, payload: dict) -> int:
    rendered = json_bytes(stable_document(path, payload), rows=path.name == "find.json")
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or path.read_bytes() != rendered:
        path.write_bytes(rendered)
    return len(rendered)


def publish_frame(name: str, extension: str, content: bytes, root: Path = ROOT) -> dict:
    """Create a frame exclusively; even a truncated-hash collision cannot overwrite it."""
    relative = Path(name)
    if relative.is_absolute() or not relative.parts or ".." in relative.parts:
        raise ValueError(f"invalid frame name: {name!r}")
    if "/" in extension or "\\" in extension or (extension and not extension.startswith(".")):
        raise ValueError(f"invalid frame extension: {extension!r}")
    digest = hashlib.sha256(content).hexdigest()
    path = root / "versions" / relative / f"{digest[:12]}{extension}"
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with path.open("xb") as stream:
            stream.write(content)
    except FileExistsError:
        if path.read_bytes() != content:
            raise ValueError(f"immutable frame collision or corruption: {path}")
    return {
        "sha256": digest,
        "sha8": digest[:12],
        "path": path.relative_to(root).as_posix(),
    }


# In a list, a line at the level of its entries that opens nothing ends a row: an agent, a stack or a field.
ROW_ENDS = re.compile(r"^ {0,4}(?! |.*[\[{]$).*\n", re.M)


def take_apart(text: str) -> tuple[list, dict]:
    """A list as fingerprints: every row under its own, and groups of them under theirs, until 32 or fewer are left.
    A group ends where a fingerprint ends in 0, so a changed row changes its own group and no other."""
    parts = {}

    def keep(part):
        name = hashlib.sha256((part if isinstance(part, str) else " ".join(part)).encode("utf-8")).hexdigest()[:12]
        parts[name] = part
        return name

    cuts = [0, *(end.end() for end in ROW_ENDS.finditer(text)), len(text)]
    names = [keep(text[a:b]) for a, b in zip(cuts, cuts[1:]) if a < b]
    while len(names) > 32:
        groups = [[]]
        for name in names:
            groups[-1].append(name)
            if name.endswith("0"):
                groups.append([])
        names = [keep(group) for group in groups if group]
    return names, parts


def read_rows(shelf: Path) -> tuple[dict, dict]:
    """Every row and every list on a shelf. A changed file, or a row that a list names and nobody has, is an error."""
    parts, lists = {}, {}
    for path in sorted(shelf.glob("*.json")):
        content = path.read_bytes()
        if hashlib.sha256(content).hexdigest()[:12] != path.stem:
            raise ValueError(f"a kept list was changed: {path}")
        kept = json.loads(content)
        parts.update(kept["new"])
        lists[path] = kept
    named = {n for kept in lists.values() for n in kept["rows"]}
    named.update(n for part in parts.values() if isinstance(part, list) for n in part)
    if named - parts.keys():
        raise ValueError(f"{len(named - parts.keys())} kept rows are gone from {shelf}: bring back the file deleted there, git has it")
    return parts, lists


def whole_list(path: Path) -> bytes:
    """The list that a file in versions/.../rows/ stands for, put together again to the letter."""
    parts, lists = read_rows(path.parent)

    def text(names):
        return "".join(parts[n] if isinstance(parts[n], str) else text(parts[n]) for n in names)

    content = text(lists[path]["rows"]).encode("utf-8")
    if hashlib.sha256(content).hexdigest() != lists[path]["sha256"]:
        raise ValueError(f"the list can't be put together again: {path}")
    return content


def publish_list(name: str, extension: str, content: bytes, root: Path = ROOT) -> dict:
    """Keep a list row by row: a new copy holds the rows that nobody kept before, and fingerprints for all the others.
    What is small, or one long line such as a picture, is kept whole."""
    if len(content) < 50_000 or content.count(b"\n") < 100:
        return publish_frame(name, extension, content, root)
    digest = hashlib.sha256(content).hexdigest()
    parts, lists = read_rows(root / "versions" / name / "rows")
    path = next((p for p, kept in lists.items() if kept["sha256"] == digest), None)
    if path is None:
        names, mine = take_apart(content.decode("utf-8"))
        path = root / publish_frame(f"{name}/rows", ".json", json_bytes({
            "schema": "rar-kept-list/1.0", "list": f"{name}{extension}", "sha256": digest, "rows": names,
            "new": {n: part for n, part in mine.items() if n not in parts},
        }, rows=True), root)["path"]
        whole_list(path)
    return {"sha256": digest, "sha8": digest[:12], "path": path.relative_to(root).as_posix()}


if __name__ == "__main__":   # python3 scripts/static_api.py versions/registry/rows/NAME.json > registry.json
    sys.stdout.buffer.write(whole_list(Path(sys.argv[1])))
