# Setup Epic Template

The setup epic and its work items, in the order they are created. `scripts/render_epic.py` fills this in, so edit the wording here and nowhere else.

- Each `## <Type>: <title>` heading starts a work item. The first one is the epic, and the rest go under it.
- `{{NAME}}`, `{{KEY}}` and `{{REPO}}` are filled in for each project.
- A heading or line starting with `[web-app]` is only used for web applications started from `laravel-launchpad`. One starting with `[other]` is only used for everything else.

## Epic: Setup

[web-app] **Summary:** Set Up and Deploy Base {{NAME}} Application
[other] **Summary:** Set Up the Base {{NAME}} Application

[web-app] **Description:** Everything needed to get _{{NAME}}_ off the ground: a configured place to track the work, a code repository that explains the app, and a first live version of the app.
[other] **Description:** Everything needed to get _{{NAME}}_ off the ground: a configured place to track the work, a code repository that explains the project, and a link between the two.

[web-app] **Goal:** Have _{{NAME}}_ running live under its own name, with every future change going live automatically once it passes its checks.
[other] **Goal:** Have _{{NAME}}_ in its own _GitHub_ repository, described clearly enough that anyone landing on it knows what it is, with its work tracked in a connected _Jira_ space.

[web-app] **Value:** With the foundations in place from the start, all later work on _{{NAME}}_ can go straight into building features, and each one can be tried out on the live site as soon as it is ready.
[other] **Value:** With the foundations in place from the start, all later work on _{{NAME}}_ can go straight into the project itself, and each piece can be traced from its work item to the code that delivered it.

**Scope:**
* Creating the `{{KEY}}` _Jira_ space.
[web-app] * Creating the `{{REPO}}` _GitHub_ repository from the `laravel-launchpad` template and cloning it.
[other] * Creating the `{{REPO}}` _GitHub_ repository and cloning it.
* Connecting the repository to the _Jira_ space.
* Filling in the repository's description, topics and home page sections.
* Writing a `README` that tells _{{NAME}}_'s own story.
[web-app] * Setting the name, tagline and icon, and deploying the app to _Azure_ with deploys on merge.
[web-app] * Filing the repository's _Dependabot_ updates in the `{{KEY}}` space.
[other] * Setting up _Dependabot_, and filing its updates in the `{{KEY}}` space.

**Out of Scope:**
[web-app] * Any features beyond what the template provides, which get their own epics.
[web-app] * A custom domain for the live site.
[other] * Building any part of the project itself, which gets its own epics.
* The _Dependabot_ updates themselves, which sit under the yearly _Dependabot_ epic.

**Exit Criteria:**
* Every work item in this epic is done.
* The `{{KEY}}` space is company-managed and set up the same way as the other personal spaces.
* The `{{REPO}}` repository is connected to the `{{KEY}}` space through the _GitHub for Jira_ app.
[web-app] * The repository has a description and topics, and its `README` describes _{{NAME}}_ rather than the template.
[other] * The repository has a description and topics, and its `README` describes _{{NAME}}_.
[web-app] * The app is live on _Azure_ with its own name, tagline and icon, behind _Microsoft_ sign-in.
[web-app] * Merging a pull request to `main` deploys it to the live site.
* A new _Dependabot_ pull request creates one Dependency Update in the `{{KEY}}` space with no manual steps.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Task: Jira space

**Summary:** Create the {{NAME}} Jira Space

**Description:** Set up a dedicated company-managed _Jira_ space for _{{NAME}}_ so all of its work has one place to live.

**Why:** A space of its own keeps _{{NAME}}_ work separate from other projects, so it is easy to see what is planned, in progress and done, and every work item has a clear home from day one.

**Definition of Done:**
* The space exists with the key `{{KEY}}` and can be opened from the _Jira_ sidebar.
* The space is company-managed and its work items have the same work types and fields as the other personal spaces.
* The space uses the same field configuration scheme as the other personal spaces.
* The board has the same columns, backlog and filter as the other personal spaces.

**Technical Decisions:**
* Use `{{KEY}}` as the space key, so work item keys are short and match the project's name.
* Create the space as company-managed from the start, so it can share its settings with the other personal spaces.
* Use the same work item types and screens as the other personal spaces, so the _Skills Stash_ work item skills apply unchanged.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## [web-app] Task: Repository from the template

**Summary:** Create the GitHub Repository From the Laravel Launchpad Template

**Description:** Create the _GitHub_ repository for _{{NAME}}_ from the `laravel-launchpad` template, and clone it locally.

**Why:** Starting from the template means _{{NAME}}_ begins with a working app, automated tests and a ready-made route to production, instead of spending time rebuilding the same foundations by hand.

