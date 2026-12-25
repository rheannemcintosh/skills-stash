---
name: name-branch
description: Name the current git branch after its Jira work item, such as TT-12, replacing the made-up name a coding agent or app started it with, such as claude/fix-login-1a2b3c. Use this skill before the first commit, push or pull request on any branch, without waiting to be asked, and whenever someone says a branch or pull request has the wrong branch name, asks to rename a branch, or starts work on a work item. Do not use it for Dependabot branches, or to write the commit message or the pull request itself.
---

# Name the Branch

A branch is named after its work item's key and nothing else: `TT-12`. Not `claude/tt-12-1a2b3c`, `tt-12` or `TT-12-fix-login`.

Coding agents and apps often start work on a branch they named themselves. That name ends up on the pull request, so put it right **before the first commit**. After the pull request is open, it is too late.

## Step 1: Look at the branch

```
git branch --show-current
git status -sb
gh pr list --head "$(git branch --show-current)" --state all
```

| The branch is | Do this |
|---|---|
| Already the bare key of the work being done | Nothing. Carry on |
| The bare key of a **different** work item | Leave it alone and start a new branch for this work (Step 3) |
| `main`, or no branch at all | Start a new branch (Step 3) |
| Made by _Dependabot_ (`dependabot/…`) | Leave it. Its name can't be changed |
| Behind an **open** pull request | Leave it. Replacing its branch closes the pull request, so tell the user and let them decide |
| Behind a merged or closed pull request | Start a new branch from the latest `main` for any new work (Step 3) |
| Anything else, such as `claude/…` | Rename it (Step 3) |

If the project doesn't use Jira work items, follow the names its other branches use instead, and skip the rest.

## Step 2: Find the key

Use the first of these that gives a clear answer:

1. The user named the work item, or it was created earlier in this conversation.
2. The branch's own name has a key in it, such as `claude/tt-12-1a2b3c`, and that work item matches the work.
3. An open work item in the project's Jira space plainly describes this work.

**If none does, ask.** Don't guess, and don't make up a key: a wrong one links the work to someone else's work item. If there is no work item yet, offer to create one with the matching Jira work item skill, and wait for its key.

Write the key in capitals, exactly as Jira shows it.

## Step 3: Name it

**First check the name is free**, locally and on the remote:

```
git fetch origin
git branch --all --list 'TT-12' 'remotes/origin/TT-12'
```

If it lists anything, that work item already has a branch. Don't overwrite it or add a suffix. Tell the user what is there and ask whether to carry on from it.

**To rename the current branch**, which keeps its commits and works inside a worktree:

```
git branch -m TT-12
```

**To start a new branch** from the latest `main`:

```
git switch --no-track -c TT-12 origin/main
```

Uncommitted changes come along with it. If git refuses because they clash, stop and tell the user rather than discarding or stashing them.

## Step 4: Push under the same name

```
git push -u origin TT-12
```

Give the name in full. A renamed branch can still be set to follow its old name, so a plain `git push` may go to the wrong place.

If the old name was already pushed, it is still on the remote. Tell the user, and delete it only if they say yes.

## Step 5: Check it

Before opening the pull request, check that `git branch --show-current` prints the bare key. Afterwards, check the pull request has it too:

```
gh pr view --json headRefName --jq .headRefName
```

Commit messages that quote the branch name need the new one. If a commit was made before the rename and hasn't been pushed, correct its message. If it has been pushed, leave it and tell the user.

## Checklist before finishing

- The branch is the bare key, in capitals, of the work item this work belongs to.
- The key came from the user, the conversation or Jira, not a guess.
- No other branch was overwritten, and no branch behind an open pull request was renamed.
- The branch on the remote and on the pull request has the same name.
