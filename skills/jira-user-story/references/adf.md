# ADF for User Story Fields

Each field is a complete ADF document of its own:

```json
{ "type": "doc", "version": 1, "content": [ /* block nodes */ ] }
```

The description is one sentence and can be sent as markdown, or as ADF with a single paragraph.

## Why (paragraph)

```json
{ "type": "doc", "version": 1, "content": [
  { "type": "paragraph", "content": [
    { "type": "text", "text": "The list shows the order of the day but not its shape. A timeline accurate to the minute shows which items are long, which are tight together and where there's free time." }
  ] }
] }
```

## User Stories (bullet list, one paragraph per story)

Each story is **one paragraph** with a `hardBreak` between its three parts. Add a `listItem` per story.

```json
{ "type": "doc", "version": 1, "content": [
  { "type": "bulletList", "content": [
    { "type": "listItem", "content": [ { "type": "paragraph", "content": [
      { "type": "text", "text": "As a", "marks": [ { "type": "strong" } ] },
      { "type": "text", "text": " user managing my categories," },
      { "type": "hardBreak" },
      { "type": "text", "text": "I want to", "marks": [ { "type": "strong" } ] },
      { "type": "text", "text": " describe what each one is for," },
      { "type": "hardBreak" },
      { "type": "text", "text": "So that", "marks": [ { "type": "strong" } ] },
      { "type": "text", "text": " I can see what belongs in it, and my calendar items are matched to the right one." }
    ] } ] }
  ] }
] }
```

## Acceptance Criteria (table)

- `isNumberColumnEnabled: true`, and no number column of your own.
- Two columns. The header row uses `tableHeader` cells with **bold** text.
- Each criterion has **one paragraph per keyword**: **GIVEN**, **WHEN**, **THEN** and any **AND**. No `hardBreak`.
- Each notes cell is a **bullet list**: a **NOTE:** bullet holding a nested list of the notes, or a single `N/A.` bullet.

```json
{ "type": "doc", "version": 1, "content": [
  { "type": "table", "attrs": { "isNumberColumnEnabled": true, "layout": "default" }, "content": [
    { "type": "tableRow", "content": [
      { "type": "tableHeader", "attrs": {}, "content": [ { "type": "paragraph", "content": [ { "type": "text", "text": "Acceptance Criteria", "marks": [ { "type": "strong" } ] } ] } ] },
      { "type": "tableHeader", "attrs": {}, "content": [ { "type": "paragraph", "content": [ { "type": "text", "text": "Notes / Mockups", "marks": [ { "type": "strong" } ] } ] } ] }
    ] },
    { "type": "tableRow", "content": [
      { "type": "tableCell", "attrs": {}, "content": [ { "type": "paragraph", "content": [
        { "type": "text", "text": "GIVEN", "marks": [ { "type": "strong" } ] },
        { "type": "text", "text": " the description is already 255 characters" }
      ] }, { "type": "paragraph", "content": [
        { "type": "text", "text": "WHEN", "marks": [ { "type": "strong" } ] },
        { "type": "text", "text": " I try to type or paste more" }
      ] }, { "type": "paragraph", "content": [
        { "type": "text", "text": "THEN", "marks": [ { "type": "strong" } ] },
        { "type": "text", "text": " nothing more is added" }
      ] }, { "type": "paragraph", "content": [
        { "type": "text", "text": "AND", "marks": [ { "type": "strong" } ] },
        { "type": "text", "text": " I'm told the description cannot be longer than 255 characters." }
      ] } ] },
      { "type": "tableCell", "attrs": {}, "content": [ { "type": "bulletList", "content": [
        { "type": "listItem", "content": [
          { "type": "paragraph", "content": [ { "type": "text", "text": "NOTE:", "marks": [ { "type": "strong" } ] } ] },
          { "type": "bulletList", "content": [
            { "type": "listItem", "content": [ { "type": "paragraph", "content": [
              { "type": "text", "text": "The message goes away once I delete a character." }
            ] } ] }
          ] }
        ] }
      ] } ] }
    ] },
    { "type": "tableRow", "content": [
      { "type": "tableCell", "attrs": {}, "content": [ { "type": "paragraph", "content": [
        { "type": "text", "text": "GIVEN", "marks": [ { "type": "strong" } ] },
        { "type": "text", "text": " a category has a description" }
      ] }, { "type": "paragraph", "content": [
        { "type": "text", "text": "WHEN", "marks": [ { "type": "strong" } ] },
        { "type": "text", "text": " I clear it and save" }
      ] }, { "type": "paragraph", "content": [
        { "type": "text", "text": "THEN", "marks": [ { "type": "strong" } ] },
        { "type": "text", "text": " the category no longer has a description." }
      ] } ] },
      { "type": "tableCell", "attrs": {}, "content": [ { "type": "bulletList", "content": [
        { "type": "listItem", "content": [ { "type": "paragraph", "content": [
          { "type": "text", "text": "N/A." }
        ] } ] }
      ] } ] }
    ] }
  ] }
] }
```

## Blockers, Notes (bullet list)

```json
{ "type": "doc", "version": 1, "content": [
  { "type": "bulletList", "content": [
    { "type": "listItem", "content": [ { "type": "paragraph", "content": [
      { "type": "text", "text": "CC-119", "marks": [ { "type": "link", "attrs": { "href": "https://rheanne-mcintosh.atlassian.net/browse/CC-119" } } ] },
      { "type": "text", "text": " needs to be merged first, because it records the changes this history shows." }
    ] } ] }
  ] }
] }
```

When there is nothing to say, a single item: `{ "type": "text", "text": "N/A." }`.

## Marks

- Italics for application and product names: `{ "type": "em" }`, splitting the text so only the name carries the mark.
- Bold for the story and criteria keywords: `{ "type": "strong" }`.
- No code marks anywhere in a User Story.

## Full create payload (REST API)

When creating with `POST /rest/api/3/issue`, all fields can go in one request. With an MCP connector, create the work item first and then set the custom fields in an edit.

```json
{
  "fields": {
    "project": { "key": "CC" },
    "issuetype": { "name": "User Story" },
    "parent": { "key": "CC-105" },
    "summary": "Add a Description to a Category",
    "description": { "type": "doc", "version": 1, "content": [
      { "type": "paragraph", "content": [
        { "type": "text", "text": "The user can give each of their categories a short description of what it is for, so they can see it at a glance and " },
        { "type": "text", "text": "Calendar Cockpit", "marks": [ { "type": "em" } ] },
        { "type": "text", "text": " knows more about it than just its name." }
      ] }
    ] },
    "customfield_10111": { "type": "doc", "version": 1, "content": [ "…Why…" ] },
    "customfield_10120": { "type": "doc", "version": 1, "content": [ "…User Stories…" ] },
    "customfield_10121": { "type": "doc", "version": 1, "content": [ "…Acceptance Criteria table…" ] },
    "customfield_10123": { "type": "doc", "version": 1, "content": [ "…Blockers…" ] },
    "customfield_10124": { "type": "doc", "version": 1, "content": [ "…Notes…" ] }
  }
}
```
