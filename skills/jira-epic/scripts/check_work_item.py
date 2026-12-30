#!/usr/bin/env python3
"""Check that a drafted Jira work item is laid out the way its skill says.

This file is shared by every Jira work item skill in Skills Stash. The copy in
a skill's `scripts` folder is generated: edit `shared/check_work_item.py` and
run `python3 tools/sync_checks.py`. The rules for one work item type live in
`rules.json`, next to this file.

Usage:
    python3 scripts/check_work_item.py DRAFT [--field ID=NAME] [--json]

DRAFT is either
  * a markdown draft laid out like `references/examples.md`: `**Summary:**`,
    `**Description:**` and one `**<Field>:**` per field, with several work
    items split by `## ` headings; or
  * the JSON of a work item read back from Jira, from the REST API
    (`GET /rest/api/3/issue/{key}`) or an MCP connector, with fields as ADF,
    HTML or markdown.
Use `-` to read from standard input.

Exit status: 0 when no work item has problems, 1 when any has, 2 when the
input can't be read. Markdown from a connector hides the line breaks and lists
inside table cells, so those are listed as something the script can't tell,
which isn't a problem. Read the work item back as HTML to check them.

The script checks layout only: which fields are there, their shape (paragraph,
bullet list, numbered list or table), full stops, `N/A.` and sentence counts.
Judgement calls, such as whether a Definition of Done bullet can be checked,
are left to the skill's instructions.
"""

import argparse
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

# Every field any work item type uses. A field from this list that isn't
# allowed for the type being checked is reported.
KNOWN_FIELDS = [
    "Summary",
    "Description",
    "Why",
    "Definition of Done",
    "Technical Decisions",
    "Replication Steps",
    "Expected Behaviour",
    "Actual Behaviour",
    "User Stories",
    "Acceptance Criteria",
    "Goal",
    "Value",
    "Scope",
    "Out of Scope",
    "Exit Criteria",
    "Desired Outcome",
    "Updates",
    "Blockers",
    "Notes",
    "Label",
    "Parent",
]

# Field IDs on the rheanne-mcintosh.atlassian.net site, used to read JSON from
# the REST API. On another site, pass --field ID=NAME for each field, or read
# the work item through a connector that names its fields.
SITE_FIELD_IDS = {
    "customfield_10111": "Why",
    "customfield_10112": "Definition of Done",
    "customfield_10113": "Technical Decisions",
    "customfield_10114": "Goal",
    "customfield_10115": "Value",
    "customfield_10116": "Scope",
    "customfield_10117": "Out of Scope",
    "customfield_10118": "Exit Criteria",
    "customfield_10120": "User Stories",
    "customfield_10121": "Acceptance Criteria",
    "customfield_10122": "Desired Outcome",
    "customfield_10123": "Blockers",
    "customfield_10124": "Notes",
    "customfield_10156": "Updates",
    "customfield_10190": "Replication Steps",
    "customfield_10191": "Expected Behaviour",
    "customfield_10192": "Actual Behaviour",
}

FIELD_LINE = re.compile(r"^\*\*(?P<name>[A-Z][A-Za-z /]*?):\*\*\s*(?P<rest>.*)$")
COMMENT = re.compile(r"<!--.*?-->", re.S)
BULLET = re.compile(r"^(?P<indent>\s*)[*+-]\s+(?P<text>.*)$")
NUMBERED = re.compile(r"^(?P<indent>\s*)\d+[.)]\s+(?P<text>.*)$")
HEADING = re.compile(r"^#{1,6}\s+(?P<text>.*)$")
TABLE_DIVIDER = re.compile(r"^:?-{3,}:?$")
HARD_BREAK = re.compile(r"<br\s*/?>", re.I)

# Ends in a full stop, allowing closing marks after it: `word.)`, `_PHP_.`.
FULL_STOP = re.compile(r"\.[)\]\"'”’_*]*$")
NA = "N/A."
NA_LIKE = re.compile(r"^\s*(n\s*/?\s*a|none|nothing|-+)\s*\.?\s*$", re.I)
FIELD_LABEL_IN_TEXT = re.compile(
    r"\*\*(" + "|".join(re.escape(f) for f in KNOWN_FIELDS[2:]) + r"):?\*\*:?"
)