**Definition of Done:**
* The `{{REPO}}` repository exists on _GitHub_, created from `laravel-launchpad`, with none of the template's history.
* The repository is cloned locally, on `main`, with nothing uncommitted.

**Technical Decisions:**
* Name the repository `{{REPO}}`, because the repository name becomes the name of every _Azure_ resource and must be 2 to 32 lowercase letters, numbers and hyphens.
* Keep the repository public unless on a paid _GitHub_ plan, so the `ci` check can be required on `main` before deploys on merge are turned on.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## [other] Task: Repository

**Summary:** Create the GitHub Repository

**Description:** Create the _GitHub_ repository for _{{NAME}}_, and clone it locally.

**Why:** A repository of its own gives _{{NAME}}_ one place where all of its files are kept, versioned and reviewed, instead of being scattered across folders.

**Definition of Done:**
* The `{{REPO}}` repository exists on _GitHub_ under the `rheannemcintosh` account.
* The repository is cloned locally, on `main`, with nothing uncommitted.

**Technical Decisions:**
* Name the repository `{{REPO}}`, so it matches the project's name and the `{{KEY}}` space.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Task: Connect GitHub

**Summary:** Connect GitHub to the {{NAME}} Jira Space

**Description:** Connect the `{{REPO}}` _GitHub_ repository to the `{{KEY}}` _Jira_ space with the _GitHub for Jira_ app, so work items can show their branches, commits and pull requests.

**Why:** Without the connection, the only way to find the code for a work item is to search _GitHub_ for its key. With it, each work item's development panel shows its branch, commits and pull request, so it is easy to see how far the work has got and to jump straight to the code.

**Definition of Done:**
* The _GitHub for Jira_ app is connected to the `rheannemcintosh` _GitHub_ account.
* The _Jira_ app on _GitHub_ has access to the `{{REPO}}` repository.

**Technical Decisions:**
* Use the _GitHub for Jira_ app made by _Atlassian_, since it is free and links work by key with no extra setup.
* Link work by naming the branch after the bare work item key, such as `{{KEY}}-12`, and starting the pull request title with it.
* Rely on the default company-managed permission scheme for View Development Tools, so the development panel shows without changing permissions.

**Blockers:**
* N/A.

**Notes:**
* Only branches, commits and pull requests made after the connection are expected to link, so do this soon after the repository is created.

## Task: Repository details

**Summary:** Edit the Repository Details

**Description:** Fill in the _GitHub_ repository details for _{{NAME}}_: its description, its topics and which sections show on the repository's home page.

[web-app] **Why:** A new repository has no description or topics, so anyone landing on it can't tell what _{{NAME}}_ is or what it's built with, and it can't be found by topic. Tidying the home page sections removes an empty Releases panel the project doesn't use.
[other] **Why:** A new repository has no description or topics, so anyone landing on it can't tell what _{{NAME}}_ is, and it can't be found by topic. Tidying the home page sections removes empty panels the project doesn't use.

**Definition of Done:**
[web-app] * The repository has a description of no more than 350 characters saying what the app does and what it's built with.
[web-app] * The repository has topics covering the app's purpose and its tech stack.
[web-app] * Under Include in the home page, Releases is unchecked, Deployments stays unchecked and Packages stays checked.
[other] * The repository has a description of no more than 350 characters saying what the project is.
[other] * The repository has topics covering the project's purpose and the tools it works with.
[other] * Under Include in the home page, only the sections the repository uses are checked.

**Technical Decisions:**
[web-app] * Follow the product vision in the description, once it exists, so the two tell the same story.
[web-app] * Keep Packages on the home page, because the deploy workflow publishes the app's container image to `ghcr.io`.
[web-app] * Remove Releases, because the app deploys on merge to `main` and doesn't cut releases.
[other] * Remove Releases from the home page unless the repository starts cutting releases, so there is no empty panel.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## [web-app] Coding Task: README for a web application

**Summary:** Write the {{NAME}} README

**Description:** Replace the template's `README` with one that tells _{{NAME}}_'s own story: what it is, what it does, how it works and how to run it locally.

**Why:** The `README` is still the _Laravel_ template's guide to setting up a new app, so anyone opening the repository learns how the template works but nothing about _{{NAME}}_. A `README` about the product itself explains the problem it solves, who it is for and what it can do today, and points to the product documents for the thinking behind it.

**Definition of Done:**
* The `README` opens with the app's icon, its name, its tagline and a row of badges for the tools it uses, with no two badges of the same colour side by side.
* A nested contents list links to every section and sub-section.
* The Overview explains the problem and the idea, linking to any product documents, such as the vision and personas, where they come up.
* The Features section describes what people can do today in plain language.
* How It Works has a diagram of the app's architecture and a diagram of the route from merge to production, each with a few sentences, and both render on _GitHub_.
* Getting Started takes a fresh clone to a running app with _Sail_, and lists any optional keys and how to run the tests.
* The License section carries the all-rights-reserved note.
* Names of tools and services in the text link to their websites.

