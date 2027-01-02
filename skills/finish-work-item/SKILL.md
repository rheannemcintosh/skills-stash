---
name: finish-work-item
description: Finish off a work item once its pull request is merged, or an epic once all its work is done - check every criterion, tidy the pull request, then set the dates, assignee and Done status in Jira, clear the blockers it leaves behind, remove the merged branch, and offer to archive the session. Use this skill whenever someone says "merged", "merged, update Jira", "update the Jira", "that's done" or "mark it as done", asks to finish or close an epic, says a finished work item has no dates or assignee, or asks for old work items or merged pull requests to be tidied up. Do not use it to merge a pull request, to open or write one (use pull-request), or to start work on a work item (use implement-work-item).
---

# Finish a Work Item

Merging isn't the end of the work. The pull request and the work item should both show what was done, when and by whom.

"Merged, update Jira" is the go-ahead for everything in Steps 3 to 6, including removing blocker links and the merged branch. The only change it covers on other work items is taking this one out of their blockers. It doesn't cover changing anything else a work item says.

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
- Take out anything in the description about what the change builds on or follows, or what to merge first, unless the user wrote or asked for it. Leave the criteria as they are.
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

## Step 5: Clear the blockers

Do this only once the work item reads back as Done. Until then, other work is still waiting for it.

A blocker is recorded in two places, and both need clearing: the **Blockers** field (`customfield_10123` on `rheanne-mcintosh.atlassian.net`) and _Jira_'s **Blocks** links. A Dependency Update has no Blockers field, so for one, only the links matter.

**On this work item,** nothing is waiting any more:

1. Check that everything in its Blockers and its "is blocked by" links is done. If something isn't, or you can't tell, ask the user and leave this work item's blockers alone until they answer.
2. Set Blockers to a single bullet, `N/A.`
3. Remove its "is blocked by" links.

**On each work item that was waiting for it:**

1. Find them all. Look at this work item's "blocks" links, and search for its key in the field too, as one may be recorded without the other: `cf[10123] ~ "\"TT-12\""`.
2. Take only this work item out of the Blockers text. Leave any others and their reasons, even when they share a sentence: "TT-12 and TT-14 need to be merged first, because…" becomes "TT-14 needs to be merged first, because…". If none are left, use a single bullet, `N/A.`
3. Remove the link between the two.
4. Change nothing else on it, including its status.

**To remove a link,** read it first, as it can't be restored. Each entry in a work item's `issuelinks` has the link's `id`, its type and the other work item's key. Check that the type is Blocks and the two keys are the ones you expect, then call `DELETE /rest/api/3/issueLink/{id}`. Never remove any other type of link.

The _Atlassian_ connector had no operation for this when it was last checked, only one for creating links. Search its `discover` tool in case there is one now. If there isn't, and you have no signed-in way to call the REST API, still update the Blockers text, then list the links for the user to remove by hand. Don't ask for an API token.

Read each changed work item back.

## Step 6: Remove the merged branch

Remove the branch of the pull request being finished, on _GitHub_ and locally, and no other. Skip this step if there was no pull request.

**First check it is safe.** With `TT-12` as the branch:

```
git fetch origin
gh pr list --state open --head TT-12
gh pr list --state open --base TT-12
git log --oneline origin/main..origin/TT-12
git log --oneline origin/main..TT-12
```

All four lists must be empty. An error from `gh` or `git` isn't an empty list, except that a branch which is already gone needs no check. Leave the branch, and tell the user why, if:

- **An open pull request uses it,** as its head or its base. _GitHub_ closes a pull request when its base is deleted, which would break stacked work.
- **It has commits that aren't in `origin/main`.** Being merged into another branch isn't enough. A squash or rebase merge also looks like this, as its commits are rewritten.
- **It is `main`,** which is never removed.

**Then remove the local branch.** See where it is checked out with `git worktree list`:

