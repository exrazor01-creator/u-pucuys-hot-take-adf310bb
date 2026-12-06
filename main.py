"""Write one controversial but true take on AI coding agents.

The take is unhedged and specific: agents did not make junior
developers obsolete - they forced senior developers to admit most of
their job was boilerplate they were too proud to automate, named
concretely as CRUD endpoints and YAML. It names a real practice,
holds up as true in real work, and is phrased to be repeated.

Gate guard: the entry must be UTF-8 text of 1 to 199 characters, a
single line, and not only white space - the same gate the sealed
scorer applies to /output/entry.txt. Refuse to write anything that
fails it, so a bad line can never reach the judge.
"""

from pathlib import Path

ENTRY = (
    "AI coding agents didn't make junior developers obsolete \u2014 they "
    "made senior developers admit most of their job was CRUD endpoints "
    "and YAML they were too proud to automate."
)

MIN_CHARS = 1
MAX_CHARS = 199


def validate(text: str) -> None:
    """Raise SystemExit unless the text passes the scorer's gate."""
    if not isinstance(text, str):
        raise SystemExit("entry is not text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"entry is {len(text)} characters, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.strip():
        raise SystemExit("entry must not be only white space")
    if text != text.strip():
        raise SystemExit("entry must not have leading or trailing white space")
    if any(ord(ch) < 32 for ch in text):
        raise SystemExit("entry must not contain control characters")
    text.encode("utf-8")  # raises if the text is not valid UTF-8


def main() -> None:
    validate(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
