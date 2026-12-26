"""The site leaves out the old copies of RAR's lists so it stays under GitHub Pages' 1 GB."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORKFLOWS = ROOT / ".github" / "workflows"
SITE = (WORKFLOWS / "pages.yml").read_text()


def test_the_site_leaves_out_only_the_old_copies():
    listed = re.search(r"sparse-checkout: \|\n((?: {12}.+\n)+)", SITE).group(1).split()
    assert listed == ["/*", "!/versions/api/", "!/versions/registry/"]


def test_the_site_follows_every_workflow_that_commits():
    """A push with the workflow token starts no other workflow: one missing here would leave its page stale."""
    follows = set(re.findall(r"^      - '(.+)'$", SITE.split("types:")[0], re.M))
    commits = {re.search(r"^name: *(.+)$", t, re.M).group(1).strip()
               for f in WORKFLOWS.glob("*.yml") if f.name != "pages.yml"
               for t in [f.read_text()] if re.search(r"git push|git-auto-commit", t)}
    assert follows == commits


def test_nothing_names_an_old_list_on_the_site():
    bad = re.compile(r"kody-w\.github\.io/RAR/versions/(api|registry)")
    for f in [*ROOT.glob("*.html"), *ROOT.glob("*.js"), *ROOT.glob("scripts/*.py"), *ROOT.glob("agents/**/*.py"), *ROOT.glob("stacks/**/*.html")]:
        assert not bad.search(f.read_text(encoding="utf-8", errors="replace")), f


def test_a_robot_that_loses_the_race_tries_again():
    """Two robots saved at once on 26 December and one lost its work. A copy made from the template starts alone."""
    alone = [f.name for f in WORKFLOWS.glob("*.yml") if "git push" in f.read_text() and "git pull" not in f.read_text()]
    assert alone == ["template_setup.yml"]
