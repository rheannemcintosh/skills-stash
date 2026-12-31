"""Check the setup epic template renders into work items that pass their type's checks."""

import json
import subprocess
import sys
import tempfile
import unittest
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "skills" / "set-up-project-epic" / "scripts" / "render_epic.py"
CHECKERS = {"Epic": "jira-epic", "Task": "jira-task", "Coding Task": "jira-coding-task"}
DETAILS = ["--name", "Todo Tally", "--key", "TT"]

EVERY_PROJECT = [
    ("Task", "Create the Todo Tally Jira Space"),
    ("Task", "Connect GitHub to the Todo Tally Jira Space"),
    ("Task", "Edit the Repository Details"),
    ("Task", "Clear Out the Default GitHub Labels"),
    ("Coding Task", "Write the Todo Tally README"),
    ("Task", "Create the Dependabot Epic for 2031"),
    ("Task", "Add the Jira Sign-In as Dependabot Secrets"),
]
OTHER = [
    ("Epic", "Set Up the Base Todo Tally Application"),
    ("Task", "Create the GitHub Repository"),
    ("Coding Task", "Add Dependabot and Its Jira Workflow"),
]
WEB_APP = [
    ("Epic", "Set Up and Deploy Base Todo Tally Application"),
    ("Task", "Create the GitHub Repository From the Laravel Launchpad Template"),
    ("Task", "Deploy the Application"),
]


def run(*args):
    return subprocess.run([sys.executable, str(SCRIPT), *args],
                          capture_output=True, text=True, encoding="utf-8")


def check(kind, text, suffix):
    """Run a work item type's own checks on some text. Returns its output, or "" if it passes."""
    checker = ROOT / "skills" / CHECKERS[kind] / "scripts" / "check_work_item.py"
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / f"item{suffix}"
        path.write_text(text, encoding="utf-8")
        result = subprocess.run([sys.executable, str(checker), str(path)],
                                capture_output=True, text=True, encoding="utf-8")
    return "" if result.returncode == 0 else result.stdout + result.stderr


