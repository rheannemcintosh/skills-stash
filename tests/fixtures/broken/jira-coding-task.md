# Broken Coding Tasks

Each section has a mistake in it. The comment under its heading has one `expect:` line for each problem the check must report, and the test fails if it reports anything else.

## Three-sentence description
<!--
expect: Description: must be at most 2 sentences, not 3.
-->

**Summary:** Upgrade PHP to 8.4.27

**Description:** Update _PHP_ in _Calendar Cockpit_ to 8.4.27. It fixes CVE-2026-109618. It was announced on 21 October 2026.

**Why:** Both flaws are rated critical and could let an attacker take control of the server.

**Definition of Done:**
* The production container reports _PHP_ 8.4.27 or later.

**Technical Decisions:**
* Pin the `Dockerfile` base images to `8.4.27`, so the fix shows in the diff.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Sections put in the description
<!--
expect: Description: must be one paragraph, with no headings: each section has its own field.
-->

**Summary:** Set Up the Jev Emoji Suggestions

**Description:** Connect _Calendar Cockpit_ to _Jev_ so the app can get back the emoji that fits best.

### Definition of Done

**Why:** The sub-category pages need a quick, safe way to get an emoji suggestion.

**Definition of Done:**
* A signed-in user can ask for a suggestion.

**Technical Decisions:**
* Fake _Jev_ in tests with `Http::fake()`.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Why split into two paragraphs
<!--
expect: Why: must be one paragraph, not 2.
-->

**Summary:** Set Up the Jev Emoji Suggestions

**Description:** Connect _Calendar Cockpit_ to _Jev_ so the app can get back the emoji that fits best.

**Why:** The sub-category pages need a quick, safe way to get an emoji suggestion.

Asking from the server keeps the _Jev_ API key private.

**Definition of Done:**
* A signed-in user can ask for a suggestion.

**Technical Decisions:**
* Fake _Jev_ in tests with `Http::fake()`.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Acceptance criteria on a Coding Task
<!--
expect: Acceptance Criteria: must be left empty: a Coding Task has no Acceptance Criteria.
-->

**Summary:** Set Up the Jev Emoji Suggestions

**Description:** Connect _Calendar Cockpit_ to _Jev_ so the app can get back the emoji that fits best.

**Why:** The sub-category pages need a quick, safe way to get an emoji suggestion.

**Definition of Done:**
* A signed-in user can ask for a suggestion.

**Technical Decisions:**
* Fake _Jev_ in tests with `Http::fake()`.

**Acceptance Criteria:**

| **Acceptance Criteria** | **Notes / Mockups** |
| --- | --- |
| **GIVEN** I'm signed in<br>**WHEN** I ask<br>**THEN** I get an emoji. | N/A. |

**Blockers:**
* N/A.

**Notes:**
* N/A.
