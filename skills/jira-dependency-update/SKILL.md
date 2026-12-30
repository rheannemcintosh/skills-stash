---
name: jira-dependency-update
description: Write and create a Jira Dependency Update work item, the type used for bumping the versions of the packages and tools an app depends on, such as a Dependabot pull request for Composer, npm or GitHub Actions. Use this skill whenever someone asks for a Dependency Update, a ticket for a Dependabot pull request, a "bump X dependencies" item, or asks why a Dependabot pull request has no work item. In repositories with the `dependabot-jira` workflow these are created automatically, so the skill first checks whether one already exists. Do not use it for upgrading a language or framework that needs code changes, such as a PHP or Laravel upgrade (that is a Coding Task, or an Epic across several environments).
---

# Jira Dependency Update

A **Dependency Update** bumps the versions of the packages and tools an app depends on, with **no other code change**. Most come from _Dependabot_ pull requests, one per ecosystem per week.

Every Dependency Update has a **summary**, a **one-sentence description**, one field filled in separately, **Updates** (a table of packages), a **label**, and the year's _Dependabot_ epic as its **parent**. It has **no Why, Definition of Done, Technical Decisions, Blockers or Notes**.

`references/examples.md` has finished Dependency Updates to copy from. `references/adf.md` has the exact ADF for the description and the Updates table. `scripts/check_work_item.py` checks a draft's layout against the rules for this type in `scripts/rules.json`.

## Step 1: Check whether one already exists

Repositories with `.github/workflows/dependabot-jira.yml` (such as `calendar-cockpit`) **create the Dependency Update automatically** when _Dependabot_ opens a pull request. The workflow creates the work item, puts it under the year's epic, renames the pull request to `<KEY> | <summary>` and labels the pull request with the epic.

So before writing one by hand:

1. Look at the pull request's title. If it already starts with a work item key (`CC-150 | Bump npm Dependencies [26-12-05]`), the work item exists: give the user that key and stop.
2. If the title still reads like _Dependabot_'s own (`Bump the npm group with 8 updates`), find out why the workflow didn't create one. Its run on the pull request says which:
   - **"Jira sign-in not set up"**: the `JIRA_BASE_URL`, `JIRA_EMAIL` or `JIRA_API_TOKEN` _Dependabot_ secrets are missing. Create the work item by hand (below), and tell the user to add the secrets.
   - **"No epic"**: the work item was created, but without a parent, and the pull request has no epic label. Don't create a second one: set its parent to the year's epic (Step 5), creating that Epic with the `jira-epic` skill if it doesn't exist yet, and add the epic label to the pull request.
   - **An error from Jira**: create the work item by hand, and mention the error to the user, since the workflow may need a fix (a Coding Task).
3. Search the space for the summary (Step 3) before creating anything, in case it was made by hand already.

Create one by hand only when none exists: the workflow failed, the repository has no workflow, or the update was done by hand (a package _Dependabot_ is told to ignore, for example).

**Is it really a Dependency Update?** Only if the pull request does nothing but bump versions. A language or framework upgrade that needs code, config or environment changes, such as moving _PHP_ or _Laravel_ to a new major version, is a **Coding Task** (or an **Epic** when it spans several environments). If it is not a Dependency Update, say which type it is and stop.

## Step 2: Gather what's missing

Make sure you know:

- the **space key** (e.g. `CC`) and the **application name** (e.g. _Calendar Cockpit_), which is the repository name in Title Case;
- the **ecosystem**, and whether _Dependabot_ grouped the updates (it does whenever `.github/dependabot.yml` has a `groups` entry);
- every **package**, with the version it moves **from** and **to**;
- the **date the pull request was opened**, in UTC.

Read these from the pull request: its title and body list the packages and versions. Don't guess a version: the Updates table is the record of what changed.

## Step 3: Write the summary

`Bump <Ecosystem> Dependencies [YY-MM-DD]`, where the date is the day the pull request was opened:

| Ecosystem in `dependabot.yml` | Name in the summary and description |
|---|---|
| `composer` | `Composer` |
| `npm` | `npm` |
| `github-actions` | `GitHub Actions` |

For example `Bump Composer Dependencies [26-11-21]`. Write `npm` in lowercase, as the workflow does: the earliest items (CC-51, CC-52) say `NPM`, which is out of date.

Any other ecosystem uses its own name as written by its makers (`Docker`, `pip`). An update done by hand uses the date the work item is created.

## Step 4: Write the description

**One sentence**, exactly in this form:

- Grouped: `Bump the _<Ecosystem>_ group in _<Application>_ with <N> updates.`
- Not grouped: `Bump the _<Ecosystem>_ dependencies in _<Application>_ with <N> updates.`

