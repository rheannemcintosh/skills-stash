---
name: finish-work-item
description: Finish off a work item once its pull request is merged, or an epic once all its work is done - check every criterion, tidy the pull request, then set the dates, assignee and Done status in Jira, and offer to archive the session. Use this skill whenever someone says "merged", "merged, update Jira", "update the Jira", "that's done" or "mark it as done", asks to finish or close an epic, says a finished work item has no dates or assignee, or asks for old work items or merged pull requests to be tidied up. Do not use it to merge a pull request, to open or write one (use pull-request), or to start work on a work item (use implement-work-item).
---

# Finish a Work Item

Merging isn't the end of the work. The pull request and the work item should both show what was done, when and by whom.

"Merged, update Jira" is the go-ahead for everything in Steps 3 and 4. It doesn't cover changing what the work item says, or anything on other work items.

## Step 1: Check it is merged

```
gh pr view <number or branch> --json number,title,state,createdAt,mergedAt,baseRefName,headRefName,body,assignees,labels
```

- **Not merged:** say so and stop. Never merge it yourself.
- **Merged into something other than `main`:** the work may not have reached `main`, which happens with stacked pull requests. Run `git fetch origin`, then check its changes are in `origin/main`. If they aren't, tell the user and stop.
- **More than one pull request for the work item:** finish it only when the last one is merged.
- **No pull request,** as for a Task: ask when it was started and finished, unless the user has said.

Several can be finished in one go. Do every step for each one.

**For an epic,** go to [Finish an epic](#finish-an-epic) instead.

## Step 2: Check the criteria

Read the work item from _Jira_ and compare its criteria with the pull request's checklist. For each one that isn't ticked:

1. **Check it now.** Many are left because they could only be checked after merging or deploying. Run it, try it, or read the finished result. If it is a set of instructions, reading the finished text is the check.
2. **If it is true,** it can be ticked.
3. **If it isn't true, or can't be checked,** leave it unticked and ask the user which they want:
   - finish the work, in a new work item if it is a separate piece
   - change the criterion in _Jira_, because the work rightly went another way
   - check it themselves

**Never tick something to make the list look finished.** The user saying they tested it counts as a check.

A Dependency Update has no criteria, so skip this step for one.

## Step 3: Tidy the pull request

Follow the `pull-request` skill's format, changing only what needs it:

- Tick what Step 2 showed to be true. Take out the sentence explaining unticked items if there are none left.
- Match any criterion that was changed in _Jira_.
- Leave only the coding agent in Notes. If another note says something a reader needs, move it into Work first. Keep any the user wrote or asked for.
- Assign it to the user, and add the epic's label, if either is missing.

**For a pull request _Dependabot_ opened,** only add the assignee and the epic's label. Nothing assigns it before this, as the workflow that names and labels it doesn't. Leave its description alone: it is _Dependabot_'s, and doesn't follow the format.

Otherwise, start from the description as it is now on _GitHub_, and run that skill's `scripts/check_pull_request.py` on the result.

## Step 4: Update the work item

| Field | Value | Field ID on `rheanne-mcintosh.atlassian.net` |
|---|---|---|
| Actual Start Date | The day the pull request was opened | `customfield_10157` |
| Actual End Date | The day it was merged | `customfield_10158` |
| Assignee | The user, if it is empty | `assignee` |
| Status | Done | A transition, not a field |

- On any other site, look the date fields up by name. If it has none, ask.
- _GitHub_'s times are in UTC. Turn them into the user's own time zone before taking the day, as a late-night merge can land on the wrong date.
- **Keep a date that is already there.** If it disagrees with the pull request, say so and ask.
- Start date and Due date are for epics. Leave them alone on anything else.
- Set the fields first and move it to Done last. If any criterion is still open from Step 2, ask before moving it.

Then read the work item back and check all four.

## Step 5: Look around it

Mention these in a line each, and do them only if the user says yes:

- **The epic:** every work item in it is now done, so it may be ready to finish too. See [Finish an epic](#finish-an-epic).
- **A local test copy** is still running for this branch. The `test-locally` skill stops it.
- **The branch or worktree** is no longer needed.
- **The pull request was for a skill** in the _Skills Stash_. `update-skills-stash` installs it.

## Step 6: Report back

Keep it short: the work item with its link, its dates, and anything not ticked or not done.

## Step 7: Offer to archive the session

Finished sessions pile up and hide the ones that still need attention. If your tool can archive a session, offer it once the work item reads back as Done, as a short question at the end of the report.

- **Wait for a yes, every time.** "Merged, update Jira" doesn't cover it. Say what archiving can remove: it may end this conversation and delete the session's worktree, including files _Git_ ignores, such as `.env` or a local database.
- **Don't offer it** if a criterion is still open, something from Step 5 is waiting for an answer, changes are uncommitted or unpushed, something is still running, or the session has other work left.
- **Archive, never delete.** An archived session can be reopened; a deleted one can't.
- **Do it last,** as nothing can run after a session archives itself.
- **If other sessions worked on it,** list them by name, and archive only the ones the user picks.

If your tool can't archive sessions, leave this step out.

## Finish an epic

An epic has no pull request, so its dates come from the work items in it. The user asking to finish the epic is the go-ahead for this. Finishing the last work item in it isn't.

1. **Check the work is finished.** List every work item in the epic. Each must be done or cancelled. If any isn't, name them and stop.
2. **Check its Exit Criteria,** the same way as in Step 2. If one isn't met, ask before going on.
3. **Set the fields:**

   | Field | Value | Field ID on `rheanne-mcintosh.atlassian.net` |
   |---|---|---|
   | Start date | The earliest Actual Start Date of its work items | `customfield_10015` |
   | Due date | The latest Actual End Date of its work items | `duedate` |
   | Assignee | The user, if it is empty | `assignee` |
   | Status | Done, last | A transition, not a field |

   - **Leave Actual Start Date and Actual End Date empty.** On an epic, Start date and Due date are the ones used.
   - Leave cancelled work items out when working out the dates. If a finished one has no dates, ask for them rather than guessing, and don't change that work item without a yes.
   - **Keep a date that is already there.** If it disagrees with the work items, say so and ask.
4. **Read the epic back,** then carry on from Step 6.

## Checklist before finishing

- The work is in `main`, not only in a merged pull request.
- Every tick was checked, and the user knows about anything still open.
- The pull request has its assignee, its epic's label and no stray notes.
- The dates come from the pull request or the user, in the user's time zone. An epic's come from its work items, and are its Start date and Due date.
- The work item was read back, and no other work item was changed.
- Archiving was offered only when nothing was left to do, and nothing was archived without a yes or deleted.
