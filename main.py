"""Write one short excuse line to /output/entry.txt.

The bounty asks for a single English sentence of at most 20 words:
the funniest excuse an employee could actually say to their boss
after completely forgetting an important meeting.
"""

import os

# Revision: the calendar draft blamed a reminder, which sounds like
# an excuse about software. Rehearsing an update so well that the
# brain marks the meeting attended is more human, more original,
# and still something an employee could actually say to a boss;
# it also lands the joke on the final word.
EXCUSE = (
    "Sorry, I rehearsed my update so well "
    "that my brain marked the meeting attended."
)

def validate_excuse(line: str) -> None:
    """Brief guards: one sentence, at most 20 words, at most 150 chars.

    Fail loudly here rather than ship a line the gates would reject.
    The internal-punctuation check also catches a stray second
    sentence hiding behind a question or exclamation mark.
    """
    assert line == line.strip() and "\n" not in line
    assert line.endswith(".") and line.count(".") == 1
    assert "?" not in line and "!" not in line
    assert 1 <= len(line.split()) <= 20
    assert 1 <= len(line) <= 150


def write_entry(directory: str) -> str:
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    # Read back so a silent short write cannot pass as success.
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == EXCUSE + "\n"
    return path


def main() -> None:
    validate_excuse(EXCUSE)
    try:
        write_entry("/output")
    except OSError:
        # Running locally without permission to create /output:
        # fall back to ./output/entry.txt so the line is still produced.
        write_entry(os.path.join(os.getcwd(), "output"))


if __name__ == "__main__":
    main()
