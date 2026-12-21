"""send_rars never clears the phone: python3 herd/test_send_rars.py"""
import json, os, sys, tempfile, unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import worlds


class SendRars(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory()
        self.syn = os.path.join(self.t.name, "synapse")
        self.phone = os.path.join(self.t.name, "icloud", "Documents", "Herd", "rars")
        os.makedirs(self.phone)
        for n in ("work.egg", "work.card.html", "old.egg"):
            with open(os.path.join(self.phone, n), "w") as f:
                f.write("kept")
        os.environ["OPENRAPPTER_SYNAPSE"] = self.syn

    def tearDown(self):
        os.environ.pop("OPENRAPPTER_SYNAPSE", None)
        self.t.cleanup()

    def files(self):
        return sorted(os.listdir(self.phone))

    def test_no_readable_rooms_removes_nothing(self):
        with self.assertRaises(ValueError):
            worlds.send_rars(self.phone)
        self.assertEqual(self.files(), ["old.egg", "work.card.html", "work.egg"])

    def test_a_world_with_no_card_keeps_its_files_and_only_gone_worlds_go(self):
        os.makedirs(os.path.join(self.syn, "packs"))
        os.makedirs(os.path.join(self.syn, "homes", "g1"))
        with open(os.path.join(self.syn, "packs", "buddy-herd.json"), "w") as f:
            json.dump({"rooms": {"work": "g1"}}, f)
        self.assertEqual(worlds.send_rars(self.phone), ["-old.egg"])
        self.assertEqual(self.files(), ["work.card.html", "work.egg"])


if __name__ == "__main__":
    unittest.main()
