"""digest.py: the buddy swallows what you work on, digests it into facts, and absorbs them into your Brainstem.

  swallow     one turn of your work (JSON on stdin: session, prompt, answer, tools, files, cwd), kept and
              searchable at once
  eat         a file, a folder or text you hand it, kept and searchable (secrets files are refused)
  undigested  the turns swallowed since the last digest, as JSON, for a model to boil down
  absorb      the facts that model found (JSON on stdin), written into the Brainstem's own memory
              (.brainstem_data/shared_memories/memory.json, the same records its ManageMemory agent writes)

Everything stays on this machine, under the carried folder (carry.py's home). Standard library only.
"""
import datetime
import hashlib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import carry  # noqa: E402

BRAINSTEM = os.path.expanduser(os.environ.get("BUDDY_BRAINSTEM") or "~/.brainstem/src/rapp_brainstem")
TEXTY = re.compile(r"\.(md|txt|py|js|ts|tsx|jsx|json|ya?ml|toml|ini|cfg|sh|zsh|rb|go|rs|java|kt|swift|c|h|cpp|cs|"
                   r"html|css|sql|csv|tsv|xml|rst|org|tex|ipynb|jsonl)$", re.I)
SECRET_FILE = re.compile(r"(^|/)(\.env(\..*)?|.*\.pem|.*\.key|id_[a-z0-9]+|.*credentials.*|.*secret.*|.*token.*|"
                         r"\.netrc|\.npmrc|\.pypirc)$", re.I)
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build", ".next", ".cache"}


def _root(*parts):
    p = os.path.join(carry.home(), *parts)
    os.makedirs(os.path.dirname(p) if os.path.splitext(p)[1] else p, exist_ok=True)
    return p


def _now():
    return datetime.datetime.now().isoformat(timespec="seconds")


def _index(rows):
    """rows: (text, role, session, project, ts, path). Live rows are searchable at once."""
    db = carry._db(carry.home())
    db.executemany("insert into turns values (?,?,?,?,?,?)", rows)
    db.commit()
    db.close()


# ---------------------------------------------------------------- swallow and eat

def swallow(turn):
    turn = {k: turn.get(k) for k in ("session", "prompt", "answer", "tools", "files", "cwd")}
    turn["when"] = _now()
    day = datetime.date.today().isoformat()
    path = _root("live", day + ".jsonl")
    with open(path, "a") as f:
        f.write(json.dumps(turn) + "\n")
    project = re.sub(r"[^A-Za-z0-9]+", "-", turn.get("cwd") or "").strip("-")
    rows = []
    if turn.get("prompt"):
        rows.append((str(turn["prompt"])[:8000], "user", turn.get("session") or "", project, turn["when"], "live/" + day))
    if turn.get("answer"):
        rows.append((str(turn["answer"])[:8000], "assistant", turn.get("session") or "", project, turn["when"],
                     "live/" + day))
    _index(rows)
    return {"swallowed": len(rows)}


def _chunks(text, size=4000):
    for i in range(0, len(text), size):
        yield text[i:i + size]


def eat(target):
    """A file, a folder (text files only, at most 500) or plain text."""
    eaten, refused = [], []
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    paths = []
    t = os.path.expanduser(target)
    if os.path.isdir(t):
        for dirpath, dirs, files in os.walk(t):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for name in sorted(files):
                paths.append(os.path.join(dirpath, name))
                if len(paths) >= 2000:
                    break
    elif os.path.isfile(t):
        paths = [t]
    rows = []
    if not paths:
        text = target.strip()
        if not text:
            return {"eaten": [], "refused": []}
        name = "text-%s-%s.txt" % (stamp, hashlib.sha1(text.encode()).hexdigest()[:6])
        with open(_root("eaten", name), "w") as f:
            f.write(text)
        rows += [(c, "eaten", "", "eaten", _now(), "eaten/" + name) for c in _chunks(text)]
        eaten.append(name)
    for p in paths:
        if len(eaten) >= 500:
            refused.append((p, "over 500 files"))
            break
        if SECRET_FILE.search(p):
            refused.append((p, "looks like a secret"))
            continue
        if not TEXTY.search(p) or os.path.getsize(p) > 1_000_000:
            continue
        try:
            with open(p, errors="strict") as f:
                text = f.read()
        except (OSError, UnicodeDecodeError):
            continue
        safe = re.sub(r"[^A-Za-z0-9._-]+", "-", os.path.abspath(p)).strip("-")
        dst = _root("eaten", stamp, safe)
        with open(dst, "w") as f:
            f.write(text)
        rows += [(c, "eaten", "", os.path.basename(p), _now(), "eaten/%s/%s" % (stamp, safe)) for c in _chunks(text)]
        eaten.append(p)
    _index(rows)
    return {"eaten": eaten, "refused": refused[:20], "pieces": len(rows)}


