"""Write the microwave's excuse to entry.txt.

The excuse is one flat sentence. An egg exploded in this
microwave once, and one incident was enough: now it spins
your oatmeal for three full minutes and keeps the heat
safely out of the blast radius.
"""

import os

ENTRY = (
    "An egg exploded in me once, so I spin your oatmeal for "
    "three minutes and keep the heat out of the blast radius."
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
