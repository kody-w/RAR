import csv, glob, os, subprocess, sys, tempfile, unittest
from unittest import mock

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.dont_write_bytecode = True
import ledger


class Case(unittest.TestCase):
    def setUp(self):
        d = tempfile.TemporaryDirectory(dir=HERE)
        self.addCleanup(d.cleanup)
        self.path = os.path.join(d.name, "l.csv")

    def run_(self, *args):
        return subprocess.run([sys.executable, "-B", os.path.join(HERE, "ledger.py"), self.path, *args],
                              capture_output=True, text=True, timeout=60)

    def put(self, data):
        with open(self.path, "wb") as f:
            f.write(data)

    def get(self, path=None):
        with open(path or self.path, "rb") as f:
            return f.read()

    def rows(self):
        with open(self.path, encoding="utf-8-sig", newline="") as f:
            return list(csv.reader(f))

    def refused(self, *args):
        before = self.get()
        r = self.run_(*args)
        self.assertNotEqual(r.returncode, 0, r.stdout)
        self.assertNotIn("Traceback", r.stderr)
        self.assertEqual(self.get(), before)
        return r.stderr

    def test_unreadable(self):
        self.put(b"ann,10,x\n\xff\xfe,1,y\n")
        for args in (("add", "ann", "1", "z"), ("total",), ("owes",), ("undo",)):
            self.refused(*args)

    def test_torn_save(self):
        self.put(b"ann,10,x\n")

        class Boom(list):
            def __iter__(self):
                yield ["bob", "1", "y"]
                raise OSError("disk full")

        with self.assertRaises(OSError):
            ledger.save(self.path, Boom())
        self.assertEqual(self.get(), b"ann,10,x\n")
        self.assertEqual(glob.glob(self.path + "*.tmp"), [])

    def test_commas(self):
        self.put(b"ann,10,milk, eggs\nbob,5,bread,\n")
        self.assertEqual(self.run_("add", "cat", "1", 'tea, "good"').returncode, 0)
        self.assertEqual(self.rows(), [["ann", "10", "milk, eggs"], ["bob", "5", "bread"], ["cat", "1", 'tea, "good"']])

    def test_amount(self):
        self.put(b"ann,10,x\n")
        for bad in ("abc", "1,50", "nan", "inf", "1_000", " 5", "1.234", ""):
            with self.subTest(bad=bad):
                self.refused("add", "ann", bad, "y")
        for good in ("5", "1.50", "-5", ".5"):
            self.assertEqual(self.run_("add", "ann", good, "y").returncode, 0, good)

    def test_bad_rows(self):
        self.put(b"ann,10,x\n\n,,\n  \nbob,5,y\n")
        r = self.run_("total")
        self.assertEqual((r.returncode, r.stdout), (0, "15.00\n"), r.stderr)
        self.put(b'ann,10,x\nbob,oops,"two\nlines"\n')
        self.assertIn("line 2", self.refused("add", "ann", "1", "z"))

    def test_mark_and_spaces(self):
        self.put(b"\xef\xbb\xbfann,10,x\nann ,5,y\n")
        r = self.run_("owes")
        self.assertEqual(r.stdout, "ann 0.00\n", r.stderr)
        self.run_("add", "bob", "1", "z")
        self.assertTrue(self.get().startswith(b"\xef\xbb\xbfann,"))

    def test_empty(self):
        for args in (("undo",), ("owes",)):
            r = self.run_(*args)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertFalse(os.path.exists(self.path))
        self.put(b"\n\n")
        for args in (("undo",), ("owes",)):
            r = self.run_(*args)
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertEqual(self.get(), b"\n\n")

    def test_backup(self):
        first = b"ann,10,x\n"
        self.put(first)
        self.run_("add", "bob", "1", "y")
        second = self.get()
        self.run_("add", "cat", "2", "z")
        self.assertEqual(self.get(self.path + ".bak"), second)
        dated = glob.glob(self.path + ".bak-*")
        self.assertEqual(len(dated), 1)
        self.assertEqual(self.get(dated[0]), first)
        good = self.get(self.path + ".bak")
        self.put(b"")
        self.run_("add", "ann", "1", "w")
        self.assertEqual(self.get(self.path + ".bak"), good)
        self.assertEqual(self.get(dated[0]), first)

    def test_money_looks(self):
        self.put(b"ann,0.1,x\nann,0.2,y\n")
        self.assertEqual(self.run_("total").stdout, "0.30\n")
        self.assertEqual(self.run_("owes").stdout, "ann 0.00\n")

    def test_says_so(self):
        for args in (("ttl",), ()):
            r = self.run_(*args)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("add NAME AMOUNT WHAT", r.stderr)
            self.assertNotIn("Traceback", r.stderr)
            self.assertEqual(os.listdir(os.path.dirname(self.path)), [])

    def test_together(self):
        ps = [subprocess.Popen([sys.executable, "-B", os.path.join(HERE, "ledger.py"), self.path, "add", "p%d" % i, "1", "x"],
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) for i in range(20)]
        for p in ps:
            self.assertEqual(p.wait(timeout=60), 0)
        self.assertEqual(len(self.rows()), 20)


if __name__ == "__main__":
    unittest.main()
