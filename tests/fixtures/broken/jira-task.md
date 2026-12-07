# Broken Tasks

Each section has a mistake in it. The comment under its heading has one `expect:` line for each problem the check must report, and the test fails if it reports anything else.

## Missing full stop on a bullet
<!--
expect: Definition of Done: bullet 2 must end in a full stop.
-->

**Summary:** Create the GitHub Repository

**Description:** Create the _GitHub_ repository for _Skills Stash_, and clone it locally.

**Why:** A repository of its own gives _Skills Stash_ one place where every skill is kept.

**Definition of Done:**
* The `skills-stash` repository exists on _GitHub_.
* The repository is cloned locally

**Technical Decisions:**
* Name the repository `skills-stash`, so it matches the app's name.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Two-sentence description
<!--
expect: Description: must be one sentence, not 2.
-->

**Summary:** Create the GitHub Repository

**Description:** Create the _GitHub_ repository for _Skills Stash_. Then clone it locally.

**Why:** A repository of its own gives _Skills Stash_ one place where every skill is kept.

**Definition of Done:**
* The `skills-stash` repository exists on _GitHub_.

**Technical Decisions:**
* Name the repository `skills-stash`, so it matches the app's name.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Why written as a list
<!--
expect: Why: must be a paragraph, not a bullet list.
-->

**Summary:** Create the GitHub Repository

**Description:** Create the _GitHub_ repository for _Skills Stash_, and clone it locally.

**Why:**
* A repository of its own gives _Skills Stash_ one place where every skill is kept.

**Definition of Done:**
* The `skills-stash` repository exists on _GitHub_.

**Technical Decisions:**
* Name the repository `skills-stash`, so it matches the app's name.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Empty Blockers written as a paragraph without a full stop
<!--
expect: Blockers: must be a bullet list, not a paragraph.
-->

**Summary:** Create the GitHub Repository

**Description:** Create the _GitHub_ repository for _Skills Stash_, and clone it locally.

**Why:** A repository of its own gives _Skills Stash_ one place where every skill is kept.

**Definition of Done:**
* The `skills-stash` repository exists on _GitHub_.

**Technical Decisions:**
* Name the repository `skills-stash`, so it matches the app's name.

**Blockers:** N/A

**Notes:**
* N/A.

## Notes as "None"
<!--
expect: Notes: write an empty field as `N/A.`, not `None`.
-->

**Summary:** Create the GitHub Repository

**Description:** Create the _GitHub_ repository for _Skills Stash_, and clone it locally.

**Why:** A repository of its own gives _Skills Stash_ one place where every skill is kept.

**Definition of Done:**
* The `skills-stash` repository exists on _GitHub_.

**Technical Decisions:**
* Name the repository `skills-stash`, so it matches the app's name.

**Blockers:**
* N/A.

**Notes:**
* None

## Summary with a full stop and code marks, Technical Decisions missing
<!--
expect: Summary: must not end in a full stop.
expect: Summary: must have no italics, bold or code marks.
expect: Technical Decisions: is missing or empty.
-->

**Summary:** Create the `skills-stash` Repository.

**Description:** Create the _GitHub_ repository for _Skills Stash_, and clone it locally.

**Why:** A repository of its own gives _Skills Stash_ one place where every skill is kept.

**Definition of Done:**
* The `skills-stash` repository exists on _GitHub_.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Definition of Done left as N/A
<!--
expect: Definition of Done: can't be `N/A.`
-->

**Summary:** Create the GitHub Repository

**Description:** Create the _GitHub_ repository for _Skills Stash_, and clone it locally.

**Why:** A repository of its own gives _Skills Stash_ one place where every skill is kept.

**Definition of Done:**
* N/A.

**Technical Decisions:**
* Name the repository `skills-stash`, so it matches the app's name.

**Blockers:**
* N/A.

**Notes:**
* N/A.