# ---------------------------------------------------------------- digest and absorb

def _cursor_path():
    return _root("digest-cursor.json")


def undigested(limit=12, extra_exclude=()):
    try:
        with open(_cursor_path()) as f:
            cur = json.load(f)
    except (OSError, ValueError):
        cur = {}
    turns, upto = [], dict(cur)
    live = _root("live")
    for name in sorted(os.listdir(live)):
        done = cur.get(name, 0)
        with open(os.path.join(live, name)) as f:
            lines = f.readlines()
        for i in range(done, len(lines)):
            if len(turns) >= limit:
                break
            upto[name] = i + 1
            try:
                t = json.loads(lines[i])
            except ValueError:
                continue
            if _excluded(re.sub(r"[^A-Za-z0-9]+", "-", t.get("cwd") or ""), extra_exclude):
                continue                                   # read past, never digested
            turns.append({"when": t.get("when"), "cwd": t.get("cwd"), "prompt": (t.get("prompt") or "")[:600],
                          "answer": (t.get("answer") or "")[:1200], "files": (t.get("files") or [])[:10]})
    cwds = [t["cwd"] for t in turns if t.get("cwd")]
    project = re.sub(r"[^A-Za-z0-9]+", "-", max(set(cwds), key=cwds.count)).strip("-") if cwds else ""
    return {"turns": turns, "upto": upto, "project": project}


DIGEST_PROMPT = (
    "You digest a person's recent work sessions into durable memory for their own assistant. From the turns below, "
    "pull out 0 to 5 facts worth remembering for weeks: decisions made, preferences and rules the person stated, "
    "project facts (names, paths, what was built and where), open threads. Skip chatter, one-off details and anything "
    "secret (keys, tokens, passwords). Each fact one plain sentence that stands alone. Answer with JSON only: "
    '{"facts": [{"fact": "...", "kind": "decision|preference|project|thread", "importance": 1-5}]}')


def prompt():
    """The digest prompt, plus the herd's worlds when there is a herd, so each fact names its world."""
    import worlds
    return DIGEST_PROMPT + worlds.world_prompt()


def _brainstem_storage():
    if not os.path.isdir(BRAINSTEM):
        return None
    import worlds
    LS = worlds._ls(BRAINSTEM)
    return worlds.Store(LS, os.path.join(BRAINSTEM, ".brainstem_data")) if LS else None


