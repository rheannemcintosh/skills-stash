---
name: jira-product
description: Write and create a Jira Product work item, the type used for product-discovery deliverables, such as the product vision, the problem statement, personas, an idea tree, the strategy, or a product decision like a starter set of categories. Use this skill whenever someone asks for a Product work item, a ticket for "the vision" or "the personas", or wants product thinking or research tracked in Jira as a document to produce. Do not use it for code or setup work (a Coding Task or Task), for something a user can see or do in the app (a User Story), or for a large body of work made of several items (an Epic).
---

# Jira Product

A **Product** work item produces a **product-discovery deliverable**: a document that decides what the product is for, who it serves or how it should work, before or alongside the building. The vision, problem statement, personas, idea tree and strategy are the usual set; a product decision, such as the starter categories new users get, is one too. The deliverable lands as a document in a pull request, but writing it is product thinking, not code.

Every Product work item has a **summary**, a **one-sentence description**, and three fields filled in separately: **Desired Outcome**, **Blockers** and **Notes**. None of these go in the description as headings. A Product work item has **no Why, Definition of Done or Technical Decisions**.

`references/examples.md` has finished Product work items to copy the shape and tone from. `references/adf.md` has the exact ADF for each field. `scripts/check_work_item.py` checks a draft's layout against the rules for this type in `scripts/rules.json`.

## Step 1: Check it is a Product work item

Ask: **is the work a product document that decides something, rather than code, setup or a user-facing change?**

- **Yes:** it is a Product work item. Carry on.
- **No, it is code or technical docs in a pull request** (a `README`, a CI workflow, a table): it is a **Coding Task**.
- **No, it has no pull request** (setup, accounts, configuration): it is a **Task**.
- **No, a user sees or does something new in the app:** it is a **User Story**. Building what a Product item decided (seeding the starter categories) is a User Story or Coding Task of its own.
- **It is several deliverables toward one outcome** (all of product discovery): it is an **Epic**, with one Product work item per deliverable under it (CC-9).

If it is not a Product work item, say which type it is and stop. If it is unclear, ask rather than guess.

## Step 2: Gather what's missing

Before drafting, make sure you know:

- the **space key** (e.g. `CC`) and the **application name** (e.g. _Calendar Cockpit_);
- the **parent epic**, if there is one;
- the **deliverable**: what it is called and what it is for;
- what the pull request will contain: how many files, of what kind (markdown, SVG), and what each covers.

If the space already has Product work items, read them: the standard deliverables (vision, problem statement, personas, idea tree, strategy) are worded the same way in every space, so reuse that wording with the new application's name. Ask for anything you can't work out. Don't invent sections the user hasn't asked for: the Desired Outcome is what the pull request is reviewed against.

## Step 3: Write the summary

- **Title Case**, no full stop, starting with a verb and naming the deliverable: `Define the Product Vision`, `Define the Problem Statement`, `Create Personas`, `Create an Idea Tree`, `Create the Strategy`, `Define the Starter Categories and Sub-Categories`.
- Use **Define** for a statement or a decision (a vision, a problem statement, a starter set), and **Create** for an artefact that is built up (personas, an idea tree, a strategy).
- No italics or code marks in the summary, and no application name: the space already says which app it is.
- Older items in the `MM` space are in sentence case (`Define the product vision`). New ones use Title Case.

## Step 4: Write the description

**One sentence**: what the deliverable is, then an em dash, then what it contains and what it is for.

- The standard deliverables start `Produce the <Deliverable> for _<Application>_ — …`: `Produce the Product Vision for _Calendar Cockpit_ — a concise vision statement that sets the top-level direction for the product and anchors the strategy, personas, and features that follow.`
- A product decision starts with the summary's verb instead: `Define the starter set of categories and sub-categories that _Calendar Cockpit_ offers new users — a sensible starting point a person can adjust later, rather than a fixed system.`
- Put the **application name in italics** every time it appears.
- Name the deliverable in Title Case as a proper noun (`the Product Vision`, `the Idea Tree`), the same as in the summary.
- Write it so someone who doesn't know product jargon can tell what they'll be reading. What the pull request contains goes in Desired Outcome, not here.
- Older items in the `MM` space have an `### Output` heading inside the description. Never do that: the output is the Desired Outcome field.

## Step 5: Fill the fields

### Desired Outcome

A lead-in sentence saying **what the pull request contains**, ending in a colon, then a bullet list of **what the document covers**:

> A pull request containing one markdown file covering:
>
> * The starter categories, each with its name and colour.
> * The sub-categories in each starter category, each with its emoji, name and default time type.

