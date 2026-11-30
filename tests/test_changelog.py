import os
import subprocess
import tempfile
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import build_changelog as changelog  # noqa: E402


def git(cwd, *args):
    env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.invalid",
               GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@example.invalid")
    return subprocess.run(["git", *args], cwd=cwd, check=True, env=env,
                          capture_output=True, text=True).stdout


class RenderTest(unittest.TestCase):
    ROWS = [("2026-10-31", 5, "Older"), ("2026-11-02", 9, "Newer"), ("2026-11-02", 7, "Same day")]

    def test_grouped_by_month_newest_first(self):
        out = changelog.render(self.ROWS)
        self.assertLess(out.index("## 2026-11"), out.index("## 2026-10"))
        self.assertLess(out.index("#9 Newer"), out.index("#7 Same day"))
        self.assertIn("- #5 Older (2026-10-31)\n", out)

    def test_deterministic(self):
        self.assertEqual(changelog.render(self.ROWS), changelog.render(list(reversed(self.ROWS))))


class HistoryTest(unittest.TestCase):
    def test_reads_merges_and_check_mode(self):
        with tempfile.TemporaryDirectory() as d:
            git(d, "init", "-q", "-b", "main")
            git(d, "commit", "-q", "--allow-empty", "-m", "root")
            git(d, "checkout", "-q", "-b", "topic")
            git(d, "commit", "-q", "--allow-empty", "-m", "work")
            git(d, "checkout", "-q", "main")
            git(d, "merge", "-q", "--no-ff", "topic", "-m",
                "Merge pull request #3 from someone/topic\n\nAdd a thing")
            git(d, "checkout", "-q", "-b", "other")
            git(d, "commit", "-q", "--allow-empty", "-m", "more")
            git(d, "checkout", "-q", "main")
            git(d, "merge", "-q", "--no-ff", "other", "-m", "Merge branch 'other'")
            rows = changelog.read_merges("main", cwd=d)
            self.assertEqual([(r[1], r[2]) for r in rows], [(3, "Add a thing")])
            out = os.path.join(d, "CHANGELOG.md")
            cwd = os.getcwd()
            os.chdir(d)
            try:
                self.assertEqual(changelog.main(["--check", "--out", out]), 1)
                self.assertEqual(changelog.main(["--out", out]), 0)
                self.assertEqual(changelog.main(["--check", "--out", out]), 0)
            finally:
                os.chdir(cwd)


class AliasTest(unittest.TestCase):
    def test_retiring_name_written_as_its_pointer(self):
        out = changelog.render([("2026-05-02", 73, "mirrors Old_Shelf pattern")], {"Old_Shelf": "RAR packs"})
        self.assertIn("- #73 mirrors RAR packs pattern (2026-05-02)\n", out)
        self.assertNotIn("Old_Shelf", out)

    def test_publisher_handles_are_generic(self):
        out = changelog.render([("2026-05-02", 72, "Add @someone/thing + @other-one/x, mail a@b.example")])
        self.assertIn("Add @publisher/thing + @publisher/x, mail a@b.example", out)

    def test_aliases_read_from_file(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "aliases.json")
            with open(p, "w") as f:
                f.write('{"aliases": {"Old_Shelf": {"status": "alias of RAR packs"}}}')
            self.assertEqual(changelog.load_aliases(p), {"Old_Shelf": "RAR packs"})
            self.assertEqual(changelog.load_aliases(os.path.join(d, "none.json")), {})


