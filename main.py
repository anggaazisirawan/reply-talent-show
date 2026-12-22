"""An apology from the drafts folder.

Three replies entered; none survived judging. The excuse has
to admit the delay was quality control, not indifference.
"""

import os

SENTENCE = (
    "I read it, drafted three replies, judged all three like a "
    "talent show, and by the time the winner emerged, replying "
    "felt like a sequel nobody asked for."
)


def deliver():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")
    with open(target, encoding="utf-8") as fh:
        assert fh.read().rstrip("\n") == SENTENCE
    assert SENTENCE.count(".") == 1, "one sentence only"
    print("winner announced late:", len(SENTENCE), "chars")


if __name__ == "__main__":
    deliver()
