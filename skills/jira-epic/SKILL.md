---
name: jira-epic
description: Write and create a Jira Epic work item, the type used for a large body of work that groups other work items (User Stories, Coding Tasks, Tasks, Bugs) toward one outcome, such as a new area of an app, a set of views, a security patch across every environment, or setting up and deploying a new project. Use this skill whenever someone asks for an Epic, an "epic for X", a ticket to group or plan a larger piece of work, or pastes a feature, project or upgrade too big for one work item. Do not use it for a single piece of work that fits in one work item (a User Story, Coding Task, Task or Bug).
---

# Jira Epic

An **Epic** is a **large body of work** that groups other work items toward **one outcome**. It says what the outcome is, why it matters, and where its edges are. The building itself happens in the work items under it.

Every Epic has a **summary**, a **short description**, and seven fields filled in separately: **Goal**, **Value**, **Scope**, **Out of Scope**, **Exit Criteria**, **Blockers** and **Notes**. None of these go in the description as headings. An Epic has **no Why, Definition of Done or Technical Decisions**.

`references/examples.md` has finished Epics to copy the shape and tone from. `references/adf.md` has the exact ADF for each field. `scripts/check_work_item.py` checks a draft's layout against the rules for this type in `scripts/rules.json`.

## Step 1: Check it is an Epic

Ask: **will this take several work items to deliver, all toward one outcome?**

- **Yes:** it is an Epic. Carry on.
- **No, it fits in one work item:** it is a **User Story** (the user sees or does something new), a **Coding Task** (code in a pull request), a **Task** (no pull request) or a **Bug** (something broken).
- **It has several unrelated outcomes:** it is more than one Epic. Suggest the split.

If it is not an Epic, say which type it is and stop. If it is unclear, ask rather than guess.

## Step 2: Gather what's missing

Before drafting, make sure you know:

- the **space key** (e.g. `CC`, `SS`) and the **application name** (e.g. _Calendar Cockpit_);
- the **outcome**: what is true once the Epic is finished;
- what is **in** and what is deliberately **out**, and why;
- any **dates** the user wants: a start date and a due date.

If the project's code or the space's existing work items are to hand, read them so the scope uses the names already in use and links the work items that already exist. Ask for anything you can't work out. Don't invent versions, CVE IDs, dates or limits: the Exit Criteria are what the Epic is closed against.

## Step 3: Write the summary

- **Title Case**, no full stop, naming the **outcome**, usually starting with a verb: `View Calendar Items in a Calendar`, `Categorise Calendar Items`, `Set Up and Deploy Base Calendar Cockpit Application`, `Patch PHP to 8.4.28`.
- Name what the user or the project ends up with, not the list of work inside it.
- Product names keep their own capitals (`PHP`, `GitHub`), but no italics or code marks in the summary.
- **Security patches and upgrades** are named by the version being moved to: `Patch PHP to 8.4.28`. Keep CVE IDs and dates out of the summary.

## Step 4: Write the description

Usually **one sentence** saying what the Epic delivers, written as an instruction: `Let people sort their calendar items in _Calendar Cockpit_ into categories, each with a name and a colour, and split each category into sub-categories, each with an emoji and a name.`

- Put the **application name in italics** every time it appears. Italicise other product, service and language names the same way (`_PHP_`, `_Jira_`, `_GitHub_`, `_Azure_`).
- A **second or third short sentence** is fine when the outcome needs one more detail to be clear, such as how the views are switched (CC-67), or the date of the security release being patched (CC-90).
- Repository names, space keys and other literal values go in code marks.
- Keep the scope list out of the description: it has its own field.

## Step 5: Fill the fields

### Goal

**One sentence** stating the end state, the thing that is true once the Epic is finished:

- `You can see how your time is spread across a day, week or month at a glance, as well as reading it as a list.`
- `_Calendar Cockpit_ runs on _PHP_ 8.4.28 or later everywhere: the live server, the automated tests and local development on every Mac.`

For a user-facing Epic, say what the user can do ("A signed-in user can…", "You can…"). For technical work, say what is in place. Never "I" or "me".

### Value

One paragraph on **why the outcome matters**, written so someone who doesn't code can follow it. Say what is missing, hard or at risk today, and what the Epic changes. Concrete examples help ("A 10-minute call and a 3-hour block look the same size in a list"). For security work, say how serious the flaws are and what they could let an attacker do. Third person, passive or "you": never "I" or "me". Two to four sentences is normal.

### Scope

A bullet list of **what the Epic covers**, one piece per bullet, written as a noun phrase or an "-ing" phrase with a full stop:

