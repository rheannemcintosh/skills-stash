---
name: jira-coding-task
description: Write and create a Jira Coding Task work item, the type used for code work that ships in a pull request but gives the user nothing new to see or do, such as a table and model, an integration with an outside API, a refactor, a README, a CI workflow, a tooling change or a PHP or framework upgrade. Use this skill whenever someone asks for a Coding Task, a "coding task for X", or a ticket for technical work that will end in a pull request. Do not use it for work with no pull request (that is a Task), for fixing something broken (a Bug), for work that gives a user something they can see or do (a User Story), or for a Dependabot pull request (a Dependency Update).
---

# Jira Coding Task

A **Coding Task** is code work that **ends in a pull request** but has **no direct user value** on its own: the plumbing, data, tooling and upgrades that features stand on.

Every Coding Task has a **summary**, a **short description**, and five fields filled in separately: **Why**, **Definition of Done**, **Technical Decisions**, **Blockers** and **Notes**. None of these go in the description as headings.

`references/examples.md` has finished Coding Tasks to copy the shape and tone from. `references/adf.md` has the exact ADF for each field. `scripts/check_work_item.py` checks a draft's layout against the rules for this type in `scripts/rules.json`.

## Step 1: Check it is a Coding Task

Ask: **will this work end in a pull request, and what does it do?**

- **No pull request:** it is a **Task**, not a Coding Task.
- **It fixes something broken:** it is a **Bug**.
- **It gives a user something they can see or do:** it is a **User Story**. Technical work a story needs goes in its own Coding Task, and the story's Blockers waits on it.
- **It is a pull request opened by _Dependabot_:** it is a **Dependency Update**.
- **Otherwise:** it is a Coding Task. Carry on.

If it is not a Coding Task, say which type it is and stop. If it is unclear, ask rather than guess.

## Step 2: Gather what's missing

Before drafting, make sure you know:

- the **space key** (e.g. `CC`, `SS`) and the **application name** (e.g. _Calendar Cockpit_);
- the **parent epic**, if there is one;
- what "done" looks like, and any choices already made: libraries, file names, versions, limits.

If the project's code is to hand, read it to get file, class and command names right. Ask for anything you can't work out. Don't invent versions, CVE IDs, API endpoints or thresholds: a wrong Technical Decision sends the work the wrong way.

## Step 3: Write the summary

- **Title Case**, no full stop, starting with a verb: `Set Up the Jev Emoji Suggestions`, `Create the Events Table and Model`, `Write the Skills Stash README`, `Create the Task Skill`.
- Name the thing being built, not how it is built. Leave file names, classes and libraries for Technical Decisions.
- Product names keep their own capitals (`PHP`, `GitHub`), but no italics or code marks in the summary.
- **Upgrades** are named by the version being moved to: `Upgrade PHP to 8.4.27`. Keep CVE IDs and dates out of the summary and put them in the description.

## Step 4: Write the description

Usually **one sentence** saying what the work is, written as an instruction: `Connect _Calendar Cockpit_ to _Jev_ so the app can send a sub-category's name and category and get back the emoji that fits it best.`

- Put the **application name in italics** every time it appears. Italicise other product, service and language names the same way (`_Jev_`, `_PHP_`, `_Laravel_`, `_GitHub_`).
- Repository names, commands, files and literal values go in code marks.
- A **second sentence** is fine only for context that has to travel with the work item, such as the CVE IDs and announcement date of a security upgrade (see CC-24 in the examples).
- Mention another work item as a link: `[CC-39](https://<site>.atlassian.net/browse/CC-39)`.

## Step 5: Fill the fields

### Why

One paragraph on the benefit, written so someone who doesn't code can follow it. Say what is missing or at risk without this work and what it makes possible. Explain technical reasons in plain words ("asking from the server keeps the API key private"). Third person or passive: never "I" or "me". Italics for names, as in the description.

### Definition of Done

A bullet list of **end states a reviewer can check as true or false** on the pull request or the running app:

- behaviour: `A signed-in user can ask for a suggestion for a name and category, and gets back an emoji from the candidate list or no suggestion.`
- failure and edge cases: `Guests can't ask for a suggestion, and a blank name or one over 50 characters is rejected.`
- tests: `Feature tests cover a suggestion, low confidence, a _Jev_ failure, a guest and invalid input, without calling _Jev_.`
- configuration and environments: `` `TYPESAFE_API_KEY` is listed in `.env.example`. ``, `` The production container reports _PHP_ 8.4.27 or later (`php -v` inside the running container). ``

Each bullet is a flat statement in the present tense ending in a full stop. No GIVEN/WHEN/THEN, no table. Say *what is true*, not *how it was built*: that belongs in Technical Decisions. Code names in code marks are fine here when they are what the reviewer checks.

### Technical Decisions

A bullet list, one choice per bullet, each with its reason. This is the place for the technical detail:

- `` Call `POST https://api.typesafe.ai/v1/systemone` with the model `jev-latest` using _Laravel_'s `Http` client, as _TypeSafe AI_ has no PHP SDK. ``
- `` Read the key from `TYPESAFE_API_KEY` through `config/services.php`. ``
- `` Fake _Jev_ in tests with `Http::fake()`. ``

