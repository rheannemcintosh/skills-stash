---
name: set-up-project-epic
description: Create the standard first epic for a new project in Jira, with the same work items under it every time - creating the Jira space and GitHub repository, connecting them, the repository details and labels, the README and Dependabot, plus deploying for web applications. Use this skill whenever someone starts a new project, app or repository and wants its setup tracked, asks for the "setup epic", the "initial epic" or the "usual first work items", or has just created a Jira space and it is still empty. Do not use it for any other epic (use jira-epic), to create the Jira space itself (use create-jira-space), or to do the setup work.
---

# Set Up Project Epic

Every new project starts with the **same epic and the same work items**. The wording is fixed in `references/template.md`, and `scripts/render_epic.py` fills in the project's details. **Never write or reword these work items yourself:** if the wording is wrong, the template needs changing, so every later project gets the fix.

| Work item | Type | Used for |
|---|---|---|
| The setup epic | Epic | Every project |
| Create the Jira space | Task | Every project |
| Create the GitHub repository | Task | Every project |
| Connect GitHub to the Jira space | Task | Every project |
| Edit the repository details | Task | Every project |
| Clear out the default GitHub labels | Task | Every project |
| Write the README | Coding Task | Every project |
| Deploy the application | Task | Web applications |
| Add Dependabot and its Jira workflow | Coding Task | Everything else |
| Create the year's Dependabot epic | Task | Every project |
| Add the Jira sign-in as Dependabot secrets | Task | Every project |

## Step 1: Get the details

- **Name:** the project's name, such as _Todo Tally_.
- **Key:** the Jira space's key, such as `TT`.
- **Repository:** the name in lowercase with hyphens, such as `todo-tally`, unless the user says otherwise.
- **Web application or not:** a web application is one started from the `laravel-launchpad` template. Everything else is not.

Use what the conversation already says, and ask only for what is missing. Don't guess whether it is a web application.

## Step 2: Check the space

- **The space exists.** If it doesn't, use `create-jira-space` first.
- **It has no setup epic yet.** List the space's work items. If any match the ones in the template, by summary, tell the user and create only the missing ones, under the epic that is already there. Never make a second setup epic. `Create the Dependabot Epic for <year>` counts as there whatever its year, as the setup only needs the first one.

## Step 3: Show the draft

From this skill's folder, run:

```bash
python3 scripts/render_epic.py --name "Todo Tally" --key TT --web-app
```

Use `--other` instead of `--web-app` for anything else, and `--repo` if the repository's name differs. The _Dependabot_ epic's year is the current one, so only pass `--year` if the user wants another. In late December, ask which year they need. It needs only _Python_ 3.

Show the user the epic and the list of work items, with the full draft if they want it. Wait for a clear yes before creating anything. If they want an item left out or changed for this project, do that, and ask whether the template should change too.

## Step 4: Create them

Run the same command with `--json` to get each work item's `type`, `summary`, `description` and `fields`. Add `--item 1` for the epic, `--item 2` for the next, and so on, to take them one at a time.

1. **Create the epic** first, and note its key. Give it a colour as the `jira-epic` skill's Colour section says, in the "Issue colour" field, `customfield_10017`, and check it saved. It is never `grey` or `dark_grey`.
2. **Create each work item in order**, with the epic as its parent. The order is roughly the order the work is done in.
3. **Fill in the fields**, using each value in `fields` exactly as printed. Each is a complete ADF document. With the REST API they can go in the create request. With an MCP connector, create the work item first, then set them in an edit.

The field IDs are for `rheanne-mcintosh.atlassian.net`. On another site, look the fields up by name and pass `--field <id>=<name>` for each.

If something fails part way, go back to Step 2 and create only what is missing.

Leave the dates, the assignee and the **status** alone, even for work that is already done, such as creating the space. The owner moves work items themselves.

If no Jira tool is available, give the user the draft and the JSON instead.

## Step 5: Check them

Read every work item back. Each needs the right type, the epic as its parent, and content in every field that matches the draft. The epic needs its colour. If the `jira-epic`, `jira-task` and `jira-coding-task` skills are installed, save each work item's JSON and run that type's `scripts/check_work_item.py` on it. Fix anything that differs.

## Step 6: Report back

Give the user the epic's link and the work items' keys. Say which are already done, so they can move them.

Also offer to write the `Dependabot Updates for YYYY` epic with `jira-epic`, which is what the `Create the Dependabot Epic for YYYY` Task is for. It needs to exist before the Jira sign-in is added, because the workflow doesn't create it and files updates without an epic until it is there. Only the Task is part of the setup epic. The yearly epic is separate and never goes under it, because there is a new one every year.

## Changing the template

Edit `references/template.md`, which explains its own layout, then run the _Skills Stash_ tests. They check every work item against its type's format rules:

```bash
python3 -m unittest discover -s tests
```

Keep the table at the top of this file in step.

## Checklist before finishing

- There is one setup epic in the space, and no duplicates under it.
- The epic has a colour, which isn't either grey.
- Every work item has the epic as its parent, and its wording came from the script.
- Every field was read back and has content.
- No status, date or assignee was set.
- Nothing was created without a yes.
