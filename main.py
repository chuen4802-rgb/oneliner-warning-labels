"""Machine-Written Warning Labels, One Line Each.

Deterministic entry program: writes a single original warning-label
sentence to /output/entry.txt and verifies the bytes it wrote.
No randomness, no network, no clock.
"""

from pathlib import Path

ENTRY = "WARNING: This treadmill has logged 312 workouts, 311 of which were you hanging laundry on it while it quietly calculated your excuses."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, f"entry length {len(text)} outside 1-200"
    assert text and not text.isspace()
    assert "\n" not in text
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    read_back = OUTPUT_PATH.read_text(encoding="utf-8")
    assert read_back == text, "round-trip mismatch"
    assert read_back.encode("utf-8") == text.encode("utf-8")
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
