# Example Coding Tasks

Finished Coding Tasks to copy the shape and tone from. Markdown here stands for the ADF in each field.

## New piece of the project: SS-9

**Summary:** Create the Task Skill

**Description:** Write the _Skills Stash_ skill that creates Task work items: units of work with no direct user value, such as setup or configuration.

**Why:** A skill just for Task work items means each one is written in the same shape every time, with the right summary style and every section filled in, so it can be created in any personal _Jira_ space without tidying.

**Definition of Done:**
* A `jira-task` skill exists in the `skills-stash` repository, with a `SKILL.md` whose description makes it trigger when someone asks for a Task work item.
* The skill writes the summary in the style Task work items use.
* The skill fills the description and the Why, Definition of Done, Technical Decisions, Blockers and Notes fields, as the personal _Jira_ spaces set them out.

**Technical Decisions:**
* Name the skill `jira-task`, so the _Jira_ work item skills sort together.
* Put each section in its own _Jira_ field rather than all in the description, matching how the personal spaces are set up.
* Italicise the application name wherever it appears, as the other work items do.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Integration with an outside API: CC-40

**Summary:** Set Up the Jev Emoji Suggestions

**Description:** Connect _Calendar Cockpit_ to _Jev_ so the app can send a sub-category's name and category and get back the emoji that fits it best.

**Why:** The sub-category pages need a quick, safe way to get an emoji suggestion. Asking from the server keeps the _Jev_ API key private, and lets the forms carry on as normal when _Jev_ doesn't answer.

**Definition of Done:**
* A signed-in user can ask for a suggestion for a name and category, and gets back an emoji from the candidate list or no suggestion.
* When _Jev_ errors, times out or isn't confident enough, no suggestion is returned instead of an error.
* Guests can't ask for a suggestion, and a blank name or one over 50 characters is rejected.
* Feature tests cover a suggestion, low confidence, a _Jev_ failure, a guest and invalid input, without calling _Jev_.
* `TYPESAFE_API_KEY` is listed in `.env.example`.

**Technical Decisions:**
* Call `POST https://api.typesafe.ai/v1/systemone` with the model `jev-latest` using _Laravel_'s `Http` client, as _TypeSafe AI_ has no PHP SDK.
* Read the key from `TYPESAFE_API_KEY` through `config/services.php`.
* Ask one choice question, with the sub-category and category names as the state and a curated list of up to 255 emoji, each with a short description of when it fits, as the criteria, to stay within _Jev_'s single-stage limit.
* Only return _Jev_'s choice when its confidence meets a threshold set in config.
* Use a short timeout of about 2 seconds, and throttle the route.
* Fake _Jev_ in tests with `Http::fake()`.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Security upgrade: CC-24 (Technical Decisions shortened)

**Summary:** Upgrade PHP to 8.4.27

**Description:** Update the version of _PHP_ that _Calendar Cockpit_ runs on to the newly released 8.4.27, everywhere it runs: the live server, the automated test pipeline and local development. This release fixes two critical security flaws in _PHP_ itself (CVE-2026-109618 and CVE-2026-109619), announced on 21 October 2026.

**Why:** Both flaws are rated critical (9.2 out of 10) and could let an attacker on the internet take control of the server running _Calendar Cockpit_ without needing to log in. The problem is in _PHP_ itself rather than in _Laravel_ or our own code, so no change to the app can protect it. The _PHP_ team says updating is the only complete fix. Some early attack attempts have already been reported, so this should be done ahead of other work.

**Definition of Done:**
* The production container reports _PHP_ 8.4.27 or later (`php -v` inside the running container).
* The CI test workflow runs on _PHP_ 8.4.27 or later, shown in the Setup PHP step's log, and the full suite (`composer ci:check`) passes.
* `composer install` refuses to run on a _PHP_ version older than 8.4.27.

**Technical Decisions:**
* Affected versions are _PHP_ 8.2 before 8.2.35, 8.3 before 8.3.36, 8.4 before 8.4.27 and 8.5 before 8.5.12. We are on the 8.4 branch (local CLI is currently 8.4.17), so the target is 8.4.27. No move to _PHP_ 8.5 is needed.
* No _Laravel_ or _Composer_ package upgrade is needed. _Laravel_ 13.32 is not the vulnerable component; the fix comes from the _PHP_ runtime.
* Pin the `Dockerfile` base images to the patched patch version rather than the floating `8.4` tag: `serversideup/php:8.4.27-cli` for the build stage and `serversideup/php:8.4.27-fpm-nginx` for the runtime stage. Pinning makes the fix visible in the diff and stops a stale cached `8.4` layer from shipping the vulnerable version. Build with `--pull --no-cache`.
* Raise the _Composer_ _PHP_ constraint in `composer.json` from `^8.4.1` to `^8.4.27` and refresh `composer.lock` (`composer update --lock`) so no environment can install on a vulnerable _PHP_.
* In `.github/workflows/tests.yml`, set `php-version` to `8.4.27` in the `shivammathur/setup-php` step instead of `8.4`, so the runner cannot silently use a cached older build.
* Rebuild the _Sail_ image in `docker/8.4` with `sail build --no-cache` so it picks up the patched `php8.4-*` packages. Check the installed version, because the repository may lag behind upstream.
* Sources: _php.net_ security release announcement (21 Oct 2026), _Rapid7_ ETR on CVE-2026-109618/109619, _Canadian Centre for Cyber Security_ alert AL26-026.

**Blockers:**
* N/A.

**Notes:**
* N/A.