| The branch is | Do this |
|---|---|
| Not checked out anywhere | `git branch -d TT-12` |
| Checked out in the main checkout, with nothing uncommitted | `git switch main`, `git merge --ff-only origin/main`, then `git branch -d TT-12` |
| Checked out in the main checkout, with uncommitted changes | Leave it and tell the user |
| Checked out in the worktree this session runs in | Leave the worktree and the branch, as Step 9 deals with them |
| Checked out in another worktree, or in use by another session | Leave it and tell the user |

Use `-d`, never `-D`. If _Git_ refuses, leave the branch and say so.

**Then remove it on _GitHub_,** even if the local branch had to stay because it is checked out:

```
git push origin --delete TT-12
git fetch --prune origin
```

Skip the first command if the branch is already gone. For a _Dependabot_ branch it usually is, as _GitHub_ or _Dependabot_ removes it after the merge.

## Step 7: Look around it

Mention these in a line each, and do them only if the user says yes:

- **The epic:** every work item in it is now done, so it may be ready to finish too. See [Finish an epic](#finish-an-epic).
- **A local test copy** is still running for this branch. The `test-locally` skill stops it.
- **A worktree** for this branch, other than the one this session runs in, is no longer needed. Removing it also deletes files _Git_ ignores. Once it is gone, remove its local branch as in Step 6.
- **The pull request was for a skill** in the _Skills Stash_. `update-skills-stash` installs it.

## Step 8: Report back

Keep it short: the work item with its link, its dates, and anything not ticked or not done. Add a line each for:

- **Blockers:** the work items that were waiting for this one, which of them now have no blockers left, and any link the user has to remove by hand.
- **The branch:** whether it was removed on _GitHub_ and locally, and why if either was left.

## Step 9: Offer to archive the session

Finished sessions pile up and hide the ones that still need attention. If your tool can archive a session, offer it once the work item reads back as Done, as a short question at the end of the report.

- **Wait for a yes, every time.** "Merged, update Jira" doesn't cover it. Say what archiving can remove: it may end this conversation and delete the session's worktree and its branch, including files _Git_ ignores, such as `.env` or a local database.
- **Don't offer it** if a criterion is still open, something from Steps 5 to 7 is waiting for an answer, changes are uncommitted, commits are neither pushed nor in `origin/main`, something is still running, or the session has other work left. This session's own branch and worktree being left in Step 6 isn't a reason to hold back, and nor is a link the user has to remove by hand.
- **Archive, never delete.** An archived session can be reopened; a deleted one can't.
- **Do it last,** as nothing can run after a session archives itself.
- **If other sessions worked on it,** list them by name, and archive only the ones the user picks.

If your tool can't archive sessions, leave this step out.

## Finish an epic

An epic has no pull request, so its dates come from the work items in it. The user asking to finish the epic is the go-ahead for this, including clearing its blockers. Finishing the last work item in it isn't.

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
4. **Read the epic back.**
5. **Clear the blockers,** the same way as in Step 5: the epic's own, and those of anything that was waiting for the epic.
6. **Carry on from Step 8,** as an epic has no branch to remove.

## Checklist before finishing

- The work is in `main`, not only in a merged pull request.
- Every tick was checked, and the user knows about anything still open.
- The pull request has its assignee, its epic's label and no stray notes.
- The dates come from the pull request or the user, in the user's time zone. An epic's come from its work items, and are its Start date and Due date.
- The work item was read back as Done before any blocker was cleared.
- Its own Blockers say `N/A.`, unless the user was asked about one that isn't done.
- On other work items, only this one was taken out of their blockers, and nothing else was changed.
- Every link was read before it was removed, and was a Blocks link between the two expected work items.
- The merged branch is gone on _GitHub_ and locally, or the user knows why it was left. No other branch was removed, and nothing was forced.
- Archiving was offered only when nothing was left to do, and nothing was archived without a yes or deleted.
