"""New One, Genius: caught at the login screen again.

Gate: /output/entry.txt, UTF-8, 1-140 characters, one line.
Judge order: a funny excuse for forgetting the password again
first, then a twist that pays off inside the line, then one
believable personal detail that sounds like a specific real
person, then fitting the moment of being caught at the login
screen, then sharp use of the 140 characters with no padding.
Drafts below are scored in exactly that order; the winner pairs
a lost-phone password manager with the sticky note that was
supposed to be the backup plan and very much was not.
"""

import os

# (line, excuse, twist, personal_detail, login_moment, sharp)
DRAFTS = [
    (
        "My password manager is on the phone I left in a taxi "
        "on Friday, and the sticky note under my keyboard just "
        "says 'new one, genius.'",
        5, 5, 5, 5, 5,
    ),
    (
        "I changed it Friday to something unforgettable, then "
        "my toddler renamed me, the dog, and every object in "
        "the house over the weekend.",
        5, 4, 5, 3, 4,
    ),
    (
        "It was my anniversary plus the dog's name, but we "
        "replaced the dog and, frankly, the anniversary is "
        "under review too.",
        4, 5, 4, 3, 4,
    ),
    (
        "I typed it perfectly three times; the keyboard my "
        "cat slept on all weekend just disagrees about which "
        "keys are which.",
        4, 3, 4, 5, 3,
    ),
]

WEIGHTS = (16, 8, 4, 2, 1)


def chosen_line():
    ranked = sorted(
        DRAFTS,
        key=lambda draft: (
            sum(w * s for w, s in zip(WEIGHTS, draft[1:])),
            -len(draft[0]),
        ),
        reverse=True,
    )
    line = ranked[0][0]
    assert 1 <= len(line) <= 140, len(line)
    assert "\n" not in line
    # The believable detail and the punchline are the same
    # object: a backup sticky note that backs up nothing.
    assert "sticky note" in line and "genius" in line
    return line


def main():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w",
              encoding="utf-8") as handle:
        handle.write(chosen_line())


if __name__ == "__main__":
    main()
