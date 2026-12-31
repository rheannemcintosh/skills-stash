# Example Epics

Finished Epics to copy the shape and tone from. Markdown here stands for the ADF in each field. The `README` lines in CC-15 and CC-67 were added afterwards, to show how that update is planned.

## New feature area: CC-15

**Summary:** Categorise Calendar Items

**Description:** Let people sort their calendar items in _Calendar Cockpit_ into categories, each with a name and a colour, and split each category into sub-categories, each with an emoji and a name.

**Goal:** A signed-in user can set up their own categories and the sub-categories within them, give a new calendar item one of those sub-categories, and then see at a glance in their calendar items list which part of their life each item belongs to.

**Value:** _Calendar Cockpit_ is meant to show not just what is planned but which part of life each piece of time belongs to. Colour-coded categories make it easy to see the balance of a day or a week at a glance, such as how much is work and how much is family, and an emoji for each sub-category makes individual items quick to recognise without reading every title.

**Scope:**
* Storing categories, each belonging to the user who created it, with a name and a colour.
* Storing sub-categories, each always belonging to one category, with an emoji and a name.
* Creating a category, with its colour picked from 18 suggested swatches or any other colour.
* Creating a sub-category within a category, with its emoji picked from an emoji picker or typed in.
* A page listing a user's categories with the sub-categories under each one, where editing and deleting start from.
* Choosing a sub-category when creating a calendar item. The calendar item's category is always the sub-category's category, so the two can never disagree. Choosing one is optional, so a calendar item can still be left uncategorised.
* Editing the name and colour of a category, and the emoji and name of a sub-category.
* Deleting categories and sub-categories without deleting any calendar items.
* Showing each calendar item's category colour and name, and its sub-category emoji and name, in the calendar items list.
* Updating the `README` to describe categories and sub-categories.

**Out of Scope:**
* Giving a calendar item a category without a sub-category. A category needs at least one sub-category before calendar items can use it.
* Categorising calendar items that already exist. Editing calendar items is not built yet, so this comes with that work.
* Moving a sub-category to a different category.
* Filtering, searching or hiding the calendar items list by category.
* Reports or totals of time spent per category.
* More than two levels, such as sub-sub-categories, or a sub-category shared between several categories.
* Ready-made starter categories, and sharing categories with other people.
* Reordering categories or sub-categories by hand. They are listed alphabetically.

**Exit Criteria:**
* Every work item in this epic is done.
* A signed-in user can create a category and a sub-category, create a calendar item with that sub-category, and see the category's colour and the sub-category's emoji on that item in the list.
* Users only ever see and use their own categories and sub-categories.
* Deleting a category or a sub-category never deletes a calendar item.
* The `README` describes categories and sub-categories.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## New views of existing data: CC-67

**Summary:** View Calendar Items in a Calendar

**Description:** Add daily, weekly and monthly views to _Calendar Cockpit_ alongside the calendar items list. Each view shows calendar items as coloured blocks, and you can switch between views. The daily and weekly views place each block to the exact minute.

**Goal:** You can see how your time is spread across a day, week or month at a glance, as well as reading it as a list.

**Value:** The list tells you what is happening and in what order, but not how much of your day it takes up or where the gaps are. A 10-minute call and a 3-hour block look the same size in a list. Blocks sized to the minute show your real day: what's busy, what's free and how tightly things are packed.

**Scope:**
* A way to switch between the list, daily, weekly and monthly views.
* A daily view with calendar items as blocks placed to the exact minute.
* A weekly view with the same minute-accurate blocks across seven days, Sunday to Saturday.
* A monthly view with each day's calendar items as blocks in start order.
* Blocks coloured by category, with no titles.
* Seeing a block's details by hovering over it, tapping it or moving focus to it.
* Moving to the previous or next day, week or month, and back to today.
* Updating the `README` to describe the daily, weekly and monthly views.

**Out of Scope:**
* Changing the calendar items list.
* Titles shown inside blocks.
* Styling blocks differently by time type.
* A line showing the current time.
* Creating, moving or resizing calendar items from a view.
* Calendar items that cross midnight, because the form doesn't allow them yet.