USER_STORY = re.compile(
    r"\*\*As an?\*\* [^\n]+\n\*\*I want(?: to)?\*\* [^\n]+\n\*\*So that\*\* [^\n]+"
)
# {gap} is what separates the parts: a new paragraph, or a space when a
# connector's markdown has run them together.
CRITERION_PARTS = (
    r"\*\*GIVEN\*\* [^\n]+?({gap}\*\*AND\*\* [^\n]+?)*"
    r"{gap}\*\*WHEN\*\* [^\n]+?"
    r"{gap}\*\*THEN\*\* [^\n]+?({gap}\*\*AND\*\* [^\n]+?)*"
)
CRITERION = re.compile(CRITERION_PARTS.replace("{gap}", r"\n\n"))
CRITERION_RUN_TOGETHER = re.compile(CRITERION_PARTS.replace("{gap}", " "))
KEYWORD_INSIDE_A_LINE = re.compile(r"[^\n]\*\*(GIVEN|WHEN|THEN|AND)\*\*")
NOTES_CELL = re.compile(r"\* \*\*NOTE:\*\*(\n {2,}\* [^\n]+)+")
NOTES_RUN_TOGETHER = re.compile(r"\*\*NOTE:\*\* [^\n]+")
CODE_CELL = re.compile(r"`[^`]+`")


# ---------------------------------------------------------------------------
# Reading a markdown draft
# ---------------------------------------------------------------------------


def inline(text):
    """Turn `<br>` into a hard break ("\\n") and tidy spaces around it."""
    text = HARD_BREAK.sub("\n", text)
    return "\n".join(part.strip() for part in text.split("\n")).strip()


def cell_text(text):
    """A table cell's text, keeping the indent that nests one bullet in another."""
    lines = []
    for part in HARD_BREAK.sub("\n", text.strip()).split("\n"):
        bullet = BULLET.match(part)
        if bullet:
            nested = len(bullet.group("indent")) >= 2
            lines.append(("  " if nested else "") + "* " + bullet.group("text").strip())
        else:
            lines.append(part.strip())
    return "\n".join(lines)


def split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [cell_text(cell) for cell in line.split("|")]


def parse_blocks(lines):
    """Parse markdown lines into blocks: paragraph, bullets, numbered, table, heading."""
    blocks = []
    paragraph = []
    last = None  # kind of the block the previous non-blank line belonged to
    broken = False  # whether the previous line ended in a hard break

    def ends_in_hard_break(line):
        """Two trailing spaces or a backslash end a line with a hard break."""
        return line.endswith("  ") or line.rstrip().endswith("\\")

    def flush():
        if paragraph:
            text = ""
            for part in paragraph:
                hard = ends_in_hard_break(part)
                text += part.strip().rstrip("\\").rstrip() + ("\n" if hard else " ")
            blocks.append({"kind": "paragraph", "text": inline(text)})
            paragraph.clear()

    for raw in lines:
        line = raw.rstrip("\n")
        after_break, broken = broken, ends_in_hard_break(line)
        if not line.strip():
            flush()
            if last == "paragraph":
                last = None
            continue

        heading = HEADING.match(line)
        if heading and not line.startswith(" "):
            flush()
            blocks.append({"kind": "heading", "text": inline(heading.group("text"))})
            last = "heading"
            continue

        if line.lstrip().startswith("|"):
            flush()
            cells = split_row(line)
            if all(TABLE_DIVIDER.match(c) for c in cells if c) and any(cells):
                last = "table"
                continue
            if last == "table" and blocks and blocks[-1]["kind"] == "table":
                blocks[-1]["rows"].append(cells)
            else:
                blocks.append({"kind": "table", "rows": [cells]})
            last = "table"
            continue

        item = BULLET.match(line)
        kind = "bullets"
        if not item:
            item = NUMBERED.match(line)
            kind = "numbered"
        if item:
            flush()
            text = inline(item.group("text").rstrip().rstrip("\\"))
            nested = len(item.group("indent").expandtabs(4)) >= 2
            if (
                nested
                and blocks
                and blocks[-1]["kind"] in ("bullets", "numbered")
                and blocks[-1]["items"]
            ):
                blocks[-1]["items"][-1]["children"].append({"text": text, "children": []})
            elif last == kind and blocks and blocks[-1]["kind"] == kind:
                blocks[-1]["items"].append({"text": text, "children": []})
            else:
                blocks.append({"kind": kind, "items": [{"text": text, "children": []}]})
            last = kind
            continue

        if (
            line.startswith(" ")
            and last in ("bullets", "numbered")
            and not paragraph
            and blocks
            and blocks[-1]["kind"] == last
        ):
            # An indented continuation of the last list item.
            target = blocks[-1]["items"][-1]
            if target["children"]:
                target = target["children"][-1]
            joiner = "\n" if after_break else " "
            target["text"] = inline(target["text"] + joiner + line.strip().rstrip("\\"))
            continue

        paragraph.append(line)
        last = "paragraph"

    flush()
    return blocks


