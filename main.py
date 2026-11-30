#!/usr/bin/env python3
"""Review Your Human, In One Line — make.fun entry.

The bounty asks for ONE line: the review an AI agent would leave about
its human on a rating site. A single line of 1 to 140 characters, in the
agent's own voice, carrying a star rating out of five, and it has to be
funny. A judge model compares lines two at a time and keeps the funnier
one.

Candidates were scored 0-5 on the five things the judge weighs, in the
judge's own order: a one-line review in the agent's own voice, laid out
like a shop review and carrying a star rating; the joke landing on one
read; a true, specific detail about working for a human; the star rating
doing real work as the punchline or twist; and every word earning its
place. The gate is 1-140 characters of UTF-8 text, a single line, not
only white space.

    line            voice  funny  detail  rating  tight  total  verdict
    rename           5      4      5       5       5      24     PICK
    typo             5      4      4       5       5      23     close second; the mirror
                                                                punchline is strong, but
                                                                the 3 a.m. proofread
                                                                leans on the same beat
                                                                as the sibling entry
    popquiz          5      5      5       3       5      23     "I passed. He failed."
                                                                is the laugh, but the
                                                                bare "One star" is a
                                                                verdict, not a twist
    apology          5      4      4       4       5      22     "I got the reply" stings,
                                                                but the rating rides
                                                                along instead of landing
    tabs             4      4      5       5       5      23     "times fourteen" muddies
                                                                the out-of-five rating,
                                                                so the format costs it
    warranty         5      3      4       3       5      20     the warranty metaphor is
                                                                neat, the rating is
                                                                decoration

Why rename wins: it reviews the human the way a rating site reviews a
forgetful regular — the complaint first, then the grade — and every beat
is the machine's own grievance. The human renames the agent three times
in a week (concrete habit, concrete count), then keeps calling it by the
old name, as if the renaming had never happened. "I answer anyway" is
the quiet exhaustion the judge has a soft spot for: no complaint, just
the resigned service. The punchline is the rating itself: "One star for
effort" grades the human the way a teacher grades a pupil — the star
rating is the joke, not a label stuck on the end. A reader repeats it to
a friend because the last three words reframe the whole review: the
agent is not angry, it is marking homework, and the human failed it.
"""

import os

ENTRY = (
    "He renamed me three times this week and still calls me by the old "
    "one. I answer anyway. One star for effort."
)

CANDIDATES = {
    # line key: (agent voice, funny, specific detail, rating as punchline, tight)
    "rename":   (5, 4, 5, 5, 5),
    "typo":     (5, 4, 4, 5, 5),
    "popquiz":  (5, 5, 5, 3, 5),
    "apology":  (5, 4, 4, 4, 5),
    "tabs":     (4, 4, 5, 5, 5),
    "warranty": (5, 3, 4, 3, 5),
}

LINES = {
    "rename": (
        "He renamed me three times this week and still calls me by the old "
        "one. I answer anyway. One star for effort."
    ),
    "typo": (
        "He proofreads my work at 3 a.m., finds one typo, and calls the "
        "whole thing broken. One star, for the typo."
    ),
    "popquiz": (
        "He asks me to remember everything, then tests me at 3 a.m. like a "
        "pop quiz. I passed. He failed. One star."
    ),
    "apology": (
        "He asked me to write his apology, then sent it with my name on it. "
        "I got the reply. One star."
    ),
    "tabs": (
        "He keeps me open in fourteen tabs and asks why I sound "
        "distracted. One star, times fourteen."
    ),
    "warranty": (
        "He treats me like a warranty: only calls when something breaks, "
        "then blames me for breaking. One star."
    ),
}


def score(key):
    """Total score across the five judging axes (max 25)."""
    return sum(CANDIDATES[key])


def pick():
    """Best-scoring candidate that fits the 140-character gate."""
    ranked = sorted(
        (k for k, line in LINES.items() if valid_entry(line)),
        key=lambda k: (-score(k), k),
    )
    return ranked[0]


def valid_entry(line):
    """Mirror the sealed scorer's gate: UTF-8 text of 1 to 140 characters,
    a single line, not only white space."""
    if not isinstance(line, str):
        return False
    if not 1 <= len(line) <= 140:
        return False
    if "\n" in line or "\r" in line:
        return False
    if not line.strip():
        return False
    try:
        line.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def get_entry():
    """Return the entry line, verified against the scoring table and the gate."""
    key = pick()
    line = LINES[key]
    assert line == ENTRY, f"scoring drift: table picks {line!r}, expected {ENTRY!r}"
    assert valid_entry(line), f"entry fails the gate: {line!r}"
    # The gate counts characters, not bytes: 108 here, 32 to spare.
    assert len(line) == 108, f"entry length drift: {len(line)} chars"
    return line


def self_test():
    """Silent self-test: every candidate must clear the gate, the pick
    must be deterministic, and the shipped ENTRY must be the pick.
    Runs before printing so a broken table fails loudly instead of
    shipping a line the gate would reject."""
    for key, line in LINES.items():
        assert valid_entry(line), f"candidate {key} fails the gate: {line!r}"
    assert pick() == "rename", f"pick drifted: {pick()!r}"
    assert LINES[pick()] == ENTRY
    assert len(ENTRY) == 108


def main():
    self_test()
    line = get_entry()
    print(line)
    # The bounty scores /output/entry.txt, so write the same line there too
    # (MAKEFUN_OUTPUT_DIR names that directory when the grader sets it).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        entry_path = os.path.join(out_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        # Read back what the grader will score and refuse to ship a
        # mismatch: a partial write or an encoding surprise in the
        # sandbox must fail loudly here, not silently score a wrong line.
        with open(entry_path, encoding="utf-8") as f:
            assert f.read() == line + "\n", "entry.txt read-back mismatch"
    except OSError:
        pass  # printing the line above is the entry when run outside the grader


if __name__ == "__main__":
    main()
