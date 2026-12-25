"""The experiments of this hunt. python3 clues.py before   or   python3 clues.py after. Each one prints what it saw."""
import os, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); WHERE = os.path.join(HERE, sys.argv[1] if len(sys.argv) > 1 else "before")
sys.dont_write_bytecode = True; sys.path.insert(0, WHERE); import orders
T = tempfile.TemporaryDirectory(); N = iter(range(99))


def book(): return os.path.join(T.name, "book%d" % next(N))
def run(f, *a): return subprocess.run([sys.executable, "-B", os.path.join(WHERE, "orders.py"), f, *map(str, a)], capture_output=True, text=True).stdout.strip()
def show(title, *what): print("\n" + title + "\n  " + "\n  ".join(str(w).replace("\n", "\n  ") for w in what))


b = book(); run(b, "take", "Ana Ruiz", "cake", 2); run(b, "take", "Ana Ruiz", "bread", 2)
show("same name, two orders", "in the book: %d" % len(orders.load(b)), run(b, "bake", 2))
b = book(); [run(b, "take", "Caller %d" % i, "rolls", 2) for i in range(1, 24)]; s = run(b, "bake", 2).splitlines()
show("23 callers for one day", "in the book: %d" % len(orders.load(b)), "on the sheet: %d" % len([x for x in s if "Caller" in x]), "last line: " + s[-1])
b = book(); run(b, "take", "Bo", "pie", 2); run(b, "take", "Cy", "tart", 2)


class Stops(list):
    def __iter__(self): yield orders.load(b)[0]; raise OSError("the disk is full")


try: orders.save(b, Stops())
except OSError as e: show("a save that stops halfway", e, "still in the book: %d" % len(orders.load(b)))
b = book(); show("late calls", run(b, "take", "Bo", "pie", 1, "18:30"), run(b, "take", "Cy", "pie", 1, "18:00"), run(b, "take", "Di", "pie", 3, "19:00"), *["day %d: %s" % (d, run(b, "bake", d)) for d in (1, 2, 3)])
b = book(); run(b, "take", "Bo", "pie", 2); run(b, "take", "Cy", "tart", 2); run(b, "cancel", 1); show("one cancelled, one after it", run(b, "take", "Di", "roll", 2), run(b, "bake", 2))
b = book(); show("around 18:00, and an early call", *[t + ": " + run(b, "take", "Caller " + t, "pie", 1, t) for t in ("17:59", "18:00", "18:01", "9:05")])
b = book(); run(b, "take", "Bo", "pie", 2); run(b, "take", "Cy", "tart", 2); run(b, "cancel", 2); show("the last one cancelled", run(b, "take", "Di", "roll", 2) + " (2 is not used again)", run(b, "bake", 2))
b = book(); ps = [subprocess.Popen([sys.executable, "-B", os.path.join(WHERE, "orders.py"), b, "take", "Caller %d" % i, "rolls", "2"], stdout=-3, stderr=-3) for i in range(20)]; [p.wait() for p in ps]
show("20 taken at the same moment", "in the book: %d" % len(orders.load(b)))
