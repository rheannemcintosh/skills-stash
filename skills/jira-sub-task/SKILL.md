---
name: jira-sub-task
description: Write and create a Jira Sub-task work item, a smaller piece of work that sits under another work item, such as one step of setting up a Jira space, one part of a migration or one check within a larger Task. Use this skill whenever someone asks for a Sub-task, a "sub-task under X", or wants to split an existing work item into smaller pieces. Do not use it for work that stands on its own under an epic (a Task, Coding Task, User Story, Bug or Product), or for a large body of work made of several items (an Epic).
---

# Jira Sub-task

A **Sub-task** is a **smaller piece of a work item that already exists**: one step the parent needs, small enough to be ticked off on its own. The parent carries the Why, the Definition of Done and the Technical Decisions; the Sub-task just says what this piece is.

Every Sub-task has a **parent**, a **summary**, a **one-sentence description**, and two fields filled in separately: **Blockers** and **Notes**. A Sub-task has **no Why, Definition of Done or Technical Decisions**.

`references/examples.md` has finished Sub-tasks to copy the shape and tone from. `references/adf.md` has the exact ADF for each field. `scripts/check_work_item.py` checks a draft's layout against the rules for this type in `scripts/rules.json`.

## Step 1: Check it is a Sub-task

Ask: **is this one piece of a work item that already exists, and only makes sense under it?**

- **Yes:** it is a Sub-task. Carry on.
- **No, it stands on its own under an epic:** it is a work item of its own type (Task, Coding Task, User Story, Bug or Product). Use that type's skill.
- **No, the parent doesn't exist yet:** create the parent first, then split it.
- **It is several pieces toward one outcome with no parent work item:** that is an **Epic** with work items under it.

If it is not a Sub-task, say which type it is and stop. If it is unclear, ask rather than guess.

## Step 2: Gather what's missing

Before drafting, make sure you know:

- the **parent work item's key** (e.g. `AA-7`). A Sub-task can't be created without one;
- the **space key** and the **application name**, which come from the parent;
- what this piece covers, and where it stops so it doesn't overlap the other Sub-tasks.

Read the parent first: its Definition of Done and Technical Decisions say what the pieces are and how they're done, so each Sub-task should match one part of it. When splitting a parent into several Sub-tasks, draft them together so between them they cover the parent and none overlap.

## Step 3: Write the summary

- **Title Case**, no full stop, starting with a verb: `Create the Space`, `Configure the Work Types`, `Set the Field Scheme`.
- Short. The parent already says what it is all for, so don't repeat the application or space name: `Configure the Screen`, not `Configure the Screen for the Attention Alliteration Space`.
- Product names keep their own capitals, but no italics or code marks in the summary.

## Step 4: Write the description

**One sentence** saying what this piece is, written as an instruction: `Point the `AA` space at the same field configuration scheme as _Calendar Cockpit_, so its fields behave the same way.`

- Put the **application name in italics** every time it appears. Italicise other product and service names the same way (`_Jira_`, `_Kanban_`).
- Space keys, scheme names, commands and other literal values go in code marks.
- Mention another work item as a link: `[AA-7](https://<site>.atlassian.net/browse/AA-7)`.
- Say enough to tell where this piece ends. A short "so that…" or "to match…" clause is fine; a list of end states is not. Those belong to the parent.

## Step 5: Fill the fields

### Blockers

A bullet list of what this piece is waiting for, **each with the reason it blocks**, so anyone can tell when it no longer does: `[AA-8](…) needs to be done first, because the space has to exist before its work types can be set.` Sub-tasks under one parent often wait on each other. If nothing, a single bullet: `N/A.`

When the blocker is another work item, link its key here and also add a _Jira_ link between the two (Step 6). The two must match. Anything else, such as waiting for a weekly pull request, stays as text only.

### Notes

A bullet list of anything useful that fits nowhere else. When the Sub-task is new this is almost always a single bullet: `N/A.`

