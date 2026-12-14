"""Use ClaudeExtract action account, sign in directly in installed Chrome and click Start.
For one project use browser with its URL. For a downloaded export use export_zip.
Review the private text and gaps before passing the run ID to ClaudeToAgents.
No binary originals, password handling, or automatic installation.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time
import uuid
from zipfile import BadZipFile, ZipFile

if __name__ != "__main__":
    try:
        from agents.basic_agent import BasicAgent
    except ImportError:
        from basic_agent import BasicAgent
else:
    BasicAgent = object

__manifest__ = {
    "schema": "rapp-agent/1.0", "name": "@local/claude-extract",
    "display_name": "Claude Extract", "version": "1.0.0",
    "description": "Archive Claude.ai workspace content or capture a single project as local JSON.",
    "dependencies": ["@rapp/basic_agent"], "requires_env": [],
}
ROOT = Path.home() / ".grail-claude"
INDEX = "https://claude.ai/projects"
PLAYWRIGHT = "1.65.3"
KINDS = ("description", "instructions", "file", "memory", "chat", "attachment", "artifact", "gap", "check")
GUIDE = "Use status with your run ID. Captures are saved locally and unencrypted."


def _url(value, kind="project"):
    match = re.fullmatch(r"https://claude\.ai/" + kind + r"/([a-fA-F0-9-]{36})/?", value)
    if not match or str(uuid.UUID(match[1])) != match[1].lower():
        raise ValueError("Use a direct https://claude.ai/" + kind + "/<UUID> link.")
    return value.rstrip("/")


def _dir(run):
    if not re.fullmatch("[a-f0-9]{32}", run):
        raise ValueError("Supply the run returned by start.")
    folder = ROOT / run
    if folder.is_symlink() or not folder.is_dir():
        raise ValueError("Unknown run.")
    return folder


def _save(path, text):
    fd, tmp = tempfile.mkstemp(dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as stream:
            stream.write(text)
        os.replace(tmp, path)
    finally:
        Path(tmp).unlink(missing_ok=True)


def _load(folder):
    path = folder / "project.json"
    if path.is_symlink():
        raise ValueError("Invalid snapshot.")
    return json.loads(path.read_text(encoding="utf-8"))


def _store(folder, data):
    text = json.dumps(data, ensure_ascii=False, indent=2)
    if len(text) > 2_000_000:
        raise ValueError("Snapshot exceeds 2 million characters. Split the import; item not saved.")
    _save(folder / "project.json", text)


def _start(url, title, account=False):
    url = INDEX if account else _url(url)
    ROOT.mkdir(mode=0o700, exist_ok=True)
    folder = ROOT / uuid.uuid4().hex
    folder.mkdir(mode=0o700)
    _store(folder, {"url": url, "title": title.strip()[:120] or "Claude project", "items": [], "account": account})
    return folder


def _record(folder, kind, label, text, source, question=""):
    data = _load(folder)
    if kind not in KINDS or not text.strip() or not label.strip() or len(label) > 200:
        raise ValueError("Provide a supported type, short label and nonempty text.")
    source = source.rstrip("/")
    if source != data["url"]:
        if kind not in ("chat", "attachment", "artifact", "check", "gap"):
            raise ValueError("Wrong project.")
        _url(source, "chat")
    elif kind in ("chat", "check"):
        raise ValueError("Use the direct chat link after verifying its parent project.")
    if kind == "check" and not question.strip():
        raise ValueError("A check needs the original question and Claude answer.")
    item = dict(kind=kind, label=label, text=text, source=source)
    if kind == "check":
        item["question"] = question
    for old in data["items"]:
        if old == item:
            return
        if source == old["source"] and source != data["url"] and "check" in (kind, old["kind"]):
            raise ValueError("Use a separate chat for each held-out check.")
        if (kind, label, source) == (old["kind"], old["label"], old["source"]):
            raise ValueError("Label already used. Give this version a distinct label.")
    data["items"].append(item)
    _store(folder, data)


def _status(folder):
    data = _load(folder)
    if data.get("account"):
        return {"next": "After review use ClaudeToAgents with this run ID.", "run": folder.name, "folder": str(folder), "report": str(folder / "archive.json"),
                "status": (folder / "status.txt").read_text(encoding="utf-8")}
    return {"next": "After review use ClaudeToAgents with this run ID.", "run": folder.name, "folder": str(folder), "project": data["url"],
            "records": [(i["kind"], i["label"]) for i in data["items"]],
            "not_captured": [k for k in KINDS if k != "gap" and not any(i["kind"] == k for i in data["items"])],
            "browser": (folder / "status.txt").read_text(encoding="utf-8") if (folder / "status.txt").exists() else "not started"}


def _import_export():
    path = Path.home() / "Downloads" / "claude-export.zip"
    if path.is_symlink() or not path.is_file():
        raise ValueError("In regular Chrome, use Claude.ai Settings > Privacy > Export data. "
                         "Save the downloaded ZIP as Downloads/claude-export.zip, then retry export_zip.")
    tables = {}
    try:
        with ZipFile(path) as archive:
            for key in ("projects", "conversations"):
                matches = [f for f in archive.infolist() if f.filename.split("/")[-1] == key + ".json"]
                if not matches:
                    tables[key] = []
                    continue
                if len(matches) != 1 or matches[0].file_size > 128 * 1024**2 or matches[0].flag_bits & 1:
                    raise ValueError(f"Expected one unencrypted {key}.json up to 128 MiB.")
                rows = json.loads(archive.read(matches[0]))
                if isinstance(rows, dict):
                    rows = rows.get(key)
                if not isinstance(rows, list) or not all(isinstance(r, dict) for r in rows):
                    raise ValueError("Unsupported export schema for " + key)
                tables[key] = rows
    except (BadZipFile, UnicodeError, NotImplementedError) as exc:
        raise ValueError("Cannot read this Claude export ZIP.") from exc
    if not any(tables.values()):
        raise ValueError("No projects or conversations in the export.")

    folder = _start("", "Claude export", account=True)
    groups = {}
    gaps = []

    def field(row, *keys):
        return next((row[k] for k in keys if isinstance(row.get(k), str) and row[k].strip()), "")

    def identity(row, kind, number):
        try:
            return _url("https://claude.ai/" + kind + "/" + field(row, "uuid", "id"), kind)
        except ValueError:
            return f"export:{kind}:{number}"

    for n, project in enumerate(tables["projects"], 1):
        url = identity(project, "project", n)
        if url in groups:
            raise ValueError("Duplicate project ID in export.")
        title = field(project, "name", "title") or f"Project {n}"
        items = []
        groups[url] = {"title": title[:120], "url": url, "items": items}
        for kind, keys in (("description", ("description",)), ("instructions", ("instructions", "custom_instructions", "prompt_template"))):
            value = field(project, *keys)
            if value:
                items.append(dict(kind=kind, label=kind, text=value, source=url))
        for key in ("docs", "documents", "knowledge", "files", "attachments"):
            docs = project.get(key, [])
            if not isinstance(docs, list):
                gaps.append(f"Project {n}: unsupported {key}")
                continue
            for doc in docs:
                body = field(doc, "content", "text", "extracted_content") if isinstance(doc, dict) else ""
                if body:
                    items.append(dict(kind="file", label=field(doc, "filename", "file_name", "name", "title")[:200] or key,
                                      text=body, source=url))
                else:
                    gaps.append(f"Project {n}: missing document text")

    for n, chat in enumerate(tables["conversations"], 1):
        url = identity(chat, "chat", n)
        title = field(chat, "name", "title")[:120] or f"Chat {n}"
        parent = "https://claude.ai/project/" + field(chat, "project_uuid", "project_id")
        messages = chat.get("chat_messages")
        turns = []
        incomplete = False
        for msg in messages if isinstance(messages, list) else []:
            if not isinstance(msg, dict) or msg.get("sender") not in ("human", "assistant"):
                incomplete = True
                continue
            blocks = msg.get("content") or []
            parts = [b["text"] for b in blocks if isinstance(b, dict) and b.get("type") == "text"
                     and isinstance(b.get("text"), str)] if isinstance(blocks, list) else []
            body = field(msg, "text") or "\n".join(parts)
            if not body or not isinstance(blocks, list) or len(parts) != len(blocks) or msg.get("attachments") or msg.get("files"):
                incomplete = True
            if body:
                turns.append(msg["sender"] + ": " + body)
        if incomplete or not turns:
            gaps.append(f"Chat {n}: missing or non-text content")
        if turns:
            if parent not in groups:
                if url in groups:
                    raise ValueError("Duplicate standalone chat ID in export.")
                groups[url] = {"url": url, "title": title, "items": []}
                parent = url
            groups[parent]["items"].append(dict(kind="chat", label=title, text="\n\n".join(turns), source=url))
    snapshots = []
    for number, data in enumerate(groups.values(), 1):
        dest = folder / f"snapshot-{number:05d}"
        dest.mkdir(mode=0o700)
        try:
            if not data["items"]:
                raise ValueError("Empty snapshot.")
            _store(dest, data)
            snapshots.append(str((dest / "project.json").relative_to(folder)))
        except ValueError:
            gaps.append(f"Snapshot {number}: empty or oversized; retain original ZIP.")
    report = {"snapshots": snapshots, "state": "finished", "gaps": gaps, "limits": "Exported text only. No original binaries, "
              "separate memories or artifact downloads. Chats without explicit project IDs stay separate."}
    _save(folder / "archive.json", json.dumps(report, indent=2))
    _save(folder / "status.txt", f"Local export: {len(snapshots)} snapshots saved, {len(gaps)} gaps. "
          "Review archive.json before conversion. No browser opened.")
    return _status(folder)


class ClaudeExtractAgent(BasicAgent):
    def __init__(self):
        params = {key: {"type": "string", "description": desc} for key, desc in {
            "url": "Direct Claude project URL for start/browser; verified source URL for record.",
            "run": "Run ID returned by start or browser.", "title": "Project name.",
            "label": "Filename, chat title, memory or check label.",
            "text": "Approved visible text; Claude answer for check.",
            "question": "Exact Claude question for a held-out check."}.items()}
        params["action"] = {"type": "string", "enum": ["help", "account", "export_zip", "browser", "start", "record", "status"]}
        params["kind"] = {"type": "string", "enum": list(KINDS)}
        super().__init__(name="ClaudeExtract", metadata={"name": "ClaudeExtract",
            "description": "For all Claude.ai projects, chats and artifacts use account once without URL, "
            "then status with run ID. For one project use browser with URL. Both use installed Google Chrome "
            "in a separate window and bootstrap Playwright. Use export_zip only when the user requests "
            "import of their official Claude export from Downloads/claude-export.zip. "
            "For manual capture use start and record with "
            "an authorized browser assistant. Never invent content. Return the run ID for ClaudeToAgents.",
            "parameters": {"type": "object", "properties": params, "required": ["action"]}})

    def perform(self, action="help", url="", run="", title="", kind="", label="", text="", question="", **kwargs):
        try:
            if action == "help":
                return __doc__ + GUIDE
            if action == "export_zip":
                return json.dumps(_import_export())
            if action in ("browser", "start", "account"):
                account = action == "account"
                if account and (run or url):
                    raise ValueError("Start account without URL or run ID. Use status for existing runs.")
                folder = _dir(run) if run and action == "browser" else _start(url, title, account)
                if action != "start":
                    if not account and _load(folder).get("account"):
                        raise ValueError("Start a new account run to avoid mixing workspaces.")
                    if url and _url(url) != _load(folder)["url"]:
                        raise ValueError("This run belongs to another project.")
                    _save(folder / "status.txt", "Preparing installed Google Chrome in a fresh window. First use downloads Playwright. "
                          + ("Sign in, choose your workspace and click Start in the Archive tab." if account else
                             "Sign in directly on Claude.ai, then use the Capture tab. Ask for status with the run ID."))
                    subprocess.Popen([sys.executable, "-I", str(Path(__file__).absolute()), folder.name],
                                     cwd=folder, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                     stderr=subprocess.DEVNULL)
                result = _status(folder) if account else dict(_status(folder), guide=GUIDE)
            else:
                folder = _dir(run)
                if _load(folder).get("account") and action != "status":
                    raise ValueError("Use status for account runs. Review the snapshots locally.")
                if action == "record":
                    _record(folder, kind, label, text, url, question)
                if action in ("record", "status"):
                    result = _status(folder)
                else:
                    raise ValueError("Unknown action.")
            return json.dumps(result, ensure_ascii=False)
        except (ValueError, OSError, AttributeError, TypeError) as error:
            return "Import stopped: " + str(error)


_PANEL = """<!doctype html><meta charset=utf-8><title>Capture | Claude project</title>
<style>body{font:18px/1.5 system-ui;max-width:760px;margin:3em auto;padding:1em}
input,select,button,textarea{font:inherit;padding:.45em;margin:.25em}textarea{width:95%}
button{cursor:pointer}pre{white-space:pre-wrap;overflow-wrap:anywhere}</style>
<h1>Capture one Claude project</h1>
<p>Sign in on the Claude tab. Open your project, then select the exact text to keep.
For a chat opened from the project, leave the selection empty to read visible messages.
Expand collapsed content first. Only text is captured. Use gap for missing files.</p>
<p>Return here to preview. Edit or redact before saving. Saved records stay on disk;
using the resulting agent sends retrieved text to your Brainstem model.</p>
<select id=k></select><input id=l placeholder="Filename or title">
<button onclick="request('read')">Preview selection</button>
<textarea id=q rows=2 placeholder="For check only: exact question (use a separate chat)"></textarea>
<textarea id=t rows=9 placeholder="Preview; for check keep only Claude's answer"></textarea>
<button onclick="request('save')">Save reviewed text</button>
<pre id=msg></pre><pre id=items></pre>
<script>
for(const name of KINDS) k.add(new Option(name,name));
let pending=null;
function request(action){if(!pending)pending={action,kind:k.value,label:l.value,text:t.value,question:q.value}}
</script>"""


def _preview(page, project, kind):
    source = page.url.rstrip("/")
    if source == project:
        if not page.locator("h1:visible").count():
            raise ValueError("Open the signed-in project first.")
    else:
        _url(source, "chat")
        links = page.locator('a[href*="/project/"]:visible').evaluate_all(
            "els=>els.filter(e=>!e.closest('nav,aside,article,[role=navigation]')).map(e=>e.href)")
        if set(link.rstrip("/") for link in links) != {project}:
            raise ValueError("Could not verify this chat's project. Open it from the selected project.")
    body = page.evaluate("""() => {
        const e = document.activeElement;
        if(e && e.tagName==='TEXTAREA') return e.value.slice(e.selectionStart,e.selectionEnd);
        return window.getSelection().toString();
    }""")
    if not body and kind == "chat" and source != project:
        messages = page.locator('[data-testid="user-message"]:visible, .font-claude-response:visible').evaluate_all(
            """els=>els.map(e=>[e.matches('[data-testid="user-message"]')?'User':'Claude',e.innerText])""")
        if {role for role, content in messages if content.strip()} == {"User", "Claude"}:
            body = "\n\n".join(role + ": " + content for role, content in messages)
    if not body.strip():
        raise ValueError("Select text on the Claude tab first. Never select account or sidebar content.")
    return source, body


def _bootstrap(folder):
    import venv
    runtime = ROOT / f"playwright-{PLAYWRIGHT}-py{sys.version_info.major}{sys.version_info.minor}"
    runtime.mkdir(mode=0o700, exist_ok=True)
    python = runtime / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
    ready = runtime / "ready"
    status = folder / "status.txt"
    lock = runtime / "installing"
    for _ in range(600):
        if ready.is_file() and python.is_file():
            return python
        try:
            lock.mkdir()
            break
        except FileExistsError:
            time.sleep(1)
    else:
        raise TimeoutError("Another browser setup is still running.")
    try:
        _save(status, "Creating isolated Python environment.")
        venv.EnvBuilder(with_pip=True).create(runtime)
        _save(status, "Installing Playwright in the importer environment.")
        subprocess.run([str(python), "-I", "-m", "pip", "--isolated", "install",
                        "--disable-pip-version-check", "--only-binary=:all:", "playwright==" + PLAYWRIGHT],
                       check=True, timeout=180)
        _save(ready, PLAYWRIGHT)
    finally:
        lock.rmdir()
    return python


_ARCHIVE = """<!doctype html><meta charset=utf-8><title>Archive | Claude.ai</title>
<style>body{font:19px/1.6 system-ui;max-width:680px;margin:10vh auto;padding:1em}
button{font:inherit;padding:.6em 1em}pre{white-space:pre-wrap;overflow-wrap:anywhere}</style>
<h1>Archive my Claude workspace</h1>
<p>Sign in on the Claude tab, choose the workspace you are authorized to copy,
and open Projects. Then return here. One click starts all visible projects,
chat history, project memories, file previews and artifacts. Do not switch workspaces.</p>
<p>Private text and JSON snapshots will be stored unencrypted on this computer.
Nothing is installed in Grail automatically. Close the window to stop.</p>
<button id=start onclick="this.disabled=true">Start local archive</button>
<pre id=progress></pre>"""


class _Paused(Exception):
    pass


def _visit(page, url):
    result = page.goto(url, wait_until="domcontentloaded", timeout=45000)
    if result and result.status in (401, 403, 429):
        raise _Paused(f"Claude returned HTTP {result.status}. No further requests made.")
    page.wait_for_timeout(1200)
    if re.search(r"/(login|signin|oauth|auth)(/|$|\?)", page.url) or re.search(
            r"just a moment|verify you are human|sign in|log in", page.title(), re.I):
        raise _Paused("Sign-in or verification required.")
    if page.url.split("?")[0].rstrip("/") != url or (result and not result.ok):
        raise ValueError("Page unavailable or redirected.")
    page.locator("main, [role=main], h1").first.wait_for(state="visible", timeout=12000)


def _links(page, kind):
    # Collect before each scroll: virtual lists can remove earlier rows.
    found = {}
    stable = 0
    for _ in range(1000):
        before = len(found)
        rows = page.locator(f'a[href*="/{kind}/"]:visible').evaluate_all("""els =>
            els.filter(e=>!e.closest('aside,nav,[role=navigation],[data-testid=sidebar]'))
               .map(e=>[e.href.split(/[?#]/)[0],e.innerText.trim().slice(0,120)])""")
        for href, name in rows:
            try:
                found[_url(href, kind)] = name
            except ValueError:
                continue
        more = page.get_by_role("button", name=re.compile(
            r"^(load more|show more (projects|chats|artifacts)|next page)$", re.I)).first
        if more.is_visible() and more.is_enabled() and len(found) > before:
            more.click(timeout=3000)
            moved = True
        else:
            moved = page.evaluate("""() => {
                let moved=false;
                for(const e of new Set([document.scrollingElement,...document.querySelectorAll('main,main *,[role=main],div')])) {
                    if(e.clientHeight<150 || e.scrollHeight<=e.clientHeight ||
                       e.closest('nav,aside,[role=navigation]')) continue;
                    const old=e.scrollTop;
                    e.scrollTop+=e.clientHeight*.85;
                    if(e.scrollTop>old) moved=true;
                }
                return moved;
            }""")
        stable = stable+1 if not moved and before == len(found) else 0
        if stable >= 3:
            return found, more.is_visible() and more.is_enabled()
        page.wait_for_timeout(650)
    return found, True


def _project_content(page, add, gap):
    from playwright.sync_api import Error
    desc = page.locator('[data-testid="project-description"], main h1 + p').first
    if desc.is_visible():
        add("description", "Description", desc.inner_text())
    else:
        gap("Description not detected")
    for name, kind in [("Edit instructions", "instructions"), ("Show context", "file"), ("View memory", "memory")]:
        button = page.get_by_role("button", name=name, exact=True).first
        if not button.is_visible():
            gap(name + " unavailable")
            continue
        try:
            button.click(timeout=4000)
            dialog = page.locator('[role=dialog]:visible,dialog[open],'
                                  '[role=group][aria-label="Set project instructions"]:visible,'
                                  '[role=group][aria-label="Context"]:visible:has(button[aria-label]),'
                                  '[role=group][aria-label="Memory"]:visible:has(table)').last
            dialog.wait_for(timeout=4500)
            page.wait_for_timeout(400)
            if kind == "instructions":
                value = dialog.locator("textarea").first.input_value(timeout=3000)
                if value.strip():
                    add(kind, "Project instructions", value)
                else:
                    gap("No instructions visible")
                continue
            if kind == "memory":
                entries = dialog.get_by_role("row", name=re.compile("^View "))
            else:
                entries = dialog.locator('button[aria-label]')
            labels = entries.evaluate_all("""els=>els.map(e=>e.getAttribute('aria-label')||'')""")
            if kind == "file":
                options = dialog.locator('[aria-label^="More options for "]').evaluate_all(
                    """els=>els.map(e=>e.getAttribute('aria-label').slice(17))""")
                labels = [s for s in labels if s in options or
                          re.fullmatch(r"[\w.-]+\.[a-zA-Z0-9]{1,12}", s)]
                count = re.search(r"\b(\d+) files?\b", dialog.inner_text())
                if count and int(count[1]) != len(labels):
                    gap("File count differs from available previews")
            if not labels:
                gap(kind + " list empty or not recognized")
            for i, label in enumerate(labels, 1):
                if not label or labels.count(label) > 1:
                    gap(f"Ambiguous {kind} entry {i}")
                    continue
                try:
                    row = dialog.get_by_role("row" if kind == "memory" else "button", name=label, exact=True)
                    row.click(timeout=3000)
                    page.wait_for_timeout(500)
                    if kind == "memory":
                        content = page.locator('[role=dialog]:visible,dialog[open],'
                                               '[role=group]:visible:has(li)').last.locator("li")
                        content.first.wait_for(timeout=3000)
                        body = "\n".join(content.all_inner_texts())
                    else:
                        content = page.get_by_role("group", name=label, exact=True).last
                        if not content.is_visible():
                            content = page.locator('[role=dialog] pre:visible, [role=dialog] .prose:visible, '
                                                   '[role=dialog] table:visible, [data-testid="file-preview"]:visible').last
                        body = content.inner_text(timeout=3000)
                    add(kind, label, body)
                except Error:
                    gap(f"{kind} preview {i} unavailable")
                finally:
                    close = page.get_by_role("button", name="Close preview" if kind == "file" else "Close", exact=True).last
                    if close.is_visible():
                        close.click(timeout=2500)
                        page.wait_for_timeout(300)
        except Error:
            gap(name + " could not be fully read")
        finally:
            if not page.is_closed():
                page.keyboard.press("Escape")
                page.wait_for_timeout(300)


def _chat_content(page, add, gap):
    messages = page.locator('[data-testid="user-message"]:visible, .font-claude-response:visible, '
                            '[data-testid="assistant-message"]:visible')
    messages.first.wait_for(timeout=10000)
    # Some long chats start at the bottom and load earlier turns on scroll.
    for _ in range(100):
        previous = messages.count()
        messages.first.evaluate("""e=>{for(let p=e.parentElement;p;p=p.parentElement)p.scrollTop=0}""")
        page.wait_for_timeout(600)
        if messages.count() == previous:
            break
    else:
        gap("History scroll limit reached")
    turns = messages.evaluate_all("""els=>els.filter(e=>!els.some(other=>other!==e&&other.contains(e)))
        .map(e=>[e.matches('[data-testid="user-message"]')?'User':'Claude',e.innerText.trim()])""")
    if not turns or {role for role,text in turns if text} != {"User", "Claude"}:
        gap("Incomplete speaker coverage")
    if any(not text for _, text in turns):
        gap("Empty or non-text message")
    add("chat", page.title(), "\n\n".join(role + ": " + text for role, text in turns if text))
    for kind in ("artifact", "attachment"):
        items = page.locator(f'main [data-testid*="{kind}"]:visible, '
                             f'main button[aria-label^="View {kind}" i]:visible, '
                             f'main button[aria-label^="Open {kind}" i]:visible')
        for i, item in enumerate(items.all(), 1):
            text = item.inner_text(timeout=2500)
            label = item.get_attribute("aria-label") or ""
            if re.match(rf"^(view|open) {kind}\b", label, re.I) and item.evaluate(
                    "e=>e.tagName==='BUTTON'&&!e.closest('form,a')"):
                item.click(timeout=3000)
                page.wait_for_timeout(500)
                preview = page.locator(':is(dialog[open],[role=dialog]) pre:visible, '
                                       ':is(dialog[open],[role=dialog]) .prose:visible, '
                                       '[data-testid="artifact-content"]:visible, [data-testid="file-preview"]:visible')
                if preview.count():
                    text = "\n".join(preview.all_inner_texts())
                page.keyboard.press("Escape")
            if text.strip():
                add(kind, f"{kind} {i} (visible text)", text)
            gap(f"{kind} {i}: original not verified")
    if page.get_by_role("button", name=re.compile(r"^(show more|expand|load earlier)", re.I)).count():
        gap("Collapsed content may be missing")


def _crawl(folder, page, progress):
    from playwright.sync_api import Error
    report = {"state": "running", "sources": {}, "gaps": [],
              "limits": "Visible text only in the selected workspace. No binary originals, hidden versions, "
                        "account settings, external integrations, or guarantee of complete history."}
    sources = report["sources"]
    queue = {}
    owners = {}
    groups = {}

    def checkpoint(message):
        if report["state"] != "running" or len(sources) % 20 == 0:
            _save(folder / "archive.json", json.dumps(report, ensure_ascii=False, indent=2))
        _save(folder / "status.txt", message)
        progress(message)

    def discover(kind, parent=None):
        links, limited = _links(page, kind)
        if limited or (not links and not parent):
            report["gaps"].append(f"{kind} index: " + ("scroll limit" if limited else "empty or unsupported"))
        for url, title in links.items():
            queue.setdefault(url, title or kind)
            if parent:
                owners.setdefault(url, set()).add(parent)

    try:
        for kind, path in (("project", "projects"), ("chat", "recents"), ("artifacts", "artifacts")):
            checkpoint(f"Reading {path} index...")
            try:
                _visit(page, "https://claude.ai/" + path)
                discover(kind)
            except (Error, ValueError) as error:
                if page.is_closed():
                    raise _Paused("Window closed.")
                report["gaps"].append(path + ": " + type(error).__name__)
        # Project links are processed before chats so membership is known before grouping.
        for kind in ("project", "chat", "artifacts"):
            for url, title in list(queue.items()):
                if not url.startswith("https://claude.ai/" + kind + "/"):
                    continue
                checkpoint(f"Reading {kind} {len(sources)+1} of {len(queue)} discovered pages...")
                items = []
                entry = sources[url] = {"title": title, "gaps": []}
                gap = entry["gaps"].append

                def add(category, label, body):
                    if body.strip():
                        items.append(dict(kind=category, label=label[:200], text=body, source=url))
                    else:
                        gap("No readable text: " + category)

                try:
                    _visit(page, url)
                    if kind == "project":
                        heading = page.locator("main h1, [role=main] h1, h1").first
                        if heading.is_visible():
                            entry["title"] = heading.inner_text().strip()[:120] or title
                        discover("chat", url)
                        _project_content(page, add, gap)
                    elif kind == "chat":
                        parents = page.locator('a[href*="/project/"]:visible').evaluate_all(
                            """els=>els.filter(e=>!e.closest('nav,aside,article,[role=navigation],.font-claude-response'))
                            .map(e=>e.href)""")
                        for href in parents:
                            if href.rstrip("/") in queue:
                                owners.setdefault(url, set()).add(href.rstrip("/"))
                        _chat_content(page, add, gap)
                    else:
                        body = page.locator('[data-testid="artifact-content"]:visible, main pre:visible, main .prose:visible')
                        add("artifact", title, "\n".join(body.all_inner_texts()))
                except (Error, ValueError) as error:
                    if page.is_closed():
                        raise _Paused("Window closed.")
                    gap("Page or preview unavailable: " + type(error).__name__)
                parents = owners.get(url, set())
                if len(parents) > 1:
                    gap("Conflicting project links; kept separate")
                group = next(iter(parents)) if len(parents) == 1 else url
                entry.update(group=group, records=len(items))
                path = folder / (kind + "-" + url.rsplit("/", 1)[1] + ".json")
                _save(path, json.dumps(items, ensure_ascii=False, indent=2))
                entry["file"] = path.name
                groups.setdefault(group, []).append(url)
        checkpoint("Building private snapshots...")
        for group, urls in groups.items():
            dest = folder / ("snapshot-" + hashlib.sha256(group.encode()).hexdigest()[:16])
            dest.mkdir(mode=0o700)
            records = []
            size = 0
            for url in urls:
                entry = sources[url]
                raw = (folder / entry["file"]).read_text(encoding="utf-8")
                size += len(raw)
                if size > 2_000_000:
                    break
                records.extend(json.loads(raw))
                records.extend(dict(kind="gap", label=g, text=g, source=url) for g in entry["gaps"])
            try:
                if size > 2_000_000:
                    raise ValueError("Too large for one embedded agent.")
                if not any(i["kind"] != "gap" for i in records):
                    raise ValueError("No readable text.")
                _store(dest, {"url": group, "title": sources[group]["title"], "items": records})
                sources[group]["snapshot"] = str((dest / "project.json").relative_to(folder))
            except ValueError as error:
                sources[group]["gaps"].append(str(error) + " Raw captures retained.")
        report["state"] = "finished" if sources else "no content discovered"
    except _Paused as error:
        report["state"] = "stopped"
        report["gaps"].append(str(error))
    finally:
        if report["state"] == "running":
            report["state"] = "interrupted"
        count = sum("snapshot" in entry for entry in sources.values())
        gaps = len(report["gaps"]) + sum(len(entry["gaps"]) for entry in sources.values())
        checkpoint(f"Archive {report['state']}: {len(sources)} pages attempted, {count} snapshots saved, "
                   f"{gaps} gaps. Review {folder / 'archive.json'} before conversion. Visible text only.")


def _account_browser(folder, context):
    panel = context.new_page()
    panel.set_content(_ARCHIVE)
    page = context.new_page()
    page.goto(INDEX, wait_until="domcontentloaded")
    def progress(message):
        if not panel.is_closed() and panel.url == "about:blank":
            panel.locator("#progress").evaluate("(e,m)=>e.textContent=m", message)
    while not panel.is_closed() and not page.is_closed() and panel.url == "about:blank":
        page.wait_for_timeout(300)
        if not panel.locator("#start").is_disabled():
            continue
        if page.url.split("?")[0].rstrip("/") != INDEX or not page.get_by_role(
                "button", name=re.compile("new project|search projects", re.I)).count():
            progress("Finish signing in and open Projects in the Claude tab first.")
            panel.locator("#start").evaluate("e=>e.disabled=false")
            continue
        _crawl(folder, page, progress)
        while not panel.is_closed() and not page.is_closed():
            page.wait_for_timeout(500)
        return
    _save(folder / "status.txt", "Closed before archive started.")


def _browser(folder):
    from playwright.sync_api import sync_playwright
    data = _load(folder)
    status = folder / "status.txt"
    with sync_playwright() as pw:
        _save(status, "Opening installed Google Chrome. If it is unavailable, install Google Chrome or use export_zip.")
        browser = pw.chromium.launch(channel="chrome", headless=False)
        context = browser.new_context()
        if data.get("account"):
            _save(status, "Google Chrome: sign in to Claude.ai and click Start in the Archive tab. "
                  "If Google declines automated sign-in, use your normal Chrome window for Settings > Privacy > Export data, then export_zip.")
            _account_browser(folder, context)
            return
        project = _url(data["url"])
        panel = context.new_page()
        panel.set_content(_PANEL.replace("KINDS", json.dumps(KINDS)))
        page = context.new_page()
        page.goto(project, wait_until="domcontentloaded")
        _save(status, "Use the Capture tab to preview and save text. Close the window when finished.")
        preview = None
        while not panel.is_closed() and not page.is_closed():
            page.wait_for_timeout(250)
            if panel.is_closed() or panel.url != "about:blank":
                break
            data = panel.evaluate("pending")
            if not data:
                continue
            message = ""
            try:
                if data["action"] == "read":
                    preview = None
                    panel.locator("#t").fill("")
                    source, text = _preview(page, project, data["kind"])
                    preview = (source, data["kind"])
                    panel.locator("#t").fill(text)
                    message = "Review for missing or unrelated text: " + source
                elif data["action"] == "save":
                    if not preview or preview != (page.url.rstrip("/"), data["kind"]):
                        raise ValueError("Preview this item first.")
                    _record(folder, data["kind"], data["label"], data["text"], preview[0], data["question"])
                    preview = None
                    for field in ("#l", "#q", "#t"):
                        panel.locator(field).fill("")
                    message = "Saved."
            except ValueError as error:
                message = str(error)
            panel.evaluate("""([msg,items])=>{
                document.querySelector('#msg').textContent=msg;
                document.querySelector('#items').textContent=items;pending=null;
            }""", [message, json.dumps(_status(folder)["records"], indent=2)])
        browser.close()
        _save(status, status.read_text(encoding="utf-8") + "\nCapture closed. Resume with browser and this run ID.")


if __name__ == "__main__":
    if len(sys.argv) not in (2, 3):
        raise SystemExit(__doc__)
    folder = _dir(sys.argv[1])
    try:
        if len(sys.argv) == 2:
            executable = _bootstrap(folder)
            subprocess.run([str(executable), "-I", str(Path(__file__).absolute()), folder.name, "--capture"], check=True)
        else:
            _browser(folder)
    except Exception as error:
        previous = (folder / "status.txt").read_text(encoding="utf-8")
        _save(folder / "status.txt", previous + "\nStopped (" + type(error).__name__ +
              "). Check desktop, Python venv and internet. Resume with browser and this run ID.")
