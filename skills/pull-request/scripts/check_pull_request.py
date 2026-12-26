#!/usr/bin/env python3
"""Check that a pull request's title and description are laid out the standard way.

Usage:
    python3 scripts/check_pull_request.py DRAFT --title TITLE [--type TYPE] [--json]
    gh pr view NUMBER --json title,body,assignees,labels | \
        python3 scripts/check_pull_request.py - [--type TYPE]

DRAFT is either the description as markdown, with its title in --title, or the
JSON `gh pr view --json title,body` prints. Use `-` to read standard input.
When the JSON has assignees and labels, those are checked too.

--type is the work item's type, and checks the checklist has the heading that
type uses. --extra-notes allows notes the user asked for, and --no-epic allows
a pull request whose work item has no epic.

Exit status: 0 when it passes, 1 when it has problems, 2 when the input can't
be read.

The script checks layout only. Whether a tick is true, or a criterion is
missing, is left to the skill's instructions.
"""

import argparse
import json
import re
import sys
from pathlib import Path

CHECKLISTS = {
    "Coding Task": "Definition of Done",
    "User Story": "Acceptance Criteria",
    "Bug": "Expected Behaviour",
    "Product": "Desired Outcome",
}
SECTIONS = ["Work", "Testing", "Notes"]

TITLE = re.compile(r"([A-Z][A-Z0-9_]*-\d+) \| (\S.*)")
EPIC_LABEL = re.compile(r"[A-Z][A-Z0-9_]*-\d+ \| \S.*")
HEADING = re.compile(r"# \[([^\]]+)\]\((https://[^)\s]+)\) \| (.+)")
FENCE = re.compile(r"\s*(`{3,}|~{3,})")
ITEM = re.compile(r"- \[(.)\] \S")
BULLET = re.compile(r"[-*+] ")
AGENT = re.compile(r"- \*\*Coding Agents? Used:\*\* \S")
CREDIT = re.compile(r"\W*(generated (with|by)\b|co-authored-by:)", re.I)
# GitHub for Jira adds this line to the bottom of a description by itself.
JIRA_LINK = re.compile(r"\[[A-Z][A-Z0-9_]*-\d+\]: https?://\S+")


def without_code_blocks(body):
    """The lines, with each fenced code block replaced by one placeholder line.

    A `#` or a bullet inside a code block isn't part of the layout.
    """
    lines, fence = [], None
    for line in body.splitlines():
        match = FENCE.match(line)
        if fence:
            if match and match[1].startswith(fence) and not line.strip(" `~"):
                fence = None
        elif match:
            fence = match[1]
            lines.append("    (code block)")
        elif not JIRA_LINK.fullmatch(line.strip()):
            lines.append(line.rstrip())
    return lines


def split(lines, marker):
    """(lines before the first heading, [(heading, its lines), ...]) for one heading level."""
    before, parts = [], []
    for line in lines:
        if line.startswith(marker + " "):
            parts.append((line[len(marker) + 1:].strip(), []))
        else:
            (parts[-1][1] if parts else before).append(line)
    return before, parts


def filled(lines):
    return [line for line in lines if line.strip()]


def check_title(title):
    if not TITLE.fullmatch(title):
        return ["must be `<KEY> | <work item summary>`, such as `TT-12 | Archive a List`"]
    return ["must not end in a full stop"] if title.endswith(".") else []


def check_heading(lines, title):
    first = next(iter(filled(lines)), "")
    match = HEADING.fullmatch(first)
    if not match:
        return ["the description must start with `# [<KEY>](<link>) | <work item summary>`"]
    problems = []
    key, link, summary = match.groups()
    if f"{key} | {summary}" != title:
        problems.append("must have the same key and summary as the title")
    if not link.endswith(f"/browse/{key}"):
        problems.append(f"the link must go to {key}")
    return problems


def check_checklist(lines):
    problems, items, unticked, explained, in_item = [], 0, False, False, False
    for line in filled(lines):
        item = ITEM.match(line)
        if item:
            items, in_item = items + 1, True
            unticked = unticked or item[1] == " "
            if item[1] not in "X ":
                problems.append("tick items with `[X]` and leave the others as `[ ]`")
        elif BULLET.match(line):
            in_item = True
            problems.append(f"every bullet must be a `- [X]` or `- [ ]` item: {line[:60]}")
        elif not (in_item and line.startswith(" ")):
            in_item, explained = False, True
    if not items:
        problems.append("must have at least one `- [X]` or `- [ ]` item")
    if unticked and not explained:
        problems.append("must have a sentence saying why any items are unticked")
    return list(dict.fromkeys(problems))


