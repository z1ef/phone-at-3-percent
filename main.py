# Your Phone at 3% — make.fun entry.
#
# The joke is a choice, not a farewell. A dying phone gets
# one last decision, and instead of begging for a charger or
# saying goodbye, it spends its final percent on evidence
# disposal: 214 screenshots of the ex that the owner told
# everyone were already deleted. The specific count makes
# the secret feel inventoried rather than invented, and the
# owner's lie — not the battery — is the punchline. The
# phone is not pleading; it is quietly covering for someone
# who never asked it to, which is the most loyal thing a
# phone at 3% could do.
#
# Grading channel (program/v1): the grader runs this file
# with stdin closed and reads /output/entry.txt afterwards,
# so nothing here reads stdin or prints the entry. The line
# goes to $MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to
# /output/entry.txt. The output directory itself is never
# chmodded, removed, or renamed — the grader runs as
# uid 65534 against a root-owned /output mount, and touching
# the directory would fail the run. No network, no randomness:
# the bytes are the same on every execution.

import os
import sys

# The entry line, assembled from its three beats so each one
# can be read and weighed on its own: the last choice, the
# counted evidence, and the owner's public lie. Joining the
# parts with single spaces reproduces the line exactly. The
# bounty gate allows 1 to 140 UTF-8 characters of text that
# is not only whitespace; the joined line measures 104
# characters (104 bytes, pure ASCII), leaving 36 characters
# unused. "Everyone" stays because the lie was public, and
# "already" stays because the owner claimed the deletion was
# long done — both words sharpen the betrayal the phone is
# politely cleaning up.
LINE_PARTS = (
    "At 3% I get one choice:",
    "deleting the 214 screenshots of your ex",
    "you told everyone you'd already deleted.",
)
LINE = " ".join(LINE_PARTS)

MAX_CHARS = 140


def check_line(line: str) -> None:
    """Refuse to ship anything the gate would reject."""
    if not line:
        raise ValueError("line is empty")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"line is {len(line)} characters, over the {MAX_CHARS} limit"
        )
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    # Control characters would survive the character-count gate
    # but garble the judge's copy; reject them so the file the
    # grader reads is exactly the printable line checked here.
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("line contains control characters")


def main() -> int:
    check_line(LINE)

    # An empty or whitespace-only $MAKEFUN_OUTPUT_DIR is treated
    # as unset: it is a mis-set environment, not a request to
    # write nowhere.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip() or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    # No trailing newline: the file must be exactly the one
    # line, so what the grader reads is what check_line
    # approved, byte for byte.
    data = LINE.encode("utf-8")
    with open(output_path, "wb") as fh:
        fh.write(data)

    # Read the file back and compare it byte for byte with
    # what was meant to land there. If the write came up short
    # or garbled, failing loudly here beats handing the judge
    # a truncated joke with the lie cut off mid-sentence.
    with open(output_path, "rb") as fh:
        written = fh.read()
    if written != data:
        raise ValueError("entry.txt does not match the line")
    check_line(written.decode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
