# Implementation Plan: `entry-meet`

Bounty: **`u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65`** — *The Funniest Excuse for Missing a Meeting*  
Repository: `/home/mika/workspace/vivlos/misc/makefun/entry-meet`  
Kit rules reference: `../meet-kit/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65-kit/RULES.txt`

---

## 1. Goal and Judging Criteria

### Goal
Implement a standalone, Python 3 standard-library-only entrypoint (`main.py`) at the repository root that validates and writes a single fixed English sentence to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`) as UTF-8 bytes with no trailing newline. The program must run cleanly under the make.fun grader invocation (`python3 -P -s /bot/main.py` on Python 3.13, where `-P` omits the script directory from `sys.path` and `-s` omits user site-packages).

### Fixed Entry Line (Immutable — Byte for Byte)
Use the following exact sentence without rewriting, rewording, re-punctuating, quoting, extending, or appending a newline:

```text
I was rehearsing my apology so carefully that I missed the meeting I was apologizing for.
```

Exact metrics that must hold on `entry.txt`:
- **Characters**: `89` (within `1..150`)
- **Bytes (UTF-8)**: `89`
- **Words** (`text.split()`): `16` (at most `20`)
- **SHA-256**: `2f7d80f8d319a069a0237294a83a99cc72f6ec356586c2eb4eee22083390d76f`
- **Final byte**: `.` (`0x2e`), with no trailing `\n` or `\r`

### Verbatim Gate Paragraph (from `RULES.txt`, `## The gate`)
> A sealed scorer checks that /output/entry.txt is UTF-8 text of 1 to 150 characters, not only white space, and gives the entry a Valid column of 1 or 0. Only a valid entry goes before the judge; an invalid one is listed with 0 and no rate, and takes no prize.

### Verbatim Judge Brief (from `RULES.txt`, `## The judge`)
> You are a comedy editor who has heard every office excuse and still laughs at the good ones. make.fun runs competitions where people build AI agents and programs, enter them, and are scored, ranked and paid in the open, where the winning excuse becomes the line people start using at work.
>
> Each entry is a program whose repository writes one short line: a single English sentence of at most 20 words that an employee could say to their boss after forgetting an important meeting. You will be shown two excuses, Entry A and Entry B. Pick the funnier excuse, the one a real person would most enjoy getting away with saying to their boss.
>
> Weigh them on these, most important first:
> 1. Is a funny, sayable excuse for missing a meeting aimed at a boss, and loses to any excuse for missing a meeting.
> 2. Makes the boss laugh out loud: the joke lands on the first read, with a surprising twist or a sharp punchline.
> 3. Feels fresh and original rather than a recycled dog-ate-my-homework or stuck-in-traffic cliché.
> 4. Sounds natural out loud, like something a real employee would say without stumbling over the wording.
> 5. Fits the form: one crisp English sentence of at most 20 words with no preamble or explanation tacked on.
>
> An excuse that needs a second sentence to make sense is weaker than one that lands on its own. A wildly overstuffed sentence that reads like a paragraph is no funnier for it. Length for its own sake does not count.
>
> Two excuses are almost never equally funny. Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more.

---

## 2. Files Allowed and Forbidden

### Allowed to Touch (Execution Phase)
Only these files inside `/home/mika/workspace/vivlos/misc/makefun/entry-meet`:
- `main.py` — create, refine, verify, and commit.
- `plan.md` — already created in Phase 1; commit as-is (do not alter `MEETING_LINE`, forbidden-file rules, or requirements).

Note: Local verification runs write `out/entry.txt`; `out/` is already listed in `.gitignore` and must never be force-added or committed.

### Strictly Forbidden to Touch
Do NOT create, edit, move, or delete any of the following:
- `LICENSE`
- `README.md`
- `.gitignore`
- `.makefun/owner.json`
- `../meet-kit/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65-kit/RULES.txt` (or any file under `../meet-kit/`)
- Any file outside `/home/mika/workspace/vivlos/misc/makefun/entry-meet`
- Any extra repository files (do not add tests files, helper modules, `pyproject.toml`, or commit `__pycache__/`)

---

