---
name: jira-bug
description: Write and create a Jira Bug work item, the type used for something that is broken and needs fixing, such as a page that errors, a test that fails, a workflow that ends red or a feature that does the wrong thing. Use this skill whenever someone asks for a Bug, a "bug for X", a ticket for something broken, or pastes an error, a failing run or a "this doesn't work" report they want tracked in Jira. Do not use it for new behaviour that never existed (a User Story or Coding Task), for setup with no pull request (a Task), or for a Dependabot pull request (a Dependency Update).
---

# Jira Bug

A **Bug** is something that **used to work, or should work, and doesn't**. The fix ends in a pull request, but the work item records the problem rather than the fix: how to see it, what should happen and what happens instead.

Every Bug has a **summary**, a **one-sentence description**, and five fields filled in separately: **Replication Steps**, **Expected Behaviour**, **Actual Behaviour**, **Blockers** and **Notes**. None of these go in the description as headings. A Bug has **no Why, Definition of Done, Technical Decisions or acceptance criteria table**.

`references/examples.md` has finished Bugs to copy the shape and tone from. `references/adf.md` has the exact ADF for each field. `scripts/check_work_item.py` checks a draft's layout against the rules for this type in `scripts/rules.json`.

## Step 1: Check it is a Bug

Ask: **is something broken, compared with what it should already do?**

- **Yes:** it is a Bug. Carry on.
- **No, it is new behaviour a user can see or do:** it is a **User Story**, even if someone calls the missing feature a bug.
- **No, it is technical work with nothing broken** (a refactor, an upgrade, a new workflow): it is a **Coding Task**.
- **No, it needs no pull request** (a setting, an account, a key): it is a **Task**.
- **It is a pull request opened by _Dependabot_:** it is a **Dependency Update**. A Dependabot run that fails is still a Bug.

If it is not a Bug, say which type it is and stop. If it is unclear, ask rather than guess.

## Step 2: Gather what's missing

Before drafting, make sure you know:

- the **space key** (e.g. `CC`, `LL`) and the **application name** (e.g. _Calendar Cockpit_);
- the **parent epic**, if there is one;
- **how to see it happen**: where to go and what to do, from a clean start;
- **what should happen**, and **what happens instead**, with the exact error message, status code or failing step.

If there is a log, a screenshot or a failing run, read it for the exact wording. Ask for anything you can't work out. Don't guess at the cause: a wrong cause in a Bug sends the fix the wrong way, and the cause belongs in the pull request once it is known.

## Step 3: Write the summary

- **Title Case**, no full stop, **stating the symptom**: what is broken, not the fix. `Passkey Removal Fails on SQL Server`, `Dependabot Cannot Resolve Composer Updates`, `Bootstrap Tests Fail in an App With a Different Icon`.
- Don't start with "Fix": the summary should read as the bug itself.
- Name where it happens when it only happens somewhere (`on SQL Server`, `in an App With a Different Icon`).
- Product names keep their own capitals (`SQL Server`, `GitHub`), but no italics or code marks in the summary.

## Step 4: Write the description

**One sentence** saying what is broken and what that stops someone doing: `Removing a passkey from the Security settings page in _Calendar Cockpit_ fails on _SQL Server_, so a lost device's passkey can't be taken off the account.`

- Put the **application name in italics** every time it appears. Italicise other product and service names the same way (`_GitHub_`, `_Dependabot_`, `_SQL Server_`).
- Commands, file names, packages and other literal values go in code marks: `` `composer.json` ``, `` `laravel/framework` ``.
- Mention another work item as a link: `[CC-117](https://<site>.atlassian.net/browse/CC-117)`.
- Older Bugs in the `LL` space put `### Replication Steps` and `### Acceptance Criteria` inside the description. Never do that: each goes in its own field, and a Bug has no acceptance criteria.

## Step 5: Fill the fields

### Replication Steps

A **numbered list** of what to do to see the bug, from a clean start, so someone who has never seen it can make it happen.

- One action per step, as an instruction ending in a full stop: `Sign in and open the Security settings page.`
- Give the exact versions, settings or data that make it happen when they matter (`with laravel/framework 13.35.0 and laravel/wayfinder 0.1.22`).
- **Stop at the action that goes wrong.** What happens next goes in Actual Behaviour, not in a "See that…" step.

### Expected Behaviour

One paragraph on **what should happen** after the last step, from the user's or the reader's point of view: `The passkey is deleted and the Security settings page shows the remaining passkeys.`

- Describe the behaviour, never the fix. No class names, settings or code changes: those come out in the pull request.
- Keep it to what should be seen, so it can be checked by following the steps again once the fix is merged.

### Actual Behaviour

One paragraph on **what happens instead**, with the exact error, status code, message or failing step in code marks: `The page shows a `403 Forbidden` error and the passkey is still listed.`

- Quote errors word for word.
- Say how far it gets when that matters (`the run fails at the Azure login (OIDC) step`).
- If the cause is already known for certain, it can go in Notes, not here.

