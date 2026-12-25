"""A tiny shared-expenses ledger. python3 ledger.py FILE add NAME AMOUNT WHAT | total | owes | undo"""
import csv, sys

def load(path):
    try:
        return [r for r in csv.reader(open(path))]
    except Exception:
        return []

def save(path, rows):
    with open(path, "w") as f:
        for r in rows:
            f.write(",".join(r) + "\n")

def total(rows):
    return sum(float(r[1]) for r in rows)

def owes(rows):
    people = sorted({r[0] for r in rows})
    share = round(total(rows) / len(people), 2)
    return {p: round(share - sum(float(r[1]) for r in rows if r[0] == p), 2) for p in people}

if __name__ == "__main__":
    path, cmd, rest = sys.argv[1], sys.argv[2], sys.argv[3:]
    rows = load(path)
    if cmd == "add":
        rows.append([rest[0], rest[1], " ".join(rest[2:])]); save(path, rows); print("ok")
    elif cmd == "total":
        print(total(rows))
    elif cmd == "owes":
        for p, x in owes(rows).items(): print(p, x)
    elif cmd == "undo":
        rows.pop(); save(path, rows); print("ok")
