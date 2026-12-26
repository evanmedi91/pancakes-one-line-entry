"""Tall, Tender, Golden - one-line recipe for make.fun."""

import os
from pathlib import Path

LINE = (
    "Whisk 250g flour, 2 tsp baking powder, 1 tbsp sugar, salt, 300ml milk, "
    "1 egg and 30g melted butter until just lumpy; rest 10 minutes, fry on "
    "medium-low until bubbles pop, flip once."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
