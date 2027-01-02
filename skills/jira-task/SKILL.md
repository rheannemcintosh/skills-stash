---
name: jira-task
description: Write and create a Jira Task work item, the type used for work with no pull request, such as setting up a Jira space, creating a GitHub repository, registering an account, getting an API key, turning on two-factor authentication or checking a workflow on its next run. Use this skill whenever someone asks for a Task, a "task for X", a ticket for setup, configuration or account work, or pastes non-code work they want tracked in Jira. Do not use it for work that ships code in a pull request (that is a Coding Task), for something broken (a Bug), or for work that gives a user something they can see or do (a User Story).
---

# Jira Task

A **Task** is a unit of work with no direct user value and **no pull request**: setup, configuration, accounts, keys, checks. It is done by hand, in a browser, a console or a terminal, not by merging code.

Every Task has a **summary**, a **one-sentence description**, and five fields filled in separately: **Why**, **Definition of Done**, **Technical Decisions**, **Blockers** and **Notes**. None of these go in the description as headings.

`references/examples.md` has finished Tasks to copy the shape and tone from. `references/adf.md` has the exact ADF for each field. `scripts/check_work_item.py` checks a draft's layout against the rules for this type in `scripts/rules.json`.

## Step 1: Check it is a Task

Ask one question: **will this work end in a pull request?**

- **No:** it is a Task. Carry on.
- **Yes, and it fixes something broken:** it is a **Bug**, not a Task.
- **Yes, otherwise:** it is a **Coding Task**, not a Task.
- **It gives a user something they can see or do:** it is a **User Story**.

If it is not a Task, say which type it is and stop. If it is unclear, ask rather than guess.

## Step 2: Gather what's missing

Before drafting, make sure you know:

- the **space key** (e.g. `CC`, `SS`) and the **application name** (e.g. _Calendar Cockpit_);
- the **parent epic**, if there is one;
- what "done" looks like, and any choices already made about how to do it.

Ask for anything you can't work out from the request. Don't invent end states, tools or names: a wrong Definition of Done is worse than a short one.

## Step 3: Write the summary

- **Title Case**, no full stop, starting with a verb: `Create the GitHub Repository`, `Connect GitHub to the Skills Stash Jira Space`, `Set Up Two-Factor Authentication on Rheanne's Production Account`.
- Short and specific. Name the thing being set up, not the reason for it.
- Product names keep their own capitals (`GitHub`, `TypeSafe AI`), but no italics or code marks in the summary.
- Checks of something that only runs later follow this pattern: `Check the <Thing> on the Next <Trigger>`, e.g. `Check the Dependabot Jira Workflow on the Next Dependabot Pull Request`.

## Step 4: Write the description

**One sentence** saying what the work is, written as an instruction: `Create the _GitHub_ repository for _Skills Stash_, and clone it locally.`

- Put the **application name in italics** every time it appears (`_Skills Stash_`). Italicise other product and service names the same way (`_GitHub_`, `_Jira_`, `_Azure SQL_`, `_Dependabot_`).
- Repository names, space keys, commands and other literal values go in code marks: `` `skills-stash` ``, `` `SS` ``.
- Mention another work item as a link: `[CC-117](https://<site>.atlassian.net/browse/CC-117)`.
- A short "so that…" clause is fine when it makes the purpose obvious. Nothing more.

## Step 5: Fill the fields

### Why

One paragraph on the benefit, written so someone who doesn't code can follow it. Say what is wrong or missing without this, and what it makes possible. Third person or passive: never "I" or "me". Italics for names, as in the description.

### Definition of Done

A bullet list of **end states a reviewer can check as true or false**:

- `The `skills-stash` repository exists on _GitHub_ under the `rheannemcintosh` account.`
- `The recovery codes are stored in the password manager.`

Each bullet is a flat statement in the present tense ending in a full stop. No GIVEN/WHEN/THEN, no table. Say *what is true*, not *which tool was used*: that belongs in Technical Decisions.

### Technical Decisions

A bullet list, one choice per bullet, each with its reason:

- `Name the repository `skills-stash`, so it matches the app's name and the `SS` space.`
- `Keep the key only in the password manager and the container app's secrets, never in code, config files or tickets.`

Start each bullet with a verb ("Use", "Name", "Keep", "Run", "Register"). For a check Task, the decisions usually say what to compare against and what to do if it fails (e.g. "If anything is wrong, raise a Coding Task to fix the workflow rather than fixing the work item by hand.").

