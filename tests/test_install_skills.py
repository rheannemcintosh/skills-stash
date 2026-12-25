"""Run tools/install_skills.py against throwaway repositories and folders.

    python3 -m unittest discover -s tests -v

Nothing here touches the real skills folder: every run passes --target.
"""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "tools" / "install_skills.py"


def git(folder, *args):
    subprocess.run(
        ["git", "-C", str(folder), "-c", "user.name=Test", "-c", "user.email=test@example.com",
         "-c", "commit.gpgsign=false", *args],
        check=True, capture_output=True, text=True,
    )


class InstallSkills(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        base = Path(folder.name).resolve()
        self.target = base / "installed"
        self.remote = base / "remote"
        self.checkout = base / "checkout"

        self.remote.mkdir()
        git(self.remote, "init", "--quiet", "--initial-branch=main")
        (self.remote / "tools").mkdir()
        shutil.copy(SCRIPT, self.remote / "tools")
        self.merge_skill("first")
        subprocess.run(["git", "clone", "--quiet", str(self.remote), str(self.checkout)],
                       check=True, capture_output=True)

    def merge_skill(self, name, text="One"):
        skill = self.remote / "skills" / name
        skill.mkdir(parents=True, exist_ok=True)
        (skill / "SKILL.md").write_text(text, encoding="utf-8")
        git(self.remote, "add", "-A")
        git(self.remote, "commit", "--quiet", "-m", f"Change {name}")

    def install(self, root=None):
        script = (root or self.checkout) / "tools" / "install_skills.py"
        return subprocess.run([sys.executable, str(script), "--target", str(self.target)],
                              capture_output=True, text=True)

    def assert_installed(self, *names):
        self.assertEqual(sorted(p.name for p in self.target.iterdir()), sorted(names))

    def assert_stopped(self, result, reason):
        self.assertEqual(result.returncode, 1)
        self.assertIn(reason, result.stderr)
        self.assertFalse(self.target.exists())
        self.assertFalse((self.checkout / "skills" / "second").exists())

    def test_links_a_new_skill(self):
        self.assertEqual(self.install().returncode, 0)
        self.merge_skill("second")
        result = self.install()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Linked: second", result.stdout)
        self.assert_installed("first", "second")
        self.assertEqual((self.target / "second").resolve(), self.checkout / "skills" / "second")

    def test_updates_a_changed_skill(self):
        self.install()
        self.merge_skill("first", "Two")
        self.assertEqual(self.install().returncode, 0)
        self.assertEqual((self.target / "first" / "SKILL.md").read_text(encoding="utf-8"), "Two")

    def test_removes_the_link_to_a_removed_skill(self):
        self.merge_skill("second")
        self.install()
        git(self.remote, "rm", "-r", "--quiet", "skills/first")
        git(self.remote, "commit", "--quiet", "-m", "Remove first")
        result = self.install()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("Removed: first", result.stdout)
        self.assert_installed("second")

    def test_running_again_changes_nothing(self):
        self.install()
        result = self.install()
        self.assertEqual(result.returncode, 0)
        self.assertIn("already up to date", result.stdout)
        self.assertIn("already linked", result.stdout)

    def test_leaves_skills_from_elsewhere_alone(self):
        (self.target / "first").mkdir(parents=True)
        (self.target / "first" / "SKILL.md").write_text("Mine", encoding="utf-8")
        (self.target / "other").mkdir()
        (self.target / "broken").symlink_to(self.target / "nowhere")
        result = self.install()
        self.assertEqual(result.returncode, 1)
        self.assertIn("already has something else with that name: first", result.stderr)
        self.assert_installed("broken", "first", "other")
        self.assertEqual((self.target / "first" / "SKILL.md").read_text(encoding="utf-8"), "Mine")

    def test_links_to_the_main_checkout_from_a_worktree(self):
        worktree = self.checkout.parent / "worktree"
        git(self.checkout, "worktree", "add", "--quiet", "-b", "SS-1", str(worktree))
        self.assertEqual(self.install(worktree).returncode, 0)
        self.assertEqual((self.target / "first").resolve(), self.checkout / "skills" / "first")

    def test_stops_on_uncommitted_work(self):
        (self.checkout / "skills" / "first" / "SKILL.md").write_text("Edited", encoding="utf-8")
        self.merge_skill("second")
        self.assert_stopped(self.install(), "uncommitted work")

    def test_stops_on_another_branch(self):
        git(self.checkout, "switch", "--quiet", "-c", "SS-1")
        self.merge_skill("second")
        self.assert_stopped(self.install(), "not `main`")

    def test_stops_when_main_has_its_own_commits(self):
        (self.checkout / "local.txt").write_text("Local", encoding="utf-8")
        git(self.checkout, "add", "-A")
        git(self.checkout, "commit", "--quiet", "-m", "Local commit")
        self.merge_skill("second")
        self.assert_stopped(self.install(), "failed")


if __name__ == "__main__":
    unittest.main()