def check_work(lines, kind):
    intro, parts = split(lines, "###")
    problems = []
    if not filled(intro):
        problems.append(("Work", "must start by saying what changed"))
    names = [name for name, _ in parts]
    wanted = [CHECKLISTS[kind]] if kind else list(CHECKLISTS.values())
    for name in names:
        if name != "Why" and name not in CHECKLISTS.values():
            problems.append(("Work", f"`### {name}` isn't a standard heading"))
    checklists = [name for name in names if name in CHECKLISTS.values()]
    if len(checklists) != 1:
        problems.append(("Work", f"must have one checklist, headed {' or '.join(wanted)}"))
    elif checklists[0] not in wanted:
        problems.append(("Work", f"the checklist for a {kind} must be headed {wanted[0]}"))
    if names.count("Why") > 1:
        problems.append(("Work", "must have only one Why"))
    if "Why" in names and checklists and names.index("Why") > names.index(checklists[0]):
        problems.append(("Work", "Why must come before the checklist"))
    for name, content in parts:
        if name in CHECKLISTS.values():
            problems += [(name, problem) for problem in check_checklist(content)]
        elif name == "Why" and not filled(content):
            problems.append(("Why", "is empty: fill it in or leave it out"))
    return problems


def check_notes(lines, extra=False):
    problems = []
    if any(not BULLET.match(line) and not line.startswith(" ") for line in filled(lines)):
        problems.append("must be a bullet list")
    if not any(AGENT.match(line) for line in lines):
        problems.append("must have a `- **Coding Agent Used:** ` bullet")
    if not extra:
        problems += [f"must only name the coding agent, so move or remove: {line[:60]}"
                     for line in lines if BULLET.match(line) and not AGENT.match(line)]
    return problems


def check_details(data, no_epic=False):
    """Check the assignee and labels, when the JSON has them."""
    problems = []
    if "assignees" in data and not data["assignees"]:
        problems.append(("Assignee", "must be assigned to someone"))
    if "labels" in data and not no_epic:
        if not any(EPIC_LABEL.fullmatch(label["name"]) for label in data["labels"]):
            problems.append(("Label", "must have its epic's label, `<EPIC KEY> | <epic summary>`"))
    return problems


def check(title, body, kind=None, extra_notes=False):
    """Every problem found, as (part, message)."""
    lines = without_code_blocks(body)
    before, sections = split(lines, "##")
    problems = [("Title", problem) for problem in check_title(title)]
    problems += [("Heading", problem) for problem in check_heading(before, title)]
    if len(filled(before)) > 1:
        problems.append(("Heading", "nothing must come between it and `## Work`"))

    names = [name for name, _ in sections]
    if names != SECTIONS:
        problems.append(("Sections", f"must be {', '.join(SECTIONS)}, in that order, "
                                     f"but are {', '.join(names) or 'missing'}"))
    for name, content in sections:
        if name == "Work":
            problems += check_work(content, kind)
        elif name == "Testing" and not any(re.match(r"\d+\. \S", line) for line in content):
            problems.append(("Testing", "must have numbered steps"))
        elif name == "Notes":
            problems += [("Notes", problem) for problem in check_notes(content, extra_notes)]

    for line in lines:
        if CREDIT.match(line):
            problems.append(("Credit", f"leave this line out: {line.strip()[:60]}"))
    return problems


def read(path, title):
    text = sys.stdin.read() if path == "-" else Path(path).read_text(encoding="utf-8")
    if text.lstrip().startswith("{"):
        data = json.loads(text)
        if not isinstance(data.get("title"), str) or not isinstance(data.get("body"), str):
            raise ValueError("the JSON must have a title and a body")
        return title or data["title"], data["body"], data
    if not title:
        raise ValueError("pass the title with --title")
    return title, text, {}


def main():
    parser = argparse.ArgumentParser(description="Check a pull request's layout.")
    parser.add_argument("draft", help="the description, or JSON from `gh pr view`; `-` for stdin")
    parser.add_argument("--title", help="the pull request's title")
    parser.add_argument("--type", choices=CHECKLISTS, help="the work item's type")
    parser.add_argument("--extra-notes", action="store_true", help="allow notes the user asked for")
    parser.add_argument("--no-epic", action="store_true", help="the work item has no epic")
    parser.add_argument("--json", action="store_true", help="print the problems as JSON")
    args = parser.parse_args()
    try:
        title, body, data = read(args.draft, args.title)
    except (OSError, ValueError) as error:
        print(f"Can't read the pull request: {error}", file=sys.stderr)
        return 2

    problems = check(title, body, args.type, args.extra_notes)
    problems += check_details(data, args.no_epic)
    if args.json:
        print(json.dumps([{"part": part, "message": message} for part, message in problems]))
    elif problems:
        print(f"✗ {title}")
        for part, message in problems:
            print(f"  - {part}: {message}")
    else:
        print(f"✓ {title}")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