**Exit Criteria:**
* You can switch between the list, daily, weekly and monthly views, and the list looks the same as it does today.
* In the daily and weekly views, every block starts and ends at its calendar item's exact minute, however short the item is.
* Each day in the monthly view shows its calendar items as blocks in start order.
* Every block's title, time, time type, sub-category and location can be seen without leaving the view.
* The `README` describes the daily, weekly and monthly views.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Project setup: CC-4

**Summary:** Set Up and Deploy Base Calendar Cockpit Application

**Description:** Everything needed to get _Calendar Cockpit_ off the ground: a configured place to track the work, a code repository that explains the app, and a first live version of the app.

**Goal:** Have _Calendar Cockpit_ running live under its own name, with every future change going live automatically once it passes its checks.

**Value:** With the foundations in place from the start, all later work on _Calendar Cockpit_ can go straight into building features, and each one can be tried out on the live site as soon as it is ready.

**Scope:**
* Creating the `CC` _Jira_ space.
* Switching the space from team-managed to company-managed.
* Creating the _GitHub_ repository from the `laravel-launchpad` template and cloning it.
* Connecting the repository to the _Jira_ space.
* Filling in the repository's description, topics and home page sections.
* Writing a `README` that tells _Calendar Cockpit_'s own story.
* Setting the name, tagline and icon, and deploying the app to _Azure_ with deploys on merge.

**Out of Scope:**
* Any calendar features beyond what the template provides.
* A custom domain for the live site.
* Tracking _Dependabot_ updates in _Jira_, which CC-64 covers.

**Exit Criteria:**
* The `CC` space is company-managed and uses the default company-managed setup.
* The `calendar-cockpit` repository is connected to the `CC` space through the _GitHub for Jira_ app.
* The repository has a description and topics, and its `README` describes _Calendar Cockpit_ rather than the template.
* The app is live on _Azure_ with its own name, tagline and icon, behind _Microsoft_ sign-in.
* Merging a pull request to `main` deploys it to the live site.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Security patch: CC-90

**Summary:** Patch PHP to 8.4.28

**Description:** Move every environment _Calendar Cockpit_ runs in onto a patched version of _PHP_, fixing the 14 security flaws in _PHP_ itself that were announced in the _PHP_ security release on 19 November 2026.

**Goal:** _Calendar Cockpit_ runs on _PHP_ 8.4.28 or later everywhere: the live server, the automated tests and local development on every Mac.

**Value:** Several of the flaws are rated critical. The worst could let an attacker take control of the server running _Calendar Cockpit_, slip extra requests past the web server, or crash it. A few are in parts of _PHP_ the live server depends on directly, such as the process that runs the app behind the web server and the handling of dates and time zones. Patching closes those risks, and keeping local development on the same patched version means the app can still be run and tested before changes go live.

**Scope:**
* Upgrading the live server and the automated test pipeline to _PHP_ 8.4.28.
* Stopping the app's dependencies from installing on an unpatched _PHP_.
* Getting the local development environment onto the patched _PHP_.

**Out of Scope:**
* Moving to _PHP_ 8.5 or the newly released _PHP_ 8.6.
* Upgrading _Laravel_ or other packages, which are not affected by these flaws.
* Later _PHP_ security releases, which get their own work items.

**Exit Criteria:**
* All work items in the epic are merged.
* The live server, the automated tests and local development all report _PHP_ 8.4.28 or later.
* The app is redeployed on the patched _PHP_ and works as before.

**Blockers:**
* N/A.

**Notes:**
* The 14 CVEs fixed in _PHP_ 8.4.28, from the [PHP 8 ChangeLog](https://www.php.net/ChangeLog-8.php):
    * CGI: CVE-2026-129538
    * Date: CVE-2026-129496
    * DOM: CVE-2026-129501
    * FPM: CVE-2026-129291, CVE-2026-129289 and CVE-2026-129292
    * Phar: CVE-2026-128090
    * SOAP: CVE-2026-15353 and CVE-2026-129506
    * Session: CVE-2026-126714, CVE-2026-115560 and CVE-2026-129481
    * Standard: CVE-2026-128064 and CVE-2026-127960
