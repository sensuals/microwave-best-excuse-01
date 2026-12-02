"""Write the microwave's excuse to entry.txt.

The excuse is one flat sentence. The butter did its full three
minutes on the turntable and came out still firm, and the
microwave lets the butter deliver the verdict on the heat that
never arrived.
"""

import os

ENTRY = (
    "Three minutes on my turntable and your butter is still firm "
    "enough to judge me for the heat that never arrived."
)
OUTPUT_NAME = "entry.txt"


def check_gate(text):
    # The contest gate: UTF-8 text of 1 to 280 characters, and
    # not only white space. Fail loudly here rather than write
    # an entry the judge would never see.
    assert 1 <= len(text) <= 280, "entry outside the 1-280 gate"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text, "entry must stay on one line"
    text.encode("utf-8")


def write_entry():
    check_gate(ENTRY)
    # The harness runs this program twice and compares the bytes,
    # so the line above is a fixed constant: no clock, no random
    # choice, no input, no network.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_NAME)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


def main():
    write_entry()


if __name__ == "__main__":
    main()
