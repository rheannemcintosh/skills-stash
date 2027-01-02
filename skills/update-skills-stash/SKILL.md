---
name: update-skills-stash
description: Turn something learned while working in any project into a reviewed change to the Skills Stash, the repository the user's own skills live in - a correction to a skill, a missing step or a whole new skill - from a quick note through to a pull request, then install it once merged. Use this skill whenever the user says "note this down for next time", "remember this for the skill", "add this to skills stash", "update the skill" or "make this a skill", and whenever a Skills Stash skill turns out not to match what the user does, asks for or corrects, even if they haven't asked for it to be changed. Also use it when they say a Skills Stash pull request is merged. Do not use it for facts that only matter to the current project (those belong in that project's own docs) or for skills that come from somewhere else.
---

# Update the Skills Stash

Skills get better when a correction made in the middle of other work finds its way back into the skill. This skill takes a quick note and handles the rest: the work item, the change, the pull request and the install.

**The user's current work comes first.** Raise the note in a line or two, then get back to what they were doing. Make the change at a natural pause, or in the background if you can.

## Step 1: Raise it

Say what doesn't match and what you'd change, then ask. For example:

> `jira-task` says never to change the status, but you asked me to move SS-24 to Done. Shall I update the skill to allow it when you ask?

- **If the user asked for the note,** they have already said yes to the idea. Only ask about what is unclear.
- **If you spotted it,** wait for a clear yes. If they say no or don't answer, leave it, and don't raise the same thing again.
- **Raise real mismatches only:** the user corrected you, asked for something the skill forbids, had to add a step it misses, or something it names has changed. A one-off exception is not a mismatch. If you can't tell, ask "just this once, or every time?"

A yes covers the work item, the branch and the pull request. It never covers merging.

## Step 2: Find where it belongs

Find a clone of `rheannemcintosh/skills-stash` on this computer. The installed skills are only a copy, so they don't lead back to it. A folder is the right one if `git -C <folder> remote get-url origin` ends in `rheannemcintosh/skills-stash`, with or without `.git`. Look in this order:

1. The current project.
2. The folders next to the current project's main checkout, as repositories are usually kept side by side. If you are in a worktree, the first line of `git worktree list` gives the main checkout.
3. If it is in neither, ask the user where it is, or whether to clone it and where.

From here on, `<repository>` is the clone's main checkout.

Run `git -C <repository> fetch origin`, then compare against the skills on `origin/main`, such as with `git -C <repository> show origin/main:skills/jira-task/SKILL.md`. The installed copy and the clone's own files may both be behind.

Then choose one:

| What was learned | Where it goes |
|---|---|
| A rule, step or detail an existing skill gets wrong or misses | That skill |
| The same thing is wrong in several skills | All of them, in one change |
| Something done more than once that no skill covers, and that takes judgement | A new skill |
| Steps that are the same every time | A script, in the skill that needs it |
| Something only true of the current project | Not here. Offer to put it in that project's docs |

Check for an open pull request or work item that already covers it, and add to that rather than making a second.

## Step 3: Create the work item

Use the `jira-coding-task` skill, in the `SS` space, or `jira-bug` if a skill or script is broken. Assign it to the user.

Put several notes about the same skill in one work item. Keep unrelated ones apart.

That skill asks you to show the draft and wait. The yes from Step 1 already covers it, so show the draft and carry on, unless it goes further than what they agreed to.

## Step 4: Make the change

**Never edit the installed copy of a skill**, such as one under `~/.claude/plugins`. The edit would skip review, and the next update would replace it. Leave the clone's main checkout alone too, as the user may have work in it.

First move the work item to In Progress in _Jira_, so the board shows it is being worked on. Then:

1. **Make a worktree** from the latest `main`, with the branch named after the bare work item key:

   ```
   git -C <repository> worktree add -b SS-NN <repository>/.claude/worktrees/SS-NN origin/main
   ```

2. **Read the whole skill** before changing it, along with its references and examples.
3. **Change the rule where it lives.** Edit the existing line rather than adding an exception further down, and fix everywhere else that repeats it, such as the checklist and the examples. Search the other skills for the same rule.
4. **Say why** when the reason isn't obvious, so the rule can be applied to cases it doesn't mention.
5. **Keep it general.** Write the rule, not the story of the day it was learned.

A new skill goes in `skills/<name>/SKILL.md`, with `name` matching its folder and a `description` saying what it does, when to use it and when not to. Write it so any AI agent can follow it, not just one.

**The repository is public.** The note may come from a private project, so leave out client and employer names, people, internal links, code, keys and anything else that identifies it. Use a made-up example instead. This goes for the work item, commits and pull request too.

## Step 5: Check it

- Run `python3 -m unittest discover -s tests` from the worktree.
- If you changed `shared/check_work_item.py`, run `python3 tools/sync_checks.py` to copy it into every skill.
- Read the changed skill as if for the first time. Would it have done the right thing in the situation that started this? Does anything in it now contradict the change?
- Read the diff for private details.

## Step 6: Open the pull request

Commit using the user's commit skill if they have one, then push and open the pull request with the `pull-request` skill (`skills/pull-request/SKILL.md` in this repository). The yes from Step 1 covers opening it.

Give the user the link and one or two sentences on what changed. **Never merge it yourself**: a merged skill changes how every project works, so the user reviews it first.

## Step 7: Install it once it is merged

When the user says it is merged, or you see that it is:

1. Check that it really is merged into `main`.
2. Update the installed plugin:

   ```
   claude plugin marketplace update skills-stash
   claude plugin update stash@skills-stash
   ```

   Automatic updates would get there in time, but this makes sure of it now. If the skills were installed another way, or for another agent, update them that way instead.
3. If either command fails, tell the user what it said. Don't force it by removing and reinstalling the plugin.
4. Remove the worktree you made with `git -C <repository> worktree remove <path>`. If git refuses, leave it and say so.
5. Say what is now installed. New sessions have it. In one that is already open, the user can type `/reload-plugins`.
6. Finish the work item with the `finish-work-item` skill. Leave this until last, as it can end with archiving the session.

## Checklist before finishing

- The user said yes before anything was changed, and their other work wasn't held up.
- The change is on its own branch in a worktree, and neither the main checkout nor the installed copy was edited.
- The rule was changed everywhere it appears, with nothing left contradicting it.
- Nothing private from another project is in the change, work item, commits or pull request.
- The tests pass, and the work item is assigned to the user and was moved to In Progress when the change was started.
- The pull request is open and left for the user to merge, or it is merged and installed.