- `` Creating the `CC` _Jira_ space. ``
- `A daily view with calendar items as blocks placed to the exact minute.`
- `Deleting categories and sub-categories without deleting any calendar items.`

Each bullet roughly matches a work item, or a clear part of one. Include the rules that shape the work where they matter ("Choosing one is optional, so a calendar item can still be left uncategorised."). Keep it at the level of what is delivered, not how it is built: file names, libraries and classes belong in the Coding Tasks.

**Plan the `README` update from the start.** When the Epic changes what people can do, how the project works or how it is set up, add a bullet for it, such as `` Updating the `README` to describe categories and sub-categories. `` Otherwise every work item can be finished while the `README` still describes the old app. Leave it out if the project has no `README`, or the Epic changes nothing it says, as with a security patch.

### Out of Scope

A bullet list of what the Epic **deliberately does not cover**, in the same style as Scope. Give the reason when it isn't obvious, or say where it goes instead:

- `Categorising calendar items that already exist. Editing calendar items is not built yet, so this comes with that work.`
- `Later _PHP_ security releases, which get their own work items.`
- `Tracking _Dependabot_ updates in _Jira_, which CC-64 covers.`

List the things someone would reasonably expect to be included, so the edges are clear. Out of Scope is never empty: there is always something nearby that isn't included.

### Exit Criteria

A bullet list of **end states that can be checked as true or false** before the Epic is closed. Each is a flat statement in the present tense ending in a full stop:

- `Every work item in this epic is done.` (usually first)
- the outcome, checked end to end: `A signed-in user can create a category and a sub-category, create a calendar item with that sub-category, and see the category's colour and the sub-category's emoji on that item in the list.`
- what must not change or break: `The list looks the same as it does today.`, `Deleting a category or a sub-category never deletes a calendar item.`
- for technical work, what each environment reports: `The live server, the automated tests and local development all report _PHP_ 8.4.28 or later.`
- when Scope has a `README` update, what it now says: `` The `README` describes categories and sub-categories. ``

Exit Criteria check the whole Epic, not each work item: leave per-item detail to the work items' own criteria.

### Blockers

A bullet list of what the Epic is waiting for, linking other work items or Epics. **Every blocker says why it blocks:** `[CC-15](…) needs to be done first, because it adds the category colours the blocks use.` If you don't know the reason, ask. If nothing is in the way, a single bullet: `N/A.`

A blocker that is another work item or Epic also gets a _Jira_ link once the Epic exists (Step 6), so the two show as connected. Anything else, such as waiting for an account to be approved, stays as text only.

### Notes

A bullet list of anything useful that fits nowhere else, such as the list of CVEs a security patch fixes with a link to the source (CC-90). Nested bullets are fine for a grouped list. Otherwise a single bullet: `N/A.`

**Never use Notes for related work**, such as what this follows, what it builds on or what comes next. It doesn't help anyone do the work. Something that has to be finished first goes in Blockers, and only there. Leave the rest out.

### Dates and the rest

- **Start date** and **Due date** are the planned dates until the Epic is finished. Set them only when the user gives them. The `finish-work-item` skill fills in any that are empty at the end, from the Epic's work items.
- **Actual Start Date** and **Actual End Date** are left empty on an Epic, even when it is finished.
- An Epic has **no Why, Definition of Done or Technical Decisions**. Leave those fields empty.
- Never change the Epic's **status**. The owner moves it themselves.

### Colour

Every new Epic gets a colour, so it is easy to pick out in the backlog and its pull request label can match. Set it by name in the "Issue colour" field.

- **A `Dependabot Updates for YYYY` Epic is always `dark_grey`.** No other Epic is, so that colour always means _Dependabot_.
- **Never use `grey`.**
- **For any other Epic, pick one with the script.** Search the space for its Epics that aren't done (`project = CC AND issuetype = Epic AND statusCategory != Done`), read the colour of each, and pass them all in, repeats included. Leave out any that have no colour:

  ```
  python3 scripts/pick_colour.py purple dark_teal dark_teal
  ```

  It prints a random colour from the ones used least, so an unused colour always comes first. Don't choose one yourself, as that tends to give the same few each time.
- **If the user asks for a colour, use that one.** If it is one of the greys, say what the rule is first.

The `dark_` colours are the **lighter** ones on screen: `dark_purple` is lilac and `purple` is deep purple. If the user describes a colour by how it looks, check which one they mean.

## Step 6: Show the draft, then create it

