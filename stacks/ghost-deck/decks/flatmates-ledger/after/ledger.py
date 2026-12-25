"""A tiny shared-expenses ledger. python3 ledger.py FILE add NAME AMOUNT WHAT | total | owes | undo"""
import csv, fcntl, math, os, re, sys, tempfile
from datetime import date

def marked(path):
    try:
        with open(path, "rb") as f:
            return f.read(3) == b"\xef\xbb\xbf"
    except FileNotFoundError:
        return False

def mend(r):
    """Older versions did not quote, so a comma in a note made extra columns: join them back."""
    if r:
        r = [r[0].strip()] + r[1:]
    while len(r) > 3 and not r[-1]:
        r = r[:-1]
    return r[:2] + [",".join(r[2:])] if len(r) > 3 else r

def number(text):
    try:
        return math.isfinite(float(text))
    except ValueError:
        return False

def load(path):
    try:
        with open(path, encoding="utf-8-sig", newline="") as f:
            reader, rows, line = csv.reader(f, strict=True), [], 1
            for r in reader:
                if any(cell.strip() for cell in r):
                    if len(r) < 2 or not number(r[1]):
                        sys.exit("%s, line %d: no usable amount. Fix it by hand; nothing was changed." % (path, line))
                    rows.append(mend(r))
                line = reader.line_num + 1
            return rows
    except FileNotFoundError:
        return []
    except (OSError, UnicodeError, csv.Error) as e:
        sys.exit("Cannot read %s, so nothing was changed: %s" % (path, e))

def replace(path, write):
    """Write a new file beside path, then swap it in, so path is never half written."""
    try:
        mode = os.stat(path).st_mode & 0o777
    except FileNotFoundError:
        mask = os.umask(0); os.umask(mask); mode = 0o666 & ~mask
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path) or ".", prefix=os.path.basename(path) + ".", suffix=".tmp")
    try:
        with open(fd, "w", encoding="utf-8", newline="") as f:
            write(f)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp, mode)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)

def keep_copy(path):
    """FILE.bak is the ledger before this change; FILE.bak-DATE is how it was before the day's first change."""
    try:
        with open(path, "rb") as f:
            old = f.read()
    except FileNotFoundError:
        return
    if not old.strip():
        return
    def write(f):
        f.buffer.write(old)
    replace(path + ".bak", write)
    today = "%s.bak-%s" % (path, date.today().isoformat())
    if not os.path.exists(today):
        replace(today, write)

def save(path, rows):
    mark = "\ufeff" if marked(path) else ""
    def write(f):
        f.write(mark)
        csv.writer(f, lineterminator="\n").writerows(rows)
    path = os.path.realpath(path)
    keep_copy(path)
    replace(path, write)

def total(rows):
    return sum(float(r[1]) for r in rows)

def owes(rows):
    people = sorted({r[0] for r in rows})
    if not people:
        return {}
    share = round(total(rows) / len(people), 2)
    return {p: round(share - sum(float(r[1]) for r in rows if r[0] == p), 2) for p in people}

if __name__ == "__main__":
    if len(sys.argv) < 3 or sys.argv[2] not in ("add", "total", "owes", "undo"):
        sys.exit(__doc__)
    path, cmd, rest = sys.argv[1], sys.argv[2], sys.argv[3:]
    if cmd in ("add", "undo"):  # one writer at a time; the lock goes when the program ends
        lock = open(os.path.realpath(path) + ".lock", "a")
        fcntl.flock(lock, fcntl.LOCK_EX)
    rows = load(path)
    if cmd == "add":
        if len(rest) < 2 or not re.fullmatch(r"-?([0-9]+(\.[0-9]{1,2})?|\.[0-9]{1,2})", rest[1]):
            sys.exit("add needs a name and an amount like 12 or 12.50 (a dot, not a comma). Nothing was changed.")
        rows.append([rest[0].strip(), rest[1], " ".join(rest[2:])]); save(path, rows); print("ok")
    elif cmd == "total":
        print("%.2f" % total(rows))
    elif cmd == "owes":
        if not rows: print("nothing owed")
        for p, x in owes(rows).items(): print(p, "%.2f" % (x + 0.0))  # + 0.0: never "-0.00"
    elif cmd == "undo":
        if not rows: print("nothing to undo")
        else: rows.pop(); save(path, rows); print("ok")
