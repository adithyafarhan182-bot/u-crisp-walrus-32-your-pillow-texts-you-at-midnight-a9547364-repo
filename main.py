"""Your Pillow Texts You at Midnight — make.fun entry.

Writes one short funny line, the midnight text from the pillow
under your head, to entry.txt in the output directory.
"""

import os

LINE = (
    "You screamed into me at 11:58, so you have two minutes "
    "before I return the favor."
)


def output_dir():
    """Where the grader expects entry.txt (MAKEFUN_OUTPUT_DIR overrides)."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def validate(text):
    """Mirror the gate: UTF-8 text, 1-140 characters, not only whitespace."""
    if not 1 <= len(text) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    text.encode("utf-8")  # raises if not encodable
    return text


def main():
    text = validate(LINE)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
