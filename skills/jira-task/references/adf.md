# ADF for Task Fields

Each field is a complete ADF document of its own:

```json
{ "type": "doc", "version": 1, "content": [ /* block nodes */ ] }
```

The description is one sentence and can be sent as markdown, or as ADF with a single paragraph.

## Why (paragraph)

```json
{ "type": "doc", "version": 1, "content": [
  { "type": "paragraph", "content": [
    { "type": "text", "text": "A repository of its own gives " },
    { "type": "text", "text": "Skills Stash", "marks": [ { "type": "em" } ] },
    { "type": "text", "text": " one place where every skill is kept, versioned and reviewed, instead of being scattered across folders." }
  ] }
] }
```

## Definition of Done, Technical Decisions, Blockers, Notes (bullet list)

```json
{ "type": "doc", "version": 1, "content": [
  { "type": "bulletList", "content": [
    { "type": "listItem", "content": [ { "type": "paragraph", "content": [
      { "type": "text", "text": "The " },
      { "type": "text", "text": "skills-stash", "marks": [ { "type": "code" } ] },
      { "type": "text", "text": " repository exists on " },
      { "type": "text", "text": "GitHub", "marks": [ { "type": "em" } ] },
      { "type": "text", "text": " under the " },
      { "type": "text", "text": "rheannemcintosh", "marks": [ { "type": "code" } ] },
      { "type": "text", "text": " account." }
    ] } ] },
    { "type": "listItem", "content": [ { "type": "paragraph", "content": [
      { "type": "text", "text": "The repository is cloned locally, on " },
      { "type": "text", "text": "main", "marks": [ { "type": "code" } ] },
      { "type": "text", "text": ", with nothing uncommitted." }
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

## Link to another work item

```json
{ "type": "text", "text": "CC-117", "marks": [ { "type": "link", "attrs": { "href": "https://rheanne-mcintosh.atlassian.net/browse/CC-117" } } ] }
```

## Marks

- Italics for application and product names: `{ "type": "em" }`
- Code for repository names, keys, commands, file names and values: `{ "type": "code" }`
- Split the text so only the name carries the mark.

## Full create payload (REST API)

When creating with `POST /rest/api/3/issue`, all fields can go in one request. With an MCP connector, create the work item first and then set the custom fields in an edit.

```json
{
  "fields": {
    "project": { "key": "SS" },
    "issuetype": { "name": "Task" },
    "parent": { "key": "SS-1" },
    "summary": "Create the GitHub Repository",
    "description": { "type": "doc", "version": 1, "content": [
      { "type": "paragraph", "content": [
        { "type": "text", "text": "Create the " },
        { "type": "text", "text": "GitHub", "marks": [ { "type": "em" } ] },
        { "type": "text", "text": " repository for " },
        { "type": "text", "text": "Skills Stash", "marks": [ { "type": "em" } ] },
        { "type": "text", "text": ", and clone it locally." }
      ] }
    ] },
    "customfield_10111": { "type": "doc", "version": 1, "content": [ "…Why…" ] },
    "customfield_10112": { "type": "doc", "version": 1, "content": [ "…Definition of Done…" ] },
    "customfield_10113": { "type": "doc", "version": 1, "content": [ "…Technical Decisions…" ] },
    "customfield_10123": { "type": "doc", "version": 1, "content": [ "…Blockers…" ] },
    "customfield_10124": { "type": "doc", "version": 1, "content": [ "…Notes…" ] }
  }
}
```
