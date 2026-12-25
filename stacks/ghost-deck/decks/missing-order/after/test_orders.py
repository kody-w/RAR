"""python3 -m unittest test_orders. Each test failed on before/orders.py, for the reason on its card."""
import os, subprocess, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, HERE)
import orders


class Case(unittest.TestCase):
    def setUp(self): d = tempfile.TemporaryDirectory(); self.addCleanup(d.cleanup); self.book = os.path.join(d.name, "book")
    def start(self, *a): return subprocess.Popen([sys.executable, "-B", os.path.join(HERE, "orders.py"), self.book, *map(str, a)], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    def run_(self, *a): out, err = self.start(*a).communicate(); self.assertNotIn("Traceback", err); return out

    def test_same_name(self):
        self.run_("take", "Ana Ruiz", "cake", 2); self.run_("take", "Ana Ruiz", "bread", 2); s = self.run_("bake", 2)
        self.assertIn("cake", s); self.assertIn("bread", s)

    def test_full_page(self):
        for i in range(1, 24): self.run_("take", "Caller %d" % i, "rolls", 2)
        self.assertIn("Caller 23:", self.run_("bake", 2))

    def test_early_call(self):
        self.assertIn("for day 1", self.run_("take", "Bo", "pie", 1, "9:05")); self.assertIn("for day 1", self.run_("take", "Bo", "pie", 1, "18:00")); self.assertIn("for day 2, moved", self.run_("take", "Bo", "pie", 1, "18:01"))

    def test_together(self):
        for p in [self.start("take", "Caller %d" % i, "rolls", 2) for i in range(20)]: p.communicate()
        self.assertEqual(len(orders.load(self.book)), 20)


if __name__ == "__main__": unittest.main()
