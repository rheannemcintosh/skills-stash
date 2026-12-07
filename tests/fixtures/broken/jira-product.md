# Broken Product Work Items

Each section has a mistake in it. The comment under its heading has one `expect:` line for each problem the check must report, and the test fails if it reports anything else.

## Description without the em dash
<!--
expect: Description: must name the deliverable, then an em dash
-->

**Summary:** Define the Product Vision

**Description:** Produce the Product Vision for _Calendar Cockpit_, a concise vision statement that sets the top-level direction for the product.

**Desired Outcome:** A pull request containing one markdown file covering:
* The vision statement.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Desired Outcome without a lead-in
<!--
expect: Desired Outcome: must be a lead-in sentence ending in a colon, then a bullet list.
-->

**Summary:** Define the Product Vision

**Description:** Produce the Product Vision for _Calendar Cockpit_ — a concise vision statement that sets the top-level direction for the product.

**Desired Outcome:**
* The vision statement.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Summary with the wrong verb
<!--
expect: Summary: must start with "Define" or "Create".
-->

**Summary:** Write the Product Vision

**Description:** Produce the Product Vision for _Calendar Cockpit_ — a concise vision statement that sets the top-level direction for the product.

**Desired Outcome:** A pull request containing one markdown file covering:
* The vision statement.

**Blockers:**
* N/A.

**Notes:**
* N/A.

## Lead-in that doesn't name the files
<!--
expect: Desired Outcome: the lead-in must read "A pull request containing <files> covering:".
-->

**Summary:** Define the Product Vision

**Description:** Produce the Product Vision for _Calendar Cockpit_ — a concise vision statement that sets the top-level direction for the product.

**Desired Outcome:** The document covers:
* The vision statement.

**Blockers:**
* N/A.

**Notes:**
* N/A.
