# Broken User Stories

Each section has a mistake in it. The comment under its heading has one `expect:` line for each problem the check must report, and the test fails if it reports anything else.

## GIVEN, WHEN and THEN on one line
<!--
expect: Acceptance Criteria: row 1: the criterion must have **GIVEN**, **WHEN** and **THEN**
-->

**Summary:** Add a Description to a Category

**Description:** The user can give each of their categories a short description of what it is for.

**Why:** A name like "Everyday" doesn't always say what goes in it.

**User Stories:**
* **As a** user managing my categories,<br>**I want to** describe what each one is for,<br>**So that** I can see what belongs in it.

**Acceptance Criteria:**

| **Acceptance Criteria** | **Notes / Mockups** |
| --- | --- |
| **GIVEN** I'm editing a category **WHEN** I enter a description and save **THEN** the description is saved. | * **NOTE:**<br>  * Shown under the name. |

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Story as a plain sentence
<!--
expect: User Stories: bullet 1 must read **As a**
-->

**Summary:** Add a Description to a Category

**Description:** The user can give each of their categories a short description of what it is for.

**Why:** A name like "Everyday" doesn't always say what goes in it.

**User Stories:**
* As a user managing my categories, I want to describe what each one is for, so that I can see what belongs in it.

**Acceptance Criteria:**

| **Acceptance Criteria** | **Notes / Mockups** |
| --- | --- |
| **GIVEN** I'm editing a category<br><br>**WHEN** I enter a description and save<br><br>**THEN** the description is saved. | * **NOTE:**<br>  * Shown under the name. |

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Own number column
<!--
expect: Acceptance Criteria: the header row must be Acceptance Criteria | Notes / Mockups, not # | Acceptance Criteria | Notes / Mockups.
expect: Acceptance Criteria: row 1 has 3 cells, not 2.
-->

**Summary:** Add a Description to a Category

**Description:** The user can give each of their categories a short description of what it is for.

**Why:** A name like "Everyday" doesn't always say what goes in it.

**User Stories:**
* **As a** user managing my categories,<br>**I want to** describe what each one is for,<br>**So that** I can see what belongs in it.

**Acceptance Criteria:**

| **#** | **Acceptance Criteria** | **Notes / Mockups** |
| --- | --- | --- |
| 1 | **GIVEN** I'm editing a category<br>**WHEN** I enter a description and save<br>**THEN** the description is saved. | Shown under the name. |

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Notes cell as lines, criterion without a full stop
<!--
expect: Acceptance Criteria: row 1: the criterion must end in a full stop.
expect: Acceptance Criteria: row 1: the notes cell must be a bullet **NOTE:**
-->

**Summary:** Add a Description to a Category

**Description:** The user can give each of their categories a short description of what it is for.

**Why:** A name like "Everyday" doesn't always say what goes in it.

**User Stories:**
* **As a** user managing my categories,<br>**I want to** describe what each one is for,<br>**So that** I can see what belongs in it.

**Acceptance Criteria:**

| **Acceptance Criteria** | **Notes / Mockups** |
| --- | --- |
| **GIVEN** I'm editing a category<br><br>**WHEN** I enter a description and save<br><br>**THEN** the description is saved | * **NOTE:**<br>  * Shown under the name.<br>Up to 255 characters. |

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Technical detail and a Definition of Done
<!--
expect: Definition of Done: must be left empty: a User Story has no Definition of Done.
expect: Definition of Done: must have no code marks
-->

**Summary:** Add a Description to a Category

**Description:** The user can give each of their categories a short description of what it is for.

**Why:** A name like "Everyday" doesn't always say what goes in it.

**User Stories:**
* **As a** user managing my categories,<br>**I want to** describe what each one is for,<br>**So that** I can see what belongs in it.

**Acceptance Criteria:**

| **Acceptance Criteria** | **Notes / Mockups** |
| --- | --- |
| **GIVEN** I'm editing a category<br><br>**WHEN** I enter a description and save<br><br>**THEN** the description is saved. | * N/A. |

**Definition of Done:**
* The `description` column exists on `categories`.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Old layout, with line breaks and a plain notes cell
<!--
expect: Acceptance Criteria: row 1: the criterion must have **GIVEN**, **WHEN** and **THEN**
expect: Acceptance Criteria: row 1: the notes cell must be a bullet **NOTE:**
expect: Acceptance Criteria: row 2: the notes cell must be a bullet **NOTE:**
-->

**Summary:** Add a Description to a Category

**Description:** The user can give each of their categories a short description of what it is for.

**Why:** A name like "Everyday" doesn't always say what goes in it.

**User Stories:**
* **As a** user managing my categories,<br>**I want to** describe what each one is for,<br>**So that** I can see what belongs in it.

**Acceptance Criteria:**

| **Acceptance Criteria** | **Notes / Mockups** |
| --- | --- |
| **GIVEN** I'm editing a category<br>**WHEN** I enter a description and save<br>**THEN** the description is saved. | Shown under the name. |
| **GIVEN** a category has a description<br><br>**WHEN** I clear it and save<br><br>**THEN** the category no longer has a description. | N/A. |

**Blockers:**
* N/A.

**Notes:**
* N/A.
