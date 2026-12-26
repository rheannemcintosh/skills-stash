"""Check the pull request skill's examples pass, and that each kind of mistake is caught."""

import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent / "skills" / "pull-request"
SCRIPT = SKILL / "scripts" / "check_pull_request.py"
EXAMPLE = re.compile(r"^## ([^\n,]+)[^\n]*\n+\*\*Title:\*\* `([^\n]+)`\n+````markdown\n(.*?)^````$",
                     re.M | re.S)
EXAMPLES = {kind: (title, body) for kind, title, body in
            EXAMPLE.findall((SKILL / "references" / "examples.md").read_text(encoding="utf-8"))}
AGENT = "- **Coding Agent Used:** [Claude Code](https://claude.com/claude-code)\n"

# (what is wrong, text to replace in the Coding Task example, its replacement, problems expected)
BROKEN = [
    ("no heading", "# [TT-12](https://example.atlassian.net/browse/TT-12) | Set Up the Weekly Backup\n",
     "", ["Heading: the description must start with"]),
    ("key not linked", "[TT-12](https://example.atlassian.net/browse/TT-12)", "TT-12",
     ["Heading: the description must start with"]),
    ("heading differs from the title", "| Set Up the Weekly Backup", "| Set Up Backups",
     ["Heading: must have the same key and summary"]),
    ("link to another work item", "browse/TT-12", "browse/TT-13", ["Heading: the link must go to TT-12"]),
    ("text above Work", "## Work\n", "Hello.\n\n## Work\n", ["Heading: nothing must come between"]),
    ("section renamed", "## Work\n", "## Description\n", ["Sections: must be Work, Testing, Notes"]),
    ("extra section", "## Testing\n", "## Screenshots\n\nNone.\n\n## Testing\n", ["Sections: must be"]),
    ("extra heading in Work", "### Why\n", "### Overlap\n", ["Work: `### Overlap` isn't a standard"]),
    ("wrong checklist for the type", "### Definition of Done", "### Acceptance Criteria",
     ["Work: the checklist for a Coding Task must be headed Definition of Done"]),
    ("no checklist", "### Definition of Done\n", "", ["Work: must have one checklist"]),
    ("plain bullet in the checklist", "- [X] A failed", "- A failed",
     ["Definition of Done: every bullet must be"]),
    ("lowercase tick", "- [X] A failed", "- [x] A failed", ["Definition of Done: tick items with"]),
    ("unticked with no reason",
     "The unticked item needs a backup from the live site, so it can only be checked after merging.\n",
     "", ["Definition of Done: must have a sentence saying why"]),
    ("steps not numbered", re.compile(r"^\d\. ", re.M), "- ", ["Testing: must have numbered steps"]),
    ("Notes not a list", AGENT, "Some text.\n" + AGENT, ["Notes: must be a bullet list"]),
    ("another note", AGENT, "- Follows on from TT-11.\n" + AGENT, ["Notes: must only name the coding agent"]),
    ("no coding agent", AGENT, "", ["Notes: must have a `- **Coding Agent Used:** ` bullet"]),
    ("generated footer", AGENT, AGENT + "\n🤖 Generated with [Claude Code](https://claude.com/claude-code)\n",
     ["Notes: must be a bullet list", "Credit: leave this line out"]),
    ("co-author line", AGENT, AGENT + "\nCo-Authored-By: Someone <someone@example.com>\n",
     ["Notes: must be a bullet list", "Credit: leave this line out"]),
]


def run(text, *args):
    return subprocess.run([sys.executable, str(SCRIPT), "-", *args], input=text,
                          capture_output=True, text=True, encoding="utf-8")


def problems(title, body, *args):
    result = run(json.dumps({"title": title, "body": body}), "--json", *args)
    return [f"{p['part']}: {p['message']}" for p in json.loads(result.stdout)]


class PullRequest(unittest.TestCase):
    def test_there_is_a_passing_example_for_every_type(self):
        self.assertEqual(list(EXAMPLES), ["Coding Task", "User Story", "Bug", "Product"])
        for kind, (title, body) in EXAMPLES.items():
            with self.subTest(kind=kind):
                result = run(body, "--title", title, "--type", kind)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_each_mistake_is_the_only_one_reported(self):
        title, body = EXAMPLES["Coding Task"]
        for name, old, new, expected in BROKEN:
            with self.subTest(mistake=name):
                broken = old.sub(new, body) if isinstance(old, re.Pattern) else body.replace(old, new, 1)
                self.assertNotEqual(broken, body, "the example no longer has the text to break")
                found = problems(title, broken, "--type", "Coding Task")
                self.assertEqual(len(found), len(expected), found)
                for problem, want in zip(found, expected):
                    self.assertTrue(problem.startswith(want), f"{want!r} not in {found}")

    def test_titles(self):
        _, body = EXAMPLES["Coding Task"]
        for title in ("Set Up the Weekly Backup", "TT-12 Set Up the Weekly Backup",
                      "tt-12 | Set Up the Weekly Backup", "TT-12 | Set Up the Weekly Backup."):
            with self.subTest(title=title):
                self.assertTrue(problems(title, body)[0].startswith("Title: "))

    def test_code_blocks_are_not_part_of_the_layout(self):
        title, body = EXAMPLES["Coding Task"]
        block = "```bash\n## not a heading\nGenerated by a script\n```\n\n"
        self.assertEqual(problems(title, body.replace("## Notes\n", block + "## Notes\n")), [])

    def test_the_line_github_for_jira_adds_is_allowed(self):
        title, body = EXAMPLES["Coding Task"]
        added = "\n\n[TT-12]: https://example.atlassian.net/browse/TT-12?atlOrigin=abc"
        self.assertEqual(problems(title, body + added), [])

    def test_a_note_the_user_asked_for_is_allowed(self):
        title, body = EXAMPLES["Coding Task"]
        noted = body.replace(AGENT, "- Follows on from TT-11.\n" + AGENT)
        self.assertEqual(problems(title, noted, "--extra-notes"), [])

    def test_assignee_and_epic_label(self):
        title, body = EXAMPLES["Coding Task"]

        def found(assignees, labels, *args):
            data = {"title": title, "body": body, "assignees": assignees, "labels": labels}
            result = run(json.dumps(data), "--json", *args)
            return [p["part"] for p in json.loads(result.stdout)]

        me, epic, other = [{"login": "me"}], [{"name": "TT-1 | Base App"}], [{"name": "bug"}]
        self.assertEqual(found(me, epic), [])
        self.assertEqual(found([], epic), ["Assignee"])
        self.assertEqual(found(me, []), ["Label"])
        self.assertEqual(found(me, other), ["Label"])
        self.assertEqual(found(me, [], "--no-epic"), [])

    def test_windows_line_endings(self):
        title, body = EXAMPLES["User Story"]
        self.assertEqual(problems(title, body.replace("\n", "\r\n")), [])

    def test_input_that_cannot_be_read(self):
        _, body = EXAMPLES["Coding Task"]
        for text in (body, "{", '{"title": "TT-12 | Archive a List"}'):
            with self.subTest(text=text[:20]):
                self.assertEqual(run(text).returncode, 2)


if __name__ == "__main__":
    unittest.main()