1. **Check the draft, then show it.** Write the draft as markdown laid out like `references/examples.md`, save it to a file and run `python3 scripts/check_work_item.py <draft>.md` from this skill's folder. It needs only _Python_ 3, with nothing to install. Fix everything it lists and run it again until it passes, then show the draft to the user: the summary, the description, the colour and each field as markdown. Wait for their go-ahead or changes.
2. **Create the work item** with issue type `Epic` in the given space, with the summary, the description (markdown is fine), the colour and any dates the user gave. The colour is just its name, such as `dark_teal`. If _Jira_ refuses it, create the Epic without it and go by the note under the table.
3. **Fill the seven fields** on the new work item, each as its own ADF document (see `references/adf.md`). On the `rheanne-mcintosh.atlassian.net` site the field IDs are:

   | Field | ID |
   |---|---|
   | Goal | `customfield_10114` |
   | Value | `customfield_10115` |
   | Scope | `customfield_10116` |
   | Out of Scope | `customfield_10117` |
   | Exit Criteria | `customfield_10118` |
   | Blockers | `customfield_10123` |
   | Notes | `customfield_10124` |
   | Start date | `customfield_10015` |
   | Due date | `duedate` |
   | Issue colour | `customfield_10017` |

   On any other site, look the fields up by name in the Epic type's create metadata first: IDs differ between sites.

   **Check the colour saved.** _Jira_ gives a new Epic a colour of its own, and "Issue colour" may not be on the space's screens, so the one you sent can be refused or ignored. If it isn't the one chosen, set it in an edit and read it again. If that doesn't work either, choose it from the coloured square beside the Epic's summary in the browser, or ask the user to, and never report it as set when it isn't.

4. **Link the blockers.** For each work item or Epic in Blockers, add a link of type `Blocks`, so the new Epic shows "is blocked by" the other one. The **blocker is the inward issue** and the **new Epic is the outward issue**:

   - with the Atlassian MCP connector, run `createJiraIssueLink` through `executeWrite`, with `linkType` as `Blocks`, `inwardIssue` as the blocker's key and `outwardIssue` as the new Epic's key;
   - with the REST API, send `POST /rest/api/3/issueLink` (see `references/adf.md`).

5. **Read it back** with those field IDs and `issuelinks`, and check every field has content, the colour is the one chosen, the description is unchanged, and names and code are still marked. Check the links match Blockers: every work item named there appears as an `inwardIssue` on a `Blocks` link, which _Jira_ shows as "is blocked by", and no other work item does. Fix anything that didn't save. Then save the work item's JSON, as the Jira tool returned it, and run `python3 scripts/check_work_item.py <work-item>.json` on it. It reads REST API ADF, and connector HTML or markdown. On a site other than `rheanne-mcintosh.atlassian.net`, pass `--field <id>=<name>` for each field ID that differs. Fix anything it lists.
6. Give the user the Epic's key and link. If they want the work items under it next, write each one with its own skill (`jira-user-story`, `jira-coding-task`, `jira-task`) with this Epic as the parent. If Scope has a `README` update, make sure one of them covers it: either its own Coding Task, done last, or the story that makes the `README` wrong, named in that story.

Any tool that can call the Jira REST API works: an Atlassian MCP connector (`createJiraIssue`, `editJiraIssue`, `getJiraIssue`) or `POST /rest/api/3/issue` and `PUT /rest/api/3/issue/{key}` directly. If no Jira tool is available, give the user the draft and the JSON payload from `references/adf.md` instead.

## Checklist before finishing

- It is really an Epic: several work items toward one outcome.
- The summary is Title Case, names the outcome and has no full stop; a patch or upgrade is named by its target version.
- The description is one sentence (up to three only when needed), with the application name in italics.
- Goal is one sentence stating the end state.
- Value is one paragraph, readable without coding knowledge, never "I" or "me".
- Scope and Out of Scope are bullet lists of phrases ending in full stops, with reasons given for what is left out.
- Every Exit Criterion is a checkable end state for the whole Epic.
- If the Epic makes the `README` wrong, updating it is in Scope and Exit Criteria, and in one of the work items if they were written too.
- Blockers and Notes are filled in, with `N/A.` when empty.
- Notes doesn't mention earlier, later or related work.
- Every blocker says why it blocks, and each one that is a work item or Epic has a matching "is blocked by" link.
- It has a colour: `dark_grey` for a yearly _Dependabot_ Epic, and one from `scripts/pick_colour.py` for any other.
- No Why, Definition of Done or Technical Decisions, and nothing from these sections in the description.
- `scripts/check_work_item.py` passes on the draft and on the read-back.
