---
name: pull-request
description: Write, open or update a GitHub pull request in the standard format - titled after its Jira work item, with Work, Testing and Notes sections, the work item's criteria as an honestly ticked checklist, an assignee and its epic's label. Use this skill whenever someone asks to open, create, raise, write, draft, update, tidy or reformat a pull request or PR, or its title or description, and whenever finished work is about to go up as a pull request, even if they only say "ship it" or "put this up for review". Do not use it for Dependabot pull requests, to review someone else's pull request, to merge one, or to write commit messages.
---

# Pull Request

Every pull request belongs to one _Jira_ work item and is laid out the same way, so a reviewer always knows where to look:

```markdown
# [TT-12](https://<site>.atlassian.net/browse/TT-12) | Work Item Summary

## Work

What changed, in plain words.

### Definition of Done

- [X] A criterion that has been checked.

## Testing

1. A step the reviewer can follow.

## Notes

- **Coding Agent Used:** [Agent Name](https://link-to-the-agent)
```

`references/examples.md` has a finished pull request for each type of work item. `scripts/check_pull_request.py` checks a draft's layout.

## Step 1: Look at what is there

```
git branch --show-current
git status -sb
git fetch origin
gh pr list --head "$(git branch --show-current)" --state all --json number,title,state,url
```

- **An open pull request** for the branch: update it (Step 7). Never open a second one.
- **A merged or closed one:** new work needs a new branch from `main`. Say so rather than reusing the old one.
- **Opened by _Dependabot_:** stop. Its workflow already names and labels it, and the `finish-work-item` skill assigns it to the user once it is merged. Until then, a missing assignee isn't a mistake.
- **Uncommitted changes:** ask whether they belong in the pull request, unless the user has already said. Commit them with the user's commit skill if they have one.
- **The branch isn't named after its work item,** and has no pull request yet: put that right first, with the `name-branch` skill if it is installed.

Then read the whole change against the branch it will merge into, usually `main`: `git diff origin/main...HEAD` and `git log origin/main..HEAD`. Describe what is in the diff, not what was planned.

## Step 2: Find the work item

Take the key from the branch name, such as `TT-12` or `claude/tt-12-1a2b3c`. If there isn't one there, use the work item named or created in the conversation.

**If neither gives a clear answer, ask.** Never make up a key or guess: a wrong one links the work to someone else's work item. If there is no work item, offer to create one with the matching _Jira_ work item skill.

Read the work item from _Jira_: its summary, its type, its criteria and its parent epic. Check it describes this change; if it doesn't, ask. If _Jira_ can't be reached, ask the user for these rather than writing them from memory.

The criteria come from a different field for each type, and the checklist's heading is the field's name:

| Work item type | Checklist heading | Field ID on `rheanne-mcintosh.atlassian.net` |
|---|---|---|
| Coding Task | Definition of Done | `customfield_10112` |
| User Story | Acceptance Criteria | `customfield_10121` |
| Bug | Expected Behaviour | `customfield_10191` |
| Product | Desired Outcome | `customfield_10122` |

On any other site, look every field up by name. For any other type, or when the field is empty, ask which criteria to use.

## Step 3: Write the title and heading

- **Title:** `<KEY> | <work item summary>`, with the summary exactly as _Jira_ has it.
- **Heading:** the first line of the description repeats the title, with the key linked to the work item.

If the summary no longer fits the work, tell the user. Don't quietly write a different one.

## Step 4: Write the description

Put application, product and language names in italics (`_Jira_`, `_Laravel_`), and files, commands and values in code marks.

### Work

Start with one to three short paragraphs on **what changed and what it means for whoever uses it**, readable without opening the diff. Don't list files or walk through the code. For a Bug, say what used to go wrong and what happens now.

**Describe this change only.** Don't say what it builds on, follows or comes before, or what has to be merged first, here or anywhere else in the description. It says nothing about what changed, and a merge order is out of date as soon as the other pull request is merged. If another one really does have to be merged first, tell the user in your reply (Step 8). A criterion that names another work item is still copied as it is.