**Never use Notes for related work**, such as what this follows, what it builds on or what comes next. It doesn't help anyone do the work. Something that has to be finished first goes in Blockers, and only there. Leave the rest out.

### Leave these alone

- A Sub-task has **no Why, Definition of Done or Technical Decisions**. The screen may show those fields; leave them empty, since the parent holds them. Older Sub-tasks (AA-8 to AA-12) filled them in. New ones don't.
- **Actual Start Date** and **Actual End Date** are filled in when the work is done, not when the Sub-task is created.
- Never change the Sub-task's **status**. The owner moves it themselves.

## Step 6: Show the draft, then create it

1. **Check the draft, then show it.** Write the draft as markdown laid out like `references/examples.md`, save it to a file and run `python3 scripts/check_work_item.py <draft>.md` from this skill's folder. It needs only _Python_ 3, with nothing to install. Fix everything it lists and run it again until it passes, then show the draft to the user: the parent key, the summary, the description and each field as markdown. When there are several Sub-tasks, show them all together. Wait for their go-ahead or changes.
2. **Create the work item** with issue type `Sub-task` in the parent's space, with the parent set, the summary and the description (markdown is fine for one sentence).
3. **Fill the two fields** on the new work item, each as its own ADF document (see `references/adf.md`). On the `rheanne-mcintosh.atlassian.net` site the field IDs are:

   | Field | ID |
   |---|---|
   | Blockers | `customfield_10123` |
   | Notes | `customfield_10124` |

   On any other site, look the fields up by name in the Sub-task type's create metadata first: IDs differ between sites.

4. **Link the blockers.** For each work item in Blockers, add a _Jira_ link of type `Blocks`, so this work item shows "is blocked by" the other. **The blocker is always the inward issue, and this work item the outward one:**
   - _Atlassian_ connector: `executeWrite` with the operation `createJiraIssueLink` and the inputs `linkType: "Blocks"`, `inwardIssue: "<blocker>"`, `outwardIssue: "<this work item>"`.
   - REST API: `POST /rest/api/3/issueLink` with `{ "type": { "name": "Blocks" }, "inwardIssue": { "key": "<blocker>" }, "outwardIssue": { "key": "<this work item>" } }`.

5. **Read it back** and check the parent is set, both fields have content, the description is still one sentence, and the names are still in italics. Fix anything that didn't save. Then save the work item's JSON, as the Jira tool returned it, and run `python3 scripts/check_work_item.py <work-item>.json` on it. It reads REST API ADF, and connector HTML or markdown. On a site other than `rheanne-mcintosh.atlassian.net`, pass `--field <id>=<name>` for each field ID that differs. Fix anything it lists. Read its links too (`getJiraIssue` with `view: "evidence"`, or the `issuelinks` field): the work items shown as "is blocked by" must be exactly the ones in Blockers. If one is missing, add it. If one is the wrong way round or shouldn't be there, tell the user, as the connector may not be able to remove it.
6. Give the user each work item's key and link.

Any tool that can call the Jira REST API works: an Atlassian MCP connector (`createJiraIssue`, `editJiraIssue`, `getJiraIssue`) or `POST /rest/api/3/issue` and `PUT /rest/api/3/issue/{key}` directly. If no Jira tool is available, give the user the draft and the JSON payload from `references/adf.md` instead.

## Checklist before finishing

- It is really a Sub-task: one piece of an existing work item, with the parent set.
- The summary is Title Case, starts with a verb, doesn't repeat the parent's context and has no full stop.
- The description is one sentence, with the application name in italics.
- Blockers and Notes are filled in, with `N/A.` when empty, and Blockers links any sibling it waits on.
- Notes doesn't mention earlier, later or related work.
- Every blocker says why it blocks, and each one that is a work item is also linked as "is blocked by".
- Why, Definition of Done and Technical Decisions are left empty.
- Sibling Sub-tasks don't overlap, and together they cover the parent.
- `scripts/check_work_item.py` passes on the draft and on the read-back.
