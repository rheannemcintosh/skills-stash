# GitHub Commands and Screens

The exact commands and pages, as they were in December 2026 with `gh` 2.103. If something isn't where this says, look for it nearby, then tell the user what changed so this file can be updated.

Replace these throughout:

| Placeholder | Meaning | Example |
|---|---|---|
| `<owner>` | GitHub account | `rheannemcintosh` |
| `<name>` | Repository name | `todo-tally` |
| `<KEY>` | Jira space key | `TT` |
| `<site>` | Jira site | `https://rheanne-mcintosh.atlassian.net` |

## Check first

```bash
gh auth status
gh repo view <owner>/<name>
ls -d ~/"GitHub Repositories/<name>"
```

The last two should both fail for a new repository. `gh repo view` also fails when you're offline or signed out, so only trust "Could not resolve to a Repository".

## Create and clone

Put the description in single quotes. If it has an apostrophe, write it as `'\''`. Use `--private` instead of `--public` if that was agreed.

**From the template:**

```bash
cd ~/"GitHub Repositories"
gh repo create <owner>/<name> --template <owner>/laravel-launchpad --public --description '<description>' --clone
```

GitHub copies the template in the background. If the clone fails or is empty, the repository still exists, so don't create it again. Wait a few seconds, then run `gh repo clone <owner>/<name>`, or `git pull origin main` inside an empty clone.

**Blank, with a README:**

```bash
cd ~/"GitHub Repositories"
gh repo create <owner>/<name> --public --description '<description>' --add-readme --clone
```

**From an existing folder:**

1. Look at what would be published. Run these inside the folder. The last two need it to be a Git repository already:

   ```bash
   git status --short --ignored
   git ls-files
   git log --all --name-only --format= | sort -u
   ```

   Look for names such as `.env`, `*.pem`, `*.key` and `credentials`, and search the files and history for keys and passwords. Use a secret scanner such as `gitleaks` if one is installed.
2. If it isn't a Git repository, run `git init -b main`, add a `.gitignore`, and make the first commit. Show the user the list of files before committing.
3. If the branch isn't `main`, ask before renaming it. If there is already an `origin` remote, stop and ask.
4. Create and push:

   ```bash
   gh repo create <owner>/<name> --public --description '<description>' --source . --remote origin --push
   ```

**Check the clone:**

```bash
git -C ~/"GitHub Repositories/<name>" status -sb
git -C ~/"GitHub Repositories/<name>" log --oneline -3
```

## Fill in the details

```bash
gh repo edit <owner>/<name> --description '<description>' --add-topic <topic>,<topic>
```

Add `--homepage '<address>'` only for a site anyone can open. If the site is behind a sign-in, such as Microsoft Easy Auth, leave it out, as for every `laravel-launchpad` app. To clear an address that shouldn't be there, use `--homepage ''`.

On an existing repository, `--add-topic` keeps the old topics, so use `--remove-topic` for any that no longer fit.

**Home page sections**, in the browser, signed in as the owner:

1. Open `https://github.com/<owner>/<name>`.
2. Select the cog next to **About**.
3. Under **Include in the home page**, tick or untick **Releases**, **Deployments** and **Packages**.
4. Select **Save changes**.

If the browser isn't signed in, ask the user to sign in. Never enter their password.

### Default labels

