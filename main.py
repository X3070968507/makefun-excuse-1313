"""Write one short excuse line to /output/entry.txt.

The bounty asks for a single English sentence of at most 20 words:
the funniest excuse an employee could actually say to their boss
after completely forgetting an important meeting.
"""

import os

EXCUSE = (
    "Sorry, my calendar reminded me so confidently "
    "that I assumed I had already attended."
)

assert EXCUSE.endswith(".") and EXCUSE.count(".") == 1
assert len(EXCUSE.split()) <= 20
assert 1 <= len(EXCUSE) <= 150


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(EXCUSE + "\n")
    except OSError:
        local_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(local_dir, exist_ok=True)
        with open(os.path.join(local_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