Use `1 update` (singular) when there is only one. The ecosystem and the application name are both in italics. Nothing else goes in the description: the packages go in Updates.

## Step 5: Fill the fields

### Updates

A table with a header row `Package | From | To` and **one row per package**, in the order the pull request lists them. Every package name and version is in code marks:

| Package | From | To |
|---|---|---|
| `laravel/fortify` | `1.43.0` | `1.44.0` |
| `laravel/framework` | `13.44.1` | `13.45.0` |

Versions are written as they appear in the pull request, without a leading `v`. The number of rows must match the number in the description.

### Label

One label per language label _Dependabot_ puts on the pull request, prefixed with `dependabot_`. The `dependencies` label is left out, since every one of these is a dependency update:

| Ecosystem | Label |
|---|---|
| Composer | `dependabot_php` |
| npm | `dependabot_javascript` |
| GitHub Actions | `dependabot_github_actions` |

An update done by hand, not by _Dependabot_, has no `dependabot_` label.

### Parent

The year's _Dependabot_ epic, named `Dependabot Updates for <YYYY>` after the year the pull request was opened (e.g. CC-59, `Dependabot Updates for 2026`). Find it by searching the space for Epics with that exact summary. If none exists, say so and offer to create it with the `jira-epic` skill rather than leaving the parent empty without telling the user.

### Leave these alone

- A Dependency Update has **no Why, Definition of Done, Technical Decisions, Blockers or Notes**. Its type has none of those fields.
- **Actual Start Date** and **Actual End Date** are filled in when the pull request is merged, not when the work item is created.
- Never change the work item's **status**. When _Dependabot_ replaces a pull request with a newer one, a new Dependency Update is created for the new pull request and the owner cancels the old one themselves (CC-54 was replaced by CC-53).

## Step 6: Show the draft, then create it

1. **Check the draft, then show it.** Write the draft as markdown laid out like `references/examples.md`, save it to a file and run `python3 scripts/check_work_item.py <draft>.md` from this skill's folder. It needs only _Python_ 3, with nothing to install. Fix everything it lists and run it again until it passes, then show the draft to the user: the summary, the description, the Updates table, the label and the parent. Wait for their go-ahead or changes.
2. **Create the work item** with issue type `Dependency Update` in the given space, with the summary, the description, the label and the parent. On the `rheanne-mcintosh.atlassian.net` site the Updates field is `customfield_10156`; on any other site, look it up by name in the Dependency Update type's create metadata first, since IDs differ between sites.
3. **Fill Updates** as an ADF table (see `references/adf.md`). Markdown tables don't always convert, so send ADF.
4. **Read it back** with `customfield_10156` and check the table has every package, the versions are in code marks, and the names in the description are still in italics. Fix anything that didn't save. Then save the work item's JSON, as the Jira tool returned it, and run `python3 scripts/check_work_item.py <work-item>.json` on it. It reads REST API ADF, and connector HTML or markdown. On a site other than `rheanne-mcintosh.atlassian.net`, pass `--field <id>=<name>` for each field ID that differs. Fix anything it lists.
5. **Link the pull request**: rename it to `<KEY> | <summary>` (e.g. `CC-150 | Bump npm Dependencies [26-12-05]`), so _GitHub for Jira_ links the two, and label it with the epic as `<EPIC KEY> | <epic summary>`. _Dependabot_'s branch names can't be changed, so the title is the only link. Ask before editing the pull request if the user only asked for the work item.
6. **Assign the pull request** to the user if it has no assignee, whenever you link it.
7. Give the user the work item's key and link.

Any tool that can call the Jira REST API works: an Atlassian MCP connector (`createJiraIssue`, `editJiraIssue`, `getJiraIssue`) or `POST /rest/api/3/issue` and `PUT /rest/api/3/issue/{key}` directly. If no Jira tool is available, give the user the draft and the JSON payload from `references/adf.md` instead.

## Checklist before finishing

- No Dependency Update already exists for this pull request.
- It is really a Dependency Update: versions only, no code changes.
- The summary is `Bump <Ecosystem> Dependencies [YY-MM-DD]`, dated the day the pull request was opened, with `npm` in lowercase.
- The description is the one-sentence form, with the ecosystem and application name in italics, and the count matches the table.
- Updates has one row per package, every name and version in code marks.
- The `dependabot_` label and the year's epic are set.
- No Why, Definition of Done, Technical Decisions, Blockers or Notes.
- `scripts/check_work_item.py` passes on the draft and on the read-back.
