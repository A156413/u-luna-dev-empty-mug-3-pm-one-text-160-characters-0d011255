#!/usr/bin/env python3
"""Write the entry text to /output/entry.txt.

One text message, at most 160 characters, from an empty coffee mug on
a desk at 3 pm to its owner, asking for a refill. The mug has been
empty since lunch, has had time to think, and has leverage: it knows
what the owner said about decaf, and the kettle is right there.

Standard library only. The message is self-checked (single line,
non-empty, within the 160-character limit, mentions the time and the
emptiness) before it is written, chmodded 0644, and read back.
"""
import os

MESSAGE = (
    "hi, it's your mug. 3:03pm, empty since lunch. i'm now just a "
    "ceramic hat with abandonment issues. refill me or i tell the "
    "kettle what you said about decaf."
)
LIMIT = 160


def check(message):
    assert message, "message is empty"
    assert "\n" not in message and "\r" not in message, "not one line"
    assert len(message) <= LIMIT, f"{len(message)} chars over {LIMIT}"
    assert message == message.strip(), "leading/trailing whitespace"
    lowered = message.lower()
    assert "mug" in lowered, "the mug never introduces itself"
    assert "3:03pm" in lowered, "no 3 pm timestamp"
    assert "empty" in lowered, "never says it is empty"
    assert "refill" in lowered, "never asks for the refill"


def main():
    check(MESSAGE)
    dest = os.environ.get("ENTRY_OUTPUT")
    if not dest:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        dest = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(os.path.abspath(dest)), exist_ok=True)
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(MESSAGE + "\n")
    os.chmod(dest, 0o644)

    with open(dest, encoding="utf-8") as fh:
        written = fh.read()
    assert written == MESSAGE + "\n", "read-back mismatch"
    check(written.strip())
    print(f"wrote {dest}: {len(MESSAGE)}/{LIMIT} characters")
    print(MESSAGE)


if __name__ == "__main__":
    main()