Start each bullet with a verb ("Use", "Add", "Call", "Pin", "Name", "Read") or state the fact the choice rests on. Put files, classes, commands, endpoints and config keys in code marks. Record what is deliberately *not* being done and why (`No _Laravel_ or _Composer_ package upgrade is needed…`). For security or upgrade work, end with a `Sources:` bullet naming where the facts came from.

Keep Definition of Done and Technical Decisions apart: if a bullet is a choice, it goes here; if it is an end state, it goes in the Definition of Done.

### Blockers

A bullet list of what the Coding Task is waiting for, **each with the reason it blocks**, so anyone can tell when it no longer does: `[TT-12](…) needs to be merged first, because it adds the table this page reads from.` If nothing, a single bullet: `N/A.`

When the blocker is another work item, link its key here and also add a _Jira_ link between the two (Step 6). The two must match. Anything else, such as waiting for a weekly pull request, stays as text only.

### Notes

A bullet list of anything useful that fits nowhere else, such as a link to the parent epic's list of CVEs. When the Coding Task is new this is usually a single bullet: `N/A.`

**Never use Notes for related work**, such as what this follows, what it builds on or what comes next. It doesn't help anyone do the work. Something that has to be finished first goes in Blockers, and only there. Leave the rest out.

### Leave these alone

- **Actual Start Date** and **Actual End Date** are filled in when the work is done (the day the pull request is opened and the day it is merged), not when the Coding Task is created.
- Never change the Coding Task's **status**. The owner moves it themselves.

## Step 6: Show the draft, then create it

1. **Check the draft, then show it.** Write the draft as markdown laid out like `references/examples.md`, save it to a file and run `python3 scripts/check_work_item.py <draft>.md` from this skill's folder. It needs only _Python_ 3, with nothing to install. Fix everything it lists and run it again until it passes, then show the draft to the user: the summary, the description and each field as markdown. Wait for their go-ahead or changes.
2. **Create the work item** with issue type `Coding Task` in the given space, with the summary, the description (markdown is fine) and the parent epic if there is one.
3. **Fill the five fields** on the new work item, each as its own ADF document (see `references/adf.md`). On the `rheanne-mcintosh.atlassian.net` site the field IDs are:

   | Field | ID |
   |---|---|
   | Why | `customfield_10111` |
   | Definition of Done | `customfield_10112` |
   | Technical Decisions | `customfield_10113` |
   | Blockers | `customfield_10123` |
   | Notes | `customfield_10124` |

   On any other site, look the fields up by name in the Coding Task type's create metadata first: IDs differ between sites.

4. **Link the blockers.** For each work item in Blockers, add a _Jira_ link of type `Blocks`, so this work item shows "is blocked by" the other. **The blocker is always the inward issue, and this work item the outward one:**
   - _Atlassian_ connector: `executeWrite` with the operation `createJiraIssueLink` and the inputs `linkType: "Blocks"`, `inwardIssue: "<blocker>"`, `outwardIssue: "<this work item>"`.
   - REST API: `POST /rest/api/3/issueLink` with `{ "type": { "name": "Blocks" }, "inwardIssue": { "key": "<blocker>" }, "outwardIssue": { "key": "<this work item>" } }`.

5. **Read it back** with those field IDs and check every field has content, the description is unchanged, and names and code are still marked. Fix anything that didn't save. Then save the work item's JSON, as the Jira tool returned it, and run `python3 scripts/check_work_item.py <work-item>.json` on it. It reads REST API ADF, and connector HTML or markdown. On a site other than `rheanne-mcintosh.atlassian.net`, pass `--field <id>=<name>` for each field ID that differs. Fix anything it lists. Read its links too (`getJiraIssue` with `view: "evidence"`, or the `issuelinks` field): the work items shown as "is blocked by" must be exactly the ones in Blockers. If one is missing, add it. If one is the wrong way round or shouldn't be there, tell the user, as the connector may not be able to remove it.
6. Give the user the work item's key and link.

Any tool that can call the Jira REST API works: an Atlassian MCP connector (`createJiraIssue`, `editJiraIssue`, `getJiraIssue`) or `POST /rest/api/3/issue` and `PUT /rest/api/3/issue/{key}` directly. If no Jira tool is available, give the user the draft and the JSON payload from `references/adf.md` instead.

## Checklist before finishing

- It is really a Coding Task: it ends in a pull request, fixes nothing broken, and gives the user nothing new on its own.
- The summary is Title Case, starts with a verb and has no full stop; an upgrade is named by its target version.
- The description is one sentence (two only for context like CVEs), with the application name in italics.
- Why is one paragraph, third person, readable without coding knowledge.
- Every Definition of Done bullet is a checkable end state, tests included where the work has behaviour, and none repeats a Technical Decision.
- Every Technical Decision gives its reason, with code names in code marks.
- Blockers and Notes are filled in, with `N/A.` when empty.
- Notes doesn't mention earlier, later or related work.
- Every blocker says why it blocks, and each one that is a work item is also linked as "is blocked by".
- Nothing from these sections is in the description.
- `scripts/check_work_item.py` passes on the draft and on the read-back.
