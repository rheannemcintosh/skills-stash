"""Check the files that let Claude Code install and update the skills as a plugin."""

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(name):
    return json.loads((ROOT / ".claude-plugin" / name).read_text(encoding="utf-8"))


class Plugin(unittest.TestCase):
    def setUp(self):
        self.plugin = load("plugin.json")
        self.marketplace = load("marketplace.json")

    def test_names_match_the_install_command(self):
        """Changing either name breaks every existing install."""
        self.assertEqual(self.plugin["name"], "stash")
        self.assertEqual(self.marketplace["name"], "skills-stash")
        self.assertTrue(self.marketplace["owner"]["name"])

    def test_the_marketplace_offers_this_repository_as_its_one_plugin(self):
        entry, = self.marketplace["plugins"]
        self.assertEqual(entry["name"], self.plugin["name"])
        self.assertEqual(entry["description"], self.plugin["description"])
        self.assertEqual((ROOT / entry["source"]).resolve(), ROOT)

    def test_no_version_is_set(self):
        """Without one, every commit is a new version. A set one holds updates back."""
        self.assertNotIn("version", self.plugin)
        self.assertNotIn("version", self.marketplace["plugins"][0])

    def test_skills_are_found_in_the_default_folder(self):
        self.assertNotIn("skills", self.plugin)
        self.assertNotIn("skills", self.marketplace["plugins"][0])


if __name__ == "__main__":
    unittest.main()
