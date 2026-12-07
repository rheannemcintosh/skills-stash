#!/usr/bin/env python3
"""Copy the shared work item checks into every Jira work item skill.

Each skill takes only its own folder with it when it is installed, so each one
carries its own copy of `shared/check_work_item.py` in its `scripts` folder,
next to the `rules.json` for its type. Edit the shared file, then run:

    python3 tools/sync_checks.py          # copy it into every skill
    python3 tools/sync_checks.py --check  # fail if any copy differs (used in CI)
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "shared" / "check_work_item.py"


def skills():
    """Every skill with a rules.json is a work item skill that needs the checks."""
    return sorted(p.parent.parent for p in ROOT.glob("skills/*/scripts/rules.json"))


def main(argv):
    check_only = "--check" in argv
    source = SOURCE.read_bytes()
    stale = []
    for skill in skills():
        copy = skill / "scripts" / SOURCE.name
        if copy.exists() and copy.read_bytes() == source:
            continue
        stale.append(copy.relative_to(ROOT))
        if not check_only:
            copy.write_bytes(source)
            copy.chmod(0o755)

    if check_only and stale:
        print("These copies differ from shared/check_work_item.py:")
        for path in stale:
            print(f"  {path}")
        print("Run `python3 tools/sync_checks.py` and commit the result.")
        return 1
    action = "Would update" if check_only else "Updated"
    print(f"{action} {len(stale)} of {len(skills())} skills." if stale
          else f"All {len(skills())} skills have the current checks.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