class SetUpProjectEpic(unittest.TestCase):
    def payloads(self, kind, *args):
        result = run(*DETAILS, kind, "--json", *args)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def test_each_kind_of_project_gets_its_work_items(self):
        for kind, extra in (("--web-app", WEB_APP), ("--other", OTHER)):
            with self.subTest(kind=kind):
                found = [(i["type"], i["summary"]) for i in self.payloads(kind, "--year", "2031")]
                self.assertEqual(found[0], extra[0], "the epic comes first")
                self.assertCountEqual(found, EVERY_PROJECT + extra)

    def test_every_draft_and_payload_passes_its_checks(self):
        for kind in ("--web-app", "--other"):
            for n, item in enumerate(self.payloads(kind), 1):
                with self.subTest(kind=kind, summary=item["summary"]):
                    draft = run(*DETAILS, kind, "--item", str(n)).stdout
                    self.assertEqual(check(item["type"], draft, ".md"), "")
                    issue = {"fields": {"summary": item["summary"],
                                        "description": item["description"], **item["fields"]}}
                    self.assertEqual(check(item["type"], json.dumps(issue), ".json"), "")

    def test_nothing_from_the_template_is_left_over(self):
        for kind in ("--web-app", "--other"):
            with self.subTest(kind=kind):
                draft = run(*DETAILS, kind).stdout
                for leftover in ("{{", "}}", "[web-app]", "[other]"):
                    self.assertNotIn(leftover, draft)
                # Marks become ADF marks, so none are left in the text itself.
                texts = []

                def collect(node):
                    if node.get("type") == "text" and not node.get("marks"):
                        texts.append(node["text"])
                    for child in node.get("content", []):
                        collect(child)

                for item in self.payloads(kind):
                    for document in item["fields"].values():
                        collect(document)
                self.assertTrue(texts)
                for text in texts:
                    self.assertNotRegex(text, r"[`_*]")

    def test_other_projects_never_mention_the_web_application_setup(self):
        draft = run(*DETAILS, "--other").stdout
        for word in ("Laravel", "Azure", "`LL`"):
            self.assertNotIn(word, draft)

    def test_the_sign_in_waits_for_the_workflow_to_name_the_right_space(self):
        """Adding it sooner would file updates in the template's space."""
        for kind, blocker in (("--web-app", "Waits for the application to be deployed"),
                              ("--other", "Waits for the `dependabot-jira` workflow to be merged")):
            with self.subTest(kind=kind):
                n = [i["summary"] for i in self.payloads(kind)].index(
                    "Add the Jira Sign-In as Dependabot Secrets") + 1
                self.assertIn(blocker, run(*DETAILS, kind, "--item", str(n)).stdout)

    def test_the_dependabot_epic_comes_straight_before_the_sign_in(self):
        """The workflow files updates once it can sign in, and doesn't create a missing epic."""
        for kind in ("--web-app", "--other"):
            with self.subTest(kind=kind):
                summaries = [i["summary"] for i in self.payloads(kind, "--year", "2031")]
                epic = summaries.index("Create the Dependabot Epic for 2031")
                self.assertEqual(summaries[epic + 1], "Add the Jira Sign-In as Dependabot Secrets")

    def test_the_labels_are_cleared_after_the_repository_details(self):
        for kind in ("--web-app", "--other"):
            with self.subTest(kind=kind):
                summaries = [i["summary"] for i in self.payloads(kind)]
                labels = summaries.index("Clear Out the Default GitHub Labels")
                self.assertEqual(summaries[labels - 1], "Edit the Repository Details")

    def test_the_epics_scope_covers_the_labels_and_the_dependabot_epic(self):
        for kind in ("--web-app", "--other"):
            with self.subTest(kind=kind):
                epic = run(*DETAILS, kind, "--year", "2031", "--item", "1").stdout
                scope = epic.split("**Scope:**")[1].split("**Out of Scope:**")[0]
                self.assertIn("Clearing out the labels", scope)
                self.assertIn("Creating the _Dependabot_ epic for 2031", scope)

    def test_year(self):
        # Read before and after, in case the year changes while the test runs.
        years = {date.today().year}
        draft = run(*DETAILS, "--other").stdout
        years.add(date.today().year)
        self.assertTrue(any(f"`Dependabot Updates for {year}`" in draft for year in years))

        chosen = run(*DETAILS, "--other", "--year", "2031").stdout
        self.assertIn("`Dependabot Updates for 2031`", chosen)
        for year in years:
            self.assertNotIn(str(year), chosen)

    def test_repository_name(self):
        self.assertIn("`todo-tally`", run(*DETAILS, "--other").stdout)
        renamed = run(*DETAILS, "--other", "--repo", "tally").stdout
        self.assertIn("`tally`", renamed)
        self.assertNotIn("`todo-tally`", renamed)

    def test_fields_on_another_site(self):
        epic = self.payloads("--other", "--item", "1", "--field", "customfield_1=Goal")[0]
        self.assertIn("customfield_1", epic["fields"])
        self.assertNotIn("customfield_10114", epic["fields"])

    def test_bad_details_are_refused(self):
        for args in (
            ["--name", "Todo Tally", "--key", "tt", "--other"],
            ["--name", "Todo _Tally_", "--key", "TT", "--other"],
            ["--name", "Todo Tally", "--key", "TT"],
            [*DETAILS, "--web-app", "--repo", "Todo_Tally"],
            [*DETAILS, "--other", "--item", "0"],
            [*DETAILS, "--other", "--year", "31"],
            [*DETAILS, "--other", "--year", "next"],
        ):
            with self.subTest(args=args):
                self.assertEqual(run(*args).returncode, 2)


if __name__ == "__main__":
    unittest.main()
