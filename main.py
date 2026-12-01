"""Standup Alibi Sprint — make.fun entry.

Writes exactly one excuse for missing the morning standup to
/output/entry.txt.

The line (84 characters, 86 bytes, no trailing newline):

    I couldn't stand up — literally. My knees held a vote at 8:59 and the motion failed.

Method: 36 candidate lines were written and scored 0-5 on each of the five
criteria in the published judge brief, in order (see candidates.md in the
builder workdir). This line is the unique top scorer at 24/25 on the brief's
own order: it is the only top-tier line whose joke IS the standup itself
(you cannot stand up for standup), the twist lands in the final words
("the motion failed" — a parliamentary vote held by the speaker's own
knees), "8:59" makes the moment concrete, and it parses on first read in
one breath. It follows the winning pattern from our three earlier
one-liner wins: one concrete image + twist in the last words, a
literalised idiom ("couldn't stand up"), every word earning its place.

Stdlib only. No network, no randomness, no environment secrets. The
output is deterministic: the same bytes on every run.
"""

import hashlib
import os

ENTRY = "I couldn't stand up — literally. My knees held a vote at 8:59 and the motion failed."

# Expected sha256 of ENTRY encoded as UTF-8 (84 characters, 86 bytes, no
# trailing newline). The write-back check below raises unless the bytes on
# disk match this digest exactly, so a corrupted constant or a partial
# write fails loudly instead of shipping a wrong line.
EXPECTED_SHA256 = "9dc7a6fcfc85d18f219ff3d811ed0a4d85e0931ed3e39520f30575351b8b2e6c"

# The competition gate: /output/entry.txt must be UTF-8 text of 1 to 180
# characters, not only whitespace. Enforce it here so a bad line fails
# loudly at build time instead of silently at grading time.
if not (1 <= len(ENTRY) <= 180):
    raise ValueError(f"ENTRY is {len(ENTRY)} characters, gate is 1-180")
if not ENTRY.strip():
    raise ValueError("ENTRY is only whitespace")
if "\n" in ENTRY or "\r" in ENTRY:
    raise ValueError("ENTRY must be a single line")
if any(ord(ch) < 0x20 for ch in ENTRY):
    raise ValueError("ENTRY holds a control character")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("write-back mismatch: entry.txt bytes differ")
    digest = hashlib.sha256(written).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(
            f"sha256 mismatch: wrote {digest}, expected {EXPECTED_SHA256}"
        )
    print(f"wrote {len(written)} bytes to {path} sha256={digest}")


if __name__ == "__main__":
    main()
