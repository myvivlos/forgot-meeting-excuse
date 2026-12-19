"""Entry program for make.fun bounty: The Funniest Excuse for Missing a Meeting.

Writes a validated single-sentence excuse as UTF-8 bytes with no trailing
newline to ``/output/entry.txt`` (or ``$MAKEFUN_OUTPUT_DIR/entry.txt``).
Set ``MAKEFUN_VERBOSE=1`` to print character, byte, word, and SHA-256 metrics.
"""

import hashlib
import os
from pathlib import Path

MEETING_LINE: str = (
    "I was rehearsing my apology so carefully that I missed the meeting I was apologizing for."
)
CHAR_LIMITS: tuple[int, int] = (1, 150)
WORD_LIMIT: int = 20
OUTPUT_FILENAME: str = "entry.txt"
EXPECTED_SHA256: str = (
    "2f7d80f8d319a069a0237294a83a99cc72f6ec356586c2eb4eee22083390d76f"
)


def build_entry(text: str | None = None) -> str:
    """Validate and return the single-sentence meeting excuse.

    The fixed sentence is never rewritten, only checked.

    Args:
        text: Optional candidate text to validate. Defaults to ``MEETING_LINE``.

    Returns:
        The validated entry string, unchanged.

    Raises:
        SystemExit: If ``text`` is not a valid UTF-8 ``str``, falls outside
            ``CHAR_LIMITS``, is whitespace-only, exceeds ``WORD_LIMIT`` words,
            or contains line breaks.
    """
    candidate = MEETING_LINE if text is None else text

    if not isinstance(candidate, str):
        raise SystemExit(
            f"Invalid entry: expected str, got {type(candidate).__name__}."
        )

    try:
        candidate.encode("utf-8", errors="strict")
    except UnicodeEncodeError as exc:
        raise SystemExit(f"Invalid entry: not valid UTF-8 text ({exc}).") from exc

    min_chars, max_chars = CHAR_LIMITS
    char_count = len(candidate)
    if char_count < min_chars or char_count > max_chars:
        raise SystemExit(
            f"Invalid entry: character count {char_count} outside "
            f"allowed range {min_chars}..{max_chars}."
        )

    if not candidate.strip():
        raise SystemExit("Invalid entry: text must not be whitespace-only.")

    word_count = len(candidate.split())
    if word_count > WORD_LIMIT:
        raise SystemExit(
            f"Invalid entry: word count {word_count} exceeds limit of {WORD_LIMIT}."
        )

    if "\n" in candidate or "\r" in candidate:
        raise SystemExit("Invalid entry: text must be a single line with no line breaks.")

    return candidate


def write_entry(out_dir: Path | str, text: str | None = None) -> Path:
    """Create ``out_dir`` if needed and write ``entry.txt`` as UTF-8 bytes.

    Args:
        out_dir: Destination directory for ``entry.txt``.
        text: Optional candidate text to validate and write. Defaults to
            ``MEETING_LINE``.

    Returns:
        Path to the written ``entry.txt`` file.
    """
    entry_text = build_entry(text)
    payload = entry_text.encode("utf-8", errors="strict")

    target_dir = Path(out_dir)
    target_dir.mkdir(parents=True, exist_ok=True)

    output_path = target_dir / OUTPUT_FILENAME
    output_path.write_bytes(payload)
    return output_path


def main() -> None:
    """Run the entry writer using ``MAKEFUN_OUTPUT_DIR``, ``MAKEFUN_VERIFY``, and ``MAKEFUN_VERBOSE``."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = write_entry(out_dir)

    verify = os.environ.get("MAKEFUN_VERIFY") == "1"
    verbose = os.environ.get("MAKEFUN_VERBOSE") == "1"
    if not (verify or verbose):
        return

    payload = output_path.read_bytes()
    digest = hashlib.sha256(payload).hexdigest()

    if verify and digest != EXPECTED_SHA256:
        raise SystemExit(
            f"Verification failed: expected sha256 {EXPECTED_SHA256}, got {digest}."
        )

    if verbose:
        text = payload.decode("utf-8", errors="strict")
        chars = len(text)
        byte_count = len(payload)
        words = len(text.split())
        print(
            f"wrote {output_path}: chars={chars} bytes={byte_count} "
            f"words={words} sha256={digest}"
        )


if __name__ == "__main__":
    main()
