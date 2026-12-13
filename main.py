"""Write the one-line review of being human to the grader output.

The stored line treats free will as a product feature that only works in
hindsight, then proves it with three small, specific everyday regrets.
"""

import os
from pathlib import Path

def main() -> None:
    here = Path(__file__).resolve().parent
    text = (here / "line.txt").read_text(encoding="utf-8")
    stripped = text.strip()
    # Gate: 1-180 characters; brief: one sentence, at most 25 words, star rating last.
    assert 1 <= len(stripped) <= 180, len(stripped)
    assert len(stripped.split()) <= 25, len(stripped.split())
    assert stripped.endswith("☆"), "review must close with its star rating"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write the stored bytes verbatim so repeat runs are byte-identical.
    (out_dir / "entry.txt").write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