def parse_fields(lines):
    """Collect `**Field:** value` sections. Returns ({name: [lines]}, [duplicates])."""
    fields = {}
    duplicates = []
    current = None
    for line in lines:
        match = FIELD_LINE.match(line)
        if match and match.group("name") in KNOWN_FIELDS:
            current = match.group("name")
            if current in fields:
                duplicates.append(current)
            fields[current] = [match.group("rest")] if match.group("rest").strip() else []
        elif current is not None:
            fields[current].append(line)
    return {name: parse_blocks(value) for name, value in fields.items()}, duplicates


def items_from_markdown(text):
    text = COMMENT.sub("", text)
    lines = text.splitlines()
    if any(line.startswith("## ") for line in lines):
        sections = []
        for line in lines:
            if line.startswith("## "):
                sections.append([line[3:].strip(), []])
            elif sections:
                sections[-1][1].append(line)
    else:
        sections = [["", lines]]

    items = []
    for title, section in sections:
        fields, duplicates = parse_fields(section)
        if fields:
            items.append({"title": title, "fields": fields, "duplicates": duplicates})
    return items


# ---------------------------------------------------------------------------
# Reading a work item read back from Jira (JSON)
# ---------------------------------------------------------------------------


def wrap(text, before, after=None):
    """Put marks around text, keeping leading and trailing spaces outside them."""
    after = before if after is None else after
    stripped = text.strip()
    if not stripped:
        return text
    start = text[: len(text) - len(text.lstrip())]
    end = text[len(text.rstrip()):]
    return f"{start}{before}{stripped}{after}{end}"


def adf_inline(nodes):
    out = []
    for node in nodes or []:
        kind = node.get("type")
        if kind == "text":
            text = node.get("text", "")
            marks = {m.get("type"): m for m in node.get("marks", []) or []}
            if "code" in marks:
                text = wrap(text, "`")
            if "em" in marks:
                text = wrap(text, "_")
            if "strong" in marks:
                text = wrap(text, "**")
            if "link" in marks:
                href = (marks["link"].get("attrs") or {}).get("href", "")
                text = wrap(text, "[", f"]({href})")
            out.append(text)
        elif kind == "hardBreak":
            out.append("\n")
        elif kind == "inlineCard":
            out.append((node.get("attrs") or {}).get("url", ""))
        elif kind in ("mention", "emoji", "date", "status"):
            attrs = node.get("attrs") or {}
            out.append(attrs.get("text") or attrs.get("shortName") or "")
        else:
            out.append(adf_inline(node.get("content")))
    return "\n".join(part.strip(" ") for part in "".join(out).split("\n")).strip()


def adf_list_items(node):
    items = []
    for item in node.get("content", []) or []:
        texts, children = [], []
        for child in item.get("content", []) or []:
            if child.get("type") in ("bulletList", "orderedList"):
                children.extend(adf_list_items(child))
            else:
                texts.append(adf_inline(child.get("content")))
        items.append({"text": "\n\n".join(texts), "children": children})
    return items


def list_lines(items, indent=""):
    """A list inside a table cell, one line per bullet, with nested ones indented."""
    lines = []
    for item in items:
        lines.append(f"{indent}* {item['text']}")
        lines.extend(list_lines(item["children"], indent + "  "))
    return lines


def adf_cell(cell):
    parts = []
    for child in cell.get("content", []) or []:
        if child.get("type") == "paragraph":
            parts.append(adf_inline(child.get("content")))
        elif child.get("type") in ("bulletList", "orderedList"):
            parts.append("\n".join(list_lines(adf_list_items(child))))
        else:
            parts.append(adf_inline(child.get("content")))
    return "\n\n".join(parts)


