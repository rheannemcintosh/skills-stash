# Broken Epics

Each section has a mistake in it. The comment under its heading has one `expect:` line for each problem the check must report, and the test fails if it reports anything else.

## Goal in two sentences
<!--
expect: Goal: must be one sentence, not 2.
-->

**Summary:** Patch PHP to 8.4.28

**Description:** Move every environment _Calendar Cockpit_ runs in onto a patched version of _PHP_.

**Goal:** _Calendar Cockpit_ runs on _PHP_ 8.4.28 or later. This is true everywhere.

**Value:** Several of the flaws are rated critical.

**Scope:**
* Upgrading the live server to _PHP_ 8.4.28.

**Out of Scope:**
* Moving to _PHP_ 8.5.

**Exit Criteria:**
* All work items in the epic are merged.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Out of Scope left empty
<!--
expect: Out of Scope: can't be `N/A.`
-->

**Summary:** Patch PHP to 8.4.28

**Description:** Move every environment _Calendar Cockpit_ runs in onto a patched version of _PHP_.

**Goal:** _Calendar Cockpit_ runs on _PHP_ 8.4.28 or later everywhere.

**Value:** Several of the flaws are rated critical.

**Scope:**
* Upgrading the live server to _PHP_ 8.4.28.

**Out of Scope:**
* N/A.

**Exit Criteria:**
* All work items in the epic are merged.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Four-sentence description and Technical Decisions filled
<!--
expect: Description: must be at most 3 sentences, not 4.
expect: Technical Decisions: must be left empty: an Epic has no Technical Decisions.
-->

**Summary:** Patch PHP to 8.4.28

**Description:** Move every environment onto a patched _PHP_. It fixes 14 flaws. They were announced in November. All three environments need it.

**Goal:** _Calendar Cockpit_ runs on _PHP_ 8.4.28 or later everywhere.

**Value:** Several of the flaws are rated critical.

**Scope:**
* Upgrading the live server to _PHP_ 8.4.28.

**Out of Scope:**
* Moving to _PHP_ 8.5.

**Exit Criteria:**
* All work items in the epic are merged.

**Technical Decisions:**
* Pin the base image to `8.4.28`.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Scope bullet without a full stop
<!--
expect: Scope: bullet 2 must end in a full stop.
-->

**Summary:** Patch PHP to 8.4.28

**Description:** Move every environment _Calendar Cockpit_ runs in onto a patched version of _PHP_.

**Goal:** _Calendar Cockpit_ runs on _PHP_ 8.4.28 or later everywhere.

**Value:** Several of the flaws are rated critical.

**Scope:**
* Upgrading the live server to _PHP_ 8.4.28.
* Getting local development onto the patched _PHP_

**Out of Scope:**
* Moving to _PHP_ 8.5.

**Exit Criteria:**
* All work items in the epic are merged.

**Blockers:**
* N/A.

**Notes:**
* N/A.