### Blockers

A bullet list of what the fix is waiting for, **each with the reason it blocks**, so anyone can tell when it no longer does: `[TT-12](…) needs to be merged first, because it adds the table this page reads from.` If nothing, a single bullet: `N/A.`

When the blocker is another work item, link its key here and also add a _Jira_ link between the two (Step 6). The two must match. Anything else, such as waiting for a weekly pull request, stays as text only.

### Notes

A bullet list of anything useful that fits nowhere else: a known cause, a workaround, the run or log where it was seen, other places that may have the same bug. When nothing is known yet, a single bullet: `N/A.`

**Never use Notes for related work**, such as what this follows, what it builds on or what comes next. It doesn't help anyone do the work. Something that has to be finished first goes in Blockers, and only there. Leave the rest out.

### Leave these alone

- A Bug has **no Why, Definition of Done or Technical Decisions**. Don't fill them even where the screen shows them.
- **Actual Start Date** and **Actual End Date** are filled in when the work is done, not when the Bug is created.
- Never change the Bug's **status**. The owner moves it themselves.

## Step 6: Show the draft, then create it

1. **Check the draft, then show it.** Write the draft as markdown laid out like `references/examples.md`, save it to a file and run `python3 scripts/check_work_item.py <draft>.md` from this skill's folder. It needs only _Python_ 3, with nothing to install. Fix everything it lists and run it again until it passes, then show the draft to the user: the summary, the description and each field as markdown. Wait for their go-ahead or changes.
2. **Create the work item** with issue type `Bug` in the given space, with the summary, the description (markdown is fine for one sentence) and the parent epic if there is one.
3. **Fill the five fields** on the new work item, each as its own ADF document (see `references/adf.md`). On the `rheanne-mcintosh.atlassian.net` site the field IDs are:

   | Field | ID |
   |---|---|
   | Replication Steps | `customfield_10190` |
   | Expected Behaviour | `customfield_10191` |
   | Actual Behaviour | `customfield_10192` |
   | Blockers | `customfield_10123` |
   | Notes | `customfield_10124` |

   On any other site, look the fields up by name in the Bug type's create metadata first (`GET /rest/api/3/issue/createmeta/{space}/issuetypes/{id}`): IDs differ between sites. If Replication Steps, Expected Behaviour or Actual Behaviour isn't on the Bug screen, stop and tell the user the field needs adding in _Jira_ first. Don't fall back to putting them in the description.

4. **Link the blockers.** For each work item in Blockers, add a _Jira_ link of type `Blocks`, so this work item shows "is blocked by" the other. **The blocker is always the inward issue, and this work item the outward one:**
   - _Atlassian_ connector: `executeWrite` with the operation `createJiraIssueLink` and the inputs `linkType: "Blocks"`, `inwardIssue: "<blocker>"`, `outwardIssue: "<this work item>"`.
   - REST API: `POST /rest/api/3/issueLink` with `{ "type": { "name": "Blocks" }, "inwardIssue": { "key": "<blocker>" }, "outwardIssue": { "key": "<this work item>" } }`.

5. **Read it back** with those field IDs and check every field has content, the description is still one sentence, and the names are still in italics. Fix anything that didn't save. Then save the work item's JSON, as the Jira tool returned it, and run `python3 scripts/check_work_item.py <work-item>.json` on it. It reads REST API ADF, and connector HTML or markdown. On a site other than `rheanne-mcintosh.atlassian.net`, pass `--field <id>=<name>` for each field ID that differs. Fix anything it lists. Read its links too (`getJiraIssue` with `view: "evidence"`, or the `issuelinks` field): the work items shown as "is blocked by" must be exactly the ones in Blockers. If one is missing, add it. If one is the wrong way round or shouldn't be there, tell the user, as the connector may not be able to remove it.
6. Give the user the work item's key and link.

Any tool that can call the Jira REST API works: an Atlassian MCP connector (`createJiraIssue`, `editJiraIssue`, `getJiraIssue`) or `POST /rest/api/3/issue` and `PUT /rest/api/3/issue/{key}` directly. If no Jira tool is available, give the user the draft and the JSON payload from `references/adf.md` instead.

## Checklist before finishing

- It is really a Bug: something that should work and doesn't.
- The summary is Title Case, states the symptom, doesn't start with "Fix" and has no full stop.
- The description is one sentence, with the application name in italics.
- Replication Steps is a numbered list, one action per step, stopping at the action that goes wrong.
- Expected Behaviour says what should be seen, with nothing about the fix.
- Actual Behaviour quotes the error or failure exactly.
- Blockers and Notes are filled in, with `N/A.` when empty.
- Notes doesn't mention earlier, later or related work.
- Every blocker says why it blocks, and each one that is a work item is also linked as "is blocked by".
- No Why, Definition of Done, Technical Decisions or acceptance criteria, and nothing from these fields in the description.
- `scripts/check_work_item.py` passes on the draft and on the read-back.