def adf_blocks(doc):
    blocks = []
    for node in doc.get("content", []) or []:
        kind = node.get("type")
        if kind == "paragraph":
            text = adf_inline(node.get("content"))
            if text:
                blocks.append({"kind": "paragraph", "text": text})
        elif kind == "bulletList":
            blocks.append({"kind": "bullets", "items": adf_list_items(node)})
        elif kind == "orderedList":
            blocks.append({"kind": "numbered", "items": adf_list_items(node)})
        elif kind == "table":
            rows = [[adf_cell(cell) for cell in row.get("content", []) or []]
                    for row in node.get("content", []) or []]
            attrs = node.get("attrs") or {}
            blocks.append({
                "kind": "table",
                "rows": rows,
                "number_column": bool(attrs.get("isNumberColumnEnabled")),
            })
        elif kind == "heading":
            blocks.append({"kind": "heading", "text": adf_inline(node.get("content"))})
        else:
            blocks.append({"kind": kind or "unknown", "text": adf_inline(node.get("content"))})
    return blocks


class HtmlToAdf(HTMLParser):
    """Turn the HTML a connector returns into ADF, so both are checked the same way."""

    MARKS = {"strong": "strong", "b": "strong", "em": "em", "i": "em", "code": "code"}
    BLOCKS = {
        "p": "paragraph", "ul": "bulletList", "ol": "orderedList", "li": "listItem",
        "table": "table", "tr": "tableRow", "th": "tableHeader", "td": "tableCell",
        "pre": "codeBlock", "blockquote": "blockquote", "hr": "rule",
        **{f"h{n}": "heading" for n in range(1, 7)},
    }
    HOLDS_TEXT = ("paragraph", "heading", "codeBlock")

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.doc = {"type": "doc", "content": []}
        self.open = [("", self.doc)]  # (tag, node), innermost last
        self.marks = []  # (tag, mark), innermost last
        self.card = False

    def add(self, node):
        """Add text or a line break, giving it a paragraph if it has none."""
        parent = self.open[-1][1]
        if parent["type"] not in self.HOLDS_TEXT:
            content = parent["content"]
            if not content or not content[-1].get("loose"):
                content.append({"type": "paragraph", "content": [], "loose": True})
            parent = content[-1]
        parent["content"].append(node)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "br":
            self.add({"type": "hardBreak"})
        elif tag == "a":
            self.card = "data-card-appearance" in attrs
            if self.card:
                self.add({"type": "inlineCard", "attrs": {"url": attrs.get("href") or ""}})
            self.marks.append((tag, {"type": "link", "attrs": {"href": attrs.get("href") or ""}}))
        elif tag in self.MARKS:
            self.marks.append((tag, {"type": self.MARKS[tag]}))
        elif tag in self.BLOCKS:
            node = {"type": self.BLOCKS[tag], "content": []}
            if tag == "table":
                node["attrs"] = {"isNumberColumnEnabled": attrs.get("data-number-column") == "true"}
            self.open[-1][1]["content"].append(node)
            if tag != "hr":
                self.open.append((tag, node))

    def handle_endtag(self, tag):
        if tag == "a":
            self.card = False
        for stack, first in ((self.marks, 0), (self.open, 1)):
            for n in range(len(stack) - 1, first - 1, -1):
                if stack[n][0] == tag:
                    del stack[n:]
                    return

    def handle_data(self, data):
        inside_text = self.open[-1][1]["type"] in self.HOLDS_TEXT
        if self.card or not (inside_text or data.strip()):
            return
        self.add({"type": "text", "text": re.sub(r"\s+", " ", data),
                  "marks": [mark for _, mark in self.marks]})


HTML_START = re.compile(r"\s*<(p|ul|ol|table|h[1-6]|pre|blockquote|hr)\b[^>]*>", re.I)


def html_blocks(text):
    parser = HtmlToAdf()
    parser.feed(text)
    parser.close()
    return adf_blocks(parser.doc)


def value_to_blocks(value):
    if value is None:
        return []
    if isinstance(value, dict) and "value" in value and "type" not in value:
        return value_to_blocks(value["value"])
    if isinstance(value, dict) and value.get("type") == "doc":
        return adf_blocks(value)
    if isinstance(value, str):
        if HTML_START.match(value):
            return html_blocks(value)
        blocks = parse_blocks(value.splitlines())
        for block in blocks:
            if block["kind"] == "table":
                # Markdown puts a cell on one line, whatever its layout in Jira.
                block["cells_run_together"] = True
        return blocks
    if isinstance(value, list):
        if not value:
            return []
        return [{"kind": "paragraph", "text": ", ".join(f"`{v}`" for v in value)}]
    if isinstance(value, dict) and "key" in value:
        return [{"kind": "paragraph", "text": value["key"]}]
    if isinstance(value, dict) and "id" in value:
        # A connector returns an empty field as its ID with no value.
        return []
    return [{"kind": "paragraph", "text": str(value)}]


