#!/usr/bin/env python3
"""Update the main checkout and link every skill into the personal skills folder.

Run it after a skill's pull request is merged:

    python3 tools/install_skills.py                  # links into ~/.claude/skills
    python3 tools/install_skills.py --target <path>  # links into another folder

It works on the main checkout even when it is run from a worktree, because
worktrees are removed when their work is finished. It fast-forwards `main`,
links any skill that isn't installed, and removes links to skills that no
longer exist. It stops before changing anything if the main checkout has
uncommitted work or isn't on `main`, and never touches skills from elsewhere.
"""

import argparse
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class Stop(Exception):
    """A reason to stop that the user needs to sort out."""


def git(folder, *args):
    result = subprocess.run(["git", "-C", str(folder), *args], capture_output=True, text=True)
    if result.returncode != 0:
        raise Stop(f"`git {' '.join(args)}` failed: {result.stderr.strip()}")
    return result.stdout.strip()


def main_checkout():
    """The first worktree git lists is always the main checkout."""
    first = git(ROOT, "worktree", "list", "--porcelain").splitlines()[0]
    return Path(first[len("worktree "):]).resolve()


def update(checkout):
    """Fast-forward main, and say whether anything new came in."""
    branch = git(checkout, "branch", "--show-current")
    if branch != "main":
        raise Stop(f"{checkout} is on `{branch or 'no branch'}`, not `main`.")
    if git(checkout, "status", "--porcelain"):
        raise Stop(f"{checkout} has uncommitted work.")
    before = git(checkout, "rev-parse", "HEAD")
    git(checkout, "fetch", "--quiet", "origin", "main")
    git(checkout, "merge", "--ff-only", "--quiet", "FETCH_HEAD")
    after = git(checkout, "rev-parse", "HEAD")
    return "already up to date" if before == after else f"updated {before[:7]} to {after[:7]}"


def link_skills(source, target):
    """Link new skills and remove dead links. Returns (linked, removed, in_use)."""
    target.mkdir(parents=True, exist_ok=True)
    skills = {p.parent.name: p.parent for p in sorted(source.glob("*/SKILL.md"))}
    linked, removed, in_use = [], [], []

    for link in sorted(target.iterdir()):
        if not link.is_symlink() or link.name in skills:
            continue
        points_to = Path(os.path.normpath(link.parent / os.readlink(link)))
        if points_to.parent == source:
            link.unlink()
            removed.append(link.name)

    for name, skill in skills.items():
        link = target / name
        if link.is_symlink() and link.resolve() == skill:
            continue
        if link.exists() or link.is_symlink():
            in_use.append(name)
            continue
        link.symlink_to(skill, target_is_directory=True)
        linked.append(name)

    return linked, removed, in_use


def main(argv):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--target", type=Path, default=Path.home() / ".claude" / "skills",
                        help="the folder to link skills into (default: ~/.claude/skills)")
    target = parser.parse_args(argv).target.expanduser().resolve()

    try:
        checkout = main_checkout()
        print(f"main: {update(checkout)}")
    except Stop as reason:
        print(f"Stopped, nothing was changed. {reason}", file=sys.stderr)
        return 1

    linked, removed, in_use = link_skills(checkout / "skills", target)
    for label, names in (("Linked", linked), ("Removed", removed)):
        if names:
            print(f"{label}: {', '.join(names)}")
    if not (linked or removed or in_use):
        print(f"Every skill is already linked in {target}.")
    if in_use:
        print(f"Not linked, as {target} already has something else with that name: "
              f"{', '.join(in_use)}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
