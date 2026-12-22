"""carry.py: the buddy carries what you put into Claude Code home to your Brainstem.

Everything you made or said in Claude Code is copied, on this machine only, into
~/.brainstem/carried/claude-code/ (CARRY_HOME overrides): every session transcript, your memory notes,
CLAUDE.md files, skills, agents, commands, mods, plans, prompt history, pasted text, uploads, file history, your
buddy's record, and your settings with secrets taken out. Then it indexes your words and Claude's replies so the
Brainstem can search them (recall).

Left behind on purpose, listed in manifest.json: login tokens and anything holding them (~/.claude.json and its
backups, .credentials.json, shell snapshots, session-env), Claude Code's own program and the plugins other people
wrote, and its caches, logs and telemetry.

Copies are incremental: a file already carried with the same size and time is skipped. Standard library only.
"""
import datetime
import json
import os
import re
import shutil
import sqlite3
import sys

CLAUDE = os.path.expanduser("~/.claude")

# What is yours, by where Claude Code keeps it.
YOURS = [
    ("projects", "every session transcript, by project, and your memory notes"),
    ("history.jsonl", "every prompt you typed"),
    ("CLAUDE.md", "your global instructions"),
    ("skills", "your skills"),
    ("agents", "your subagents"),
    ("commands", "your slash commands"),
    ("dev-mods", "the mods you had made"),
    ("plans", "your plans"),
    ("todos", "your task lists"),
    ("paste-cache", "text you pasted"),
    ("uploads", "files you uploaded"),
    ("file-history", "the versions of your files Claude Code kept"),
    ("keybindings.json", "your key bindings"),
]
SCRUBBED = ["settings.json", "settings.local.json"]      # yours, copied with secret values taken out
LEFT_BEHIND = {
    "~/.claude.json and backups/": "holds your login tokens",
    ".credentials.json": "your login token",
    "cc-plugin-buddy/": "Claude Code's own buddy internals (clean room: never opened)",
    "shell-snapshots/, session-env/": "can hold environment secrets",
    "plugins/": "code other people wrote (the list of what you installed is kept in installed-plugins.json)",
    "the Claude Code program": "Anthropic's, not yours",
    "cache/, debug/, telemetry/, statsig/, daemon*, jobs/, state/": "Claude Code's own working files",
}
SECRETISH = re.compile(r"token|secret|passw|api[_-]?key|apikey|auth|credential|cookie|private", re.I)


def home():
    return os.path.expanduser(os.environ.get("CARRY_HOME") or "~/.brainstem/carried/claude-code")


# ---------------------------------------------------------------- copying

def _copy_tree(src, dst, stats):
    if os.path.islink(src):
        return
    if os.path.isdir(src):
        for name in os.listdir(src):
            _copy_tree(os.path.join(src, name), os.path.join(dst, name), stats)
        return
    try:
        st = os.stat(src)
        if os.path.exists(dst):
            dt = os.stat(dst)
            if dt.st_size == st.st_size and int(dt.st_mtime) == int(st.st_mtime):
                stats["kept"] += 1
                return
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)
        stats["copied"] += 1
        stats["bytes"] += st.st_size
    except OSError as e:
        stats["errors"].append("%s: %s" % (src, e.strerror))


def scrub(obj):
    """Settings with every secret-looking value replaced, so the copy can travel."""
    if isinstance(obj, dict):
        return {k: ("<left behind: secret>" if SECRETISH.search(k) and isinstance(v, str) else scrub(v))
                for k, v in obj.items()}
    if isinstance(obj, list):
        return [scrub(v) for v in obj]
    return obj


def _scrubbed_copy(src, dst):
    try:
        with open(src) as f:
            data = json.load(f)
    except (OSError, ValueError):
        return False
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(dst, "w") as f:
        json.dump(scrub(data), f, indent=2)
    return True


