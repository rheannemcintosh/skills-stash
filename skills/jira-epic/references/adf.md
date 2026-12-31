# ADF for Epic Fields

Each field is a complete ADF document of its own:

```json
{ "type": "doc", "version": 1, "content": [ /* block nodes */ ] }
```

The description is short and can be sent as markdown, or as ADF with a single paragraph.

## Goal, Value (paragraph)

Goal is one sentence, Value one paragraph. Both are a single `paragraph` node.

```json
{ "type": "doc", "version": 1, "content": [
  { "type": "paragraph", "content": [
    { "type": "text", "text": "Calendar Cockpit", "marks": [ { "type": "em" } ] },
    { "type": "text", "text": " runs on " },
    { "type": "text", "text": "PHP", "marks": [ { "type": "em" } ] },
    { "type": "text", "text": " 8.4.28 or later everywhere: the live server, the automated tests and local development on every Mac." }
  ] }
] }
```

## Scope, Out of Scope, Exit Criteria, Blockers, Notes (bullet list)

```json
{ "type": "doc", "version": 1, "content": [
  { "type": "bulletList", "content": [
    { "type": "listItem", "content": [ { "type": "paragraph", "content": [
      { "type": "text", "text": "Creating the " },
      { "type": "text", "text": "CC", "marks": [ { "type": "code" } ] },
      { "type": "text", "text": " " },
      { "type": "text", "text": "Jira", "marks": [ { "type": "em" } ] },
      { "type": "text", "text": " space." }
    ] } ] },
    { "type": "listItem", "content": [ { "type": "paragraph", "content": [
      { "type": "text", "text": "Switching the space from team-managed to company-managed." }
    ] } ] }
  ] }
] }
```

## Nested list (grouped Notes)

A `bulletList` can sit inside a `listItem`, after its paragraph, as in the CVE list on CC-90.

```json
{ "type": "doc", "version": 1, "content": [
  { "type": "bulletList", "content": [
    { "type": "listItem", "content": [
      { "type": "paragraph", "content": [
        { "type": "text", "text": "The 14 CVEs fixed in " },
        { "type": "text", "text": "PHP", "marks": [ { "type": "em" } ] },
        { "type": "text", "text": " 8.4.28, from the " },
        { "type": "text", "text": "PHP 8 ChangeLog", "marks": [ { "type": "link", "attrs": { "href": "https://www.php.net/ChangeLog-8.php" } } ] },
        { "type": "text", "text": ":" }
      ] },
      { "type": "bulletList", "content": [
        { "type": "listItem", "content": [ { "type": "paragraph", "content": [ { "type": "text", "text": "CGI: CVE-2026-129538" } ] } ] },
        { "type": "listItem", "content": [ { "type": "paragraph", "content": [ { "type": "text", "text": "Date: CVE-2026-129496" } ] } ] }
      ] }
    ] }
  ] }
] }
```

## Empty field (Blockers or Notes with nothing to say)

```json
{ "type": "doc", "version": 1, "content": [
  { "type": "bulletList", "content": [
    { "type": "listItem", "content": [ { "type": "paragraph", "content": [ { "type": "text", "text": "N/A." } ] } ] }
  ] }
] }
```

## Link to another work item

```json
{ "type": "text", "text": "CC-64", "marks": [ { "type": "link", "attrs": { "href": "https://rheanne-mcintosh.atlassian.net/browse/CC-64" } } ] }
```

## Blocker with its reason

```json
{ "type": "doc", "version": 1, "content": [
  { "type": "bulletList", "content": [
    { "type": "listItem", "content": [ { "type": "paragraph", "content": [
      { "type": "text", "text": "CC-15", "marks": [ { "type": "link", "attrs": { "href": "https://rheanne-mcintosh.atlassian.net/browse/CC-15" } } ] },
      { "type": "text", "text": " needs to be done first, because it adds the category colours the blocks use." }
    ] } ] }
  ] }
] }
```

The matching _Jira_ link is a separate request, sent once the Epic exists: `POST /rest/api/3/issueLink`. The inward issue blocks the outward one, so here CC-67 is the new Epic and shows "is blocked by CC-15".

```json
{
  "type": { "name": "Blocks" },
  "inwardIssue": { "key": "CC-15" },
  "outwardIssue": { "key": "CC-67" }
}
```

## Marks

- Italics for application and product names: `{ "type": "em" }`
- Code for repository names, space keys, commands and values: `{ "type": "code" }`
- Split the text so only the name carries the mark.

## Full create payload (REST API)

When creating with `POST /rest/api/3/issue`, all fields can go in one request. With an MCP connector, create the work item first and then set the custom fields in an edit. Leave out `customfield_10015` and `duedate` unless the user gave dates. `customfield_10017` is the Epic's colour, sent as plain text.

```json
{
  "fields": {
    "project": { "key": "CC" },
    "issuetype": { "name": "Epic" },
    "summary": "Categorise Calendar Items",
    "description": { "type": "doc", "version": 1, "content": [
      { "type": "paragraph", "content": [
        { "type": "text", "text": "Let people sort their calendar items in " },
        { "type": "text", "text": "Calendar Cockpit", "marks": [ { "type": "em" } ] },
        { "type": "text", "text": " into categories, each with a name and a colour, and split each category into sub-categories, each with an emoji and a name." }
      ] }
    ] },
    "customfield_10015": "2026-10-24",
    "duedate": "2026-10-27",
    "customfield_10017": "dark_teal",
    "customfield_10114": { "type": "doc", "version": 1, "content": [ "…Goal…" ] },
    "customfield_10115": { "type": "doc", "version": 1, "content": [ "…Value…" ] },
    "customfield_10116": { "type": "doc", "version": 1, "content": [ "…Scope…" ] },
    "customfield_10117": { "type": "doc", "version": 1, "content": [ "…Out of Scope…" ] },
    "customfield_10118": { "type": "doc", "version": 1, "content": [ "…Exit Criteria…" ] },
    "customfield_10123": { "type": "doc", "version": 1, "content": [ "…Blockers…" ] },
    "customfield_10124": { "type": "doc", "version": 1, "content": [ "…Notes…" ] }
  }
}
```
