---
name: jira-user-story
description: Write and create a Jira User Story work item, the type used for work that gives a user something new they can see or do, such as a new page, view, button, form field, setting or piece of history. Use this skill whenever someone asks for a User Story, a "story for X", "as a user I want…", or a ticket for a feature or change a user would notice. Do not use it for technical work with no direct user value (a Coding Task if it ends in a pull request, a Task if not), or for fixing something broken (a Bug).
---

# Jira User Story

A **User Story** is work that gives the **user something new they can see or do**. It is written entirely from the user's side: what they want, why, and how they will know it works. **Nothing technical goes in a User Story.**

Every User Story has a **summary**, a **one-sentence description**, and five fields filled in separately: **Why**, **User Stories**, **Acceptance Criteria**, **Blockers** and **Notes**. A User Story has **no Definition of Done and no Technical Decisions**.

`references/examples.md` has finished User Stories to copy the shape and tone from. `references/adf.md` has the exact ADF for each field. Get the Acceptance Criteria table exactly right: it is the field most often broken. `scripts/check_work_item.py` checks a draft's layout against the rules for this type in `scripts/rules.json`.

## Step 1: Check it is a User Story

Ask: **will a user notice this, and be able to see or do something new?**

- **Yes:** it is a User Story. Carry on.
- **It fixes something that used to work, or should have:** it is a **Bug**.
- **No, it is technical groundwork** (a table, an API integration, a refactor): it is a **Coding Task**, or a **Task** if there is no pull request. If the story needs that groundwork, it goes in its own work item, and the story's Blockers waits on it.

If the request mixes the two, split it: the user-facing part is the story, the technical part a Coding Task. If it is unclear, ask rather than guess.

## Step 2: Gather what's missing

Before drafting, make sure you know:

- the **space key** (e.g. `CC`) and the **application name** (e.g. _Calendar Cockpit_);
- the **parent epic**, if there is one;
- **who the user is** in this story, and what they're doing when they need it;
- the rules the user will meet: limits, what's optional, what happens when something goes wrong, what other users can't see.

If the app is to hand, look at the screens the story touches so the criteria use the names the user sees. Ask for any rule you can't work out. Don't invent limits, wording or behaviour: the criteria are what the work is checked against.

## Step 3: Write the summary

- **Title Case**, no full stop, starting with what **the user does**: `Add a Description to a Category`, `See the Changes Made to a Sub-Category`, `View a Day's Calendar Items as Blocks Placed to the Minute`, `Add the Starter Categories From an Empty Categories Page`.
- Use the words the user sees in the app, not the names in the code.
- No italics or code marks in the summary.

## Step 4: Write the description

**One sentence** saying what the user gets, in plain words:

- `The user can give each of their categories a short description of what it is for, so they can see it at a glance and _Calendar Cockpit_ knows more about it than just its name.`
- `Shows a history of the changes made to each sub-category in _Calendar Cockpit_.`

Put the **application name in italics** every time it appears, and other product names the same way (`_Jev_`). No code marks, file names or technical terms.

## Step 5: Fill the fields

### Why

One paragraph on the value **to the user**, readable by anyone. Say what is hard, missing or easy to get wrong today, and what this changes. Third person or passive: never "I" or "me". Keep it short: two or three sentences is normal.

### User Stories

A bullet list, **one bullet per story**. Most items have one; add another when the work serves a second need or a second kind of user (CC-69, CC-58). Each bullet is **one paragraph** with a hard break between its three parts, the keywords in bold:

> **As a** user managing my categories,
> **I want to** describe what each one is for,
> **So that** I can see what belongs in it, and my calendar items are matched to the right one.

- Make the user specific when it helps: "a user managing my sub-categories", "a new user with no categories".
- Write the want in the user's own words, and the "so that" as the real reason, not a restatement of the want.
- `**I want**` without "to" is fine when it reads better ("**I want** each calendar item drawn exactly as long as it really is").

### Acceptance Criteria

**One table**, two columns with bold headers, **Acceptance Criteria** and **Notes / Mockups**, with _Jira_'s number column turned on. Don't add a number column of your own. One row per criterion.

**The criterion cell** has **one paragraph for each keyword**:

> **GIVEN** I'm creating or editing a category
>
> **WHEN** I enter a description and save
>
> **THEN** the description is saved with the category.

- **GIVEN**, **WHEN**, **THEN** in bold capitals, each starting its own paragraph. **AND** is optional, in its own paragraph, after THEN (or after GIVEN for a second condition).
- Write in the **first person**, as the user: "I'm on…", "I click…", "I see…".
- Use concrete examples where they make the rule clear: `a calendar item from 09:07 to 09:23`, `"120 / 255"`.
- End the criterion with a **full stop**.
- Never put GIVEN, WHEN and THEN on one line, or in one paragraph with line breaks.

**The notes cell** is a **bullet list**: a bullet saying **NOTE:** in bold, with each note as a bullet nested under it. Most cells have one note:

> * **NOTE:**
>   * Plain text, up to 255 characters.

When there's nothing to add, it is a single bullet, `N/A.`, with no **NOTE:**. Each note is one or more short sentences ending in a full stop. Use the cell for the detail a builder needs that isn't the rule itself: where something appears, limits, the exact wording or format, what existing data does, and links to other work items.

Stories written before this layout stay as they are. Don't change one unless the user asks.

**Cover more than the happy path.** Between them, the rows usually cover:

1. the main thing the user can now do;
2. what is optional, and what leaving it empty does;
3. changing or clearing it afterwards;
4. limits and what the user is told when they hit one;
5. what happens when something slips past the screen, or two tabs disagree;
6. empty states (no items yet, nothing to show);
7. other users: what they **can't** see or do;
8. accessibility, such as keyboard focus and what a screen reader hears;
9. knock-on effects elsewhere in the app, such as history entries.