**Technical Decisions:**
* Use _Mermaid_ for both diagrams, so _GitHub_ draws them from text and they stay easy to change.
* Use the app's own `public/favicon.svg` as the `README` icon instead of an emoji, so it matches the app.
* Link the product documents where they come up in the text, not in a section of their own, so each is read in context.
* Only badge the _Azure_ services the app runs on every day, _Container Apps_ and _Azure SQL_, not the ones the setup scripts touch once.
* Leave the template's operations guides (setting up _Azure_, deploys, the _Dependabot_ to _Jira_ workflow, updating _Vite+_) out of the `README`, so it stays about the product.

**Blockers:**
* N/A.

**Notes:**
* With the icon first, `npm run brand -- --name ... --package ...` no longer renames the `README` title, and prints a note instead.

## [other] Coding Task: README

**Summary:** Write the {{NAME}} README

**Description:** Write a `README` that tells _{{NAME}}_'s own story: what it is, what it holds and how to use it.

**Why:** The `README` is the first thing anyone sees when opening the repository. A clear one explains what _{{NAME}}_ is for and shows how to start using it, without anyone needing to read the files first.

**Definition of Done:**
* The `README` opens with the project's name, its tagline and a row of badges for the tools it uses.
* A contents list links to every section.
* The Overview explains what _{{NAME}}_ is and why it exists.
* Getting Started takes someone from a fresh clone to using the project.
* The License section carries the all-rights-reserved note.
* Names of tools and services in the text link to their websites.

**Technical Decisions:**
* Keep detailed instructions next to the files they describe, and only summarise them in the `README`, so nothing has to be updated twice.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## [web-app] Task: Deploy

**Summary:** Deploy the Application

**Description:** Give _{{NAME}}_ its own name, tagline and icon, put it live on the internet for the first time, and set it up so future changes go live automatically once they pass their checks.

**Why:** Getting _{{NAME}}_ live early, under its own identity, proves the whole route from code to a working site, so every later feature can be shipped and tried out as soon as it is ready.

**Definition of Done:**
* The name, tagline and icon are committed and pushed to `main`.
* The app is reachable at its _Azure_ address and shows the _{{NAME}}_ name, tagline and icon.
* Visitors must sign in with a _Microsoft_ account before reaching the app, and an account has been registered on the app's register page.
* The `ci` status check is required on `main`.
* Merging a pull request to `main` runs the deploy workflow and the change appears on the live site.

**Technical Decisions:**
* Run `./deploy/bootstrap.sh` to brand and provision everything in one step, since it is safe to re-run if a step fails.
* Let the bootstrap script apply the branding through `npm run brand`, which also sets the _Composer_ package name and `README` title.
* Host on _Azure Container Apps_ with _Azure SQL_, using the image the deploy workflow pushes to `ghcr.io`.
* Protect the site with _Easy Auth_ so it is not open to the public.
* Deploy from _GitHub Actions_ through _OIDC_, so no long-lived _Azure_ secrets are stored in the repository.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## [web-app] Coding Task: Dependabot workflow

**Summary:** Point the Dependabot Jira Workflow at the {{NAME}} Space

**Description:** Change the `dependabot-jira` workflow so it files _{{NAME}}_'s _Dependabot_ updates in the `{{KEY}}` space rather than _Laravel Launchpad_'s `LL` space, which it names in the template.

**Why:** _{{NAME}}_ is started from the _Laravel Launchpad_ template, and the workflow keeps the template's _Jira_ space. Once the _Jira_ sign-in is added, every dependency update for _{{NAME}}_ would be filed in _Laravel Launchpad_'s space, mixing the two apps' upkeep.

**Definition of Done:**
* `JIRA_PROJECT` in `.github/workflows/dependabot-jira.yml` is `{{KEY}}`, merged to `main`.
* The link to the new work item in the run's summary opens it on `rheanne-mcintosh.atlassian.net`.

**Technical Decisions:**
* Change only what this app needs, so the workflow stays easy to compare with the template's.
* Keep `JIRA_UPDATES_FIELD` as `customfield_10156`, because the Updates field is shared across the site.
* Set `JIRA_SITE_URL` in the workflow for the summary link, because with a scoped token `JIRA_BASE_URL` is the `api.atlassian.com` gateway, which can't open work items in a browser.

**Blockers:**
* N/A.

**Notes:**
* If the template's setup script has already set the space key, this only needs checking.

## [other] Coding Task: Add Dependabot

**Summary:** Add Dependabot and Its Jira Workflow