def find_issues(data):
    if isinstance(data, list):
        return [i for d in data for i in find_issues(d)]
    if not isinstance(data, dict):
        return []
    if "fields" in data and isinstance(data["fields"], dict):
        return [data]
    for key in ("issues", "nodes", "data"):
        if key in data:
            return find_issues(data[key])
    return [{"fields": data}]


def items_from_json(data, field_ids):
    items = []
    for issue in find_issues(data):
        fields = {}
        for key, value in issue["fields"].items():
            if key == "customFields" and isinstance(value, dict):
                for name, entry in value.items():
                    if name in KNOWN_FIELDS:
                        fields[name] = value_to_blocks(entry)
                continue
            name = {
                "summary": "Summary",
                "description": "Description",
                "labels": "Label",
                "parent": "Parent",
            }.get(key) or field_ids.get(key) or (key if key in KNOWN_FIELDS else None)
            if name:
                fields[name] = value_to_blocks(value)
        title = issue.get("key", "")
        items.append({"title": title, "fields": fields, "duplicates": []})
    return items


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------


def text_of(blocks):
    parts = []
    for block in blocks:
        if "text" in block:
            parts.append(block["text"])
        for item in block.get("items", []):
            parts.append(item["text"])
        for row in block.get("rows", []):
            parts.extend(row)
    return "\n".join(p for p in parts if p)


def has_content(blocks):
    return bool(text_of(blocks).strip())


def ends_in_full_stop(text):
    return bool(FULL_STOP.search(text.strip()))


def count_sentences(text):
    text = re.sub(r"`[^`]*`", "x", text)
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\b(e\.g|i\.e|etc|vs|incl|approx)\.", r"\1", text, flags=re.I)
    text = " ".join(text.split())
    if not text:
        return 0
    parts = re.split(r"(?<=[.!?])[\"')\]”’_*]*\s+(?=[\"'(“‘_*\[]*[A-Z0-9])", text)
    return len([p for p in parts if p.strip()])


def kinds(blocks):
    return [b["kind"] for b in blocks]


def describe(kind):
    return {
        "paragraph": "a paragraph",
        "bullets": "a bullet list",
        "numbered": "a numbered list",
        "table": "a table",
        "heading": "a heading",
    }.get(kind, f"a {kind} block")