GitHub adds these ten to a new repository, as listed in [its documentation](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/managing-labels#about-default-labels): `accessibility`, `bug`, `documentation`, `duplicate`, `enhancement`, `good first issue`, `help wanted`, `invalid`, `question` and `wontfix`.

1. **List what is there.** `gh` shows only 30 labels unless you raise the limit:

   ```bash
   gh label list --repo <owner>/<name> --limit 1000 --json name,isDefault --jq '.[] | "\(.isDefault)\t\(.name)"'
   ```

   GitHub's own start with `true`. Only the ten names above can go. Epic labels, such as `TT-1 | Set Up Todo Tally`, and the ones Dependabot adds, such as `dependencies`, `php`, `javascript` and `github_actions`, always stay. If GitHub has added a new default, tell the user rather than deleting it.

2. **On an existing repository, see where each one is used.** This only reads. It prints the issues and pull requests that have each label, open or closed:

   ```bash
   for label in "accessibility" "bug" "documentation" "duplicate" "enhancement" "good first issue" "help wanted" "invalid" "question" "wontfix"; do
     echo "== $label"
     gh issue list --repo <owner>/<name> --state all --label "$label"
     gh pr list --repo <owner>/<name> --state all --label "$label"
   done
   ```

   If a label has anything under it, ask before deleting it. Deleting a label takes it off every issue and pull request, and adding it again doesn't put it back on them.

3. **Delete them one at a time,** leaving out any that aren't there or that the user wants to keep:

   ```bash
   gh label delete "accessibility" --repo <owner>/<name> --yes
   gh label delete "bug" --repo <owner>/<name> --yes
   gh label delete "documentation" --repo <owner>/<name> --yes
   gh label delete "duplicate" --repo <owner>/<name> --yes
   gh label delete "enhancement" --repo <owner>/<name> --yes
   gh label delete "good first issue" --repo <owner>/<name> --yes
   gh label delete "help wanted" --repo <owner>/<name> --yes
   gh label delete "invalid" --repo <owner>/<name> --yes
   gh label delete "question" --repo <owner>/<name> --yes
   gh label delete "wontfix" --repo <owner>/<name> --yes
   ```

   `--yes` skips `gh`'s own question, so only run this once the user has agreed.

## Connect to Jira

The GitHub for Jira app is already installed and connected on the Jira side, so only GitHub needs changing. The GitHub CLI's sign-in can't list or change an app's access, so use the browser.

1. Select the profile picture, then **Settings**.
2. Under **Integrations**, select **Applications**, then **Installed GitHub Apps**.
3. Select **Configure** next to **Jira**. GitHub may ask the user to confirm it's them, which only they can do.
4. Look at **Repository access**:
   - **All repositories:** nothing to do. The new one is included.
   - **Only select repositories:** open **Select repositories**, add `<name>`, and select **Save**. Leave the others as they are.

If Jira isn't in the list, the app isn't installed on this account. Tell the user rather than installing it.

**To see it working,** open a work item with a branch or pull request made after connecting, and look at its development panel. It can take a few minutes. If there isn't one yet, say this wasn't checked rather than making a test branch.

## Dependabot work items

### Point the workflow at the space

`./deploy/bootstrap.sh` does this for a `laravel-launchpad` app when it is first deployed. Do it by hand only if the app won't be deployed soon, or wasn't made from the template.

In `.github/workflows/dependabot-jira.yml`:

1. Set `JIRA_PROJECT` to `<KEY>`. The template has `LL`.
2. If there is no `JIRA_SITE_URL`, add it under `env`, next to `JIRA_PROJECT`:

   ```yaml
     # Where people open work items in a browser, for the link in the run's summary. The
     # JIRA_BASE_URL secret can't be used for it: with a scoped API token it's the
     # api.atlassian.com address, which only answers API calls.
     JIRA_SITE_URL: <site>
   ```

3. In the line that starts `echo "Created [$key]`, use `${JIRA_SITE_URL%/}` instead of `${JIRA_BASE_URL%/}`. Leave every other `JIRA_BASE_URL` alone.
4. Leave `JIRA_UPDATES_FIELD` as it is. The field is shared by every space on the site.

This ships in a pull request, so it needs a Coding Task and a branch named after it.

### Add the secrets

They must be **Dependabot** secrets, because workflows that Dependabot starts can't read Actions secrets. Each repository needs its own copy.

| Secret | Value |
|---|---|
| `JIRA_BASE_URL` | `https://api.atlassian.com/ex/jira/<cloud id>` |
| `JIRA_EMAIL` | The email address of the Atlassian account that owns the token |
| `JIRA_API_TOKEN` | The shared scoped token, with only `read:jira-work` and `write:jira-work` |

Find the cloud ID at `<site>/_edge/tenant_info`. A scoped token doesn't work with the site's own address.

Give the user these to run in their own terminal. Each one asks for the value, so nothing ends up in the chat or the shell history:

```bash
gh secret set JIRA_BASE_URL --app dependabot --repo <owner>/<name>
```

```bash
gh secret set JIRA_EMAIL --app dependabot --repo <owner>/<name>
```

```bash
gh secret set JIRA_API_TOKEN --app dependabot --repo <owner>/<name>
```

If they no longer have the token, they can make a new one at `https://id.atlassian.com/manage-profile/security/api-tokens`, and keep it in their password manager.

Check the names, which is all GitHub will show:

```bash
gh secret list --app dependabot --repo <owner>/<name>
```

### Check the next run

The only real test is the next Dependabot pull request. In its `dependabot-jira` run, look for notices as well as failures: a missing secret or epic only shows as a notice on a green run.

## Protect main

Find the check's exact name on a recent pull request or commit. It is the job's name, not the workflow's:

```bash
gh api repos/<owner>/<name>/commits/main/check-runs --jq '.check_runs[].name'
```

Make sure the workflow runs on every `pull_request`, with no `paths` filter. Then see whether `main` is already protected. "Branch not protected" means it isn't. If it is, leave it alone:

```bash
gh api repos/<owner>/<name>/branches/main/protection
gh api repos/<owner>/<name>/rulesets
```

Require the check, matching the other repositories. This example is for `ci`:

```bash
gh api --method PUT repos/<owner>/<name>/branches/main/protection --input - <<'JSON'
{
  "required_status_checks": { "strict": false, "checks": [{ "context": "ci", "app_id": 15368 }] },
  "enforce_admins": false,
  "required_pull_request_reviews": null,
  "restrictions": null
}
JSON
```

`15368` is GitHub Actions, so no other app can pass the check. A 403 on a private repository means the plan doesn't allow protection. Tell the user, and don't make the repository public to get round it.

## Read it all back

```bash
gh repo view <owner>/<name> --json name,visibility,description,homepageUrl,repositoryTopics,defaultBranchRef,templateRepository,url
gh label list --repo <owner>/<name> --limit 1000
gh api repos/<owner>/<name>/contents/.github/workflows/dependabot-jira.yml -H 'Accept: application/vnd.github.raw' | grep -E 'JIRA_(PROJECT|SITE_URL):'
gh secret list --app dependabot --repo <owner>/<name>
gh api repos/<owner>/<name>/branches/main/protection --jq '.required_status_checks.contexts'
```

An empty `homepageUrl` is right when no website was agreed.

Reload the repository's page to check the home page sections, and the Jira app's **Configure** page to check its access.
