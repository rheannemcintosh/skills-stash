#!/usr/bin/env python3
"""Fill in the setup epic template for one project.

Usage:
    python3 scripts/render_epic.py --name "Todo Tally" --key TT [--repo todo-tally]
        (--web-app | --other) [--year YYYY] [--json] [--item N] [--field ID=NAME]

Prints the epic and its work items as a markdown draft to show the user. With
--json, prints them ready to create instead: each has its `type`, `summary`,
`description` (markdown) and `fields`, a map of Jira field ID to ADF document.
--item prints one work item only, counting from 1 (the epic). --year is the year
of the Dependabot epic, which is the current year unless given.

The wording is all in `references/template.md`. Needs only Python 3.
"""

import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / "references" / "template.md"

# Field IDs on the rheanne-mcintosh.atlassian.net site.
FIELD_IDS = {
    "Why": "customfield_10111",
    "Definition of Done": "customfield_10112",
    "Technical Decisions": "customfield_10113",
    "Goal": "customfield_10114",
    "Value": "customfield_10115",
    "Scope": "customfield_10116",
    "Out of Scope": "customfield_10117",
    "Exit Criteria": "customfield_10118",
    "Blockers": "customfield_10123",
    "Notes": "customfield_10124",
}

HEADING = re.compile(r"## (Epic|Task|Coding Task): (.+)")
FIELD = re.compile(r"\*\*([^*]+):\*\*\s*(.*)")
ONLY_FOR = re.compile(r"^(## )?\[(web-app|other)\] ")
MARKED = re.compile(r"`([^`]+)`|(?<!\w)_([^_`]+)_(?!\w)")


def render(name, key, repo, web_app, year, template=None):
    """The draft for one project: a list of {type, title, fields: {name: text}}.

    A field's value is a string for a paragraph and a list for bullets.
    """
    text = TEMPLATE.read_text(encoding="utf-8") if template is None else template
    kind = "web-app" if web_app else "other"
    items, item, field = [], None, None

    for line in text.splitlines():
        skip = False
        only_for = ONLY_FOR.match(line)
        if only_for:
            skip = only_for.group(2) != kind
            line = (only_for.group(1) or "") + line[only_for.end():]

        if line.startswith("## "):
            heading = HEADING.fullmatch(line)
            if not heading:
                raise ValueError(f"Can't read the template heading: {line}")
            item = {"type": heading.group(1), "title": heading.group(2), "fields": {}}
            field = None
            if not skip:
                items.append(item)
            continue
        if item is None or skip or not line.strip():
            continue

        for placeholder, value in (("NAME", name), ("KEY", key), ("REPO", repo),
                                   ("YEAR", year)):
            line = line.replace("{{" + placeholder + "}}", value)
        if "{{" in line:
            raise ValueError(f"Unknown placeholder in the template: {line}")

        start = FIELD.fullmatch(line)
        if start:
            field = start.group(1)
            if field in item["fields"]:
                raise ValueError(f"{item['title']} has two {field} fields.")
            item["fields"][field] = start.group(2) or []
        elif line.startswith("* ") and field and isinstance(item["fields"][field], list):
            item["fields"][field].append(line[2:])
        else:
            raise ValueError(f"Can't read the template line: {line}")
    return items


def to_markdown(items):
    out = []
    for item in items:
        out.append(f"## {item['type']}: {item['fields']['Summary']}")
        for field, value in item["fields"].items():
            if isinstance(value, list):
                value = "\n" + "\n".join(f"* {bullet}" for bullet in value)
                out.append(f"**{field}:**{value}")
            else:
                out.append(f"**{field}:** {value}")
    return "\n\n".join(out) + "\n"


def adf_text(text):
    nodes, end = [], 0
    for mark in MARKED.finditer(text):
        if mark.start() > end:
            nodes.append({"type": "text", "text": text[end:mark.start()]})
        code, italic = mark.groups()
        nodes.append({"type": "text", "text": code or italic,
                      "marks": [{"type": "code" if code else "em"}]})
        end = mark.end()
    if end < len(text):
        nodes.append({"type": "text", "text": text[end:]})
    return {"type": "paragraph", "content": nodes}


def to_adf(value):
    if isinstance(value, list):
        content = {"type": "bulletList", "content": [
            {"type": "listItem", "content": [adf_text(bullet)]} for bullet in value]}
    else:
        content = adf_text(value)
    return {"type": "doc", "version": 1, "content": [content]}


def to_payloads(items, field_ids=None):
    field_ids = {**FIELD_IDS, **(field_ids or {})}
    return [{
        "type": item["type"],
        "summary": item["fields"]["Summary"],
        "description": item["fields"]["Description"],
        "fields": {field_ids[field]: to_adf(value) for field, value in item["fields"].items()
                   if field not in ("Summary", "Description")},
    } for item in items]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--name", required=True, help="the project's name, such as \"Todo Tally\"")
    parser.add_argument("--key", required=True, help="the Jira space key, such as TT")
    parser.add_argument("--repo", help="the repository name (default: the name in lowercase with hyphens)")
    kind = parser.add_mutually_exclusive_group(required=True)
    kind.add_argument("--web-app", action="store_true", help="a web application from laravel-launchpad")
    kind.add_argument("--other", action="store_true", help="any other repository")
    parser.add_argument("--year", default=str(date.today().year), metavar="YYYY",
                        help="the year of the Dependabot epic (default: the current year)")
    parser.add_argument("--json", action="store_true", help="print the work items ready to create")
    parser.add_argument("--item", type=int, metavar="N", help="print only the Nth work item (1 is the epic)")
    parser.add_argument("--field", action="append", default=[], metavar="ID=NAME",
                        help="the field ID on another site, e.g. customfield_10190=Why")
    args = parser.parse_args(argv)

    name = args.name.strip()
    if not name or re.search(r"[_`*{}\[\]\n]", name):
        parser.error("--name must be plain text, with no formatting characters.")
    if not re.fullmatch(r"[A-Z][A-Z0-9]{1,9}", args.key):
        parser.error("--key must be 2 to 10 capital letters and numbers, starting with a letter.")
    repo = args.repo or re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    if args.web_app and not re.fullmatch(r"[a-z0-9-]{2,32}", repo):
        parser.error(f"--repo must be 2 to 32 lowercase letters, numbers and hyphens, not {repo!r}.")
    if not re.fullmatch(r"[A-Za-z0-9._-]+", repo):
        parser.error(f"--repo can't be {repo!r}.")

    if not re.fullmatch(r"[0-9]{4}", args.year):
        parser.error(f"--year must be four digits, such as 2026, not {args.year!r}.")

    field_ids = {}
    for pair in args.field:
        field_id, _, field = pair.partition("=")
        if field not in FIELD_IDS:
            parser.error(f"--field: no field called {field!r}.")
        field_ids[field] = field_id

    items = render(name, args.key, repo, args.web_app, args.year)
    if args.item is not None:
        if not 1 <= args.item <= len(items):
            parser.error(f"--item must be between 1 and {len(items)}.")
        items = [items[args.item - 1]]
    if args.json:
        print(json.dumps(to_payloads(items, field_ids), indent=2, ensure_ascii=False))
    else:
        print(to_markdown(items), end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
