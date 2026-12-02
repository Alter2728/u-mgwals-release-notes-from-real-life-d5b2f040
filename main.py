"""Release Notes From Real Life — writes one changelog line to /output/entry.txt."""
import os

# Final line (local judge winner, 71/100) — revised from the runner-up draft.
LINE = "v6.0.0 — Alarm stability improved: the 6:00 wake-up now fails reliably at 6:09, 6:18, and 6:27."


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
