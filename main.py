"""Write the dog's one-line Yelp review to /output/entry.txt."""

import os

LINE = (
    "★★★★☆ He says 'sorry' to the kitchen chair he bumps, yet calls "
    "my 3 a.m. water-bowl inspection 'dramatic'—but he warms my "
    "blanket in the dryer, so I renew nightly."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