def _installed_plugins():
    names = set()
    for p in ("settings.json", "plugins/installed_plugins.json"):
        try:
            with open(os.path.join(CLAUDE, p)) as f:
                d = json.load(f)
        except (OSError, ValueError):
            continue
        for key in ("enabledPlugins", "plugins"):
            v = d.get(key)
            if isinstance(v, dict):
                names.update(v)
    return sorted(names)


def _repo_instructions(cwds, out, stats):
    """The CLAUDE.md / AGENTS.md of every folder you worked in, kept by folder."""
    n = 0
    for cwd in sorted(cwds):
        for name in ("CLAUDE.md", "AGENTS.md", os.path.join(".claude", "CLAUDE.md")):
            src = os.path.join(cwd, name)
            if os.path.isfile(src):
                slug = re.sub(r"[^A-Za-z0-9._-]+", "-", cwd).strip("-")
                _copy_tree(src, os.path.join(out, "repos", slug, name), stats)
                n += 1
        local = os.path.join(cwd, ".claude", "settings.json")
        if os.path.isfile(local):
            slug = re.sub(r"[^A-Za-z0-9._-]+", "-", cwd).strip("-")
            _scrubbed_copy(local, os.path.join(out, "repos", slug, ".claude", "settings.json"))
    return n


# ---------------------------------------------------------------- the index

def _texts(content):
    if isinstance(content, str):
        return [content]
    out = []
    for part in content or []:
        if isinstance(part, dict) and part.get("type") == "text" and part.get("text"):
            out.append(part["text"])
    return out


def _db(out):
    db = sqlite3.connect(os.path.join(out, "index.db"))
    db.execute("create table if not exists files(path text primary key, size int, mtime int)")
    db.execute("create virtual table if not exists turns using fts5(text, role unindexed, session unindexed, "
               "project unindexed, ts unindexed, path unindexed)")
    return db


def _index(out, cwds):
    db = _db(out)
    seen = {r[0]: (r[1], r[2]) for r in db.execute("select path, size, mtime from files")}
    indexed = 0
    root = os.path.join(out, "projects")
    for dirpath, _, files in os.walk(root):
        for name in files:
            p = os.path.join(dirpath, name)
            rel = os.path.relpath(p, out)
            st = os.stat(p)
            if seen.get(rel) == (st.st_size, int(st.st_mtime)):
                continue
            project = os.path.relpath(dirpath, root).split(os.sep)[0]
            rows = []
            if name.endswith(".jsonl"):
                with open(p, errors="ignore") as f:
                    for line in f:
                        if '"type":"user"' not in line and '"type":"assistant"' not in line \
                                and '"type": "user"' not in line and '"type": "assistant"' not in line:
                            continue
                        try:
                            d = json.loads(line)
                        except ValueError:
                            continue
                        if d.get("type") not in ("user", "assistant") or d.get("isSidechain"):
                            continue
                        if d.get("cwd"):
                            cwds.add(d["cwd"])
                        for t in _texts((d.get("message") or {}).get("content")):
                            if t.startswith("<") and t.lstrip("<").split(">")[0] in ("system-reminder", "command-name",
                                                                                     "local-command-stdout"):
                                continue
                            rows.append((t[:8000], d["type"], d.get("sessionId") or name[:-6], project,
                                         d.get("timestamp", ""), rel))
            elif name.endswith(".md") and os.sep + "memory" + os.sep in p:
                with open(p, errors="ignore") as f:
                    rows.append((f.read()[:8000], "memory", "", project,
                                 datetime.datetime.fromtimestamp(st.st_mtime).isoformat(), rel))
            else:
                continue
            db.execute("delete from turns where path = ?", (rel,))
            # the turns the buddy swallowed live are in this transcript now: keep one copy
            for sess in {r[2] for r in rows if r[2]}:
                db.execute("delete from turns where path like 'live/%' and session = ?", (sess,))
            db.executemany("insert into turns values (?,?,?,?,?,?)", rows)
            db.execute("insert or replace into files values (?,?,?)", (rel, st.st_size, int(st.st_mtime)))
            indexed += 1
    db.commit()
    total = db.execute("select count(*) from turns").fetchone()[0]
    sessions = db.execute("select count(distinct session) from turns where session != ''").fetchone()[0]
    db.close()
    return indexed, total, sessions


