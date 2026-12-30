"""Run every work item skill's checks against its examples and broken fixtures.

    python3 -m unittest discover -s tests -v

* Every example in a skill's `references/examples.md` must pass.
* Every section of `tests/fixtures/broken/<skill>.md` must fail with exactly
  the problems listed on the `expect:` lines of the comment under its heading.
* Every `tests/fixtures/readback/<skill>-pass-*.json` must pass, and every
  `<skill>-fail-*.json` must fail with exactly the problems in its `_expect`.
  What the checks can't tell must be exactly what is in its `_unsure`.
* Every skill's copy of the checks must match `shared/check_work_item.py`.
"""

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = Path(__file__).resolve().parent / "fixtures"
SKILLS = sorted(p.parent.parent.name for p in ROOT.glob("skills/*/scripts/rules.json"))
EXPECT = re.compile(r"^expect:\s*(.+?)\s*$", re.M)
COMMENT = re.compile(r"<!--(.*?)-->", re.S)


def run_check(skill, path):
    script = ROOT / "skills" / skill / "scripts" / "check_work_item.py"
    result = subprocess.run(
        [sys.executable, str(script), str(path), "--json"],
        capture_output=True, text=True, encoding="utf-8",
    )
    output = json.loads(result.stdout) if result.stdout.strip() else {"items": []}
    return result.returncode, output["items"], result.stderr


def problems(item, key="problems"):
    return [f"{p['field']}: {p['message']}" for p in item[key]]


def expectations(markdown):
    """{section title: [expected problem, ...]} from a broken fixture file."""
    expected = {}
    for section in re.split(r"^## ", markdown, flags=re.M)[1:]:
        title = section.splitlines()[0].strip()
        expected[title] = [e for c in COMMENT.findall(section) for e in EXPECT.findall(c)]
    return expected


def assert_exactly(case, found, wanted, where):
    unmatched = list(found)
    for want in wanted:
        match = next((p for p in unmatched if want in p), None)
        case.assertIsNotNone(match, f"{where}: expected a problem containing {want!r}, got {found}")
        unmatched.remove(match)
    case.assertEqual(unmatched, [], f"{where}: unexpected problems {unmatched}")


class SharedChecks(unittest.TestCase):
    def test_every_skill_has_a_checker(self):
        for skill in sorted(p.name for p in (ROOT / "skills").glob("jira-*")):
            with self.subTest(skill=skill):
                self.assertTrue((ROOT / "skills" / skill / "scripts" / "rules.json").exists())
                self.assertTrue((ROOT / "skills" / skill / "scripts" / "check_work_item.py").exists())

    def test_copies_match_the_shared_source(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "tools" / "sync_checks.py"), "--check"],
            capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


class SkillChecks(unittest.TestCase):
    def test_examples_pass(self):
        for skill in SKILLS:
            with self.subTest(skill=skill):
                code, items, stderr = run_check(skill, ROOT / "skills" / skill / "references" / "examples.md")
                self.assertTrue(items, f"{skill}: no examples found. {stderr}")
                for item in items:
                    self.assertEqual(problems(item), [], f"{skill}: {item['title']}")
                    self.assertEqual(problems(item, "unsure"), [], f"{skill}: {item['title']}")
                self.assertEqual(code, 0)

    def test_broken_examples_fail(self):
        for skill in SKILLS:
            with self.subTest(skill=skill):
                path = FIXTURES / "broken" / f"{skill}.md"
                self.assertTrue(path.exists(), f"{skill} has no broken fixture")
                expected = expectations(path.read_text(encoding="utf-8"))
                code, items, _ = run_check(skill, path)
                self.assertEqual(code, 1)
                self.assertEqual([i["title"] for i in items], list(expected))
                for item in items:
                    wanted = expected[item["title"]]
                    self.assertTrue(wanted, f"{skill}: {item['title']} has no expect comment")
                    assert_exactly(self, problems(item), wanted, f"{skill}: {item['title']}")

    def test_read_back_json(self):
        for path in sorted((FIXTURES / "readback").glob("*.json")):
            skill, outcome = re.match(r"(.+)-(pass|fail)-", path.name).groups()
            with self.subTest(file=path.name):
                code, items, stderr = run_check(skill, path)
                self.assertEqual(len(items), 1, stderr)
                fixture = json.loads(path.read_text(encoding="utf-8"))
                assert_exactly(self, problems(items[0]), fixture.get("_expect", []), path.name)
                assert_exactly(self, problems(items[0], "unsure"), fixture.get("_unsure", []), path.name)
                self.assertEqual(code, 0 if outcome == "pass" else 1)


if __name__ == "__main__":
    unittest.main()
