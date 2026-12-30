---
name: create-jira-space
description: Create and set up a new Jira space for an app or repository in the browser, matching the existing spaces - company-managed, on the shared schemes, with the standard board and tabs - then clear up the unused schemes Jira creates along the way. Use this skill whenever someone asks to create, add or set up a Jira space or Jira project, says "new space for X, key Y", is starting a new app or repository that needs somewhere to track work, or wants an existing space brought into line with the others. Do not use it to create work items inside a space (use the Jira work item skills) or to create the GitHub repository (use create-github-repository).
---

# Create a Jira Space

Every repository gets its own Jira space, to see what to do next and track when work started and finished. The space comes **before** the GitHub repository.

Do the work yourself in the browser. Don't hand the user a list of steps unless you have no browser to use.

`references/screens.md` has the exact pages, buttons and names for every step, and how to get past the awkward ones. Read it before you start.

## Step 1: Check what you need

- **Name:** the app's name, such as _Todo Tally_. Ask if you don't have it.
- **Key:** the app's initials, such as `TT`. If the user gave none, use the initials and say so.
- **A browser signed in to Jira** as an admin. If it isn't signed in, open Jira and ask the user to sign in. Never enter their password.
- **The name and key aren't taken.** Look at the list of spaces first. If the space already exists, ask whether to bring it into line rather than making a second one.

The names in this skill are for `rheanne-mcintosh.atlassian.net`. On any other site, ask which space to copy, then read its schemes from its **Summary** page and use those instead.

Jira connectors usually can't create spaces or switch schemes, which is why this uses the browser. Use a connector for reading things back if you have one.

## Step 2: Create the space

Use the **Kanban** template. The space is **always company-managed**: team-managed spaces can't use the shared schemes.

Leave every optional setup screen as it is. Don't invite anyone or connect a repository.

## Step 3: Switch to the shared schemes

Switch these four, in this order:

| Setting | Scheme |
|---|---|
| Work types | `RM Work Item Type Scheme` |
| Workflow | `CCNEW: Software Simplified Workflow Scheme` |
| Screens | `RM Issue Type Screen Scheme` |
| Fields | `RM Field Scheme` |

**Switch schemes, never edit them.** Every space uses these four, so an edit changes all of them.

If the space already has work items, Jira may ask how to move them to the new work types or statuses. Stop and ask the user.

## Step 4: Set up the board

- **Name:** `<KEY> board`, with a small "b", such as `TT board`.
- **Sub-filter:** `worktype != Epic`. This keeps epics out of the columns.
- **Board filter:** `project = <KEY> ORDER BY Rank ASC`. It must let every work type through, because the Timeline only lists epics that the board filter includes. Leave epics out with the sub-filter, never here. Set the sub-filter first, so epics don't show up as cards in between.
- **Columns**, in this order:

  | Column | Status |
  |---|---|
  | Backlog | Idea |
  | To Do | To Do |
  | In Progress | In Progress |
  | Testing | Testing |
  | Done | Done |
  | Cancelled | Cancelled |

  **Backlog** here is the space Jira keeps away from the board, which some screens call **Kanban backlog**. A new board also has an ordinary column called Backlog, which has to go.

- **Tabs**, in this order: Summary, Backlog, Kanban board, Timeline, List. Remove the rest.
- **Swimlanes:** None.
- **Time zone:** London. This is the system default, so leave **Region** on **System default**.
- **Scrolling:** Whole board.

Then turn **Standups in Jira** off in the space's **Features**. New spaces start with it on.

A new space should already have the right name, swimlanes, time zone and scrolling, but check them. An older space may not.

Never select **Simplify workflow**, and never rename, delete or create a status while setting up the columns: the workflow and its statuses are shared with the other spaces.

## Step 5: Check it

Read the settings back rather than trusting that each click worked:

- The space's **Summary** page lists all four schemes from Step 3.
- The board's columns, their order, their statuses and the sub-filter match Step 4. Use a connector's board configuration if you have one, otherwise reload the board settings.
- The board filter matches Step 4. A board configuration may only give the filter's number, so read the query itself in the board settings.
- If the space has epics, the **Timeline** tab lists them all and the board's columns show none.
- The tabs are right after reloading the board.
- The board's name, swimlanes, time zone and scrolling match Step 4, and Standups is still off after reloading. The connector doesn't show the last four, so check them in the browser.

Fix anything that differs, then check again. Don't start Step 6 until all of it matches.

## Step 6: Clear up what Jira created

Creating the space also creates its own schemes, workflow and screens, which nothing uses after Step 3. There are normally 10, named after the new key.

1. **Find them.** Look through the six admin pages in `references/screens.md`.
2. **Check each one is unused.** It must be named after the new key and have no space against it.
3. **List them by name and ask the user for a clear yes.** Say that deleting them can't be undone. Do this every time, even if they asked for the clean-up at the start.
4. **Delete them** in the order in `references/screens.md`. Read the name on every confirmation page before accepting it.
5. **Check again:** none are left, and the space's Summary page still lists the four shared schemes.

Only delete what the user said yes to. If you see leftovers from other spaces, mention them and leave them alone.

**Never delete the `CCNEW` workflow or workflow scheme.** They look like leftovers, but every space uses them.

## Step 7: Report back

Give the user the link to the board, and say what matched, what you deleted and anything you couldn't check.

Then offer the setup epic and its work items, which are the same for every project, using the `set-up-project-epic` skill. Don't create them without a yes.

If the repository doesn't exist yet, offer to create it with the `create-github-repository` skill, which also connects it to Jira.

## Checklist before finishing

- The space is company-managed, with the right name and key.
- Summary lists all four shared schemes, and none were edited.
- The board's name, columns, board filter, sub-filter, tabs, swimlanes, time zone and scrolling match Step 4.
- Standups is off.
- Everything deleted was named after the new key, unused, and agreed by the user.
- Nobody was invited, and no work items were created without a yes.
