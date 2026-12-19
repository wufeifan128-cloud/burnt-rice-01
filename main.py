"""Burnt rice rescue entry.

Exactly three steps: lift the good top layer away, steam it
back to life with a damp towel, and leave the scorched
bottom behind without scraping.
"""

import os

TEXT = """1. Spoon the unburnt top layer into a clean bowl, stopping well above the scorched bottom — never scrape, or bitter flecks spread through everything.
2. Sprinkle 2 tablespoons of warm water over the rescued rice, cover with a damp towel and lid, and rest 5 minutes so steam restores its texture.
3. Fluff gently with a fork, taste, and finish with a pinch of salt or squeeze of lemon to lift any lingering smoky smell."""


def main() -> None:
    assert len(TEXT.splitlines()) == 3, TEXT
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