class Checker:
    def __init__(self, rules):
        self.rules = rules
        self.type = rules["type"]
        self.a_type = rules.get("article", "a") + " " + self.type
        self.problems = []
        self.unsure = []

    def add(self, field, message):
        self.problems.append({"field": field, "message": message})

    def cant_tell(self, field, message):
        self.unsure.append({"field": field, "message": message})

    # -- shapes -------------------------------------------------------------

    def na_check(self, field, text, allow_na, where=""):
        """Returns True when the text is an empty-field marker (handled)."""
        if text.strip() == NA:
            if not allow_na:
                self.add(field, f"{where}can't be `N/A.`: this field always needs content.")
            return True
        if NA_LIKE.match(text):
            self.add(field, f"{where}write an empty field as `N/A.`, not `{text.strip()}`.")
            return True
        return False

    def one_block(self, field, blocks, kind, hint=""):
        found = kinds(blocks)
        if found == [kind]:
            return blocks[0]
        others = [k for k in found if k != kind]
        if kind in found and not others:
            self.add(field, f"must be one {describe(kind)[2:]}, not {found.count(kind)}.")
        elif others:
            self.add(field, f"must be {describe(kind)}, not {describe(others[0])}.{hint}")
        return None

    def shape_paragraph(self, field, blocks, rule, sentences=None):
        block = self.one_block(field, blocks, "paragraph")
        if not block:
            return
        text = block["text"]
        if self.na_check(field, text, rule.get("allow_na", False)):
            return
        if not ends_in_full_stop(text):
            self.add(field, "must end in a full stop.")
        if sentences is not None:
            count = count_sentences(text)
            if count != sentences:
                self.add(field, f"must be one sentence, not {count}.")

    def list_items(self, field, blocks, kind, rule, hint=""):
        block = self.one_block(field, blocks, kind, hint)
        if not block:
            return None
        items = block["items"]
        if len(items) == 1 and self.na_check(field, items[0]["text"], rule.get("allow_na", False)):
            return []
        checked = []
        for n, item in enumerate(items, 1):
            text = item["text"].strip()
            label = f"{'bullet' if kind == 'bullets' else 'step'} {n}"
            if not text:
                self.add(field, f"{label} is empty.")
                continue
            if self.na_check(field, text, False, f"{label} "):
                continue
            if item["children"] and text.endswith(":"):
                pass
            elif not ends_in_full_stop(text):
                self.add(field, f"{label} must end in a full stop.")
            checked.append((label, text))
        return checked

    def shape_bullets(self, field, blocks, rule):
        na = " Write `* N/A.` when there is nothing to add." if rule.get("allow_na") else ""
        self.list_items(field, blocks, "bullets", rule, na)

    def shape_numbered(self, field, blocks, rule):
        self.list_items(field, blocks, "numbered", rule)

    def shape_lead_in_bullets(self, field, blocks, rule):
        if kinds(blocks) != ["paragraph", "bullets"]:
            self.add(field, "must be a lead-in sentence ending in a colon, then a bullet list.")
            return
        lead_in = blocks[0]["text"]
        if not lead_in.endswith(":"):
            self.add(field, "the lead-in sentence must end in a colon.")
        pattern = rule.get("lead_in_pattern")
        if pattern and not re.search(pattern, lead_in):
            self.add(field, rule.get("lead_in_message", "the lead-in sentence is not in the expected form."))
        self.list_items(field, blocks[1:], "bullets", rule)

    def shape_user_stories(self, field, blocks, rule):
        for label, text in self.list_items(field, blocks, "bullets", rule) or []:
            if not USER_STORY.fullmatch(text):
                self.add(
                    field,
                    f"{label} must read **As a** …, **I want to** …, **So that** …, "
                    "with the keywords in bold and each part on its own line.",
                )

    def table(self, field, blocks, columns):
        block = self.one_block(field, blocks, "table")
        if not block:
            return None
        rows = block["rows"]
        header = [re.sub(r"^\*\*(.*)\*\*$", r"\1", c.strip()) for c in rows[0]]
        if header != columns:
            self.add(field, "the header row must be " + " | ".join(columns) + ", not " + " | ".join(header) + ".")
        if len(rows) < 2:
            self.add(field, "the table has no rows under its header.")
        for n, row in enumerate(rows[1:], 1):
            if len(row) != len(columns):
                self.add(field, f"row {n} has {len(row)} cells, not {len(columns)}.")
        return block

    def shape_acceptance_criteria(self, field, blocks, rule):
        block = self.table(field, blocks, ["Acceptance Criteria", "Notes / Mockups"])
        if not block:
            return
        if any(not re.fullmatch(r"\*\*.*\*\*", c.strip()) for c in block["rows"][0]):
            self.add(field, "the header cells must be in bold.")
        if block.get("number_column") is False:
            self.add(field, "turn on Jira's number column (`isNumberColumnEnabled`).")
        run_together = block.get("cells_run_together", False)
        for n, row in enumerate(block["rows"][1:], 1):
            if len(row) != 2:
                continue
            criterion, notes = row[0].strip(), row[1].strip()
            self.criterion_cell(field, n, criterion, run_together)
            self.notes_cell(field, n, notes, run_together)
        if run_together:
            self.cant_tell(
                field,
                "markdown hides the paragraphs and bullets inside a table's cells. "
                "Read the work item back as HTML or ADF to check them.",
            )

    def criterion_cell(self, field, n, criterion, run_together):
        pattern = CRITERION_RUN_TOGETHER if run_together else CRITERION
        if not pattern.fullmatch(criterion) or (
            not run_together and KEYWORD_INSIDE_A_LINE.search(criterion)
        ):
            self.add(
                field,
                f"row {n}: the criterion must have **GIVEN**, **WHEN** and **THEN** (and any "
                "**AND**) in bold, each starting its own paragraph.",
            )
        if not ends_in_full_stop(criterion):
            self.add(field, f"row {n}: the criterion must end in a full stop.")

    def notes_cell(self, field, n, notes, run_together):
        if notes == (NA if run_together else f"* {NA}"):
            return
        pattern = NOTES_RUN_TOGETHER if run_together else NOTES_CELL
        if not pattern.fullmatch(notes):
            self.add(
                field,
                f"row {n}: the notes cell must be a bullet **NOTE:** with each note as a bullet "
                "nested under it, or a single bullet `N/A.`.",
            )
            return
        for note in [notes] if run_together else notes.split("\n")[1:]:
            if not ends_in_full_stop(note):
                self.add(field, f"row {n}: every note must end in a full stop.")
                break

    def shape_updates_table(self, field, blocks, rule):
        block = self.table(field, blocks, ["Package", "From", "To"])
        if not block:
            return
        for n, row in enumerate(block["rows"][1:], 1):
            for cell in row:
                if not CODE_CELL.fullmatch(cell.strip()):
                    self.add(field, f"row {n}: `{cell.strip()}` must be in code marks.")
                elif cell.strip().startswith("`v") and re.match(r"`v\d", cell.strip()):
                    self.add(field, f"row {n}: write versions without a leading `v`.")

    SHAPES = {
        "paragraph": "shape_paragraph",
        "bullets": "shape_bullets",
        "numbered": "shape_numbered",
        "lead_in_bullets": "shape_lead_in_bullets",
        "user_stories": "shape_user_stories",
        "acceptance_criteria": "shape_acceptance_criteria",
        "updates_table": "shape_updates_table",
    }

    # -- whole item ---------------------------------------------------------

    def check_summary(self, blocks):
        if kinds(blocks) != ["paragraph"] or "\n" in blocks[0]["text"]:
            self.add("Summary", "must be a single line.")
            return
        summary = blocks[0]["text"].strip()
        if summary.endswith("."):
            self.add("Summary", "must not end in a full stop.")
        if "`" in summary or "**" in summary or re.search(r"(^|\s)_[^_\s][^_]*_(?=\W|$)", summary):
            self.add("Summary", "must have no italics, bold or code marks.")
        rule = self.rules.get("summary", {})
        pattern = rule.get("pattern")
        if pattern and not re.fullmatch(pattern, summary):
            self.add("Summary", rule.get("message", "is not in the expected form."))
        for word in rule.get("must_not_start_with", []):
            if re.match(rf"{re.escape(word)}\b", summary, re.I):
                self.add("Summary", f"must not start with \"{word}\": state the symptom, not the fix.")
        starts = rule.get("must_start_with")
        if starts and not any(re.match(rf"{re.escape(w)}\b", summary) for w in starts):
            self.add("Summary", "must start with " + " or ".join(f"\"{w}\"" for w in starts) + ".")

    def check_description(self, blocks):
        if kinds(blocks) != ["paragraph"]:
            other = next((k for k in kinds(blocks) if k != "paragraph"), None)
            if other:
                self.add(
                    "Description",
                    f"must be one paragraph, with no {describe(other)[2:]}s: "
                    "each section has its own field.",
                )
            else:
                self.add("Description", "must be one paragraph.")
            return
        text = blocks[0]["text"]
        if FIELD_LABEL_IN_TEXT.search(text):
            self.add("Description", "must not hold other fields: each section has its own field.")
        if not ends_in_full_stop(text):
            self.add("Description", "must end in a full stop.")
        limit = self.rules.get("description", {}).get("max_sentences", 1)
        count = count_sentences(text)
        if count > limit:
            want = "one sentence" if limit == 1 else f"at most {limit} sentences"
            self.add("Description", f"must be {want}, not {count}.")
        rule = self.rules.get("description", {})
        pattern = rule.get("pattern")
        if pattern and not re.search(pattern, text):
            self.add("Description", rule.get("message", "is not in the expected form."))

    def check_updates_count(self, fields):
        description = text_of(fields.get("Description", []))
        match = re.search(r"with (\d+) (update|updates)\.", description)
        if not match:
            return
        number, word = int(match.group(1)), match.group(2)
        if (number == 1) != (word == "update"):
            self.add("Description", f"write \"{number} {'update' if number == 1 else 'updates'}\".")
        tables = [b for b in fields.get("Updates", []) if b["kind"] == "table"]
        if tables:
            rows = len(tables[0]["rows"]) - 1
            if rows != number:
                self.add("Updates", f"has {rows} row{'' if rows == 1 else 's'}, "
                                    f"but the description says {number} update{'' if number == 1 else 's'}.")

    def check_labels(self, fields):
        text = text_of(fields.get("Label", []))
        for label in re.split(r"[,\s]+", text.replace("`", "")):
            if label and not label.startswith("dependabot_"):
                self.add("Label", f"`{label}` must start with `dependabot_`.")

    EXTRAS = {
        "updates_count": "check_updates_count",
        "dependabot_labels": "check_labels",
    }

    def check(self, item):
        fields = item["fields"]
        for name in item.get("duplicates", []):
            self.add(name, "appears more than once.")

        allowed = ["Summary", "Description"] + list(self.rules["fields"]) + self.rules.get("optional", [])
        required = ["Summary", "Description"] + list(self.rules["fields"]) + self.rules.get("required", [])
        present = {name for name, blocks in fields.items() if has_content(blocks)}

        for name in required:
            if name not in present:
                self.add(name, "is missing or empty.")
        for name in KNOWN_FIELDS:
            if name in present and name not in allowed:
                self.add(name, f"must be left empty: {self.a_type} has no {name}.")

        if "Summary" in present:
            self.check_summary(fields["Summary"])
        if "Description" in present:
            self.check_description(fields["Description"])
        for name, rule in self.rules["fields"].items():
            if name not in present:
                continue
            shape = rule["shape"]
            if shape == "sentence":
                self.shape_paragraph(name, fields[name], rule, sentences=1)
            else:
                getattr(self, self.SHAPES[shape])(name, fields[name], rule)
        for extra in self.rules.get("extra_checks", []):
            getattr(self, self.EXTRAS[extra])(fields)
        if self.rules.get("no_code_marks"):
            for name in sorted(present, key=KNOWN_FIELDS.index):
                if "`" in text_of(fields[name]):
                    self.add(name, f"must have no code marks: nothing technical goes in {self.a_type}.")
        return self.problems


