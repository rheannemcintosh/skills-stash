# Example Tasks

Finished Tasks to copy the shape and tone from. Markdown here stands for the ADF in each field.

## Setup: SS-4

**Summary:** Create the GitHub Repository

**Description:** Create the _GitHub_ repository for _Skills Stash_, and clone it locally.

**Why:** A repository of its own gives _Skills Stash_ one place where every skill is kept, versioned and reviewed, instead of being scattered across folders.

**Definition of Done:**
* The `skills-stash` repository exists on _GitHub_ under the `rheannemcintosh` account.
* The repository is cloned locally, on `main`, with nothing uncommitted.

**Technical Decisions:**
* Name the repository `skills-stash`, so it matches the app's name and the `SS` space.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Integration: SS-7

**Summary:** Connect GitHub to the Skills Stash Jira Space

**Description:** Connect the `skills-stash` _GitHub_ repository to the `SS` _Jira_ space with the _GitHub for Jira_ app, so work items can show their branches, commits and pull requests.

**Why:** Without the connection, the only way to find the code for a work item is to search _GitHub_ for its key. With it, each work item's development panel shows its branch, commits and pull request, so it is easy to see how far the work has got and to jump straight to the code.

**Definition of Done:**
* The _GitHub for Jira_ app is connected to the `rheannemcintosh` _GitHub_ account.
* The _Jira_ app on _GitHub_ has access to the `skills-stash` repository.

**Technical Decisions:**
* Use the _GitHub for Jira_ app made by _Atlassian_, since it is free and links work by key with no extra setup.
* Link work by naming the branch after the bare work item key, such as `SS-12`, and starting the pull request title with it.
* Rely on the default company-managed permission scheme for View Development Tools, so the development panel shows without changing permissions.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Account security: CC-97

**Summary:** Set Up Two-Factor Authentication on Rheanne's Production Account

**Description:** Turn on two-factor authentication for Rheanne's account on the live _Calendar Cockpit_ site.

**Why:** If the password is ever leaked, a second step at sign-in stops anyone else from getting into the account.

**Definition of Done:**
* Two-factor authentication is turned on and confirmed from the site's security settings.
* Signing in with the password asks for a code, and a code from the authenticator app is accepted.
* The recovery codes are stored in the password manager.

**Technical Decisions:**
* Use an authenticator app (TOTP), which is what the app's two-factor sign-in supports.
* Keep the recovery codes in the password manager, so the account can still be reached if the authenticator app is lost.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Secret: CC-82

**Summary:** Get a Production TypeSafe AI API Key

**Description:** Create a second _TypeSafe AI_ API key for the live _Calendar Cockpit_ app on _Azure_, so _Jev_ can suggest emoji in production.

**Why:** The dev key from CC-39 is only for local development. The live app needs a key of its own, so production use is kept apart from testing and either key can be revoked without affecting the other.

**Definition of Done:**
* A production API key has been created in the _TypeSafe AI_ console for _Calendar Cockpit_.
* The production key is stored in the password manager, separately from the dev key.
* A test request to `POST https://api.typesafe.ai/v1/systemone` with the model `jev-latest` returns an answer using the production key.

**Technical Decisions:**
* Use a production-only key, separate from the dev key, so either one can be revoked on its own.
* Name the key after its environment, `calendar-cockpit-prod`, to match the dev key.
* Keep the key only in the password manager and the container app's secrets, never in code, config files or tickets.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Check on a later run: CC-85

**Summary:** Check the Dependabot Epic Label on the Next Dependabot Pull Request

**Description:** Check that the epic label added to the `dependabot-jira` workflow in [CC-84](https://rheanne-mcintosh.atlassian.net/browse/CC-84) works on the next pull request _Dependabot_ opens for _Calendar Cockpit_.

**Why:** The new step only runs when _Dependabot_ opens a pull request, so it couldn't be tried on its own pull request. The first real run is the only way to be sure it finds the epic in _Jira_ and labels the pull request correctly.

**Definition of Done:**
* The pull request has the label `CC-59 | Dependabot Updates for 2026`, added by `github-actions[bot]`.
* The "Label the pull request with its epic" step passes, and no second `CC-59` label is created in the repository.
* The Dependency Update is still created with its `dependabot_` label, and the pull request is still renamed to `CC-XX | <summary>`.

**Technical Decisions:**
* Compare the pull request's labels with #49, where the epic label was added by hand.
* If anything is wrong, raise a Coding Task to fix the workflow rather than labelling the pull request by hand.

**Blockers:**
* [CC-84](https://rheanne-mcintosh.atlassian.net/browse/CC-84) needs to be merged first, because it adds the label step being checked.
* _Dependabot_'s next weekly pull request needs to be opened first, because the step only runs on one.

**Notes:**
* N/A.
