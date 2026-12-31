---
name: create-github-repository
description: Create and fully set up a new GitHub repository for an app or project, from a blank start, the laravel-launchpad template or an existing local folder - then clone it, fill in its description, topics and home page sections, clear out GitHub's default labels, connect it to its Jira space, set up Dependabot work items and protect main where they apply. Use this skill whenever someone asks to create, add, start or set up a GitHub repository or repo, says "new repo for X", wants to start a new web app from the template, asks to put a local project on GitHub, asks to fill in a repository's details or connect one to Jira, or wants an existing repository brought into line with the others. Do not use it to create the Jira space (use create-jira-space), to write the README's content, or to deploy an app.
---

# Create a GitHub Repository

A new repository isn't finished when it exists. It also needs a local clone, details that say what it is, and a link to its Jira space. This skill does all of it, then reads it back.

Do the work yourself with the GitHub CLI (`gh`), and in the browser for the two steps `gh` can't do. Only hand the user the steps marked as theirs.

`references/github.md` has the exact commands and pages for every step. Read it before you start.

## Step 1: Check what you need

- **App name:** such as _Todo Tally_. Ask if you don't have it.
- **Repository name:** the app name in lowercase with hyphens, such as `todo-tally`.
- **Jira space key:** such as `TT`. The space comes **before** the repository. If there isn't one, offer to create it first with the `create-jira-space` skill. Carry on without it if the user says so, and skip Steps 5 and 6.
- **Starting point:** pick the one that fits, and ask if it isn't clear.

  | Starting point | When |
  |---|---|
  | `laravel-launchpad` template | A new web app |
  | Existing local folder | The code is already on this computer |
  | Blank, with a README | Anything else |

- **`gh` is signed in** to the right account. If it isn't, ask the user to run `gh auth login`.
- **The name isn't taken**, on GitHub or in the local folder. If the repository already exists, ask whether to bring it into line. If so, skip Step 3 and only change what differs.

For the template, the name must be 2 to 32 lowercase letters, numbers and single hyphens, starting with a letter, because it also names everything in Azure.

The account, template and Jira site in this skill are Rheanne's. For anyone else, ask for theirs.

## Step 2: Agree the details

Draft these, then show them all to the user in one go and wait for a clear yes:

- **Owner and name**, and the **starting point**.
- **Visibility:** public unless the user says otherwise. Say that anyone can see a public repository. On a free GitHub plan, a private one can't protect `main`.
- **Description:** 350 characters or fewer, saying what the app does for its user. Follow the product vision if there is one. For example: _"Skills Stash lets you write down how you like repeated work done once, as reusable AI skills, so it comes out the same way every time."_
- **Website:** only for a site anyone can open. Leave it empty on purpose when the site is behind a sign-in, such as Microsoft Easy Auth: visitors couldn't open it, and there is no reason to publish the address. `laravel-launchpad` apps are deployed behind Easy Auth, so they have none, even once they are live.
- **Topics:** up to 20, covering what it's built with and, for anything that isn't a web app, what it's for. Use lowercase letters, numbers and hyphens. Only list tools it really uses.
- **Labels:** GitHub's default labels, such as `bug` and `enhancement`, are deleted. Work is tracked in Jira, so they go unused and hide the useful ones. On an existing repository, list its labels first and say which would go.
- **Local folder:** `~/GitHub Repositories/<name>`.

Don't add a license unless the user asks for one.

## Step 3: Create and clone it

Create it from the agreed starting point, and clone it into the local folder.

**For an existing folder, check what would be published first.** Look for secrets, `.env` files, personal data and large files, in the Git history as well as the current files. Stop and tell the user if you find any.

Check the clone is on `main`, has its files and has nothing uncommitted.

## Step 4: Fill in the details

1. Set the description and topics with `gh`, and the website if one was agreed.
2. Set the **home page sections** in the browser, as `gh` can't:
   - **Releases:** off, unless the project cuts releases.
   - **Packages:** on if it publishes a package or container image, as `laravel-launchpad` apps do. Otherwise off.
   - **Deployments:** off.
