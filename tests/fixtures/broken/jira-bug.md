# Broken Bugs

Each section has a mistake in it. The comment under its heading has one `expect:` line for each problem the check must report, and the test fails if it reports anything else.

## Replication Steps as bullets
<!--
expect: Replication Steps: must be a numbered list, not a bullet list.
-->

**Summary:** Passkey Removal Fails on SQL Server

**Description:** Removing a passkey in _Calendar Cockpit_ fails on _SQL Server_, so a lost device's passkey can't be taken off the account.

**Replication Steps:**
* Sign in as a user with at least one passkey.
* Remove one of your own passkeys.

**Expected Behaviour:** The passkey is deleted.

**Actual Behaviour:** The request is refused with a `403 Forbidden`.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Summary names the fix
<!--
expect: Summary: must not start with "Fix"
-->

**Summary:** Fix Passkey Removal on SQL Server

**Description:** Removing a passkey in _Calendar Cockpit_ fails on _SQL Server_, so a lost device's passkey can't be taken off the account.

**Replication Steps:**
1. Sign in as a user with at least one passkey.
2. Remove one of your own passkeys.

**Expected Behaviour:** The passkey is deleted.

**Actual Behaviour:** The request is refused with a `403 Forbidden`.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Step without a full stop, Why filled in
<!--
expect: Replication Steps: step 2 must end in a full stop.
expect: Why: must be left empty: a Bug has no Why.
-->

**Summary:** Passkey Removal Fails on SQL Server

**Description:** Removing a passkey in _Calendar Cockpit_ fails on _SQL Server_, so a lost device's passkey can't be taken off the account.

**Why:** A lost device's passkey should be removable.

**Replication Steps:**
1. Sign in as a user with at least one passkey.
2. Remove one of your own passkeys

**Expected Behaviour:** The passkey is deleted.

**Actual Behaviour:** The request is refused with a `403 Forbidden`.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Actual Behaviour missing its full stop
<!--
expect: Actual Behaviour: must end in a full stop.
-->

**Summary:** Passkey Removal Fails on SQL Server

**Description:** Removing a passkey in _Calendar Cockpit_ fails on _SQL Server_, so a lost device's passkey can't be taken off the account.

**Replication Steps:**
1. Sign in as a user with at least one passkey.
2. Remove one of your own passkeys.

**Expected Behaviour:** The passkey is deleted.

**Actual Behaviour:** The request is refused with a `403 Forbidden`

**Blockers:**
* N/A.

**Notes:**
* N/A.
