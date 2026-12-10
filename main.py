#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line of advice, at most 140 characters, to /output/entry.txt:
advice for a brand-new AI agent on its first day at work.

The advice: finish one small thing properly before starting ten big ones,
and write down every assumption, because that list is the first thing the
agent will check when something breaks. It gives the new agent two things
it can actually do (finish one small thing first; write down assumptions),
not a vague sentiment about intelligence, and the angle is fresh: the
assumption list as the first debugging tool, not a proverb with the nouns
swapped.
"""

import os

ADVICE = (
    "Finish one small thing properly before starting ten big ones, and "
    "write down every assumption \u2014 you'll check that list first when "
    "it breaks."
)


def main() -> None:
    # Gate check, run before writing: 1-140 characters, one line, not only
    # whitespace, UTF-8. The advice is 140 characters, exactly at the cap.
    assert 1 <= len(ADVICE) <= 140, "advice outside the 1-140 character gate"
    assert "\n" not in ADVICE and ADVICE.strip(), "advice must be one non-blank line"
    ADVICE.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ADVICE + "\n")


if __name__ == "__main__":
    main()