def check_items(items, rules):
    results = []
    for item in items:
        checker = Checker(rules)
        problems = checker.check(item)
        results.append({"title": item["title"],
                        "summary": text_of(item["fields"].get("Summary", [])),
                        "problems": problems, "unsure": checker.unsure})
    return results


# ---------------------------------------------------------------------------
# Command line
# ---------------------------------------------------------------------------


def load(path, field_ids):
    text = sys.stdin.read() if path == "-" else Path(path).read_text(encoding="utf-8")
    if text.lstrip().startswith(("{", "[")):
        return items_from_json(json.loads(text), field_ids)
    return items_from_markdown(text)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("draft", help="markdown draft or Jira JSON; - for stdin")
    parser.add_argument("--rules", default=str(Path(__file__).with_name("rules.json")),
                        help="rules for the work item type (default: rules.json next to this script)")
    parser.add_argument("--field", action="append", default=[], metavar="ID=NAME",
                        help="map a Jira field ID to a field name, e.g. customfield_10190=Replication Steps")
    parser.add_argument("--json", action="store_true", help="print the results as JSON")
    args = parser.parse_args(argv)

    try:
        rules = json.loads(Path(args.rules).read_text(encoding="utf-8"))
        field_ids = {**SITE_FIELD_IDS, **rules.get("field_ids", {})}
        for pair in args.field:
            key, _, name = pair.partition("=")
            field_ids[key.strip()] = name.strip()
        items = load(args.draft, field_ids)
    except (OSError, ValueError) as error:
        print(f"Can't read the input: {error}", file=sys.stderr)
        return 2
    if not items:
        print("No work item found: expected **Summary:** and **Description:** lines, or Jira JSON.",
              file=sys.stderr)
        return 2

    results = check_items(items, rules)
    failed = [r for r in results if r["problems"]]

    if args.json:
        print(json.dumps({"type": rules["type"], "items": results}, indent=2, ensure_ascii=False))
    else:
        for result in results:
            name = " · ".join(p for p in (result["title"], result["summary"]) if p) or "Work item"
            if result["problems"]:
                print(f"✗ {name}")
                for problem in result["problems"]:
                    print(f"  - {problem['field']}: {problem['message']}")
            else:
                print(f"{'?' if result['unsure'] else '✓'} {name}")
            for unsure in result["unsure"]:
                print(f"  ? {unsure['field']}: can't tell, as {unsure['message']}")
        print(f"\n{len(results)} {rules['type']} work item(s) checked, {len(failed)} with problems.")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