Only include the rows that apply. Each row tests one thing.

**Nothing technical.** No table or column names, classes, routes, API calls, `.env` keys or status codes, in any field. Describe what the user sees. Naming an outside source the user would recognise ("Results come from TMDB") is fine.

### Blockers

A bullet list of what the story is waiting for, **each with the reason it blocks**, so anyone can tell when it no longer does: `[CC-119](…) needs to be merged first, because it records the changes this history shows.` If nothing, a single bullet: `N/A.`

When the blocker is another work item, link its key here and also add a _Jira_ link between the two (Step 6). The two must match. Anything else, such as waiting for a weekly pull request, stays as text only.

### Notes

A bullet list of anything useful that fits nowhere else, such as a link to where an idea or a figure came from. Otherwise a single bullet: `N/A.`

**Never use Notes for related work**, such as what this follows, what it builds on or what comes next. It doesn't help anyone do the work. Something that has to be finished first goes in Blockers, and only there. Leave the rest out.

### Leave these alone

- A User Story has **no Definition of Done or Technical Decisions**. Leave those fields empty.
- **Actual Start Date** and **Actual End Date** are filled in when the work is done (the day the pull request is opened and the day it is merged), not when the story is created.
- Never change the story's **status**. The owner moves it themselves.

## Step 6: Show the draft, then create it

1. **Check the draft, then show it.** Write the draft as markdown laid out like `references/examples.md`, save it to a file and run `python3 scripts/check_work_item.py <draft>.md` from this skill's folder. It needs only _Python_ 3, with nothing to install. Fix everything it lists and run it again until it passes, then show the draft to the user: the summary, the description, each field as markdown, and the Acceptance Criteria as a table. Wait for their go-ahead or changes.
2. **Create the work item** with issue type `User Story` in the given space, with the summary, the description (markdown is fine) and the parent epic if there is one.
3. **Fill the five fields** on the new work item, each as its own ADF document (see `references/adf.md`). Always send the Acceptance Criteria table as **ADF**: a markdown table loses the paragraphs and bullets inside its cells. On the `rheanne-mcintosh.atlassian.net` site the field IDs are:

   | Field | ID |
   |---|---|
   | Why | `customfield_10111` |
   | User Stories | `customfield_10120` |
   | Acceptance Criteria | `customfield_10121` |
   | Blockers | `customfield_10123` |
   | Notes | `customfield_10124` |

   On any other site, look the fields up by name in the User Story type's create metadata first: IDs differ between sites.

4. **Link the blockers.** For each work item in Blockers, add a _Jira_ link of type `Blocks`, so this work item shows "is blocked by" the other. **The blocker is always the inward issue, and this work item the outward one:**
   - _Atlassian_ connector: `executeWrite` with the operation `createJiraIssueLink` and the inputs `linkType: "Blocks"`, `inwardIssue: "<blocker>"`, `outwardIssue: "<this work item>"`.
   - REST API: `POST /rest/api/3/issueLink` with `{ "type": { "name": "Blocks" }, "inwardIssue": { "key": "<blocker>" }, "outwardIssue": { "key": "<this work item>" } }`.

5. **Read it back** with those field IDs. Check every field has content, and that in the Acceptance Criteria each **WHEN** and **THEN** starts its own paragraph and the notes are nested bullets. If the tool can return HTML, ask for it (`responseContentFormat: "html"` in the Atlassian connector): its markdown puts each cell on one line, so the script can only say it can't tell whether the layout is right. Fix anything that didn't save. Then save the work item's JSON, as the Jira tool returned it, and run `python3 scripts/check_work_item.py <work-item>.json` on it. It reads REST API ADF, and connector HTML or markdown. On a site other than `rheanne-mcintosh.atlassian.net`, pass `--field <id>=<name>` for each field ID that differs. Fix anything it lists. Read its links too (`getJiraIssue` with `view: "evidence"`, or the `issuelinks` field): the work items shown as "is blocked by" must be exactly the ones in Blockers. If one is missing, add it. If one is the wrong way round or shouldn't be there, tell the user, as the connector may not be able to remove it.
6. Give the user the work item's key and link.

Any tool that can call the Jira REST API works: an Atlassian MCP connector (`createJiraIssue`, `editJiraIssue`, `getJiraIssue`) or `POST /rest/api/3/issue` and `PUT /rest/api/3/issue/{key}` directly. If no Jira tool is available, give the user the draft and the JSON payload from `references/adf.md` instead.

## Checklist before finishing

- It is really a User Story: the user can see or do something new.
- The summary is Title Case, starts with what the user does, and has no full stop.
- The description is one sentence, with the application name in italics.
- Why is one paragraph, third person, about the value to the user.
- Every User Stories bullet has bold **As a** / **I want to** / **So that**, separated by hard breaks.
- The Acceptance Criteria table has its number column on and exactly two columns with bold headers.
- Every criterion is in the first person, with **GIVEN** / **WHEN** / **THEN** (and any **AND**) in their own paragraphs, ending in a full stop.
- Every notes cell is a **NOTE:** bullet with its notes nested under it, or a single `N/A.` bullet.
- The criteria cover more than the happy path.
- Nothing technical in any field, and no Definition of Done or Technical Decisions.
- Blockers and Notes are filled in, with `N/A.` when empty.
- Notes doesn't mention earlier, later or related work.
- Every blocker says why it blocks, and each one that is a work item is also linked as "is blocked by".
- `scripts/check_work_item.py` passes on the draft and on the read-back, with nothing it can't tell.
