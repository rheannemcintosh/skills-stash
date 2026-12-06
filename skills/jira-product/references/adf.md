# ADF for Product Fields

Each field is a complete ADF document of its own:

```json
{ "type": "doc", "version": 1, "content": [ /* block nodes */ ] }
```

The description is one sentence and can be sent as markdown, or as ADF with a single paragraph.

## Desired Outcome (lead-in paragraph, then a bullet list)

```json
{ "type": "doc", "version": 1, "content": [
  { "type": "paragraph", "content": [
    { "type": "text", "text": "A pull request containing one markdown file covering:" }
  ] },
  { "type": "bulletList", "content": [
    { "type": "listItem", "content": [ { "type": "paragraph", "content": [
      { "type": "text", "text": "The starter categories, each with its name and colour." }
    ] } ] },
    { "type": "listItem", "content": [ { "type": "paragraph", "content": [
      { "type": "text", "text": "The sub-categories in each starter category, each with its emoji, name and default time type." }
    ] } ] }
  ] }
] }
```

## Blockers, Notes (bullet list)

```json
{ "type": "doc", "version": 1, "content": [
  { "type": "bulletList", "content": [
    { "type": "listItem", "content": [ { "type": "paragraph", "content": [
      { "type": "text", "text": "Waits for " },
      { "type": "text", "text": "CC-10", "marks": [ { "type": "link", "attrs": { "href": "https://rheanne-mcintosh.atlassian.net/browse/CC-10" } } ] },
      { "type": "text", "text": ", since the strategy builds on the vision." }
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
- Split the text so only the name carries the mark.

## Full create payload (REST API)

When creating with `POST /rest/api/3/issue`, all fields can go in one request. With an MCP connector, create the work item first and then set the custom fields in an edit.

```json
{
  "fields": {
    "project": { "key": "CC" },
    "issuetype": { "name": "Product" },
    "parent": { "key": "CC-9" },
    "summary": "Define the Product Vision",
    "description": { "type": "doc", "version": 1, "content": [
      { "type": "paragraph", "content": [
        { "type": "text", "text": "Produce the Product Vision for " },
        { "type": "text", "text": "Calendar Cockpit", "marks": [ { "type": "em" } ] },
        { "type": "text", "text": " — a concise vision statement that sets the top-level direction for the product and anchors the strategy, personas, and features that follow." }
      ] }
    ] },
    "customfield_10122": { "type": "doc", "version": 1, "content": [ "…Desired Outcome…" ] },
    "customfield_10123": { "type": "doc", "version": 1, "content": [ "…Blockers…" ] },
    "customfield_10124": { "type": "doc", "version": 1, "content": [ "…Notes…" ] }
  }
}
```
