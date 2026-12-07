# ADF for Bug Fields

Each field is a complete ADF document of its own:

```json
{ "type": "doc", "version": 1, "content": [ /* block nodes */ ] }
```

The description is one sentence and can be sent as markdown, or as ADF with a single paragraph.

## Replication Steps (numbered list)

```json
{ "type": "doc", "version": 1, "content": [
  { "type": "orderedList", "attrs": { "order": 1 }, "content": [
    { "type": "listItem", "content": [ { "type": "paragraph", "content": [
      { "type": "text", "text": "Run " },
      { "type": "text", "text": "Calendar Cockpit", "marks": [ { "type": "em" } ] },
      { "type": "text", "text": " against " },
      { "type": "text", "text": "SQL Server", "marks": [ { "type": "em" } ] },
      { "type": "text", "text": "." }
    ] } ] },
    { "type": "listItem", "content": [ { "type": "paragraph", "content": [
      { "type": "text", "text": "Open the Security settings page." }
    ] } ] },
    { "type": "listItem", "content": [ { "type": "paragraph", "content": [
      { "type": "text", "text": "Remove one of your own passkeys." }
    ] } ] }
  ] }
] }
```

## Expected Behaviour, Actual Behaviour (paragraph)

```json
{ "type": "doc", "version": 1, "content": [
  { "type": "paragraph", "content": [
    { "type": "text", "text": "The request is refused with a " },
    { "type": "text", "text": "403 Forbidden", "marks": [ { "type": "code" } ] },
    { "type": "text", "text": ", even though the passkey belongs to the signed-in user, and the passkey is still listed." }
  ] }
] }
```

## Blockers, Notes (bullet list)

```json
{ "type": "doc", "version": 1, "content": [
  { "type": "bulletList", "content": [
    { "type": "listItem", "content": [ { "type": "paragraph", "content": [
      { "type": "text", "text": "SQL Server", "marks": [ { "type": "em" } ] },
      { "type": "text", "text": " returns " },
      { "type": "text", "text": "BIGINT", "marks": [ { "type": "code" } ] },
      { "type": "text", "text": " columns as strings, so the package's ownership check compares " },
      { "type": "text", "text": "\"1\"", "marks": [ { "type": "code" } ] },
      { "type": "text", "text": " to " },
      { "type": "text", "text": "1", "marks": [ { "type": "code" } ] },
      { "type": "text", "text": " and fails." }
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
- Code for errors, status codes, file names, packages, commands and values: `{ "type": "code" }`
- Split the text so only the name carries the mark.

## Full create payload (REST API)

When creating with `POST /rest/api/3/issue`, all fields can go in one request. With an MCP connector, create the work item first and then set the custom fields in an edit. Replace the `<…>` IDs with the ones found by name in the Bug type's create metadata.

```json
{
  "fields": {
    "project": { "key": "CC" },
    "issuetype": { "name": "Bug" },
    "parent": { "key": "CC-93" },
    "summary": "Passkey Removal Fails on SQL Server",
    "description": { "type": "doc", "version": 1, "content": [
      { "type": "paragraph", "content": [
        { "type": "text", "text": "Removing a passkey from the Security settings page in " },
        { "type": "text", "text": "Calendar Cockpit", "marks": [ { "type": "em" } ] },
        { "type": "text", "text": " fails on " },
        { "type": "text", "text": "SQL Server", "marks": [ { "type": "em" } ] },
        { "type": "text", "text": ", so a lost or replaced device's passkey can't be taken off the account." }
      ] }
    ] },
    "<replication-steps-id>": { "type": "doc", "version": 1, "content": [ "…Replication Steps…" ] },
    "<expected-behaviour-id>": { "type": "doc", "version": 1, "content": [ "…Expected Behaviour…" ] },
    "<actual-behaviour-id>": { "type": "doc", "version": 1, "content": [ "…Actual Behaviour…" ] },
    "customfield_10123": { "type": "doc", "version": 1, "content": [ "…Blockers…" ] },
    "customfield_10124": { "type": "doc", "version": 1, "content": [ "…Notes…" ] }
  }
}
```