class SquashTest(unittest.TestCase):
    """RAR merges most proposals by squash: "Title (#N)" on main counts too."""

    def test_squash_merges_counted_bot_commits_left_out(self):
        with tempfile.TemporaryDirectory() as d:
            git(d, "init", "-q", "-b", "main")
            git(d, "commit", "-q", "--allow-empty", "-m", "root")
            git(d, "commit", "-q", "--allow-empty", "-m", "stacks/browser (staging): a stack (#12)\n\n* work")
            git(d, "commit", "-q", "--allow-empty", "-m", "Auto-build registry.json [skip ci]")
            git(d, "commit", "-q", "--allow-empty", "-m", "Later fix (#15)")
            rows = changelog.read_merges("main", cwd=d)
            self.assertEqual([(r[1], r[2]) for r in rows],
                             [(15, "Later fix"), (12, "stacks/browser (staging): a stack")])

    def test_check_passes_after_own_squash_merge(self):
        with tempfile.TemporaryDirectory() as d:
            git(d, "init", "-q", "-b", "main")
            git(d, "commit", "-q", "--allow-empty", "-m", "First (#1)")
            os.makedirs(os.path.join(d, "docs"))
            cwd = os.getcwd()
            os.chdir(d)
            try:
                self.assertEqual(changelog.main([]), 0)
                git(d, "add", "docs/CHANGELOG.md")
                git(d, "commit", "-q", "-m", "Generated changelog (#2)")
                self.assertNotIn("#2 ", open("docs/CHANGELOG.md").read())
                self.assertEqual(changelog.main(["--check"]), 0)
                git(d, "commit", "-q", "--allow-empty", "-m", "Auto-build registry.json [skip ci]")
                git(d, "commit", "-q", "--allow-empty", "-m", "Third (#3)")
                self.assertEqual(changelog.main(["--check"]), 0)
            finally:
                os.chdir(cwd)


class MergedFileTest(unittest.TestCase):
    """Generate on a branch, commit, merge into main: --check must pass on main."""

    def test_check_passes_after_own_merge(self):
        with tempfile.TemporaryDirectory() as d:
            git(d, "init", "-q", "-b", "main")
            git(d, "commit", "-q", "--allow-empty", "-m", "root")
            git(d, "checkout", "-q", "-b", "a")
            git(d, "commit", "-q", "--allow-empty", "-m", "a work")
            git(d, "checkout", "-q", "main")
            git(d, "merge", "-q", "--no-ff", "a", "-m", "Merge pull request #1 from x/a\n\nFirst")
            git(d, "checkout", "-q", "-b", "gen")
            os.makedirs(os.path.join(d, "docs"))
            cwd = os.getcwd()
            os.chdir(d)
            try:
                self.assertEqual(changelog.main([]), 0)
                git(d, "add", "docs/CHANGELOG.md")
                git(d, "commit", "-q", "-m", "generate changelog")
                self.assertEqual(changelog.main(["--check"]), 0)
                git(d, "checkout", "-q", "main")
                git(d, "merge", "-q", "--no-ff", "gen", "-m",
                    "Merge pull request #2 from x/gen\n\nGenerated changelog")
                # On main, the file's own merge (#2) is not listed, and --check passes.
                self.assertNotIn("#2 ", open("docs/CHANGELOG.md").read())
                self.assertEqual(changelog.main(["--check"]), 0)
                # A later proposal that does not touch the file keeps main green.
                git(d, "checkout", "-q", "-b", "b")
                git(d, "commit", "-q", "--allow-empty", "-m", "b work")
                git(d, "checkout", "-q", "main")
                git(d, "merge", "-q", "--no-ff", "b", "-m", "Merge pull request #3 from x/b\n\nThird")
                self.assertEqual(changelog.main(["--check"]), 0)
                # A hand edit is still caught.
                with open("docs/CHANGELOG.md", "a") as f:
                    f.write("- stray\n")
                self.assertEqual(changelog.main(["--check"]), 1)
                git(d, "checkout", "-q", "--", "docs/CHANGELOG.md")
                # Regenerating picks up #2 and #3; committed, it is current again.
                self.assertEqual(changelog.main([]), 0)
                text = open("docs/CHANGELOG.md").read()
                self.assertIn("#3 Third", text)
                self.assertIn("#2 Generated changelog", text)
                git(d, "commit", "-q", "-am", "regenerate")
                self.assertEqual(changelog.main(["--check"]), 0)
            finally:
                os.chdir(cwd)


if __name__ == "__main__":
    unittest.main()
