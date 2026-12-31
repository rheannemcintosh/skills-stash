#!/usr/bin/env python3
"""Pick a colour for a new epic, from those the space's unfinished epics use least.

    python3 scripts/pick_colour.py purple dark_teal dark_teal

Give it the colour of every unfinished epic in the space, repeats included, or
nothing if there are none. It prints one colour, chosen at random from the least
used, so a colour that isn't in use always comes first.

It never picks `grey`, which isn't used, or `dark_grey`, which is only for the
yearly Dependabot epics. Both can still be given as colours in use.
"""

import argparse
import random
from collections import Counter

COLOURS = [shade + hue for hue in ("purple", "blue", "green", "teal", "yellow", "orange")
           for shade in ("", "dark_")]
NEVER_PICKED = ["grey", "dark_grey"]


def least_used(in_use):
    """The colours that can be picked, which are the ones used the fewest times."""
    counts = Counter(in_use)
    fewest = min(counts[colour] for colour in COLOURS)
    return [colour for colour in COLOURS if counts[colour] == fewest]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("in_use", nargs="*", metavar="COLOUR",
                        help="the colour of each unfinished epic in the space, repeats included")
    args = parser.parse_args(argv)
    for colour in args.in_use:
        if colour not in COLOURS + NEVER_PICKED:
            parser.error(f"{colour!r} isn't an epic colour. Use the names Jira gives, "
                         f"such as {COLOURS[0]} or {COLOURS[1]}.")
    print(random.choice(least_used(args.in_use)))


if __name__ == "__main__":
    main()