Two parts can follow, in this order:

1. **`### Why`**, only when the reason isn't clear from the work itself. Most pull requests don't need it. Keep it to a few sentences.
2. **The checklist,** always, under its heading from Step 2.

For the checklist:

- **Copy every criterion** in the work item's own wording and order. Don't drop, merge or soften one that wasn't met.
- Write a User Story's criteria over several lines, each ending in a backslash except the last:

  ```markdown
  - [X] **GIVEN** I have a list\
    **WHEN** I archive it\
    **THEN** it no longer shows on the home page.
  ```

- When the field is a paragraph, as in a Bug, use one item for each thing it says should happen. Leave out a lead-in such as "A pull request containing one markdown file covering:".

**Tick an item only if you saw it be true for this change:** a test that covers it passed, you ran it, or you read the finished result. Having written the code isn't enough. Use `- [X]` for ticked and `- [ ]` for not.

**Don't leave an item unticked only because nobody has checked it yet.** Go through each one before opening the pull request and check it: run it, try it, or write the missing test. When the work is itself a document or a set of instructions, such as a skill, a criterion about what it says is checked by reading the finished text.

What stays unticked should be only what can't be checked until later, such as after deploying, or isn't met. Add a sentence under the list saying why, such as "The unticked item can only be checked after deploying." If a criterion isn't met, or no longer fits the work, tell the user before opening the pull request. They may want the work or the work item changed.

### Testing

Numbered steps **the reviewer can follow** to see it working:

- Start with the command that runs the relevant tests and what should happen.
- Then the steps to try it by hand, each saying what to do and what to check.
- Include failure cases, not only the case that works.
- Mark steps that can only be done after merging or deploying.
- **Never send the reviewer to a file on the branch,** such as "Open the `README` on this branch", with or without a link. _GitHub_ already shows the changed files in the pull request, and the link goes out of date once the branch moves on or is removed.

When the change is only to a document, such as a `README`, write steps for what reading it can't show, such as running a command it gives or following a link it adds. If there is nothing like that, one step saying what to check for in the text is enough.

Only say something was tested if it was. If a test fails or couldn't be run, say so here.

### Notes

**Only the agent that did the work:** `- **Coding Agent Used:** [Claude Code](https://claude.com/claude-code)`. If several did, name each.

Don't add anything else unless the user asks for it. Decisions, history, statistics, related or follow-up work and things left out don't go here. If a reader needs a decision or something left out to understand the change, put it in a sentence in Work. Otherwise tell the user in your reply. If the user does ask for a note, pass `--extra-notes` to the script.

**Leave out any other credit**, such as a "Generated with" footer or a `Co-Authored-By` line, even if your tool adds one by default.

## Step 5: Check it

Save the description to a file outside the repository, then run this from the skill's folder, with the work item's type:

```
python3 scripts/check_pull_request.py <description>.md --title "TT-12 | Work Item Summary" --type "Coding Task"
```

It needs only _Python_ 3. Fix everything it lists and run it again until it passes. It checks layout only, so also read the draft once for the things it can't see: every tick is true, every criterion is there and nothing describes work that isn't in the diff.

**Look for private details** in the title, description and diff: keys, passwords, personal data, and in a public repository also client names and internal links. Take them out before anything is pushed.

## Step 6: Open it

If the user only asked for a draft, show it and stop here. If they asked for the pull request to be opened, that is the go-ahead.

```
git push -u origin <branch>
gh pr create --base main --head <branch> --title "TT-12 | Work Item Summary" --body-file <description>.md --assignee @me --label "TT-1 | Epic Summary"
```

**Assign it to the user,** which is `@me` when `gh` is signed in as them.

**Label it with the work item's epic,** as `<EPIC KEY> | <epic summary>`:

