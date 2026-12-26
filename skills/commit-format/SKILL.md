---
name: commit-format
description: Write git commit messages in the standard format - a short summary, a plain explanation of why, and the branch's work item key in square brackets. Use this skill for every git commit without exception, whenever the user asks to commit, stage and commit or save their work, and whenever a commit is made as part of another task. Do not use it to name the branch (use name-branch) or to write the pull request (use pull-request).
---

# Commit Format

Every commit message has the same three parts, with a blank line between each:

```
Archive a list from its menu

Finished lists cluttered the home page, and deleting one lost its
history. Archiving hides a list but keeps its tasks, so it can be
brought back later.

[TT-20]
```

1. **Summary:** what the commit does, as an instruction ("Add", not "Added"). Under 72 characters, with no full stop.
2. **Description:** why the change was made and what it means, in plain words. Don't list the files or retell the diff. Wrap it at 72 characters.
3. **Branch name:** in square brackets, which is the work item's key.

## Step 1: Check the branch

Run `git branch --show-current`. It should be the bare key, such as `TT-20`. If it is a made-up name, such as `claude/fix-login-1a2b3c`, put it right **before committing** with the `name-branch` skill, so the wrong name never ends up in the message. If that skill isn't installed, use `git branch -m <KEY>`, and ask for the key if it isn't clear.

Leave _Dependabot_ branches, branches with an open pull request and projects without work item keys as they are, and use the branch's name as it is.

## Step 2: Look at what is going in

Run `git status -sb` and `git diff --cached`.

- Stage only what belongs to this piece of work, by name. If other changes are there, leave them out and tell the user.
- If the changes do two unrelated things, make two commits.
- Look for keys, passwords, `.env` files and personal data. Stop and tell the user if you find any.

## Step 3: Commit

Write the message to a file outside the repository and use `git commit -F <file>`, so quotes and code marks survive.

A coding agent that did the work can add one `Co-Authored-By` line for itself, after the branch name with a blank line between. Add no other trailers, and no "Generated with" line.

If a hook fails, fix what it found and commit again. Never skip hooks with `--no-verify`.

Don't push unless the user asked for that too.

## Checklist before finishing

- The summary is an instruction, under 72 characters, with no full stop.
- The description says why, not which files.
- The last line is the branch name in square brackets, and it is the right work item.
- Nothing private or unrelated went in.
