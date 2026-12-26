# Skills Stash

Write it down once, get it done the same way every time.

![Claude Code](https://img.shields.io/badge/Claude%20Code-D97757?style=for-the-badge&logo=claude&logoColor=white)
![Markdown](https://img.shields.io/badge/Markdown-000000?style=for-the-badge&logo=markdown&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-181717?style=for-the-badge&logo=githubactions&logoColor=white)
![Jira](https://img.shields.io/badge/Jira-0052CC?style=for-the-badge&logo=jira&logoColor=white)

## Contents

- [Overview](#overview)
    - [The Problem](#the-problem)
    - [The Idea](#the-idea)
- [Skills](#skills)
    - [Start a Project](#start-a-project)
    - [Write Jira Work Items](#write-jira-work-items)
    - [Take Work From Start to Finish](#take-work-from-start-to-finish)
    - [Look After the Stash](#look-after-the-stash)
- [Getting Started](#getting-started)
    - [Prerequisites](#prerequisites)
    - [Add the Skills to Claude Code](#add-the-skills-to-claude-code)
    - [Use a Skill](#use-a-skill)
    - [Get the Latest Skills](#get-the-latest-skills)
    - [Run the Tests](#run-the-tests)
- [License](#license)

## Overview

Skills Stash is a personal collection of skills for AI agents. A skill is a folder of written instructions that an agent reads when a task calls for it.

### The Problem

An AI agent doesn't know how you like repeated work done. Unless it is told each time, a work item, a commit message or a pull request comes out a little differently in every conversation, and the same corrections have to be made again.

### The Idea

Each skill writes down one kind of repeated work: the steps, the format, when to stop and ask, and what to check at the end. They live in one repository, so every project uses the same version, and a correction made in one place reaches all of them.

The skills are used with [Claude Code](https://code.claude.com/docs/en/overview), but are written in plain [Markdown](https://commonmark.org/) so that other agents can follow them too.

## Skills

Each skill links to its folder, where `SKILL.md` holds the full instructions. They follow one person's way of working, so some expect particular [Jira](https://www.atlassian.com/software/jira) fields and [GitHub](https://github.com/) settings.

### Start a Project

- [`set-up-project-epic`](skills/set-up-project-epic) — Creates the standard first epic for a new project, with its usual work items.
- [`create-jira-space`](skills/create-jira-space) — Sets up a Jira space to match the existing ones.
- [`create-github-repository`](skills/create-github-repository) — Creates a GitHub repository, fills in its details and connects it to Jira.
- [`github-readme`](skills/github-readme) — Writes or updates a README in the standard structure.

### Write Jira Work Items

- [`jira-epic`](skills/jira-epic) — A large piece of work that groups other work items toward one outcome.
- [`jira-user-story`](skills/jira-user-story) — Something new that a user can see or do.
- [`jira-coding-task`](skills/jira-coding-task) — Code work that ships in a pull request but gives the user nothing new to see.
- [`jira-task`](skills/jira-task) — Work with no pull request, such as setup or account work.
- [`jira-bug`](skills/jira-bug) — Something broken that needs fixing.
- [`jira-product`](skills/jira-product) — Product thinking to produce as a document, such as a vision or personas.
- [`jira-dependency-update`](skills/jira-dependency-update) — New versions of the packages and tools an app depends on.
- [`jira-sub-task`](skills/jira-sub-task) — A smaller piece of another work item.

### Take Work From Start to Finish

- [`implement-work-item`](skills/implement-work-item) — Takes a work item from its description to finished work that is ready to try.
- [`name-branch`](skills/name-branch) — Names the branch after its work item.
- [`test-locally`](skills/test-locally) — Starts a copy of an app on localhost, with test data and steps to try.
- [`commit-format`](skills/commit-format) — Writes commit messages in the standard format.
- [`pull-request`](skills/pull-request) — Writes and opens a pull request with an honestly ticked checklist.
- [`finish-work-item`](skills/finish-work-item) — Checks and closes a work item once its pull request is merged.

### Look After the Stash

- [`update-skills-stash`](skills/update-skills-stash) — Turns something learned in any project into a reviewed change to these skills.

## Getting Started

This repository is also a [Claude Code](https://code.claude.com/docs/en/overview) plugin marketplace. It holds one plugin, `stash`, which makes every skill available in all your projects.

### Prerequisites

- [Git](https://git-scm.com/)
- [Python 3](https://www.python.org/), with no extra packages
- Claude Code, with its `claude` command available in a terminal

Many of the skills also need the [GitHub CLI](https://cli.github.com/), signed in to your account, or a connection from Claude to Jira.

### Add the Skills to Claude Code

1. Add the marketplace:

    ```bash
    claude plugin marketplace add rheannemcintosh/skills-stash
    ```

2. Install the plugin:

    ```bash
    claude plugin install stash@skills-stash
    ```

3. Turn on automatic updates, which are off to begin with. Start `claude` in a terminal, type `/plugin`, open **Marketplaces**, choose `skills-stash` and turn on auto-update.

4. Start a new session, so that Claude Code loads the skills.

### Use a Skill

Ask for what you want in your own words, such as "write a bug for the broken sign-in page", and Claude picks the skill that fits. To choose one yourself, type `/stash:` and its name, such as `/stash:jira-bug`.

### Get the Latest Skills

With automatic updates on, Claude Code checks for changes to `main` in the background. New sessions use what it finds, and `/reload-plugins` loads it into one that is already open.

To update straight away, refresh the marketplace:

```bash
claude plugin marketplace update skills-stash
```

Then update the plugin:

```bash
claude plugin update stash@skills-stash
```

### Run the Tests

The tests check that every skill can be found, that the plugin files are right, and that the format checks some skills carry still work. [GitHub Actions](https://github.com/features/actions) runs them on every pull request. To run them yourself, clone the repository and run this from its folder:

```bash
python3 -m unittest discover -s tests
```

## License

Copyright © 2026 Rheanne McIntosh. All rights reserved. This repository is public to view, but no licence is granted to use, copy, modify or distribute the code.
