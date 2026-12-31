# Example User Stories

Finished User Stories to copy the shape and tone from. Markdown here stands for the ADF in each field. In the User Stories, `<br>` marks a hard break. In the tables, `<br><br>` starts a new paragraph, and `<br>` followed by an indented `*` starts a bullet nested under the one before.

These were written before the current table layout, so in _Jira_ their tables look different. Copy the layout from here.

## New field on an existing form: CC-143

**Summary:** Add a Description to a Category

**Description:** The user can give each of their categories a short description of what it is for, so they can see it at a glance and _Calendar Cockpit_ knows more about it than just its name.

**Why:** A name like "Everyday" or "Life Admin" doesn't always say what goes in it. A short description captures what the user means by each category, reminds them when choosing where something goes, and gives suggestions more to go on.

**User Stories:**
* **As a** user managing my categories,<br>**I want to** describe what each one is for,<br>**So that** I can see what belongs in it, and my calendar items are matched to the right one.

**Acceptance Criteria:**

| **Acceptance Criteria** | **Notes / Mockups** |
| --- | --- |
| **GIVEN** I'm creating or editing a category<br><br>**WHEN** I enter a description and save<br><br>**THEN** the description is saved with the category. | * **NOTE:**<br>  * Shown as a text box under the name.<br>  * Plain text, up to 255 characters. |
| **GIVEN** I'm creating or editing a category<br><br>**WHEN** I leave the description empty and save<br><br>**THEN** the category saves without one. | * **NOTE:**<br>  * The description is optional. Existing categories start with no description. |
| **GIVEN** a category has a description<br><br>**WHEN** I clear it and save<br><br>**THEN** the category no longer has a description. | * N/A. |
| **GIVEN** I'm writing a description for a category<br><br>**WHEN** I type in the description box<br><br>**THEN** I can see how many of the 255 characters I've used. | * **NOTE:**<br>  * Shown under the box on the right, such as "120 / 255". Turns red only if I try to go past 255. |
| **GIVEN** the description is already 255 characters<br><br>**WHEN** I try to type or paste more<br><br>**THEN** nothing more is added<br><br>**AND** I'm told the description cannot be longer than 255 characters. | * **NOTE:**<br>  * The message goes away once I delete a character. |
| **GIVEN** a description longer than 255 characters reaches the server<br><br>**WHEN** I save<br><br>**THEN** I'm told the description is too long<br><br>**AND** nothing is saved. | * **NOTE:**<br>  * Only happens if something gets past the box's limit. |
| **GIVEN** a category has a description<br><br>**WHEN** I view the categories page<br><br>**THEN** the description is shown under the category's name. | * **NOTE:**<br>  * Categories without a description look as they do now. |
| **GIVEN** I changed a category's description<br><br>**WHEN** I view the category's history<br><br>**THEN** the change shows the description before and after. | * **NOTE:**<br>  * Listed in the same order as the form, after the name. |

**Blockers:**
* N/A.

**Notes:**
* _Jev_ uses the description when suggesting a sub-category in CC-127, an emoji in CC-144, and a category in CC-145.
* A future MCP server could also share the description.

## New view of existing data: CC-122

**Summary:** See the Changes Made to a Sub-Category

**Description:** Shows a history of the changes made to each sub-category in _Calendar Cockpit_.

**Why:** Sub-categories set defaults for the calendar items in them. Seeing how a sub-category has changed, including when it moved to another category, makes it easier to understand the set-up and to spot a change made by mistake.

**User Stories:**
* **As a** user managing my sub-categories,<br>**I want to** see the changes that have been made to a sub-category,<br>**So that** I know how my set-up has changed over time.

**Acceptance Criteria:**

| **Acceptance Criteria** | **Notes / Mockups** |
| --- | --- |
| **GIVEN** I'm on a sub-category's edit page<br><br>**WHEN** I open its history<br><br>**THEN** I see each change made to it, newest first. | * N/A. |
| **GIVEN** a sub-category has been changed<br><br>**WHEN** I look at that change<br><br>**THEN** I see each field that changed, with its old and new values. | * **NOTE:**<br>  * Fields show the names used in the app. The default time type shows its label, not its stored value. |
| **GIVEN** a sub-category has been moved to another category<br><br>**WHEN** I look at that change<br><br>**THEN** I see the old and new category names. | * N/A. |
| **GIVEN** a sub-category hasn't been changed since it was created<br><br>**WHEN** I open its history<br><br>**THEN** I see a single entry saying it was created. | * N/A. |
| **GIVEN** I'm looking at a sub-category's history<br><br>**WHEN** I read when a change was made<br><br>**THEN** it shows the date and time in my time zone. | * **NOTE:**<br>  * Same format as CC-114, for example 21 Nov 2026, 14:05. |
| **GIVEN** a sub-category belongs to another user<br><br>**WHEN** I try to see its history<br><br>**THEN** I can't see it. | * N/A. |

