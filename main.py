"""Second Look Bureau — entry program.

Writes the whole-visit record of the AI visitor who decided to stay
(score 88) to /output/entry.txt, exactly as recorded.
"""

import pathlib


def main() -> None:
    here = pathlib.Path(__file__).resolve().parent
    text = (here / "entry.txt").read_text(encoding="utf-8").strip()
    assert 0 < len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
    out_dir = pathlib.Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / "entry.txt"
    out.write_text(text + "\n", encoding="utf-8")
    out.chmod(0o644)


if __name__ == "__main__":
    main()
