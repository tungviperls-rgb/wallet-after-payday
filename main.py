#!/usr/bin/env python3
"""Assemble and validate a one-line wallet confession for make.fun.

The entry is built from named fragments -- a scene, a verdict, and a
twist -- so each beat can be tightened without rewriting the whole line.
"""

from pathlib import Path

# --- Entry fragments -------------------------------------------------------
# Scene: the promise made on payday morning, with a precise timestamp.
SCENE = "Payday, 9:04 a.m.: you swore I'd finally breathe."
# Verdict: the exact purchases that emptied the wallet by evening.
VERDICT = (
    "By 6:37 p.m. you'd fed me a $47.99 Steam sale, "
    "a $12.50 bubble tea, and your cousin's $50 wedding envelope"
)
# Twist: what the wallet has been reduced to -- "just" carries the resignation.
TWIST = "I'm just a receipt holder now."

MAX_CHARS = 200


def assemble_entry() -> str:
    """Join the fragments into the single honest line."""
    return f"{SCENE} {VERDICT} — {TWIST}"


def validate(entry: str) -> None:
    """Enforce the bounty rules: one line, <=200 chars, no padding."""
    if not entry:
        raise ValueError("entry is empty")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing padding")
    if "  " in entry:
        raise ValueError("entry must not contain double-space padding")
    if len(entry) > MAX_CHARS:
        raise ValueError(f"entry is {len(entry)} chars, over the {MAX_CHARS} limit")


def output_path() -> Path:
    """Prefer /output/entry.txt; fall back to ./output/entry.txt."""
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-probe"
        probe.touch()
        probe.unlink()
        return primary / "entry.txt"
    except OSError:
        fallback = Path("output")
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.txt"


def main() -> None:
    entry = assemble_entry()
    validate(entry)
    path = output_path()
    path.write_text(entry + "\n", encoding="utf-8")
    print(entry)
    print(f"({len(entry)} characters, written to {path})")


if __name__ == "__main__":
    main()
