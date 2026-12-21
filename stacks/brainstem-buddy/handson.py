"""handson.py: the hands-on queue. Remote first: the person is assumed away from every device, so a step that needs their
hands (a click, a password, a dialog) waits here, written so that doing it finishes the job by itself.

The queue is one markdown file anyone can read: ~/.brainstem/hands-on-queue.md (HANDS_ON_QUEUE overrides).
Each job is a "### N. title" block under "## Waiting"; done jobs move under "## Done".
"""
import datetime
import os
import re

HEADER = ("# Hands-on queue\n\nJobs that need you at a device (a click, a password, a dialog). Remote-first: "
          "everything else is done first, so\neach job below finishes its work by itself. Batch them in one short "
          "window. Clear a job by moving it to Done.\n\n## Waiting\n\n## Done\n")


def path():
    return os.path.expanduser(os.environ.get("HANDS_ON_QUEUE") or "~/.brainstem/hands-on-queue.md")


def _read():
    try:
        with open(path()) as f:
            return f.read()
    except OSError:
        return HEADER


def _split(text):
    waiting_at, done_at = text.find("## Waiting"), text.find("## Done")
    if waiting_at < 0 or done_at < 0:
        text = HEADER
        waiting_at, done_at = text.find("## Waiting"), text.find("## Done")
    head = text[:waiting_at + len("## Waiting")]
    body = text[waiting_at + len("## Waiting"):done_at]
    done = text[done_at:]
    jobs = re.split(r"(?m)^(?=### )", body)
    return head, [j.strip() for j in jobs if j.strip().startswith("### ")], done


def waiting():
    _, jobs, _ = _split(_read())
    out = []
    for j in jobs:
        m = re.match(r"### (\d+)\.\s*(.*)", j)
        if m:
            device = re.search(r"\(([^)]*)\)\s*$", m.group(2))
            out.append({"n": int(m.group(1)), "title": m.group(2).strip(), "device": device.group(1) if device else ""})
    return out


def add(title, device, do, why, unblocks, check=""):
    head, jobs, done = _split(_read())
    used = [int(x) for x in re.findall(r"(?m)^### (\d+)\.", _read())]
    n = max(used, default=0) + 1
    when = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    block = "### %d. %s (%s)\n- **Added:** %s\n- **Do:** %s\n- **Why:** %s\n- **Unblocks:** %s" % (
        n, title, device, when, do, why, unblocks)
    if check:
        block += "\n- **Check after:** `%s`" % check
    jobs.append(block)
    _write(head, jobs, done)
    return n


def finish(n):
    head, jobs, done = _split(_read())
    keep, moved = [], None
    for j in jobs:
        if re.match(r"### %d\." % int(n), j):
            moved = j
        else:
            keep.append(j)
    if moved is None:
        return False
    when = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    done = done.rstrip() + "\n\n" + moved.replace("\n", "\n", 1) + "\n- **Done:** %s\n" % when
    _write(head, keep, done)
    return True


def _write(head, jobs, done):
    text = head + "\n\n" + "\n\n".join(jobs) + ("\n\n" if jobs else "") + done.rstrip() + "\n"
    os.makedirs(os.path.dirname(path()), exist_ok=True)
    tmp = path() + ".tmp"
    with open(tmp, "w") as f:
        f.write(text)
    os.replace(tmp, path())


def line():
    """One short line for the buddy's row, or '' when nothing waits."""
    w = waiting()
    if not w:
        return ""
    where = sorted({j["device"] for j in w if j["device"]})
    return "%d job%s wait%s for your hands%s" % (len(w), "" if len(w) == 1 else "s", "s" if len(w) == 1 else "",
                                                 (" at " + ", ".join(where)) if where else "")
