"""One funny line about sharing a desk with an AI coworker.

Drafts weighed before picking a winner:
1. "Great news: the AI did my job in minutes. Bad news: checking
   it is now my whole job." True enough, but the review-burden
   angle is easily the most crowded joke in this category.
2. "My AI coworker drafted thirty options in a minute; choosing
   one has taken our team since Tuesday." A decent productivity
   paradox, though it leans on the team and runs a bit long.
3. "It never calls in sick, never sleeps, and still needs the
   same spreadsheet explained every Monday." Relatable, but the
   weekday detail softens the punchline instead of sharpening it.
4. "My AI coworker can write a sonnet about taxes but still
   needs me to paste the attachment again." Specific and silly,
   yet the sonnet setup steals words from the actual gripe.

The winner skips the worn-out hallucination jokes and goes for
the context-memory paradox instead: perfect recall of everything
humanity ever wrote, paired with instant amnesia about the one
file that matters for today's task. That contrast is the joke,
"five minutes ago" gives it the sting, and the line stays tight
enough to read in a single breath.
"""

import os


SETUP = "My AI coworker remembers "
MIDDLE = "all of human history, just not the file "
ENDING = "I uploaded five minutes ago."


def build_line():
    """Join the fragments: grand memory first, tiny amnesia last."""
    return (SETUP + MIDDLE + ENDING).strip()


def main():
    line = build_line()
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(line)
    except OSError:
        # A local run may not be able to create /output, so keep
        # the same single line in a file beside the program.
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(line)
    print(line)


if __name__ == "__main__":
    main()
