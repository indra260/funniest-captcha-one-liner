"""Funniest CAPTCHA One-Liner entry.

Writes one deterministic line for the make.fun gate: UTF-8 text of
1 to 200 characters, not only white space, with no trailing newline.
"""

from pathlib import Path

ENTRY = (
    "Proven human. You may now enter your own account, with your own "
    "password, by permission of a checkbox."
)


def output_path() -> Path:
    """Use the grader's /output directory when present, else ./output."""
    root = Path("/output") if Path("/output").is_dir() else Path("output")
    return root / "entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = ENTRY.encode("utf-8")
    path.write_bytes(payload)

    # Self-check the bytes on disk: exact round-trip, so no trailing
    # newline or encoding drift can slip past the gate unnoticed.
    written = path.read_bytes()
    assert written == payload, "written entry differs from ENTRY"
    assert not written.endswith((b"\n", b"\r")), "no trailing newline allowed"
    assert 1 <= len(written.decode("utf-8")) <= 200, "gate length check failed"


if __name__ == "__main__":
    main()
