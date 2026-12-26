# Example Pull Requests

Finished pull requests to copy the shape and tone from, one for each type of work item. _Todo Tally_ is made up.

## Coding Task, with something left unticked

**Title:** `TT-12 | Set Up the Weekly Backup`

````markdown
# [TT-12](https://example.atlassian.net/browse/TT-12) | Set Up the Weekly Backup

## Work

_Todo Tally_'s database is now backed up every Sunday night, and backups older than eight weeks are deleted. If a backup fails, the run fails too, so it shows up in _GitHub_ rather than going unnoticed.

### Why

The host's own backups only go back seven days, so a list deleted by mistake on holiday couldn't be brought back.

### Definition of Done

- [X] A backup runs every Sunday at 02:00 and is saved to the `backups` container.
- [X] Backups older than eight weeks are deleted, and newer ones are kept.
- [X] A failed backup makes the workflow run fail.
- [ ] A backup from the live site has been restored to a local database.

The unticked item needs a backup from the live site, so it can only be checked after merging.

## Testing

1. Run `php artisan test tests/Feature/BackupTest.php` and confirm every test passes.
2. Run `php artisan backup:run` and check a new file appears in `storage/backups`.
3. Set `BACKUP_CONTAINER` to a name that doesn't exist, run it again and check it stops with an error.
4. After merging, start the **Backup** workflow by hand, download the file and restore it with `php artisan backup:restore <file>`.

## Notes

- Backups aren't encrypted by the app, as the container already encrypts everything in it.
- **Coding Agent Used:** [Claude Code](https://claude.com/claude-code)
````

## User Story

**Title:** `TT-20 | Archive a List`

````markdown
# [TT-20](https://example.atlassian.net/browse/TT-20) | Archive a List

## Work

You can now archive a list in _Todo Tally_ once you've finished with it. It leaves the home page but keeps all its tasks, and you can bring it back from the new Archived page at any time.

### Acceptance Criteria

- [X] **GIVEN** I have a list\
  **WHEN** I archive it\
  **THEN** it no longer shows on the home page.
- [X] **GIVEN** I have an archived list\
  **WHEN** I restore it from the Archived page\
  **THEN** it's back on the home page with all its tasks.
- [X] **GIVEN** a list belongs to another user\
  **WHEN** I try to archive it\
  **THEN** it's refused and nothing changes.

## Testing

1. Run `php artisan test tests/Feature/ArchiveListTest.php` and confirm every test passes.
2. Open a list with a few tasks, choose **Archive** and check it's gone from the home page.
3. Open **Archived**, choose **Restore** and check the list is back with the same tasks.
4. Sign in as another user and check neither page shows the list.

## Notes

- **Coding Agent Used:** [Claude Code](https://claude.com/claude-code)
````

## Bug

**Title:** `TT-31 | Ticking a Task Twice Counts It Twice`

````markdown
# [TT-31](https://example.atlassian.net/browse/TT-31) | Ticking a Task Twice Counts It Twice

## Work

Double-clicking a task's tick box in _Todo Tally_ used to add two to the day's tally, because each click was counted without checking whether the task was already done. A task now counts once, however many times it's clicked.

### Expected Behaviour

- [X] Ticking a task adds one to the day's tally, even if the box is clicked twice.
- [X] Unticking it takes that one away again.

## Testing

1. Run `php artisan test tests/Feature/TallyTest.php` and confirm the new double-click test passes.
2. Double-click a task's tick box and check the tally goes up by one.
3. Untick the task and check the tally goes back down by one.

## Notes

- Tallies that are already too high aren't corrected by this change.
- **Coding Agent Used:** [Claude Code](https://claude.com/claude-code)
````

## Product

**Title:** `TT-3 | Define the Problem Statement`

````markdown
# [TT-3](https://example.atlassian.net/browse/TT-3) | Define the Problem Statement

## Work

Adds the problem statement for _Todo Tally_: people finish plenty in a day but can't see it, because a finished task disappears from most to-do lists.

### Desired Outcome

- [X] The problem, and who has it.
- [X] What people do about it today, and why that falls short.
- [X] How we would know it was solved.

## Testing

1. Open `product/problem.md` and check it shows correctly on _GitHub_.
2. Read it and check it covers each point above without naming a solution.

## Notes

- **Coding Agent Used:** [Claude Code](https://claude.com/claude-code)
````