- Name the number and kind of files in the lead-in: `one markdown file`, `one markdown file and one SVG`.
- One bullet per part of the document, as a noun phrase starting with a capital and ending in a full stop. A single-part document has one bullet (`The vision statement.`).
- Name what each part holds when it matters for review (`each with its name and colour`). Add a `References.` bullet when the document cites research.

### Blockers

A bullet list of what the work is waiting for, **each with the reason it blocks**, so anyone can tell when it no longer does: `[CC-10](…) needs to be merged first, because the strategy builds on the vision.` If nothing, a single bullet: `N/A.`

When the blocker is another work item, link its key here and also add a _Jira_ link between the two (Step 6). The two must match. Anything else, such as waiting for a weekly pull request, stays as text only.

### Notes

A bullet list of anything useful that fits nowhere else, such as a skill or template to use for the deliverable. When the work item is new this is almost always a single bullet: `N/A.`

**Never use Notes for related work**, such as what this follows, what it builds on or what comes next. It doesn't help anyone do the work. Something that has to be finished first goes in Blockers, and only there. Leave the rest out.

### Leave these alone

- A Product work item has **no Why, Definition of Done or Technical Decisions**. Its type has none of those fields.
- **Actual Start Date** and **Actual End Date** are filled in when the work is done, not when the work item is created.
- Never change the work item's **status**. The owner moves it themselves.

## Step 6: Show the draft, then create it

1. **Check the draft, then show it.** Write the draft as markdown laid out like `references/examples.md`, save it to a file and run `python3 scripts/check_work_item.py <draft>.md` from this skill's folder. It needs only _Python_ 3, with nothing to install. Fix everything it lists and run it again until it passes, then show the draft to the user: the summary, the description and each field as markdown. Wait for their go-ahead or changes.
2. **Create the work item** with issue type `Product` in the given space, with the summary, the description (markdown is fine for one sentence) and the parent epic if there is one.
3. **Fill the three fields** on the new work item, each as its own ADF document (see `references/adf.md`). On the `rheanne-mcintosh.atlassian.net` site the field IDs are:

   | Field | ID |
   |---|---|
   | Desired Outcome | `customfield_10122` |
   | Blockers | `customfield_10123` |
   | Notes | `customfield_10124` |

   On any other site, look the fields up by name in the Product type's create metadata first: IDs differ between sites.

4. **Link the blockers.** For each work item in Blockers, add a _Jira_ link of type `Blocks`, so this work item shows "is blocked by" the other. **The blocker is always the inward issue, and this work item the outward one:**
   - _Atlassian_ connector: `executeWrite` with the operation `createJiraIssueLink` and the inputs `linkType: "Blocks"`, `inwardIssue: "<blocker>"`, `outwardIssue: "<this work item>"`.
   - REST API: `POST /rest/api/3/issueLink` with `{ "type": { "name": "Blocks" }, "inwardIssue": { "key": "<blocker>" }, "outwardIssue": { "key": "<this work item>" } }`.

5. **Read it back** with those field IDs and check every field has content, the description is still one sentence, and the application name is still in italics. Fix anything that didn't save. Then save the work item's JSON, as the Jira tool returned it, and run `python3 scripts/check_work_item.py <work-item>.json` on it. It reads REST API ADF, and connector HTML or markdown. On a site other than `rheanne-mcintosh.atlassian.net`, pass `--field <id>=<name>` for each field ID that differs. Fix anything it lists. Read its links too (`getJiraIssue` with `view: "evidence"`, or the `issuelinks` field): the work items shown as "is blocked by" must be exactly the ones in Blockers. If one is missing, add it. If one is the wrong way round or shouldn't be there, tell the user, as the connector may not be able to remove it.
6. Give the user the work item's key and link.

Any tool that can call the Jira REST API works: an Atlassian MCP connector (`createJiraIssue`, `editJiraIssue`, `getJiraIssue`) or `POST /rest/api/3/issue` and `PUT /rest/api/3/issue/{key}` directly. If no Jira tool is available, give the user the draft and the JSON payload from `references/adf.md` instead.

## Checklist before finishing

- It is really a Product work item: a product document that decides something, not code, setup or a user-facing change.
- The summary is Title Case, starts with Define or Create, names the deliverable and has no full stop.
- The description is one sentence with an em dash, with the application name in italics, and no `### Output` heading.
- Desired Outcome names the files in the pull request and lists what the document covers, one bullet per part.
- Blockers and Notes are filled in, with `N/A.` when empty.
- Notes doesn't mention earlier, later or related work.
- Every blocker says why it blocks, and each one that is a work item is also linked as "is blocked by".
- No Why, Definition of Done or Technical Decisions, and nothing from these sections in the description.
- `scripts/check_work_item.py` passes on the draft and on the read-back.