3. **Delete GitHub's default labels** with `gh`, by exact name from the list in `references/github.md`. Never delete an epic's label, such as `TT-1 | Set Up Todo Tally`, one Dependabot adds, such as `dependencies` or `php`, or any other label that isn't on the list. On an existing repository, check each one first: if it is on an issue or pull request, open or closed, **ask before deleting it**, because that takes it off all of them.

Leave every other setting at GitHub's default.

## Step 5: Connect it to Jira

Give the GitHub for Jira app access to the repository, in the browser. Do this before any real work starts, because earlier branches, commits and pull requests aren't expected to link.

This lets Jira read the repository, so **ask for a yes first**. Add only this repository, and don't change access to the others.

From then on, name each branch after its work item's key, such as `TT-12`, and start the pull request title with it, such as `TT-12 | Add the Login Page`.

## Step 6: Set up Dependabot work items

Only for repositories with a `.github/workflows/dependabot-jira.yml` file, which every `laravel-launchpad` app has. It creates a Jira work item for each Dependabot pull request, but finishes green even when it isn't set up, so nothing warns you.

Do these **in this order**. Adding the secrets first would file this app's updates in the template's Jira space.

1. **Point the workflow at the new space.** For a `laravel-launchpad` app that is about to be deployed, leave this to `./deploy/bootstrap.sh`, which asks for the space's key and sets it. Steps 2 and 3 can then wait for the deploy. Otherwise, set `JIRA_PROJECT` and `JIRA_SITE_URL` yourself, and merge the change to `main` through a pull request. Ask before merging.
2. **Check the space** has the Dependency Update work type, and a `Dependabot Updates for YYYY` epic for this year. Offer to create the epic if it's missing. It needs a new one every year.
3. **Ask the user to add the three secrets.** Never ask for the API token in chat, and never type or read it yourself.

Dependabot opens its first pull requests as soon as the repository exists, so some may arrive before this is done. **Don't re-run their workflow:** a re-run uses the old file, with the template's space. Offer to create their work items with the `jira-dependency-update` skill instead.

## Step 7: Protect main

Only when the repository has a check that runs on every pull request, such as `ci`. Requiring a check that never runs blocks every merge.

- **`laravel-launchpad` apps:** leave this to `./deploy/bootstrap.sh`, which does it when the app is first deployed. If the app won't be deployed soon, offer to do it now.
- **Anything else:** offer it, naming the check.

Ask first, and never replace protection that is already there.

## Step 8: Check it

Read everything back rather than trusting that each step worked:

- The name, visibility, description, website and topics match what was agreed. An empty website is right when none was agreed, so don't report it as missing.
- None of GitHub's default labels are left, apart from any the user chose to keep, and every other label is still there.
- The home page shows only the right sections.
- The local clone is on `main`, up to date, with nothing uncommitted.
- The Jira app's repository list includes the new repository.
- Where Step 6 applies: the workflow on `main` names the right space, and all three secrets are listed. If it was left for the first deploy, say so instead.
- Where Step 7 applies: `main` requires the check.

Fix anything that differs, then check again.

## Step 9: Report back

Give the user the link to the repository and the path to the clone. Say what matched, what was skipped and why, and anything you couldn't check.

Then list what is left, and offer to do it:

- **README:** the blank and template ones are placeholders. Use the `github-readme` skill if it is installed.
- **First deploy**, for `laravel-launchpad` apps: `./deploy/bootstrap.sh`, which sets the app's name, tagline and icon, then creates everything in Azure. It costs money and needs the user's sign-ins, so never run it as part of this skill.
- **Dependabot work items,** if Step 6 was left for the first deploy: the epic and the three secrets, once the deploy has set the space.
- **Jira work items:** if the space has items for creating the repository, editing its details, clearing its default labels or connecting it to Jira, offer to move them to Done.

## Checklist before finishing

- The user said yes to the details before anything was created.
- The repository, its details and its clone match what was agreed.
- The website is empty unless anyone can open the site.
- Only GitHub's default labels were deleted, and none that was in use without a yes.
- It is connected to Jira, or the user knows it isn't.
- No secret was typed, read or published.
- Nothing was merged, protected, deployed or added to Jira without a yes.