# ---------------------------------------------------------------- the two verbs

def carry(quiet=False):
    out = home()
    os.makedirs(out, exist_ok=True)
    os.chmod(out, 0o700)
    stats = {"copied": 0, "kept": 0, "bytes": 0, "errors": []}
    carried = {}
    for rel, what in YOURS:
        src = os.path.join(CLAUDE, rel)
        if os.path.exists(src):
            _copy_tree(src, os.path.join(out, rel), stats)
            carried[rel] = what
    for rel in SCRUBBED:
        if _scrubbed_copy(os.path.join(CLAUDE, rel), os.path.join(out, rel)):
            carried[rel] = "your settings, secret values taken out"
    with open(os.path.join(out, "installed-plugins.json"), "w") as f:
        json.dump(_installed_plugins(), f, indent=2)

    cwds = set()
    known = os.path.join(out, "worked-in.json")
    try:
        with open(known) as f:
            cwds.update(json.load(f))
    except (OSError, ValueError):
        pass
    indexed, turns, sessions = _index(out, cwds)
    with open(known, "w") as f:
        json.dump(sorted(cwds), f, indent=2)
    repos = _repo_instructions(cwds, out, stats)

    manifest = {
        "carried_at": datetime.datetime.now().isoformat(timespec="seconds"),
        "from": CLAUDE, "to": out, "carried": carried, "left_behind": LEFT_BEHIND,
        "files_copied": stats["copied"], "files_unchanged": stats["kept"], "bytes_copied": stats["bytes"],
        "sessions": sessions, "turns_indexed": turns, "files_reindexed": indexed,
        "folders_worked_in": len(cwds), "repo_instruction_files": repos, "errors": stats["errors"][:50],
    }
    with open(os.path.join(out, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=2)
    return manifest


def recall(query, n=8, world=None, world_of=None, hidden=None):
    """world_of(project) -> world or None. With it, hits from another world are dropped (and counted in hidden[0]):
    a folder in a world sees its world and facts that belong to none; a folder in no world sees only those."""
    out = home()
    if not os.path.exists(os.path.join(out, "index.db")):
        return []
    words = re.findall(r"[\w'-]+", query)
    if not words:
        return []
    match = " ".join('"%s"' % w.replace('"', "") for w in words)
    db = _db(out)
    rows = db.execute(
        "select role, session, project, ts, snippet(turns, 0, '[', ']', ' … ', 18) from turns "
        "where turns match ? order by rank limit ?", (match, n * 8 if world_of else n)).fetchall()
    db.close()
    if world_of:
        keep = []
        for r in rows:
            w = r[2][6:] if r[2].startswith("world:") else world_of(r[2])
            if w and w != world:
                if hidden is not None:
                    hidden[0] += 1
                continue
            keep.append(r)
        rows = keep[:n]
    return [{"role": r[0], "session": r[1], "project": r[2], "when": r[3][:16].replace("T", " "), "snippet": r[4]}
            for r in rows]


def main(argv):
    if argv and argv[0] == "recall":
        hits = recall(" ".join(argv[1:]))
        if not hits:
            print("nothing found (run: buddy.py carry, first)")
        for h in hits:
            print("%s  %-9s %s\n    %s%s" % (h["when"], h["role"], h["project"], h["snippet"].replace("\n", " "),
                                            "\n    claude --resume " + h["session"] if h["session"] else ""))
        return 0
    m = carry()
    print("carried home to %s: %d files copied (%.1f MB), %d unchanged; %d sessions, %d turns searchable; "
          "%d instruction files from %d folders. Left behind: login tokens, Claude Code's own program and caches."
          % (m["to"], m["files_copied"], m["bytes_copied"] / 1e6, m["files_unchanged"], m["sessions"],
             m["turns_indexed"], m["repo_instruction_files"], m["folders_worked_in"]))
    if m["errors"]:
        print("could not read %d files (first: %s)" % (len(m["errors"]), m["errors"][0]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
