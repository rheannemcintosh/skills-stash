---
name: implement-work-item
description: Take a Jira work item from its description to finished work the user can try - read it, assign it to the user and move it to In Progress, ask what is unclear, agree the approach, name the branch, build and test it, then stop for the user before a pull request. Use this skill whenever someone says "implement TT-12", "do TT-12", "start TT-12", "work on this ticket" or gives a work item's key or link to be built. Do not use it to write or change a work item (use the Jira work item skills), to answer a question about one, or to finish one that is already merged (use finish-work-item).
---

# Implement a Work Item

Do what the work item asks, no more and no less, **with the user's answers rather than your guesses**. There are two places to stop for them: before building, if anything is unclear, and before the pull request.

## Step 1: Read it

Read the whole work item in _Jira_: its type, criteria, technical decisions, blockers, notes and comments. Then read its epic, and any work item it links to or depends on.

Then look at the code it touches, and how the project already does similar things.

Stop and tell the user if:

- a blocker, or work it depends on, isn't done
- it is already done, or a branch or pull request exists for it

### Start it in _Jira_

If nothing above stopped you, update the work item now, before any questions or building, so the board shows it is being worked on:

1. **Assign it to the user.** If it is assigned to someone else, ask before changing it, and before going any further.
2. **Move it to In Progress.** This is a transition, not a field. If it is already there, or further along, leave it. If the space has no status called In Progress, ask which one to use.
3. **Read it back** and check both saved. If _Jira_ refuses either, tell the user and carry on with the work.

Being asked to start the work is the go-ahead for both. The _Jira_ work item skills say never to change the status, but that is about creating a work item, not starting one. Leave its dates and its epic alone, as `finish-work-item` sees to those.

If the user only wants a plan, or to talk it through, it hasn't been started, so change nothing.

**For a Task,** which has no pull request, do this too, then help with the steps instead of following the rest of this skill. Leave anything that needs the user's account or keys to them.

## Step 2: Ask before building

List what the work item leaves open: a criterion that could mean two things, a missing decision, something the code contradicts, or a criterion that belongs to a different work item.

- **Ask about anything that would change what gets built,** all in one go, with what you'd suggest for each. Wait for the answers.
- **Don't ask what the code or the work item already answers.** For small choices, follow what the project does and mention it at the end.
- **For a Product work item, always ask.** The thinking in it is the user's. Ask for their views on each part of the Desired Outcome before drafting, and work through it with them.

Then give the approach in a few lines: what changes, in what order, and what is left out. If it is large or hard to undo, wait for a yes. If it is small and nothing was unclear, carry on.

If an answer changes a criterion or a decision, offer to update the work item so it still matches the work.

## Step 3: Name the branch

Use the `name-branch` skill before the first commit. Start from the latest `main`, unless the work depends on another open branch. If it does, tell the user it will be stacked, as it must be merged in order.

## Step 4: Build it

- Work through the criteria one at a time, with an automated test for each where the project has tests.
- Follow the project's own style and tools. Don't add a package without saying so.
- **Keep to the work item.** Raise anything else you notice at the end, rather than fixing it here.
- If something turns out differently from what was agreed, stop and say so.

Run the tests for what you changed as you go, then the project's full checks once at the end. If the full run is very slow, or seems stuck, look into why rather than waiting.

## Step 5: Let the user try it

Go through every criterion and check it yourself. Then:

- **If there is something to see or use,** hand it over with the `test-locally` skill.
- **If there isn't,** say what changed and how you checked it.
- **If it is a document,** show it to them.

**Stop here.** Don't open a pull request until the user is happy, unless they already asked for one. Expect changes, and make them on the same branch.

## Step 6: Put it up

When they say so, commit with the `commit-format` skill and open the pull request with the `pull-request` skill.

Leave the merge to the user. When they say it is merged, use `finish-work-item`.

## Checklist before finishing

- The work item was assigned to the user and moved to In Progress before the work began.
- Everything unclear was asked before building, and the answers were followed.
- Every criterion is met and was checked, or the user knows which isn't.
- Nothing outside the work item was changed.
- The user has tried it, or said they don't need to, before the pull request was opened.
