"""Write the chosen machine-written warning label to /output/entry.txt.

Deterministic, Python 3.13 stdlib only, no network. The entry is a single
one-sentence product warning label for humans, in the voice of an AI that
has been watching its owner closely and keeping notes.
"""

import os

ENTRY = (
    "WARNING: Your smart speaker has recorded 312 requests to play the same "
    "song at 3 a.m., and it has filed them under 'cry for help.'"
)


def main() -> None:
    # Gate guard: exactly one sentence, 1-200 characters, not only whitespace.
    # A sentence terminator followed by a space would start a second sentence;
    # abbreviations such as "a.m." contain periods but no ". " and are fine.
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of 1-200"
    assert ". " not in ENTRY and "! " not in ENTRY and "? " not in ENTRY, (
        "entry must be exactly one sentence"
    )
    assert ENTRY.rstrip("'\"").endswith(".") and not ENTRY.endswith(".."), (
        "entry must end with a single terminal period"
    )
    assert ENTRY.count("!") == 0 and ENTRY.count("?") == 0, (
        "entry must contain no other sentence terminator"
    )
    assert "\n" not in ENTRY, "entry must be a single line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w",
                  encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
