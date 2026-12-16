"""The Printer's Defence — one-line entry.

Joke mechanics: the printer reframes the jam as a deliberate rescue.
Instead of a stock mechanical excuse, it claims it actually read the
document and stopped the print run to save the user from handing in a
page that still contains an obvious placeholder. The concrete detail
("[INSERT NUMBERS HERE]" on page 3) makes the excuse specific, visual,
and unmistakably the printer's own first-person defence.
"""

import os
from pathlib import Path

LINE = "I jammed on purpose: page 3 still says [INSERT NUMBERS HERE], and I wasn't letting you hand that in."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