- Look for the label first with `gh label list --search "TT-1"`, and use the one that is there even if its wording or colour differs a little. Leave its colour alone unless the user asks for it to be changed.
- If there is none, create it in the epic's own colour, so the two are easy to match by eye. For an epic that is `teal` in _Jira_:

  ```
  gh label create "TT-1 | Epic Summary" --description "Epic TT-1" --color 1F6A83
  ```

  A label can be at most 50 characters, so shorten a long summary at a natural point.
- If the work item has no epic, ask which one it belongs to. If it really has none, leave the label off.

**For a new label's colour,** read the epic's "Issue colour" field in _Jira_, which is `customfield_10017` on `rheanne-mcintosh.atlassian.net`. It holds a name, so look up the colour to use:

| Jira colour | Label colour | | Jira colour | Label colour |
|---|---|---|---|---|
| `purple` | `813EA5` | | `dark_purple` | `C97CF4` |
| `blue` | `1458BC` | | `dark_blue` | `659DF1` |
| `green` | `206E4E` | | `dark_green` | `4CCE97` |
| `teal` | `1F6A83` | | `dark_teal` | `6CC3E0` |
| `yellow` | `7F5F01` | | `dark_yellow` | `FCA702` |
| `orange` | `AE2E24` | | `dark_orange` | `F87168` |
| `grey` | `64666C` | | `dark_grey` | `97999F` |

These are the colours _Jira_ shows on screen. **The `dark_` ones are the lighter of each pair,** so go by the name and not by how it looks.

If the epic has no colour, the field can't be read or the name isn't in the table, use `206E4E` and tell the user, rather than holding up the pull request or guessing the epic's colour.

Use `--body-file`, as quoting a long description on the command line breaks code marks. If the repository's default branch isn't `main`, use that.

Then go to Step 8.

## Step 7: Or update the open one

1. **Read it as it is now:** `gh pr view <number> --json title,body,comments`. Someone may have edited it since, so start from this text and not an earlier draft.
2. **Change what is out of date** and keep the rest, including anything the user wrote by hand. Ticks are the exception: go over them all, as a later commit can undo something that was true.
3. Leave the `[TT-12]: https://…` line at the bottom if there is one. _GitHub for Jira_ adds it.
4. Check it (Step 5), push any new commits, then `gh pr edit <number> --title "…" --body-file <description>.md`.
5. Add the assignee and the epic's label if they are missing, with `--add-assignee @me` and `--add-label "…"` (Step 6).

If asked to reformat an older pull request, only change its layout. Don't tick anything you haven't checked.

## Step 8: Read it back

```
gh pr view <number> --json title,body,assignees,labels | python3 scripts/check_pull_request.py - --type "Coding Task"
```

This also checks the assignee and the epic's label. Pass `--no-epic` if the work item has no epic.

Give the user the link, one or two sentences on what it does, and anything left unticked. If another pull request has to be merged first, say which and why.

**Never merge it,** approve it or turn on auto-merge, even when every check passes. That is the user's decision. Leave the work item's status alone too.

## Checklist before finishing

- The title and heading are the work item's key and exact summary, and the key came from the branch, the conversation or the user.
- Work says what changed in plain words, and there is a Why only if it was needed.
- Nothing in the description says what the change builds on or follows, or what to merge first. The user was told in the reply if the order matters.
- The checklist has the right heading for the type and every criterion, in the work item's wording.
- Every item was checked. Every tick was seen to be true, and anything unticked can't be checked yet and is explained.
- Testing is numbered steps a reviewer can follow, claims nothing that wasn't run, and never points to a file on the branch.
- Notes names the coding agent and nothing else, and there is no other credit or footer.
- It is assigned to the user and has its epic's label. A new label has the epic's _Jira_ colour, and one that was already there kept its own.
- Nothing private is in the title, description or diff.
- `scripts/check_pull_request.py` passes on the draft and on the read-back.
- There is one pull request for the branch, and it hasn't been merged.
