"""The bakery's orders. python3 orders.py FILE take "NAME" "WHAT" DAY [HH:MM] | cancel ID | bake DAY"""
import json, os, sys

CUTOFF = "18:00"   # after this the ovens are planned, so an order for tomorrow moves one day on
PAGE = 20          # one printed page

def load(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]

def save(path, orders):
    with open(path + ".new", "w", encoding="utf-8") as f:
        for o in orders:
            f.write(json.dumps(o, ensure_ascii=False) + "\n")
    os.replace(path + ".new", path)

def take(orders, name, what, day, at="09:00"):
    """day is a number: 1 is tomorrow. Late orders for tomorrow are baked the day after."""
    late = at > CUTOFF and day == 1
    o = {"id": max([o["id"] for o in orders], default=0) + 1, "name": name.strip(), "what": what,
         "day": day + 1 if late else day, "moved": late, "gone": False}
    orders.append(o)
    return o

def cancel(orders, number):
    for o in orders:
        if o["id"] == number:
            o["gone"] = True

def bake(orders, day):
    """What to bake on a day, one line for each customer, in the order they called."""
    today = {}
    for o in orders:
        if o["day"] == day and not o["gone"]:
            today[o["name"]] = o
    return sorted(today.values(), key=lambda o: o["id"])

def sheet(orders, day):
    lines = ["%d. %s: %s" % (o["id"], o["name"], o["what"]) for o in bake(orders, day)]
    return lines[:PAGE]

if __name__ == "__main__":
    path, cmd, rest = sys.argv[1], sys.argv[2], sys.argv[3:]
    orders = load(path)
    if cmd == "take":
        o = take(orders, rest[0], rest[1], int(rest[2]), *rest[3:4]); save(path, orders)
        print("Order %d for day %d%s" % (o["id"], o["day"], ", moved because it is late" if o["moved"] else ""))
    elif cmd == "cancel":
        cancel(orders, int(rest[0])); save(path, orders); print("Cancelled")
    elif cmd == "bake":
        print("\n".join(sheet(orders, int(rest[0]))) or "Nothing to bake")
