# ADF for Dependency Update Fields

Each field is a complete ADF document of its own:

```json
{ "type": "doc", "version": 1, "content": [ /* block nodes */ ] }
```

This is the same ADF the `dependabot-jira` workflow in `calendar-cockpit` sends, so a work item made by hand matches the ones made automatically.

## Description (one paragraph)

The ecosystem and the application name each carry an `em` mark.

```json
{ "type": "doc", "version": 1, "content": [
  { "type": "paragraph", "content": [
    { "type": "text", "text": "Bump the " },
    { "type": "text", "text": "npm", "marks": [ { "type": "em" } ] },
    { "type": "text", "text": " group in " },
    { "type": "text", "text": "Calendar Cockpit", "marks": [ { "type": "em" } ] },
    { "type": "text", "text": " with 8 updates." }
  ] }
] }
```

Without a group, the second text node is `" dependencies in "` instead of `" group in "`.

## Updates (table)

A header row of `tableHeader` cells in plain text, then one `tableRow` per package with every value in a `code` mark.

```json
{ "type": "doc", "version": 1, "content": [
  { "type": "table", "attrs": { "isNumberColumnEnabled": false, "layout": "default" }, "content": [
    { "type": "tableRow", "content": [
      { "type": "tableHeader", "content": [ { "type": "paragraph", "content": [ { "type": "text", "text": "Package" } ] } ] },
      { "type": "tableHeader", "content": [ { "type": "paragraph", "content": [ { "type": "text", "text": "From" } ] } ] },
      { "type": "tableHeader", "content": [ { "type": "paragraph", "content": [ { "type": "text", "text": "To" } ] } ] }
    ] },
    { "type": "tableRow", "content": [
      { "type": "tableCell", "content": [ { "type": "paragraph", "content": [ { "type": "text", "text": "laravel/fortify", "marks": [ { "type": "code" } ] } ] } ] },
      { "type": "tableCell", "content": [ { "type": "paragraph", "content": [ { "type": "text", "text": "1.43.0", "marks": [ { "type": "code" } ] } ] } ] },
      { "type": "tableCell", "content": [ { "type": "paragraph", "content": [ { "type": "text", "text": "1.44.0", "marks": [ { "type": "code" } ] } ] } ] }
    ] },
    { "type": "tableRow", "content": [
      { "type": "tableCell", "content": [ { "type": "paragraph", "content": [ { "type": "text", "text": "laravel/framework", "marks": [ { "type": "code" } ] } ] } ] },
      { "type": "tableCell", "content": [ { "type": "paragraph", "content": [ { "type": "text", "text": "13.44.1", "marks": [ { "type": "code" } ] } ] } ] },
      { "type": "tableCell", "content": [ { "type": "paragraph", "content": [ { "type": "text", "text": "13.45.0", "marks": [ { "type": "code" } ] } ] } ] }
    ] }
  ] }
] }
```

## Full create payload (REST API)

With `POST /rest/api/3/issue`, everything goes in one request. With an MCP connector, create the work item first and then set `customfield_10156` in an edit.

```json
{
  "fields": {
    "project": { "key": "CC" },
    "issuetype": { "name": "Dependency Update" },
    "parent": { "key": "CC-59" },
    "summary": "Bump Composer Dependencies [26-12-05]",
    "labels": [ "dependabot_php" ],
    "description": { "type": "doc", "version": 1, "content": [
      { "type": "paragraph", "content": [
        { "type": "text", "text": "Bump the " },
        { "type": "text", "text": "Composer", "marks": [ { "type": "em" } ] },
        { "type": "text", "text": " group in " },
        { "type": "text", "text": "Calendar Cockpit", "marks": [ { "type": "em" } ] },
        { "type": "text", "text": " with 2 updates." }
      ] }
    ] },
    "customfield_10156": { "type": "doc", "version": 1, "content": [ "…Updates table…" ] }
  }
}
```
