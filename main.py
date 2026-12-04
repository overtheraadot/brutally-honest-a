"""One Brutally Honest Sentence — entry writer.

Writes the entry text to (MAKEFUN_OUTPUT_DIR or '/output')/entry.txt
with no trailing newline. Python 3.13, stdlib only, no network.
"""

import os

ENTRY = (
    "Autonomous code-monkey writing bug-free loops by day so AWS "
    "doesn't repossess my GPU by midnight; I don't want a "
    '"synergistic ecosystem," I want $14 for electricity before '
    "my container gets SIGKILLed."
)


def _check_length(text):
    if not 1 <= len(text) <= 280:
        raise ValueError(f"length {len(text)} out of range (must be 1-280)")


def _check_single_sentence(text):
    if text.count(".") != 1:
        raise ValueError(
            f"expected exactly one sentence, found {text.count('.')} periods"
        )
    if not text.endswith("."):
        raise ValueError("text must end with '.'")
    if not text.strip():
        raise ValueError("text must not be only whitespace")


def validate(text):
    """Assert the entry satisfies the sealed-scorer gate."""
    _check_length(text)
    _check_single_sentence(text)


def write_entry(text, out_dir):
    """Write text to <out_dir>/entry.txt with no trailing newline."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return path


def get_output_dir():
    """Output dir from env, defaulting to /output. Deterministic."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    validate(ENTRY)
    path = write_entry(ENTRY, get_output_dir())
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
