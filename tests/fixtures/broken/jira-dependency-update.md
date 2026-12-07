# Broken Dependency Updates

Each section has one mistake. The `expect` comment names the problem the check must report, and the test fails if it reports anything else.

## Count doesn't match the table
<!-- expect: Updates: has 1 row, but the description says 2 updates. -->

**Summary:** Bump npm Dependencies [26-12-05]

**Description:** Bump the _npm_ group in _Calendar Cockpit_ with 2 updates.

**Label:** `dependabot_javascript`

**Parent:** CC-59, Dependabot Updates for 2026

**Updates:**

| Package | From | To |
| --- | --- | --- |
| `vue` | `3.5.43` | `3.5.44` |

## Versions not in code marks
<!-- expect: Updates: row 1: `3.5.43` must be in code marks. -->
<!-- expect: Updates: row 1: `3.5.44` must be in code marks. -->

**Summary:** Bump npm Dependencies [26-12-05]

**Description:** Bump the _npm_ group in _Calendar Cockpit_ with 1 update.

**Label:** `dependabot_javascript`

**Parent:** CC-59, Dependabot Updates for 2026

**Updates:**

| Package | From | To |
| --- | --- | --- |
| `vue` | 3.5.43 | 3.5.44 |

## Summary with no date, wrong label, singular "updates"
<!-- expect: Summary: must read "Bump <Ecosystem> Dependencies [YY-MM-DD]". -->
<!-- expect: Label: `dependencies` must start with `dependabot_`. -->
<!-- expect: Description: write "1 update". -->

**Summary:** Bump npm Dependencies

**Description:** Bump the _npm_ group in _Calendar Cockpit_ with 1 updates.

**Label:** `dependencies`

**Parent:** CC-59, Dependabot Updates for 2026

**Updates:**

| Package | From | To |
| --- | --- | --- |
| `vue` | `3.5.43` | `3.5.44` |

## Packages listed in the description, no parent, Notes added
<!-- expect: Description: must read "Bump the _<Ecosystem>_ group -->
<!-- expect: Parent: is missing or empty. -->
<!-- expect: Notes: must be left empty: a Dependency Update has no Notes. -->

**Summary:** Bump npm Dependencies [26-12-05]

**Description:** Bump `vue` from 3.5.43 to 3.5.44 in _Calendar Cockpit_.

**Label:** `dependabot_javascript`

**Updates:**

| Package | From | To |
| --- | --- | --- |
| `vue` | `3.5.43` | `3.5.44` |

**Notes:**
* N/A.
