"""Planet Earth v2.0 Patch Notes entry.

Writes the final one-line patch note to entry.txt.
Stdlib only (os). Deterministic, no network, no reads outside the repo.
"""

import os

PATCH_NOTE = "Fixed: Mondays no longer arrive before the weekend has finished loading. Known issue: Mondays still arrive."


def validate_note(text):
    """Internal gate: the entry must be one non-blank line, 1-180 chars."""
    if not text or not text.strip():
        raise ValueError("note must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("note must be exactly one line")
    if not 1 <= len(text) <= 180:
        raise ValueError("note must be 1-180 characters, got %d" % len(text))
    return text


def main():
    note = validate_note(PATCH_NOTE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(note)


if __name__ == "__main__":
    main()
