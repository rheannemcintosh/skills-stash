# Example Bugs

Finished Bugs to copy the shape and tone from. Markdown here stands for the ADF in each field. These are rewritten from CC-125, LL-28 and LL-29, which were created before the Bug format had its own fields.

## Error on one database: from CC-125

**Summary:** Passkey Removal Fails on SQL Server

**Description:** Removing a passkey from the Security settings page in _Calendar Cockpit_ fails on _SQL Server_, so a lost or replaced device's passkey can't be taken off the account.

**Replication Steps:**
1. Run _Calendar Cockpit_ against _SQL Server_.
2. Sign in as a user with at least one passkey.
3. Open the Security settings page.
4. Remove one of your own passkeys.

**Expected Behaviour:** The passkey is deleted and you are returned to the Security settings page, which no longer lists it.

**Actual Behaviour:** The request is refused with a `403 Forbidden`, even though the passkey belongs to the signed-in user, and the passkey is still listed.

**Blockers:**
* N/A.

**Notes:**
* _SQL Server_ returns `BIGINT` columns as strings, so the package's ownership check compares `"1"` to `1` and fails.

## Failing scheduled run: from LL-28

**Summary:** Dependabot Cannot Resolve Composer Updates

**Description:** _Dependabot_'s weekly check for updates to the PHP packages of _Laravel Launchpad_ fails on every run, so no PHP package update is ever proposed, in the template or in any app made from it.

**Replication Steps:**
1. Open the Actions tab of the repository.
2. Find a Dependabot Updates run whose title starts with `composer in /`.
3. Open the run and read the log.

**Expected Behaviour:** The run finishes without errors, and opens a pull request when a PHP package has a newer version.

**Actual Behaviour:** The run fails. `inertia-laravel`, `fortify`, `framework`, `larastan` and `sail` are each reported as `dependency_file_not_resolvable`, because `symfony/process` needs PHP 8.4.1 or newer while _Dependabot_ is working with PHP 8.4.

**Blockers:**
* N/A.

**Notes:**
* _Dependabot_ reads its PHP version from the lowest version the requirement in `composer.json` allows.

## Fails only in some setups: from LL-29

**Summary:** Bootstrap Tests Fail in an App With a Different Icon

**Description:** In an app made from _Laravel Launchpad_ whose icon is not the default rocket, the first test run on _GitHub_ fails, so the first pull request in a new app is red.

**Replication Steps:**
1. Create a new repository from the template.
2. Run the setup command, choosing an icon other than the rocket.
3. Open the Actions tab and find the tests run for the commit named Set the app name, tagline and icon.

**Expected Behaviour:** Every test passes, whichever icon was chosen.

**Actual Behaviour:** Two tests in the setup command's test file fail, including the one about the name in `.env.example` being the default. Both expect the icon to be the rocket.

**Blockers:**
* N/A.

**Notes:**
* The two tests read the app's real icon file, which now holds the chosen icon.
* An earlier check simulated a different name and package but not a different icon, so it missed this.
