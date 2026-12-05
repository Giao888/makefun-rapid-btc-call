"""Entry for make.fun's 'Rapid BTC Call Sprint'.

The whole entry is the single line in TEXT below: one committed call on
where Bitcoin goes next after the drop below $46,000. Running this file
writes that line, unchanged, to entry.txt in the output directory.
"""

import os

TEXT = (
    "Bitcoin reclaims $48,000 in 48 hours: the break below $46,000 "
    "flushed leveraged longs, and a 19% weekly washout this deep is "
    "capitulation, not a downtrend."
)

OUTPUT_NAME = "entry.txt"
MAX_CHARS = 160


def entry_text():
    """Return the entry line exactly as it should be read by the judges."""
    return TEXT


def write_entry(directory):
    """Write the entry line into a fresh entry.txt inside directory."""
    text = entry_text()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            "entry must be 1 to %d characters, got %d" % (MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    path = os.path.join(directory, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)


def main():
    # The harness points MAKEFUN_OUTPUT_DIR at the folder it reads back;
    # /output is only the local fallback for running the file by hand.
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    write_entry(out)


if __name__ == "__main__":
    main()
