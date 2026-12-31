# ADF for Sub-task Fields

Each field is a complete ADF document of its own:

```json
{ "type": "doc", "version": 1, "content": [ /* block nodes */ ] }
```

The description is one sentence and can be sent as markdown, or as ADF with a single paragraph.

## Blockers, Notes (bullet list)

```json
{ "type": "doc", "version": 1, "content": [
  { "type": "bulletList", "content": [
    { "type": "listItem", "content": [ { "type": "paragraph", "content": [
      { "type": "text", "text": "AA-8", "marks": [ { "type": "link", "attrs": { "href": "https://rheanne-mcintosh.atlassian.net/browse/AA-8" } } ] },
      { "type": "text", "text": " needs to be done first, because the space has to exist before its work types can be set." }
    ] } ] }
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

## Marks

- Italics for application and product names: `{ "type": "em" }`
- Code for space keys, scheme names, commands and values: `{ "type": "code" }`
- Split the text so only the name carries the mark.

## Full create payload (REST API)

When creating with `POST /rest/api/3/issue`, all fields can go in one request. With an MCP connector, create the work item first and then set the custom fields in an edit. The parent is required.

```json
{
  "fields": {
    "project": { "key": "AA" },
    "issuetype": { "name": "Sub-task" },
    "parent": { "key": "AA-7" },
    "summary": "Set the Field Scheme",
    "description": { "type": "doc", "version": 1, "content": [
      { "type": "paragraph", "content": [
        { "type": "text", "text": "Point the " },
        { "type": "text", "text": "AA", "marks": [ { "type": "code" } ] },
        { "type": "text", "text": " space at the same field configuration scheme as " },
        { "type": "text", "text": "Calendar Cockpit", "marks": [ { "type": "em" } ] },
        { "type": "text", "text": ", so its fields behave the same way." }
      ] }
    ] },
    "customfield_10123": { "type": "doc", "version": 1, "content": [ "…Blockers…" ] },
    "customfield_10124": { "type": "doc", "version": 1, "content": [ "…Notes…" ] }
  }
}
```
