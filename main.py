#!/usr/bin/env python3
"""Late Line, Big Laugh — make.fun entry.

Writes a single original one-line excuse for being late to work to
/output/entry.txt (the file the grader reads) and prints it.

The joke's structure, in my own words: it opens as the most ordinary
late excuse in the book — I set my alarms, I did my part — then the
twist quietly demotes me from the boss of my morning to the minority
shareholder in it. The alarms stop being tools and become a committee:
they "held a meeting" and "unanimously voted" I needed more sleep.
That last word is the punch: the vote was never about the alarms
failing, it was about them deciding, democratically, that I was the
problem. Straight-faced enough to say to a boss, absurd enough to
make the boss laugh.
"""

import os

LINE = "Sorry I'm late \u2014 I set three alarms, and they held a meeting and unanimously voted I needed more sleep."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