**Description:** Set up _Dependabot_ for _{{NAME}}_, with the `dependabot-jira` workflow that files each of its updates in the `{{KEY}}` space.

**Why:** Without _Dependabot_, the packages and tools _{{NAME}}_ relies on fall out of date unless someone remembers to check them, and security fixes can be missed. Filing each update in _Jira_ means that upkeep shows on the board with the rest of the work.

**Definition of Done:**
* `.github/dependabot.yml` covers every package ecosystem the repository uses, including _GitHub Actions_, and is merged to `main`.
* `.github/workflows/dependabot-jira.yml` is merged to `main`, with `JIRA_PROJECT` set to `{{KEY}}`.
* The repository's Dependabot page on _GitHub_ lists each ecosystem with no errors.
* The link to the new work item in the run's summary opens it on `rheanne-mcintosh.atlassian.net`.

**Technical Decisions:**
* Copy the `dependabot-jira` workflow from `laravel-launchpad`, changing only what this repository needs, so every repository's stays easy to compare.
* Group the updates into one weekly pull request for each ecosystem, so there are few to review.
* Keep `JIRA_UPDATES_FIELD` as `customfield_10156`, because the Updates field is shared across the site.
* Set `JIRA_SITE_URL` in the workflow for the summary link, because with a scoped token `JIRA_BASE_URL` is the `api.atlassian.com` gateway, which can't open work items in a browser.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Task: Dependabot secrets

**Summary:** Add the Jira Sign-In as Dependabot Secrets

**Description:** Give the `{{REPO}}` repository the _Jira_ sign-in its `dependabot-jira` workflow needs, so each _Dependabot_ pull request gets its own work item.

**Why:** The workflow that files _Dependabot_ updates in _Jira_ runs on every _Dependabot_ pull request, but without a _Jira_ sign-in it skips quietly and finishes green. So none of _{{NAME}}_'s dependency upkeep would show on the board, and nothing would warn that it's missing.

**Definition of Done:**
* `JIRA_BASE_URL`, `JIRA_EMAIL` and `JIRA_API_TOKEN` are set under Settings, Secrets and variables, Dependabot on the `{{REPO}}` repository.
* The next `dependabot-jira` run doesn't show the notice that the _Jira_ sign-in is not set up.

**Technical Decisions:**
* Store them as Dependabot secrets, not Actions secrets, because workflows that _Dependabot_ starts can only read Dependabot secrets.
* Use a scoped API token with only `read:jira-work` and `write:jira-work`, so it can find the year's epic and create work items but nothing else.
* Set `JIRA_BASE_URL` to the gateway address `https://api.atlassian.com/ex/jira/<cloud id>`, because a scoped token doesn't work against the site address.
* Share the one token across every repository, set in each one, since personal _GitHub_ accounts can't share Dependabot secrets between repositories.

**Blockers:**
[web-app] * Waits for the `dependabot-jira` workflow to point at `{{KEY}}`, so updates are never filed in the `LL` space.
[other] * Waits for the `dependabot-jira` workflow to be merged.

**Notes:**
* N/A.

## Task: Dependabot check

**Summary:** Check the Dependabot Jira Workflow on the Next Dependabot Pull Request

**Description:** Check that the `dependabot-jira` workflow files the next pull request _Dependabot_ opens for _{{NAME}}_ in the `{{KEY}}` space.

**Why:** The workflow finishes green even when something it needs is missing, so the first real run is the only way to be sure it files the work item in the right space and links the pull request correctly.

**Definition of Done:**
* The next _Dependabot_ pull request's `dependabot-jira` run finishes green, with no notice that the _Jira_ sign-in isn't set up or that there's no epic.
* A Dependency Update is created in `{{KEY}}` under that year's `Dependabot Updates for YYYY` epic, with a summary naming the ecosystem and the date the pull request was opened.
* Its Updates field lists every package in the pull request, with its name, old version and new version all formatted as code.
* It has a label for each of the pull request's language labels, prefixed with `dependabot_`.
* The run's summary links to the new work item, and the link opens it on `rheanne-mcintosh.atlassian.net`.
* The pull request is renamed to start with the work item's key, has the epic's label, and shows on the work item's development panel.
* Rebasing the pull request with `@dependabot rebase` doesn't create a second work item.

**Technical Decisions:**
* Compare the new work item with one of _Calendar Cockpit_'s Dependency Updates, so every project's are laid out the same way.
* If anything is wrong, raise a Coding Task to fix the workflow rather than fixing the work item by hand.

**Blockers:**
* Waits for the workflow to be merged with `{{KEY}}` as its space, the _Jira_ sign-in to be added, and _Dependabot_'s next weekly pull request.
* Waits for that year's `Dependabot Updates for YYYY` epic to exist in the `{{KEY}}` space.

**Notes:**
* N/A.