Keep Definition of Done and Technical Decisions apart: if a bullet is a choice, it goes here; if it is an end state, it goes in the Definition of Done.

### Blockers

A bullet list of what the Task is waiting for, **each with the reason it blocks**, so anyone can tell when it no longer does: `[CC-84](…) needs to be merged first, because it adds the label step being checked.` If nothing, a single bullet: `N/A.`

When the blocker is another work item, link its key here and also add a _Jira_ link between the two (Step 6). The two must match. Anything else, such as waiting for a weekly pull request, stays as text only.

### Notes

A bullet list of anything useful that fits nowhere else. When the Task is new this is almost always a single bullet: `N/A.` Notes are mostly added once the work is done, to record what actually happened.

**Never use Notes for related work**, such as what this follows, what it builds on or what comes next. It doesn't help anyone do the work. Something that has to be finished first goes in Blockers, and only there. Leave the rest out.

### Leave these alone

- **Actual Start Date** and **Actual End Date** are filled in when the work is done, not when the Task is created.
- Never change the Task's **status**. The owner moves it themselves.

## Step 6: Show the draft, then create it

1. **Check the draft, then show it.** Write the draft as markdown laid out like `references/examples.md`, save it to a file and run `python3 scripts/check_work_item.py <draft>.md` from this skill's folder. It needs only _Python_ 3, with nothing to install. Fix everything it lists and run it again until it passes, then show the draft to the user: the summary, the description and each field as markdown. Wait for their go-ahead or changes.
2. **Create the work item** with issue type `Task` in the given space, with the summary, the description (markdown is fine for one sentence) and the parent epic if there is one.
3. **Fill the five fields** on the new work item, each as its own ADF document (see `references/adf.md`). On the `rheanne-mcintosh.atlassian.net` site the field IDs are:

   | Field | ID |
   |---|---|
   | Why | `customfield_10111` |
   | Definition of Done | `customfield_10112` |
   | Technical Decisions | `customfield_10113` |
   | Blockers | `customfield_10123` |
   | Notes | `customfield_10124` |

   On any other site, look the fields up by name in the Task type's create metadata first: IDs differ between sites.

4. **Link the blockers.** For each work item in Blockers, add a _Jira_ link of type `Blocks`, so this work item shows "is blocked by" the other. **The blocker is always the inward issue, and this work item the outward one:**
   - _Atlassian_ connector: `executeWrite` with the operation `createJiraIssueLink` and the inputs `linkType: "Blocks"`, `inwardIssue: "<blocker>"`, `outwardIssue: "<this work item>"`.
   - REST API: `POST /rest/api/3/issueLink` with `{ "type": { "name": "Blocks" }, "inwardIssue": { "key": "<blocker>" }, "outwardIssue": { "key": "<this work item>" } }`.

5. **Read it back** with those field IDs and check every field has content, the description is still one sentence, and the names are still in italics. Fix anything that didn't save. Then save the work item's JSON, as the Jira tool returned it, and run `python3 scripts/check_work_item.py <work-item>.json` on it. It reads REST API ADF, and connector HTML or markdown. On a site other than `rheanne-mcintosh.atlassian.net`, pass `--field <id>=<name>` for each field ID that differs. Fix anything it lists. Read its links too (`getJiraIssue` with `view: "evidence"`, or the `issuelinks` field): the work items shown as "is blocked by" must be exactly the ones in Blockers. If one is missing, add it. If one is the wrong way round or shouldn't be there, tell the user, as the connector may not be able to remove it.
6. Give the user the work item's key and link.

Any tool that can call the Jira REST API works: an Atlassian MCP connector (`createJiraIssue`, `editJiraIssue`, `getJiraIssue`) or `POST /rest/api/3/issue` and `PUT /rest/api/3/issue/{key}` directly. If no Jira tool is available, give the user the draft and the JSON payload from `references/adf.md` instead.

## Checklist before finishing

- It is really a Task: no pull request will come out of it.
- The summary is Title Case, starts with a verb and has no full stop.
- The description is one sentence, with the application name in italics.
- Why is one paragraph, third person, readable without coding knowledge.
- Every Definition of Done bullet is a checkable end state, and none repeats a Technical Decision.
- Every Technical Decision gives its reason.
- Blockers and Notes are filled in, with `N/A.` when empty.
- Notes doesn't mention earlier, later or related work.
- Every blocker says why it blocks, and each one that is a work item is also linked as "is blocked by".
- Nothing from these sections is in the description.
- `scripts/check_work_item.py` passes on the draft and on the read-back.
