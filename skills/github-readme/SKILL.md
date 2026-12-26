---
name: github-readme
description: Write or update a GitHub repository's README in the standard structure - name, tagline, badges, contents, Overview, what it does or holds, How It Works, Getting Started and License - telling the project's own story in plain words. Use this skill whenever someone asks to write, create, update, tidy or check a README, asks for a project overview or says "document this project", and when a change makes an existing README wrong. Do not use it for product documents such as a vision or personas (use jira-product), for how-to guides that live elsewhere, or to set a repository's description and topics (use create-github-repository).
---

# GitHub README

A README is the first thing anyone sees in a repository. It tells the **project's own story**: what it is, why it exists, what it does and how to run it. It isn't a manual for every script.

## Step 1: Learn the project

Read before writing: the code, any product documents, the example environment file, the workflows, and the README that is there now. Run or check each setup command you plan to include.

- **Say only what is true today.** Don't describe planned features as if they exist.
- **Ask about what the files can't tell you,** such as why the project exists, rather than making up a reason.
- **The repository may be public.** Leave out keys, private addresses, client names and personal details.

**If there is a README already,** list what in it is still true and who needs it before changing anything. Keep that, in its new place. If something doesn't fit the structure but is still useful, such as an operations guide, ask where it should go. Never drop it silently.

If it is still the guide from a template, such as `laravel-launchpad`'s, replace it with one about this project.

## Step 2: Write it

Use these parts, in this order:

| Part | What goes in it |
|---|---|
| Icon | The app's own icon, such as `public/favicon.svg`, 80 pixels wide with alt text. Leave it out if there isn't one. Don't use an emoji instead |
| `# Name` | The project's name, with its tagline on the line below |
| Badges | One for each language, framework and service the project really uses |
| `## Contents` | A nested list linking to every section and sub-section |
| `## Overview` | What it is, the problem it solves and the idea behind it |
| `## Features` | For an app: what people can do today, in their words. For anything else, name it after what the repository holds, such as `## Skills` |
| `## How It Works` | For an app or service: the architecture, and the route from merge to production. Leave it out if there is nothing to explain |
| `## Getting Started` | From a fresh clone to using it: what to install, numbered setup steps, optional keys and how to run the tests |
| `## License` | The all-rights-reserved note, unless the repository has a licence file |

The licence note is:

```markdown
Copyright © <year> <owner>. All rights reserved. This repository is public to view, but no licence is granted to use, copy, modify or distribute the code.
```

Leave out "This repository is public to view, but" when it is private.

### Badges

- Use `https://img.shields.io/badge/<LABEL>-<COLOUR>?style=for-the-badge&logo=<logo>&logoColor=white`, with the brand's own colour and `%20` for spaces. Leave the `logo` parts out if there is no logo for it.
- Put one on each line with no blank lines between, and no two of the same colour side by side.
- Badge only what the project runs on or is built with every day, not something a setup script touches once.

### Diagrams

Draw them in _Mermaid_, so _GitHub_ renders them from text. Give each a few sentences explaining the route through it, and keep it small enough to read on a phone.

### Getting Started

- Number the steps. Each says what it does, then gives the command in a `bash` block indented by four spaces.
- End with where the app is, such as `http://localhost:8000`, and what to do first.
- Put optional environment variables in a table with what each one turns on and where to get it. Never include a real value.

### Style

- Plain words and short sentences, in the present tense. No "simply", "easily" or sales talk.
- Link a tool or service to its website the first time it comes up in a section.
- Link product documents where they come up, rather than in a section of their own.
- For a repository that holds many of one thing, group them under sub-headings by what they are for, each with one line and a link.

## Step 3: Check it

- Every command works from a fresh clone, or you say which you couldn't run.
- Every link in Contents goes to a heading that exists, and every file it links to is there.
- Every badge and tool named is really used.
- Diagrams render. Preview them, or ask the user to look at the pull request on _GitHub_.
- If you replaced an old README, go back to the list from Step 1. Everything still true is there, or the user agreed to leave it out.

Show the user the result. It goes up like any other change, with a work item, a branch and a pull request.
