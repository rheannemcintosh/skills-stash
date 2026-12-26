"""Check that every skill can be found, installed and told apart from the others."""

import re
import unittest
from pathlib import Path

SKILLS = Path(__file__).resolve().parent.parent / "skills"
FRONTMATTER = re.compile(r"\A---\nname: ([^\n]+)\ndescription: ([^\n]+)\n---\n")


class Skills(unittest.TestCase):
    def test_every_skill_is_directly_inside_the_skills_folder(self):
        """Agents and tools/install_skills.py don't look any deeper."""
        nested = [str(p.relative_to(SKILLS)) for p in SKILLS.rglob("SKILL.md")
                  if p.parent.parent != SKILLS]
        self.assertEqual(nested, [])
        for folder in SKILLS.iterdir():
            if folder.is_dir():
                self.assertTrue((folder / "SKILL.md").is_file(), f"{folder.name} has no SKILL.md")

    def test_frontmatter(self):
        for path in sorted(SKILLS.glob("*/SKILL.md")):
            with self.subTest(skill=path.parent.name):
                match = FRONTMATTER.match(path.read_text(encoding="utf-8"))
                self.assertIsNotNone(match, "must start with a name and a one-line description")
                name, description = match.groups()
                self.assertEqual(name, path.parent.name)
                self.assertLessEqual(len(description), 1024)
                self.assertNotIn(": ", description, "a colon and a space breaks the YAML")
                self.assertIn("Use this skill", description)
                self.assertIn("Do not use it", description)


if __name__ == "__main__":
    unittest.main()
