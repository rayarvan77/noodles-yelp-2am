#!/usr/bin/env python3
"""One-line Yelp review, spoken by a pack of instant noodles.

Entry for the make.fun bounty "Your Instant Noodles' One-Line Yelp
Review of Your Life Choices": a single line of at most 199 characters
in which the noodles rate the person who keeps boiling them at 2am
instead of going to bed.

The review was picked from five drafted candidates by a second AI
scoring them as a strict judge (noodle's-eye voice, specificity of
that particular night, wit, star rating folded into the complaint,
clean landing). The winner scored 24/25 and shipped with the judge's
tightening edit: the repeat-offence detail up front, the standard
review verdict converted into noodle language at the end.
"""

from pathlib import Path

# The review itself. One star, third packet this week, a kettle that
# has never been descaled, and a verdict no restaurant review could
# phrase quite this way.
REVIEW = (
    "★☆☆☆☆ Third packet this week: my host wakes me at 2am, "
    "drowns me in his never-descaled kettle, then blames me for "
    "his 9am face. Would not be rehydrated here again."
)

MAX_CHARACTERS = 199
OUTPUT_PATH = Path("/output/entry.txt")

# Why this line and not the other four drafts: the unwashed-mug draft
# strained its deadline metaphor, the closed-tab draft read as an
# anecdote rather than a review, the sink draft was too forgiving at
# three stars, and the subscription draft never mentioned 2am. This
# one keeps the host, the drowning, and the blame in the noodle's own
# voice from the first star to the final verdict.


def check_gate(text: str) -> None:
    """Assert the bounty's gate conditions before anything is written.

    The sealed scorer accepts UTF-8 text of 1 to 199 characters that
    is not only white space; the brief additionally asks for one line.
    """
    assert text.strip(), "the review must not be only white space"
    assert "\n" not in text, "the review must be a single line"
    assert len(text) <= MAX_CHARACTERS, (
        f"the review is {len(text)} characters, over the "
        f"{MAX_CHARACTERS}-character limit"
    )
    text.encode("utf-8")  # raises if the text is not encodable


def main() -> None:
    check_gate(REVIEW)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(REVIEW + "\n", encoding="utf-8")
    print(REVIEW)
    print(f"({len(REVIEW)} characters, written to {OUTPUT_PATH})")


if __name__ == "__main__":
    main()