def absorb(payload):
    facts = [f for f in (payload.get("facts") or []) if isinstance(f, dict) and str(f.get("fact") or "").strip()]
    absorbed, skipped, landed = [], 0, []
    # The herd: each fact goes to its world's OpenRappter room (a placed folder decides; else the model's pick);
    # a fact with no world stays in the person's own Brainstem.
    import worlds
    groups = {}
    for f in facts:
        groups.setdefault(worlds.route(f, payload.get("project")), []).append(f)

    def adder(group, world):
        def add(memory):
            if not isinstance(memory, dict):
                raise ValueError("Memory store is not a JSON object; refusing to overwrite it.")
            have = {str(v.get("message", "")).strip().lower() for v in memory.values() if isinstance(v, dict)}
            for f in group:
                text = str(f["fact"]).strip()
                if text.lower() in have:
                    continue
                try:
                    imp = max(1, min(5, int(f.get("importance", 3))))
                except (TypeError, ValueError):
                    imp = 3
                now = datetime.datetime.now()
                memory[hashlib.sha1(text.encode()).hexdigest()[:32]] = {
                    "conversation_id": "claude-code", "session_id": "buddy-digest", "message": text,
                    "mood": "neutral", "theme": str(f.get("kind") or "fact"), "importance": imp,
                    "tags": ["claude-code", "buddy-digest"]
                            + (["project:" + str(payload["project"])] if payload.get("project") else [])
                            + (["world:" + world] if world else []),
                    "date": now.strftime("%Y-%m-%d"),
                    "time": now.strftime("%H:%M:%S")}
                have.add(text.lower())
                absorbed.append(text)
                landed.append((text, world))
            return memory
        return add

    for world, fs in groups.items():
        store = worlds.room_storage(world, BRAINSTEM) if world else None
        if store is None:
            world, store = None, _brainstem_storage()
        if store is not None:
            store.update_json(adder(fs, world))
        else:
            adder(fs, world)({})

    if facts:
        skipped = len(facts) - len(absorbed)
        with open(_root("digested.jsonl"), "a") as out:
            for text in absorbed:
                out.write(json.dumps({"when": _now(), "fact": text}) + "\n")
        _index([(t, "digested", "", ("world:" + w) if w else "digested", _now(), "digested") for t, w in landed])
    if payload.get("upto"):
        with open(_cursor_path(), "w") as f:
            json.dump(payload["upto"], f)
    bf = payload.get("backfill")
    if isinstance(bf, dict) and bf.get("session") is not None:
        mark_backfilled(bf["session"], int(bf.get("part", 0)))
    where = {}
    for text, world in landed:
        where[world or "brainstem"] = where.get(world or "brainstem", 0) + 1
    for world, n in where.items():
        if world != "brainstem":
            worlds.book(worlds.rooms()[world], "said", {"agent": "buddy", "said": "learned %d new fact%s" % (n, "" if n == 1 else "s")})
    return {"absorbed": absorbed, "already_known": skipped, "into": where}


# ---------------------------------------------------------------- backfill: digest the sessions from before the buddy

# Never digested (backfill or live): automated runs (scratch, worktrees, climbers). Add the folders that hold other
# people's private data (customers, clients) with `buddy.py diet exclude <word>`: they must not end up in a Brainstem
# that is backed up or carried off this machine. The person's own list lives in their buddy.json, never here.
EXCLUDE = ["private-tmp", "private-var", "scratchpad", "worktree", "climb"]
CHUNK = 12000


def _backfill_state():
    try:
        with open(_root("backfill.json")) as f:
            return json.load(f)
    except (OSError, ValueError):
        return {"done": {}}


def _excluded(project, extra=()):
    low = project.lower()
    return any(w.lower() in low for w in list(EXCLUDE) + list(extra))


def backlog(extra_exclude=()):
    """The next piece of an old session to digest, or None when all are digested. A session counts if a person
    typed at least two prompts in it (one-prompt sessions are automated runs)."""
    state = _backfill_state()
    db = carry._db(carry.home())
    rows = db.execute("select session, project, role, text, ts from turns where session != '' and role in "
                      "('user','assistant') and path not like 'live/%' order by ts").fetchall()
    db.close()
    sessions = {}
    for sess, proj, role, text, ts in rows:
        if _excluded(proj, extra_exclude):
            continue
        sessions.setdefault(sess, {"project": proj, "last": ts, "turns": []})
        s = sessions[sess]
        s["last"] = ts
        s["turns"].append({"role": role, "text": text[:500] if role == "user" else text[:300]})
    eligible = [(k, v) for k, v in sessions.items() if sum(t["role"] == "user" for t in v["turns"]) >= 2]
    eligible.sort(key=lambda kv: kv[1]["last"], reverse=True)
    total_parts = 0
    todo = None
    for sess, s in eligible:
        parts, cur, size = [], [], 0
        for t in s["turns"]:
            if size + len(t["text"]) > CHUNK and cur:
                parts.append(cur)
                cur, size = [], 0
            cur.append(t)
            size += len(t["text"])
        if cur:
            parts.append(cur)
        total_parts += len(parts)
        done = state["done"].get(sess, 0)
        if todo is None and done < len(parts):
            todo = {"session": sess, "project": s["project"], "part": done, "parts": len(parts),
                    "turns": parts[done]}
    left = total_parts - sum(min(v, total_parts) for v in state["done"].values())
    if todo:
        todo.update({"sessions": len(eligible), "parts_total": total_parts, "parts_left": max(left, 1),
                     "prompt": prompt()})
    return todo


