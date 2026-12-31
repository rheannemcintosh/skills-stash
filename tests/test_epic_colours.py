"""Check how a new epic's colour is picked, and that every colour has a label colour."""

import re
import subprocess
import sys
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parent.parent / "skills"
SCRIPT = SKILLS / "jira-epic" / "scripts" / "pick_colour.py"
sys.path.insert(0, str(SCRIPT.parent))

from pick_colour import COLOURS, NEVER_PICKED, least_used  # noqa: E402


def run(*args):
    return subprocess.run([sys.executable, str(SCRIPT), *args],
                          capture_output=True, text=True, encoding="utf-8")


class PickColour(unittest.TestCase):
    def test_an_empty_space_can_have_any_colour_but_the_greys(self):
        self.assertEqual(least_used([]), COLOURS)
        self.assertEqual(len(COLOURS), 12)
        self.assertFalse(set(COLOURS) & set(NEVER_PICKED))

    def test_an_unused_colour_comes_first(self):
        in_use = [colour for colour in COLOURS if colour != "teal"]
        self.assertEqual(least_used(in_use), ["teal"])
        self.assertEqual(run(*in_use).stdout, "teal\n")

    def test_the_least_used_colours_are_next(self):
        in_use = COLOURS * 2
        in_use.remove("blue")
        in_use.remove("dark_orange")
        self.assertEqual(least_used(in_use), ["blue", "dark_orange"])

    def test_the_greys_are_accepted_but_never_picked(self):
        result = run("grey", "dark_grey", *[c for c in COLOURS if c != "green"])
        self.assertEqual((result.returncode, result.stdout), (0, "green\n"))

    def test_an_unknown_colour_is_refused(self):
        result = run("purple", "pink")
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertIn("'pink'", result.stderr)


class LabelColours(unittest.TestCase):
    def test_every_colour_has_its_own_label_colour(self):
        text = (SKILLS / "pull-request" / "SKILL.md").read_text(encoding="utf-8")
        table = re.findall(r"\| `([a-z_]+)` \| `([0-9A-F]{6})` (?=\|)", text)
        self.assertCountEqual([name for name, _ in table], COLOURS + NEVER_PICKED)
        self.assertEqual(len({value for _, value in table}), 14)


if __name__ == "__main__":
    unittest.main()