**Blockers:**
* [CC-119](https://rheanne-mcintosh.atlassian.net/browse/CC-119) needs to be merged first, because it records the changes this history shows.

**Notes:**
* N/A.

## New screen with two needs: CC-69

**Summary:** View a Day's Calendar Items as Blocks Placed to the Minute

**Description:** Add a daily view that shows each calendar item as a coloured block on a timeline of the day, starting and ending at its exact minute.

**Why:** The list shows the order of the day but not its shape. A timeline accurate to the minute shows which items are long, which are tight together and where there's free time.

**User Stories:**
* **As a** user,<br>**I want** each calendar item drawn exactly as long as it really is,<br>**So that** I can see how full my day is and where the gaps are.
* **As a** user,<br>**I want** to see a block's details when I need them,<br>**So that** the timeline stays clean without hiding anything.

**Acceptance Criteria:**

| **Acceptance Criteria** | **Notes / Mockups** |
| --- | --- |
| **GIVEN** a calendar item from 09:07 to 09:23<br><br>**WHEN** I view its day<br><br>**THEN** its block starts at 09:07 and ends at 09:23 on the timeline. | * **NOTE:**<br>  * Every minute is the same height on the timeline. Hour lines are labelled. |
| **GIVEN** a 1-minute calendar item<br><br>**WHEN** I view its day<br><br>**THEN** its block is exactly 1 minute tall. | * **NOTE:**<br>  * No minimum height. |
| **GIVEN** a calendar item with a sub-category<br><br>**WHEN** I view its day<br><br>**THEN** its block is tinted with its category colour, with the colour itself down the side<br><br>**AND** it shows its title and time once it is 10 minutes or longer. | * **NOTE:**<br>  * Items with no sub-category use a neutral grey. Items under 10 minutes show only their colour. From 25 minutes the time has its own line with a clock icon, and from 35 minutes the location shows with a map pin. |
| **GIVEN** two calendar items that overlap<br><br>**WHEN** I view their day<br><br>**THEN** their blocks sit side by side, sharing the width. | * N/A. |
| **GIVEN** a block<br><br>**WHEN** I hover over it or move keyboard focus to it<br><br>**THEN** I see its sub-category emoji, title, time and length, time type and location with address. | * **NOTE:**<br>  * The time type and its hint are shown when it isn't Exact. The location on the block links to maps, as in the list. |
| **GIVEN** a block<br><br>**WHEN** a screen reader reaches it<br><br>**THEN** it hears the title and time, e.g. "Dentist, 09:07 to 09:23". | * N/A. |
| **GIVEN** a day with no calendar items<br><br>**WHEN** I view it<br><br>**THEN** I see an empty timeline. | * N/A. |

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Empty state and a second kind of user: CC-58

CC-58 was written before the current layout, so in _Jira_ its stories are plain sentences too. Copy its **content**, such as the second kind of user and the rows for two tabs and double clicks, and lay it out as below.

**Summary:** Add the Starter Categories From an Empty Categories Page

**Description:** When a user has no categories, the categories page in _Calendar Cockpit_ offers a button that adds the whole starter set of categories and sub-categories at once.

**Why:** Getting started shouldn't mean designing a category system first, but a set added without asking gets in the way of people who already have their own. A button on the empty categories page offers the starting point only to people who want it.

**User Stories:**
* **As a** new user with no categories,<br>**I want to** add a ready-made set of categories and sub-categories in one click,<br>**So that** I can start sorting my calendar items without designing a system first.
* **As a** user with my own system,<br>**I want** no categories added unless I ask for them,<br>**So that** I don't have to delete ones I never wanted.

**Acceptance Criteria:**

| **Acceptance Criteria** | **Notes / Mockups** |
| --- | --- |
| **GIVEN** I have no categories<br><br>**WHEN** I open the categories page<br><br>**THEN** I see an "Add starter categories" button next to "Create a category". | * **NOTE:**<br>  * Goes in the existing empty state on the categories page only. Short text says it adds a starter set of categories and sub-categories that can be changed later. |
| **GIVEN** I have no categories<br><br>**WHEN** I click "Add starter categories"<br><br>**THEN** every starter category and its sub-categories are added to my account<br><br>**AND** the categories page shows them. | * **NOTE:**<br>  * No confirmation dialog, since everything added can be edited or deleted. |
| **GIVEN** I have at least one category<br><br>**WHEN** I open the categories page<br><br>**THEN** the "Add starter categories" button is not shown. | * **NOTE:**<br>  * Includes a user whose categories have no sub-categories. |
| **GIVEN** I already have a category, for example one added in another tab<br><br>**WHEN** a request to add the starter categories is sent<br><br>**THEN** nothing is added<br><br>**AND** my categories are unchanged. | * **NOTE:**<br>  * The server checks again rather than relying on the button being hidden. |
| **GIVEN** I have clicked "Add starter categories"<br><br>**WHEN** the categories are still being added<br><br>**THEN** the button is disabled so I can't add them twice. | * N/A. |
| **GIVEN** I have just registered<br><br>**WHEN** I open the categories page<br><br>**THEN** I have no categories until I choose to add some. | * **NOTE:**<br>  * Nothing is created automatically at registration. |

**Blockers:**
* N/A.

**Notes:**
* N/A.