def mark_backfilled(session, part):
    state = _backfill_state()
    state["done"][session] = max(state["done"].get(session, 0), part + 1)
    with open(_root("backfill.json"), "w") as f:
        json.dump(state, f)


# ---------------------------------------------------------------- seen: the same error, met before

def signature(error_text):
    """The words that make an error itself: its last Error/Exception line, else its first meaningful line."""
    lines = [l.strip() for l in (error_text or "").splitlines() if l.strip()]
    hit = next((l for l in reversed(lines) if re.search(r"(Error|Exception|error:|fatal:|failed|not found)", l)), "")
    line = hit or (lines[0] if lines else "")
    line = re.sub(r"(/[\w.@-]+)+", " ", line)                 # paths differ between runs
    line = re.sub(r"\b[0-9a-f]{7,}\b|\b\d+\b", " ", line)       # so do ids and numbers
    noise = {"https", "http", "www", "com", "org", "github", "line", "file", "the", "and", "for", "with"}
    words = [w for w in re.findall(r"[A-Za-z_][\w'-]{2,}", line) if w.lower() not in noise][:8]
    return " ".join(words)


def seen(error_text, session=""):
    sig = signature(error_text)
    if len(sig.split()) < 2:
        return None
    match = " ".join('"%s"' % w for w in sig.split())
    db = carry._db(carry.home())
    rows = db.execute("select session, ts, snippet(turns, 0, '', '', ' … ', 14) from turns where turns match ? "
                      "and role = 'assistant' and session != ? order by rank limit 1", (match, session)).fetchall()
    db.close()
    if not rows:
        return None
    sess, ts, snip = rows[0]
    return {"signature": sig, "session": sess, "when": ts[:10], "snippet": " ".join(snip.split())}


# ---------------------------------------------------------------- pages: one living page per project

def _pretty(project):
    return re.sub(r"^-?Users-[^-]+-?", "", project).replace("-", " ").strip() or "home folder"


def pages():
    """From what the Brainstem knows (digested facts tagged with a project), one markdown page per project."""
    store = _brainstem_storage()
    memory = {}
    if store is not None:
        store.set_memory_context(None)
        memory = dict(store.read_json() or {})
    import worlds
    for w in worlds.rooms():                       # and every world's room in OpenRappter
        rs = worlds.room_storage(w, BRAINSTEM)
        if rs is not None:
            memory.update(rs.read_json() or {})
    by = {}
    for m in memory.values():
        if not isinstance(m, dict) or "buddy-digest" not in (m.get("tags") or []):
            continue
        proj = next((t[8:] for t in m["tags"] if t.startswith("project:")), "recent work")
        by.setdefault(proj, []).append(m)
    out = _root("pages")
    order = {"decision": 0, "project": 1, "preference": 2, "thread": 3}
    written = []
    for proj, facts in sorted(by.items()):
        facts.sort(key=lambda m: (order.get(m.get("theme"), 9), -int(m.get("importance", 3))))
        lines = ["# " + _pretty(proj), "", "_What the buddy has digested about this project. Rewritten each time "
                 "`buddy.py pages` runs._", ""]
        heads = {"decision": "Decisions", "project": "What exists", "preference": "How you like it",
                 "thread": "Open threads"}
        seen_head = None
        for m in facts:
            head = heads.get(m.get("theme"), "Other")
            if head != seen_head:
                lines += ["", "## " + head]
                seen_head = head
            lines.append("- %s _(%s)_" % (m.get("message", ""), m.get("date", "")))
        name = re.sub(r"[^A-Za-z0-9._-]+", "-", _pretty(proj)) + ".md"
        with open(os.path.join(out, name), "w") as f:
            f.write("\n".join(lines) + "\n")
        written.append(name)
    return {"pages": written, "folder": out}