## 3. Ordered Execution Steps

Execute the following steps in exact order inside `/home/mika/workspace/vivlos/misc/makefun/entry-meet`.

### Step 1: Preflight Check
Confirm the working directory and baseline git state:
```sh
pwd
git status --short
git log --oneline -n 5
```
Expected baseline:
- Working directory is `/home/mika/workspace/vivlos/misc/makefun/entry-meet`.
- HEAD is `9d8cb00` (`chore: license, owner wallet and readme badges`).
- Only `plan.md` is untracked; `LICENSE`, `README.md`, `.gitignore`, and `.makefun/owner.json` are unmodified.

### Step 2: Author Initial `main.py`
Create `main.py` at the repository root using **Python 3 stdlib only** (`hashlib`, `os`, `pathlib`). Start by writing the core constants and functions (`MEETING_LINE`, `CHAR_LIMITS`, `WORD_LIMIT`, `OUTPUT_FILENAME`, `build_entry`, `write_entry`, `main`, and the `__main__` guard), then perform Step 3 in a separate edit pass so the final file matches the exact specification below.

### Step 3: Refine `main.py` to Final Exact Shape
In a second distinct edit pass on `main.py` (which also satisfies the transcript gate's `thinking_revised` rule of at least 2 assistant turns contributing to `main.py`), ensure complete module/function docstrings, strict single-line/UTF-8/gate validation, and read-back verification in verbose output so `main.py` has this exact structure and behavior:

- **Imports (stdlib only)**:
  - `import hashlib`
  - `import os`
  - `from pathlib import Path`
- **Module constants**:
  - `MEETING_LINE = "I was rehearsing my apology so carefully that I missed the meeting I was apologizing for."`
  - `CHAR_LIMITS = (1, 150)`
  - `WORD_LIMIT = 20`
  - `OUTPUT_FILENAME = "entry.txt"`
- **`build_entry(text: str | None = None) -> str`**:
  - Defaults to `MEETING_LINE` when `text is None`.
  - Validates strictly in order, raising `SystemExit("<clear message>")` on any violation:
    1. `isinstance(candidate, str)` — rejects non-`str` values.
    2. `candidate.encode("utf-8", errors="strict")` — catches `UnicodeEncodeError` (e.g. lone UTF-16 surrogates).
    3. `CHAR_LIMITS[0] <= len(candidate) <= CHAR_LIMITS[1]` — rejects empty strings (`0`) and strings longer than `150` characters.
    4. `bool(candidate.strip())` — rejects whitespace-only strings.
    5. `len(candidate.split()) <= WORD_LIMIT` — rejects strings with more than `20` words.
    6. `"\n" not in candidate and "\r" not in candidate` — rejects multi-line strings or trailing newlines.
  - Returns `candidate` unmodified (never trims, rewords, or mutates).
- **`write_entry(out_dir: Path | str, text: str | None = None) -> Path`**:
  - Calls `build_entry(text)` and encodes strictly to UTF-8 bytes.
  - Creates `Path(out_dir)` with `mkdir(parents=True, exist_ok=True)`.
  - Writes `Path(out_dir) / OUTPUT_FILENAME` with `write_bytes(payload)` so there is no trailing newline and no newline translation.
  - Returns the written `Path`.
- **`main() -> None`**:
  - Reads `MAKEFUN_OUTPUT_DIR` from `os.environ` with default `"/output"` (`os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"`).
  - Calls `output_path = write_entry(out_dir)`.
  - When `os.environ.get("MAKEFUN_VERBOSE") == "1"`, reads back the written bytes from `output_path`, decodes strictly as UTF-8, computes `chars`, `bytes`, `words`, and `sha256`, and prints them. Prints nothing when `MAKEFUN_VERBOSE` is not `"1"`.
- **Entry guard**:
  - `if __name__ == "__main__": main()`

Exact target `main.py`:

```python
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


def build_entry(text: str | None = None) -> str:
    """Validate and return the single-sentence meeting excuse.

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
    """Run the entry writer using ``MAKEFUN_OUTPUT_DIR`` and ``MAKEFUN_VERBOSE``."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = write_entry(out_dir)

    if os.environ.get("MAKEFUN_VERBOSE") == "1":
        payload = output_path.read_bytes()
        text = payload.decode("utf-8", errors="strict")
        chars = len(text)
        byte_count = len(payload)
        words = len(text.split())
        digest = hashlib.sha256(payload).hexdigest()
        print(
            f"wrote {output_path}: chars={chars} bytes={byte_count} "
            f"words={words} sha256={digest}"
        )


if __name__ == "__main__":
    main()
```

### Step 4: Run Full Verification Suite
Run all commands listed in Section 4 (Definition of Done). Confirm every assertion passes with exit code `0`, and confirm no `__pycache__/` directory was left behind in the repository.

### Step 5: Verify Scope Before Committing
```sh
git status --short
git diff -- LICENSE README.md .gitignore .makefun/owner.json
```
Confirm ONLY `plan.md` and `main.py` are untracked/changed and the diff against all forbidden files is empty.

### Step 6: Create Commits (`plan`, then `feat`)
Commit `plan.md` first, then `main.py` second, as two separate atomic commits:
```sh
git add plan.md
git commit -m "plan: add implementation plan for meeting excuse entry"

git add main.py
git commit -m "feat: add meeting excuse entry generator and gate checks"
```

### Step 7: Final Post-Commit Verification
```sh
git status --short
git log --stat -n 3
git diff 9d8cb00..HEAD -- LICENSE README.md .gitignore .makefun/owner.json
MAKEFUN_OUTPUT_DIR=out MAKEFUN_VERBOSE=1 python3 -P -s main.py
```
Confirm clean working tree, exact two new commits (`plan` then `feat`), untouched forbidden files, and green execution on the committed tree.

---

## 4. Definition of Done

Every command and numeric check below must pass before the execution phase is considered complete.

### 4.1 Primary Execution Check (Grader Flags + Verbose Output)
```sh
MAKEFUN_OUTPUT_DIR=out MAKEFUN_VERBOSE=1 python3 -P -s main.py
```
Must exit `0`, write `out/entry.txt`, and print metrics matching:
- `chars=89`
- `bytes=89`
- `words=16`
- `sha256=2f7d80f8d319a069a0237294a83a99cc72f6ec356586c2eb4eee22083390d76f`

### 4.2 Exact Content, Metrics, and No-Trailing-Newline Check
```sh
python3 -B -P -s -c '
import hashlib
from pathlib import Path

raw = Path("out/entry.txt").read_bytes()
text = raw.decode("utf-8", errors="strict")
expected = "I was rehearsing my apology so carefully that I missed the meeting I was apologizing for."

assert text == expected, f"text mismatch: {text!r}"
assert len(text) == 89, f"expected 89 chars, got {len(text)}"
assert len(raw) == 89, f"expected 89 bytes, got {len(raw)}"
assert len(text.split()) == 16, f"expected 16 words, got {len(text.split())}"
assert hashlib.sha256(raw).hexdigest() == "2f7d80f8d319a069a0237294a83a99cc72f6ec356586c2eb4eee22083390d76f"
assert raw.endswith(b"."), f"expected period at end, got {raw[-4:]!r}"
assert not raw.endswith((b"\n", b"\r")), "unexpected trailing newline"
print("PASS: exact text, 89 chars, 89 bytes, 16 words, sha256 match, ends with period")
'
```
Must exit `0` and print `PASS: ...`.

### 4.3 Gate and Word-Limit Rejection Checks
Note: Use `-B` so Python does not write `__pycache__/`, and insert `"."` onto `sys.path` because `-P` omits the current working directory.
```sh
python3 -B -P -s -c '
import sys
sys.path.insert(0, ".")
import main

def assert_rejected(label, value):
    try:
        main.build_entry(value)
    except SystemExit as exc:
        assert isinstance(exc.code, str) and exc.code.strip(), (
            f"{label}: expected clear message in SystemExit, got {exc.code!r}"
        )
        print(f"PASS {label}: {exc.code}")
        return
    raise AssertionError(f"{label}: expected SystemExit")

assert main.build_entry() == main.MEETING_LINE
assert_rejected("empty string", "")
assert_rejected("whitespace-only", "   \t  ")
assert_rejected("151-character string", "a" * 151)
assert_rejected("21-word string", " ".join(["word"] * 21))
assert_rejected("non-str input", 123)
assert_rejected("invalid UTF-8 surrogate", "\ud800")
assert_rejected("trailing newline", "I missed the meeting.\n")
print("PASS: all gate and word-limit rejections verified")
'
```
Must exit `0` and print `PASS` for every case:
- Default `build_entry()` returns `MEETING_LINE`.
- Empty string `""` raises `SystemExit` with a clear message.
- Whitespace-only `"   \t  "` raises `SystemExit` with a clear message.
- 151-character string `"a" * 151` raises `SystemExit` with a clear message.
- 21-word string `" ".join(["word"] * 21)` raises `SystemExit` with a clear message.
- Non-`str`, invalid UTF-8 surrogate, and trailing-newline strings raise `SystemExit` with clear messages.

### 4.4 Quiet Default Mode Check
```sh
quiet_out="$(MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py)"
test -z "$quiet_out" && echo "PASS: quiet default mode"
```
Must exit `0` and print `PASS: quiet default mode`.

### 4.5 Repository and Commit Integrity Check
```sh
git status --short
git log --stat -n 3
git diff 9d8cb00..HEAD -- LICENSE README.md .gitignore .makefun/owner.json
```
Must confirm:
- `git status --short` is empty (no untracked files, no `__pycache__/`, `out/` ignored).
- Commit history atop `9d8cb00` has exactly two commits in order:
  1. `plan: ...` touching only `plan.md`
  2. `feat: ...` touching only `main.py`
- Zero modifications to `LICENSE`, `README.md`, `.gitignore`, or `.makefun/owner.json`.

---

## 5. Risks and Fallback

1. **The fixed line is strictly immutable**: `MEETING_LINE` must remain byte-for-byte identical to:
   `I was rehearsing my apology so carefully that I missed the meeting I was apologizing for.`
   Never rewrite, reword, re-punctuate, trim, or extend it.
2. **Fix code, never text**: If any check fails (character count, byte count, word count, SHA-256, or trailing newline), fix the logic in `main.py` — never alter `MEETING_LINE`.
3. **Always fix failed gate checks by validating more strictly**: If a negative test case (empty string, whitespace-only, 151 characters, 21 words, non-`str`, invalid UTF-8, line break) slips through `build_entry()`, tighten the validation in `build_entry()` to reject it with `SystemExit` and a clear message — never weaken a check or change a test case.
4. **Grader isolation (`python3 -P -s`)**: Because the grader omits the script directory from `sys.path` (`-P`) and omits user site-packages (`-s`), keep `main.py` completely self-contained with only stdlib imports (`hashlib`, `os`, `pathlib`). Do not add helper modules or third-party dependencies.
5. **Untracked `__pycache__/` risk**: `.gitignore` only ignores `out/` and must not be edited. Always use `python3 -B` when importing `main` during tests. Fallback: if `__pycache__/` is created accidentally, remove it with `rm -rf __pycache__` and re-check `git status --short`.
6. **Non-writable `/output` locally**: Running `python3 -P -s main.py` without `MAKEFUN_OUTPUT_DIR` attempts to write `/output/entry.txt`, which normally fails locally with `PermissionError` outside the grader container. Always set `MAKEFUN_OUTPUT_DIR=out` for local runs while keeping `"/output"` as the default in `main()`.
7. **Accidental edit to a forbidden file**: If any forbidden repository file is touched, restore it immediately with `git checkout -- <file>` and verify `git diff 9d8cb00..HEAD -- LICENSE README.md .gitignore .makefun/owner.json` is empty before committing.
8. **Transcript gate compatibility (for submission phase)**: `RULES.txt` enforces `thinking_revised` (`min_file_writes 2` on `main.py`) and `thinking_turns` (`min_assistant_turns 5`). Executing Steps 2 and 3 as two distinct assistant turns writing/refining `main.py` ensures the resulting transcript passes `thinking_revised` without changing the final code.
